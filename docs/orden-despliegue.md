# Orden de creación y destrucción de los stacks

Este documento resume cómo se conectan los siete stacks y en qué orden deben crearse y eliminarse.
La verificación se hizo con `scripts/check-references.py` y cfn-lint sobre los templates de `templates/`.

## 1. Stacks, responsables y requisitos

| # | Stack | Template | Responsable | Capacidad requerida |
|---|---|---|---|---|
| 0 | `Network-Mauricio-Becerra-Ivan-Amaya` | `network.yml` | Integrante 1 | — |
| 1 | `S3-Mauricio-Becerra-Ivan-Amaya` | `s3.yml` | Integrante 1 | — |
| 2 | `IAM-Mauricio-Becerra-Ivan-Amaya` | `iam.yml` | Integrante 1 | `CAPABILITY_NAMED_IAM` |
| 3 | `SecurityGroups-Mauricio-Becerra-Ivan-Amaya` | `security.yml` | Integrante 1 | — |
| 4 | `EC2-Mauricio-Becerra-Ivan-Amaya` | `ec2.yml` | Integrante 2 | — |
| 5 | `ALB-ASG-Mauricio-Becerra-Ivan-Amaya` | `alb-asg.yml` | Integrante 2 | — |
| 6 | `Automation-Mauricio-Becerra-Ivan-Amaya` | `automation.yml` | Integrante 2 | `CAPABILITY_NAMED_IAM` |

`CAPABILITY_NAMED_IAM` es obligatoria en los stacks que crean roles o políticas IAM con nombre propio.

## 2. Dependencias entre stacks (Exports → ImportValue)

| Stack | Importa de | Valores importados | Lo importan |
|---|---|---|---|
| Network | — | — | Security, EC2, ALB-ASG |
| S3 | — | — | IAM, EC2, ALB-ASG |
| IAM | S3 | `BucketArn` | EC2, ALB-ASG, Automation |
| Security | Network | `VpcId`, `VpcCidr` | EC2, ALB-ASG |
| EC2 | Network, S3, IAM, Security | `PublicSubnet1Id`, `BucketName`, `InstanceProfileName`, `Ec2SecurityGroupId` | — |
| ALB-ASG | Network, S3, IAM, Security | subredes públicas y privadas, `VpcId`, `BucketName`, `InstanceProfileName`, `AlbSecurityGroupId`, `AsgSecurityGroupId` | Automation |
| Automation | IAM, ALB-ASG | `Ec2RoleArn`, `LaunchTemplateId`, `AutoScalingGroupName` | — |

Ningún stack importa un valor de un stack posterior en el orden de despliegue.

### Dependencias que no pasan por Exports

| Dependencia | Por qué importa | Cómo se resuelve |
|---|---|---|
| `app/app.zip` debe existir en S3 antes de crear EC2 y ALB-ASG | El UserData lo descarga al arrancar (reintenta 10 veces durante unos 2,5 minutos) | `deploy.yml` sube el ZIP justo después del stack S3 |
| Carpetas `app/`, `logs/deploy/`, `logs/debug/` | CloudFormation no crea objetos dentro de un bucket | `deploy.yml` las crea en un Step después del stack S3 |
| Nombre del bucket en `network.yml` y `s3.yml` | La política del S3 Gateway Endpoint lo nombra explícitamente | Ambos templates usan el mismo parámetro `BucketName` (`mauricio-becerra-0192198`) |
| Versión del Launch Template | Automation crea la v2 fuera del control del stack ALB-ASG | No actualizar ALB-ASG después de Automation; destruir siempre en orden inverso |

### Parámetros compartidos (verificados como coherentes)

| Parámetro | Valor | Stacks |
|---|---|---|
| `NamingSuffix` | `Mauricio-Becerra-Ivan-Amaya` | todos |
| `BucketName` | `mauricio-becerra-0192198` | Network, S3 |
| `InstanceType` | `t3.micro` | EC2, ALB-ASG |
| `LatestAmiId` | `/aws/service/ami-amazon-linux-latest/al2023-ami-kernel-default-x86_64` | EC2, ALB-ASG |

## 3. Orden de creación (`deploy.yml`)

1. **Network** → VPC, subredes, IGW, tablas de rutas, S3 Gateway Endpoint.
2. **S3** → bucket privado y cifrado.
3. *Paso sin stack:* crear `app/`, `logs/deploy/` y `logs/debug/`, empaquetar la aplicación y subir `app/app.zip`.
4. **IAM** → política, rol e Instance Profile.
5. **Security** → SG-EC2, SG-ALB y SG-ASG.
6. **EC2** → instancia estática y Elastic IP.
7. **ALB-ASG** → ALB, Target Group, Launch Template v1, ASG y Warm Pool.
8. **Automation** → Scheduled Actions, Launch Template v2 e instance refresh.
9. *Verificación:* leer los Outputs, consultar `http://<Elastic IP>/status.html` y `http://<DNS del ALB>/status.html`.

Si un stack falla, los siguientes no deben ejecutarse: dependen de sus Exports.

## 4. Orden de destrucción (`destroy.yml`)

El orden es exactamente el inverso. CloudFormation rechaza borrar un stack cuyos Exports siguen
importados por otro, así que cualquier otro orden falla.

1. **Automation** → elimina las Scheduled Actions, la Lambda, su rol y su grupo de logs.
2. **ALB-ASG** → elimina Warm Pool, ASG (termina sus instancias), ALB, Target Group y Launch Template con todas sus versiones.
3. **EC2** → termina la instancia y libera la Elastic IP.
4. **Security** → elimina los tres Security Groups.
5. **IAM** → elimina Instance Profile, rol y política.
6. **S3** → primero se **vacía** el bucket (ZIP y logs) y después se elimina el stack. S3 no permite borrar un bucket con objetos.
7. **Network** → elimina endpoint, subredes, tablas de rutas, IGW y VPC.

El bucket se vacía después de eliminar EC2 y ALB-ASG para que ninguna instancia siga escribiendo logs.

### Bloqueos posibles al destruir

| Síntoma | Causa | Solución |
|---|---|---|
| `Export ... cannot be deleted as it is in use by ...` | Se intentó borrar un stack antes que otro que lo importa | Respetar el orden de esta sección |
| Security o Network quedan en `DELETE_FAILED` por `DependencyViolation` | Las interfaces de red del ALB tardan unos minutos en liberarse | Esperar 2 o 3 minutos y volver a eliminar el stack |
| S3 en `DELETE_FAILED` por `BucketNotEmpty` | Quedaron objetos en el bucket | Vaciar el bucket y repetir la eliminación |

## 5. Comprobación final de costos

Después de la destrucción no debe quedar:

- ninguna instancia EC2 en ejecución ni detenida (incluidas las del Warm Pool),
- ninguna Elastic IP asignada,
- ningún Load Balancer,
- ningún volumen EBS disponible,
- ningún bucket `mauricio-becerra-0192198`.
