# Manual de implementación en AWS

Guía para que el equipo despliegue, verifique y destruya la infraestructura **sin que nadie más opere la
cuenta**. Todas las operaciones que crean, modifican o eliminan recursos las ejecuta una persona del equipo.

**Convenciones**

- 🟢 **Solo lectura**: consulta, no cambia nada ni genera costo.
- 🟡 **Crea o modifica**: crea recursos o cambia configuración.
- 🔴 **Elimina**: borra recursos. No se puede deshacer.
- Región de trabajo: **us-east-1 (N. Virginia)** en todo momento.
- Los precios citados son on-demand en us-east-1 y deben confirmarse en https://calculator.aws antes de desplegar.

**Orden general**

| Fase | Qué se hace | Dónde | Costo |
|---|---|---|---|
| A | Preparar la cuenta: región, créditos, presupuesto, cuotas | Consola AWS | Ninguno |
| B1 | Stack de bootstrap OIDC (una sola vez) | Consola AWS | Ninguno |
| B2 | Variable y entornos protegidos | GitHub | Ninguno |
| B3 | Ejecutar **Deploy** | GitHub Actions | **Empieza el cobro** |
| B4 | Verificar cada stack y tomar evidencias | Consola AWS | Sigue el cobro |
| D | Ejecutar **Destroy** y comprobar que no quede nada | GitHub Actions + consola | Termina el cobro |

---

## A. Preparación de AWS

### Operación A1: Iniciar sesión y fijar la región 🟢

**Objetivo:** entrar a la consola y trabajar siempre en us-east-1.
**Servicio:** Consola de administración de AWS.
**Costo:** ninguno.
**Requisitos previos:** correo y contraseña de la cuenta (usuario raíz) o de un usuario IAM administrador.

**Paso 1:** Abrir https://console.aws.amazon.com e iniciar sesión.
**Paso 2:** Si se entra como usuario raíz y no tiene MFA, activarlo: menú de la cuenta (arriba a la derecha) →
**Security credentials** → **Assign MFA device**.
**Paso 3:** En el selector de región (arriba a la derecha, junto al nombre de la cuenta) elegir
**United States (N. Virginia) us-east-1**.

**Resultado esperado:** la barra superior muestra "N. Virginia".
**Verificación:** abrir CloudFormation; la URL contiene `region=us-east-1`.
**Evidencia:** no se requiere.
**Errores comunes:** trabajar en otra región hace que los stacks "no aparezcan" o que se creen recursos
duplicados en otra región. Revisar siempre el selector antes de cada operación.
**Riesgos:** ninguno.

### Operación A2: Comprobar el plan y los créditos 🟢

**Objetivo:** confirmar que la cuenta está en el plan gratuito y cuántos créditos quedan.
**Servicio:** Billing and Cost Management.
**Costo:** ninguno.
**Requisitos previos:** A1.

**Paso 1:** Buscar **Billing and Cost Management** en la barra de búsqueda.
**Paso 2:** En el menú izquierdo abrir **Credits**: anotar el saldo y la fecha de vencimiento.
**Paso 3:** En **Free Tier** revisar el plan de la cuenta (Free o Paid) y los días restantes.

**Resultado esperado:** plan **Free**, saldo de créditos mayor que cero.
**Verificación:** el saldo coincide con lo que se espera ($100 iniciales más los ganados).
**Evidencia:** opcional, `aws-00-creditos-antes.png` (sin número de cuenta visible).
**Errores comunes:** no ver el menú de facturación con un usuario IAM: hace falta que el usuario raíz haya
activado el acceso de IAM a la facturación.
**Riesgos:** en el plan Free la cuenta se cierra sola al agotarse los créditos o a los 6 meses; nada de este
proyecto debe quedar encendido más de unas horas.

### Operación A3: Crear un presupuesto con alertas 🟡

**Objetivo:** recibir un correo si el uso real empieza a crecer, aunque los créditos lo estén cubriendo.
**Servicio:** AWS Budgets.
**Costo:** ninguno (los primeros presupuestos no se cobran).
**Requisitos previos:** A1.

**Paso 1:** Billing and Cost Management → **Budgets** → **Create budget**.
**Paso 2:** **Customize (advanced)** → **Cost budget** → **Next**.
**Paso 3:** Nombre `Presupuesto-Examen-Cloud`, periodo **Monthly**, tipo **Fixed**, monto **10.00 USD**.
**Paso 4:** En **Advanced options**, **desmarcar Credits**. Por defecto los presupuestos restan los créditos y
mostrarían siempre $0; sin ellos, el presupuesto mide el consumo real.
**Paso 5:** **Next** → **Add an alert threshold**: 50 % del presupuesto, tipo **Actual**, correo del equipo.
Agregar otro umbral al 100 %. → **Next** → **Create budget**.

**Resultado esperado:** el presupuesto aparece en la lista con estado normal.
**Verificación:** abrirlo y comprobar que "Credits" figura como excluido.
**Evidencia:** `aws-00-presupuesto.png`.
**Errores comunes:** dejar los créditos incluidos: la alerta nunca se dispara.
**Riesgos:** ninguno; el presupuesto solo avisa, no apaga recursos.

### Operación A4: Revisar costos potenciales 🟢

**Objetivo:** saber cuánto consume la infraestructura por hora encendida.

| Recurso | Cantidad típica | Precio aproximado (us-east-1) | Por hora |
|---|---|---|---|
| EC2 t3.micro en ejecución | 3 (1 estática + 2 ASG); hasta 4-5 durante escalado o refresh | $0.0104/h c/u | $0.031 – $0.052 |
| IPv4 pública (Elastic IP + 2 del ALB) | 3 | $0.005/h c/u | $0.015 |
| Application Load Balancer | 1 | $0.0225/h + LCU (~$0.008/h con poco tráfico) | ~$0.031 |
| EBS gp3 8 GB | 4 (incluye la del Warm Pool) | ~$0.08 por GB-mes | ~$0.004 |
| S3, Lambda, CloudWatch Logs | mínimo | céntimos | ~$0 |
| NAT Gateway | **no se usa** | — | $0 |
| **Total aproximado** | | | **~$0.08 – $0.10 por hora** |

Referencia: 8 horas encendida ≈ **$0.70**; un día completo ≈ **$2**; olvidarla un mes ≈ **$60–70**,
suficiente para agotar los créditos iniciales. Por eso la destrucción se hace el mismo día.

### Operación A5: Comprobar cuotas 🟢

**Objetivo:** confirmar que la cuenta nueva permite lanzar las instancias necesarias.
**Servicio:** Service Quotas.
**Costo:** ninguno.

**Paso 1:** Buscar **Service Quotas** → **AWS services** → **Amazon Elastic Compute Cloud (Amazon EC2)**.
**Paso 2:** Buscar **Running On-Demand Standard (A, C, D, H, I, M, R, T, Z) instances**. Debe ser **≥ 10 vCPU**
(5 instancias t3.micro × 2 vCPU en el peor momento).
**Paso 3:** Buscar **EC2-VPC Elastic IPs**: debe ser ≥ 1 (normalmente 5).

**Resultado esperado:** ambas cuotas iguales o mayores que lo indicado.
**Errores comunes:** cuentas muy nuevas con cuota de vCPU baja. Si es menor que 10, pedir el aumento desde la
misma pantalla (**Request increase at account level**) o bajar `MaxSize` a 3.
**Riesgos:** ninguno.

### Operación A6: Permisos necesarios

| Quién | Qué necesita |
|---|---|
| Persona que crea el bootstrap (B1) | Permisos de administrador (usuario raíz o usuario IAM con `AdministratorAccess`) |
| Workflows de GitHub | Nada adicional: usan el rol `GitHubActions-Deploy-Mauricio-Becerra-Ivan-Amaya` que crea el bootstrap |
| Persona que revisa la consola | Lectura de CloudFormation, EC2, S3, IAM y Auto Scaling |

---

## B. Creación de la infraestructura

### Operación B1: Stack de bootstrap OIDC 🟡 (una sola vez)

**Objetivo:** permitir que GitHub Actions entre a AWS sin claves permanentes.
**Servicio:** CloudFormation (crea un proveedor OIDC y un rol IAM).
**Costo:** ninguno; IAM no se factura.
**Requisitos previos:** A1; archivo `bootstrap\github-oidc.yml` del repositorio.

**Paso 1:** CloudFormation → **Create stack** → **With new resources (standard)**.
**Paso 2:** **Choose an existing template** → **Upload a template file** → `bootstrap\github-oidc.yml` → **Next**.
**Paso 3:** **Stack name:** `Bootstrap-GitHubOIDC`.
**Paso 4:** Parámetros (dejar los valores por defecto):

| Parámetro | Valor |
|---|---|
| GitHubOwner | `MaoB08` |
| GitHubRepo | `cloud-computing-examen` |
| DeployEnvironment | `aws-despliegue` |
| DestroyEnvironment | `aws-destruccion` |
| NamingSuffix | `Mauricio-Becerra-Ivan-Amaya` |
| BucketName | `mauricio-becerra-0192198` |
| CreateOidcProvider | `true` |

**Paso 5:** **Next** → en *Configure stack options* no cambiar nada → **Next**.
**Paso 6:** Revisar que la región sea us-east-1 y los parámetros correctos. Marcar
**I acknowledge that AWS CloudFormation might create IAM resources with custom names** → **Submit**.

**Resultado esperado:** estado `CREATE_COMPLETE` en 1-2 minutos.
**Verificación:** pestaña **Outputs** → `RoleArn` con el formato `arn:aws:iam::<cuenta>:role/GitHubActions-Deploy-Mauricio-Becerra-Ivan-Amaya`.
**Evidencia:** `aws-00-bootstrap-oidc.png` (tapar el número de cuenta).
**Errores comunes:**

| Error | Solución |
|---|---|
| `Provider ... token.actions.githubusercontent.com already exists` | Eliminar el stack fallido y crearlo de nuevo con `CreateOidcProvider = false` |
| `Requires capabilities: [CAPABILITY_NAMED_IAM]` | No se marcó la casilla del paso 6 |

**Riesgos:** este rol puede crear y borrar los recursos del proyecto. No debe compartirse su ARN fuera del
equipo ni modificarse su política de confianza.

### Operación B2: Configurar GitHub para desplegar 🟡

**Objetivo:** que solo `main`, con aprobación del otro integrante, pueda usar el rol.
**Servicio:** GitHub (no AWS).
**Costo:** ninguno.
**Requisitos previos:** B1 (RoleArn copiado).

**Paso 1:** Repositorio → **Settings → Secrets and variables → Actions → Variables → New repository variable**:
nombre `AWS_ROLE_ARN`, valor el RoleArn.
**Paso 2:** **Settings → Environments → New environment** → `aws-despliegue`:
**Required reviewers**: `MaoB08` e `IvanUfpso`; marcar **Prevent self-review**;
**Deployment branches and tags** → **Selected branches and tags** → **Add deployment branch or tag rule** → `main`.
**Paso 3:** Repetir con el entorno `aws-destruccion`, idéntico.

**Resultado esperado:** dos entornos con 2 revisores y la rama `main`.
**Evidencia:** `github-12-entornos.png`, `github-13-variable-role.png`.
**Errores comunes:** nombre de entorno distinto al del rol (por ejemplo `aws-deploy`): AWS rechazará el token
con *Not authorized to perform sts:AssumeRoleWithWebIdentity*.
**Riesgos:** ninguno.

### Operación B3: Ejecutar el workflow Deploy 🟡 (empieza el cobro)

**Objetivo:** crear los 7 stacks en orden, subir la aplicación y comprobar que responde.
**Servicio:** GitHub Actions → CloudFormation.
**Costo:** ~$0.08–0.10 por hora desde este momento (ver A4).
**Requisitos previos:** B1, B2, merge final a `main` hecho, lista de control "antes del despliegue" (sección E).

**Paso 1:** Elegir los horarios de las acciones programadas. Si el despliegue empieza a las **15:00**, usar
(formato `minuto hora * * *`, hora de Bogotá):

| Entrada | Ejemplo | Efecto |
|---|---|---|
| scale_out_1 | `40 15 * * *` | capacidad deseada 3 |
| scale_out_2 | `50 15 * * *` | capacidad deseada 4 |
| scale_in_1 | `0 16 * * *` | capacidad deseada 3 |
| scale_in_2 | `10 16 * * *` | capacidad deseada 2 |
| app_version_v2 | `v2` | versión que mostrará el Launch Template nuevo |

El deploy tarda unos 15–25 minutos; deje al menos 30 minutos entre el inicio y la primera acción.

**Paso 2:** GitHub → **Actions** → **Deploy** → **Run workflow** → rama **main** → completar las entradas →
**Run workflow**.
**Paso 3:** El otro integrante entra a la ejecución → **Review deployments** → marca `aws-despliegue` →
**Approve and deploy**.
**Paso 4:** Seguir los Steps. Cada stack es un Step con su nombre (por ejemplo "Deploy S3 Stack").

**Resultado esperado:** todos los Steps en verde. El resumen de la ejecución muestra la tabla de stacks en
`CREATE_COMPLETE` y las URL de la EC2 estática y del ALB.
**Verificación:** abrir ambas URL en el navegador; recargar la del ALB varias veces y ver cambiar el Instance ID
y la zona.
**Evidencia:** `github-14-deploy-ok.png` (lista de Steps) y una captura de cada Step de stack expandido
(`github-15-step-s3.png`, `-iam`, `-security`, `-ec2`, `-alb-asg`, `-automation`).
**Errores comunes:** ver tabla de la sección B5.
**Riesgos:** si el workflow falla a mitad, los stacks ya creados **siguen cobrando**. Corregir y volver a
ejecutar Deploy, o ejecutar Destroy.

### Operación B4: Verificar cada stack y tomar evidencias 🟢

Para todas: **CloudFormation → Stacks → (stack) →** pestañas **Resources** y **Outputs**. Cada stack debe estar
en `CREATE_COMPLETE` (📸 `aws-stack-<nombre>.png`).

| Stack | Dónde verificar en la consola | Qué debe verse | Capturas (rúbrica) |
|---|---|---|---|
| **Network-Mauricio-Becerra-Ivan-Amaya** | VPC → Your VPCs / Subnets / Route tables / Endpoints | `VPC-Mauricio-Becerra-Ivan-Amaya` 10.0.0.0/16; 4 subredes en 2 AZ; 2 tablas de rutas; endpoint S3 tipo Gateway | `aws-network-vpc.png`, `aws-network-subredes.png` |
| **S3-Mauricio-Becerra-Ivan-Amaya** | S3 → `mauricio-becerra-0192198` | Carpetas `app/`, `logs/deploy/`, `logs/debug/`; `app/app.zip`; pestaña Permissions con *Block all public access: On*; Properties con cifrado SSE-S3 | `aws-s3-bucket.png`, `aws-s3-app-zip.png`, `aws-s3-logs.png` |
| **IAM-Mauricio-Becerra-Ivan-Amaya** | IAM → Policies / Roles | `Policy-S3-EC2-Mauricio-Becerra-Ivan-Amaya` (JSON con GetObject y PutObject); `Role-EC2-Mauricio-Becerra-Ivan-Amaya` con la política; Instance profile `InstanceProfile-EC2-Mauricio-Becerra-Ivan-Amaya` | `aws-iam-politica.png`, `aws-iam-rol.png`, `aws-iam-instance-profile.png` |
| **SecurityGroups-Mauricio-Becerra-Ivan-Amaya** | EC2 → Security Groups | `SecurityGroups-EC2-…`, `-ALB-…`, `-ASG-…`; reglas de entrada (80; en ASG el origen es el SG del ALB) | `aws-sg-ec2.png`, `aws-sg-alb.png`, `aws-sg-reglas.png` |
| **EC2-Mauricio-Becerra-Ivan-Amaya** | EC2 → Instances / Elastic IPs | `EC2-Mauricio-Becerra-Ivan-Amaya` *Running* con Elastic IP; pestaña Security → IAM Role = `Role-EC2-…`; `http://<EIP>/` y `/status.html` responden | `aws-ec2-instancia-eip.png`, `aws-ec2-rol.png`, `aws-ec2-sitio.png`, `aws-ec2-status.png`, `aws-s3-logs-ec2.png` |
| **ALB-ASG-Mauricio-Becerra-Ivan-Amaya** | EC2 → Load Balancers / Target Groups / Auto Scaling Groups | ALB *Active* con su DNS; Target Group con 2 destinos *Healthy*; ASG con 2 instancias en 2 AZ; pestaña **Instance management → Warm pool** con 1 instancia *Warmed:Stopped* | `aws-alb.png`, `aws-alb-dns.png`, `aws-tg-healthy.png`, `aws-asg.png`, `aws-warm-pool.png` |
| **Automation-Mauricio-Becerra-Ivan-Amaya** | ASG → **Automatic scaling** / **Activity**; EC2 → Launch Templates | 4 Scheduled Actions; `LT-Mauricio-Becerra-Ivan-Amaya` con versiones 1 y 2 (la 2 por defecto); en Activity, el *instance refresh* y luego los cambios de capacidad; la app en instancias nuevas muestra "v2 · Launch Template v2" | `aws-scheduled-actions.png`, `aws-lt-version2.png`, `aws-asg-actividad.png`, `aws-instancias-v2.png` |

**Prueba de auto-recuperación (opcional, recomendada para la sustentación):** EC2 → Instances → seleccionar una
instancia `ASG-Mauricio-Becerra-Ivan-Amaya` en servicio → **Instance state → Terminate instance** 🔴. En 1-3 minutos el ASG
toma una instancia del Warm Pool y el Target Group vuelve a 2 *Healthy*. 📸 `aws-autorecuperacion.png`
(pestaña Activity).

### Operación B5: Errores posibles en el despliegue y su solución

| Síntoma (Step o evento) | Causa probable | Solución |
|---|---|---|
| "Configurar credenciales AWS" falla con *Not authorized to perform sts:AssumeRoleWithWebIdentity* | Variable `AWS_ROLE_ARN` mal copiada o entorno con otro nombre | Revisar B1 paso de Outputs y B2 |
| El job queda en *Waiting* | Falta la aprobación del entorno | El otro integrante aprueba en **Review deployments** |
| `... is not authorized to perform: <acción>` en un stack | Al rol de GitHub le falta un permiso | Enviar el mensaje completo para ampliar la política del bootstrap |
| S3: `mauricio-becerra-0192198 already exists` | El nombre del bucket está tomado por otra cuenta | Cambiar `BUCKET` en ambos workflows y `BucketName` en el bootstrap |
| EC2 o ALB-ASG en `CREATE_FAILED` con `VcpuLimitExceeded` | Cuota de vCPU insuficiente | Ver A5 |
| "Verificar resultados" falla para el ALB | Instancias aún arrancando o UserData con error | Esperar y recargar; revisar `logs/debug/` en S3 y Target Group → Targets → motivo |
| Instancias del ASG se reemplazan en bucle | El despliegue falla y borra `status.html` | Abrir el último archivo de `logs/deploy/` y `logs/debug/` |
| Automation en `CREATE_FAILED` | Error de la Lambda | CloudWatch → Log groups → `/aws/lambda/LT-Updater-Mauricio-Becerra-Ivan-Amaya` |
| `ROLLBACK_COMPLETE` en un stack | Falló en la primera creación | Corregir la causa, **eliminar ese stack** (CloudFormation → Delete) y volver a ejecutar Deploy |

---

## C. Comandos AWS CLI (opcionales, en AWS CloudShell)

El equipo no tiene AWS CLI instalado y no lo necesita. Para consultas rápidas se puede usar **CloudShell**:
icono `>_` en la barra superior de la consola (us-east-1). Ya trae la CLI autenticada con la sesión de la consola.

### Consultas 🟢 (solo lectura, sin costo)

| Para qué | Comando | Resultado esperado |
|---|---|---|
| Estado de los stacks | `aws cloudformation describe-stacks --query "Stacks[?ends_with(StackName,'Mauricio-Becerra-Ivan-Amaya')].[StackName,StackStatus]" --output table` | 7 stacks en `CREATE_COMPLETE` o `UPDATE_COMPLETE` (el bootstrap no termina en el sufijo y no aparece) |
| Outputs de un stack | `aws cloudformation describe-stacks --stack-name ALB-ASG-Mauricio-Becerra-Ivan-Amaya --query "Stacks[0].Outputs" --output table` | DNS del ALB, ASG, LT |
| Contenido del bucket | `aws s3 ls s3://mauricio-becerra-0192198 --recursive` | `app/app.zip` y logs |
| Leer el último log de despliegue | `aws s3 ls s3://mauricio-becerra-0192198/logs/deploy/` y luego `aws s3 cp s3://mauricio-becerra-0192198/logs/deploy/<archivo> -` | Pasos con Instance ID, fecha e IPs |
| Salud del Target Group | `aws elbv2 describe-target-health --target-group-arn $(aws cloudformation describe-stacks --stack-name ALB-ASG-Mauricio-Becerra-Ivan-Amaya --query "Stacks[0].Outputs[?OutputKey=='TargetGroupArn'].OutputValue" --output text) --output table` | 2 destinos `healthy` |
| Warm Pool | `aws autoscaling describe-warm-pool --auto-scaling-group-name ASG-Mauricio-Becerra-Ivan-Amaya --query "Instances[].[InstanceId,LifecycleState]" --output table` | 1 instancia `Warmed:Stopped` |
| Acciones programadas | `aws autoscaling describe-scheduled-actions --auto-scaling-group-name ASG-Mauricio-Becerra-Ivan-Amaya --query "ScheduledUpdateGroupActions[].[Recurrence,DesiredCapacity,TimeZone]" --output table` | 4 acciones |
| Versiones del Launch Template | `aws ec2 describe-launch-template-versions --launch-template-name LT-Mauricio-Becerra-Ivan-Amaya --query "LaunchTemplateVersions[].[VersionNumber,DefaultVersion,VersionDescription]" --output table` | versiones 1 y 2 |
| Actividad del ASG | `aws autoscaling describe-scaling-activities --auto-scaling-group-name ASG-Mauricio-Becerra-Ivan-Amaya --max-items 10 --query "Activities[].[StartTime,StatusCode,Description]" --output table` | refresh y cambios de capacidad |

### Modificaciones 🟡 (solo si se necesitan)

| Para qué | Comando | Riesgo / costo |
|---|---|---|
| Forzar que la EC2 estática descargue un ZIP nuevo | `aws ec2 reboot-instances --instance-ids <id>` | Corte de ~1 minuto en la EC2 estática |
| Probar el escalado sin esperar la hora | `aws autoscaling set-desired-capacity --auto-scaling-group-name ASG-Mauricio-Becerra-Ivan-Amaya --desired-capacity 3` | Una instancia más encendida (~$0.01/h) |

### Eliminaciones 🔴 (solo como respaldo si destroy.yml falla)

Ejecutar en este orden, **uno por uno**, esperando a que cada uno termine
(`aws cloudformation wait stack-delete-complete --stack-name <stack>`):

```bash
aws cloudformation delete-stack --stack-name Automation-Mauricio-Becerra-Ivan-Amaya
aws cloudformation delete-stack --stack-name ALB-ASG-Mauricio-Becerra-Ivan-Amaya
aws cloudformation delete-stack --stack-name EC2-Mauricio-Becerra-Ivan-Amaya
aws cloudformation delete-stack --stack-name SecurityGroups-Mauricio-Becerra-Ivan-Amaya
aws cloudformation delete-stack --stack-name IAM-Mauricio-Becerra-Ivan-Amaya
aws s3 rm s3://mauricio-becerra-0192198 --recursive
aws cloudformation delete-stack --stack-name S3-Mauricio-Becerra-Ivan-Amaya
aws cloudformation delete-stack --stack-name Network-Mauricio-Becerra-Ivan-Amaya
```

---

## D. Destrucción

### Operación D1: Ejecutar el workflow Destroy 🔴

**Objetivo:** eliminar los 7 stacks en orden inverso y confirmar que no quede nada facturable.
**Servicio:** GitHub Actions → CloudFormation.
**Costo:** detiene el cobro al terminar.
**Requisitos previos:** todas las evidencias de AWS tomadas (no se pueden recuperar después).

**Paso 1:** GitHub → **Actions** → **Destroy** → **Run workflow** → rama **main** → en confirmación escribir
exactamente `DESTRUIR-Mauricio-Becerra-Ivan-Amaya` → **Run workflow**.
**Paso 2:** El otro integrante aprueba el entorno `aws-destruccion`.
**Paso 3:** Seguir los Steps: Automation → ALB-ASG → EC2 → Security → IAM → vaciar y eliminar S3 → Network.
Tarda unos 10-20 minutos (el ALB y el Warm Pool son los más lentos).

**Resultado esperado:** todos los Steps en verde; el último muestra la tabla "Recursos restantes" con **0** en
todas las filas.
**Verificación:** sección D2.
**Evidencia:** `github-16-destroy-ok.png` (Steps y tabla final).
**Errores comunes:**

| Síntoma | Solución |
|---|---|
| "Validar confirmación" falla | La frase no es exacta (mayúsculas y guiones) |
| Security o Network en `DELETE_FAILED` por *DependencyViolation* | El script reintenta solo; si falla 3 veces, esperar 5 minutos y ejecutar Destroy otra vez |
| La tabla final muestra algo distinto de 0 | Revisar ese recurso en la consola (D2) y eliminarlo |

**Riesgos:** irreversible. El bucket se vacía: los logs se pierden (descargarlos antes si se quieren conservar).

### Operación D2: Comprobar que no queden recursos facturables 🟢

En **us-east-1**, cada pantalla debe estar vacía de recursos del proyecto:

| Consola | Qué revisar |
|---|---|
| CloudFormation → Stacks | Solo queda `Bootstrap-GitHubOIDC` (no genera costo) |
| EC2 → Instances | Ninguna instancia `EC2-` o `ASG-Mauricio-Becerra-Ivan-Amaya` en *running* ni *stopped* (las *terminated* desaparecen solas) |
| EC2 → Elastic IPs | Ninguna dirección |
| EC2 → Volumes | Ningún volumen *available* |
| EC2 → Load Balancers | Ninguno |
| EC2 → Auto Scaling Groups | Ninguno |
| VPC → NAT gateways | Ninguno (el proyecto no crea NAT, pero conviene confirmarlo) |
| S3 | No existe `mauricio-becerra-0192198` |
| Billing → Bills (al día siguiente) | El consumo dejó de crecer |

📸 `aws-99-sin-recursos.png` (CloudFormation solo con el bootstrap y EC2 sin instancias).

### Operación D3: Eliminar el bootstrap 🔴 (solo al cerrar el curso)

Cuando ya no se vayan a ejecutar los workflows: CloudFormation → `Bootstrap-GitHubOIDC` → **Delete**. Borra el
rol y el proveedor OIDC. No tiene costo mientras exista, así que puede quedarse hasta la calificación.

---

## E. Control de costos

### Lista de control ANTES de cada despliegue

- [ ] Región **us-east-1** seleccionada.
- [ ] Saldo de créditos revisado (A2) y presupuesto con alertas creado (A3).
- [ ] No hay stacks del proyecto de una ejecución anterior (CloudFormation → Stacks).
- [ ] No hay Elastic IPs sueltas ni volúmenes *available* (EC2).
- [ ] Hay tiempo para tomar todas las evidencias y **destruir el mismo día**.
- [ ] Horarios de las Scheduled Actions calculados para que ocurran durante la sesión.
- [ ] El otro integrante está disponible para aprobar Deploy y Destroy.

### Lista de control DESPUÉS de cada despliegue

- [ ] Evidencias de los 7 stacks tomadas (B4).
- [ ] Logs descargados si se quieren conservar.
- [ ] **Destroy ejecutado** y tabla final en 0 (D1).
- [ ] Revisión manual de D2 hecha.
- [ ] Al día siguiente: Billing → Bills o Cost Explorer sin cargos nuevos creciendo.
- [ ] Si algo quedó encendido por error: eliminarlo de inmediato y anotar cuánto tiempo estuvo activo.
