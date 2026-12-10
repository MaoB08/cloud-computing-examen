# Explicación técnica de la arquitectura

> Documento base. Se completa en las etapas siguientes con los detalles de cada stack.

## 1. Visión general

La solución se despliega en la región **us-east-1** dentro de una VPC propia (`10.0.0.0/16`) que abarca
dos zonas de disponibilidad. Cada zona tiene una subred pública y una privada:

| Subred | CIDR | Zona | Contenido |
|---|---|---|---|
| Pública A | 10.0.1.0/24 | us-east-1a | EC2 estática con Elastic IP, nodo del ALB |
| Pública B | 10.0.2.0/24 | us-east-1b | nodo del ALB |
| Privada A | 10.0.11.0/24 | us-east-1a | instancias del Auto Scaling Group |
| Privada B | 10.0.12.0/24 | us-east-1b | instancias del Auto Scaling Group y Warm Pool |

Las subredes públicas salen a internet por el Internet Gateway. Las privadas no tienen salida a internet:
llegan a Amazon S3 por un **S3 Gateway Endpoint**, que no tiene costo. Por ese endpoint las instancias
descargan la aplicación, suben los logs e instalan Apache, porque los repositorios de Amazon Linux 2023
están alojados en S3. Así se evita el NAT Gateway, que es uno de los recursos más costosos de la cuenta.

## 2. Flujo de tráfico

1. El usuario accede por internet y entra a la VPC por el Internet Gateway.
2. Hacia la **EC2 estática** llega por su Elastic IP; Apache responde con la aplicación publicada.
3. Hacia la **arquitectura escalable** llega por el nombre DNS del Application Load Balancer.
4. El ALB envía la petición a su Target Group, que solo considera instancias que superan el health check
   sobre `/status.html`.
5. El Target Group distribuye las solicitudes entre las instancias sanas de ambas zonas.

## 3. Respuesta ante fallos

- Si una instancia deja de responder al health check, el Target Group la marca como *unhealthy* y deja de
  enviarle tráfico; el Auto Scaling Group la termina y lanza un reemplazo.
- El reemplazo sale primero del **Warm Pool**: una instancia que ya ejecutó su configuración inicial y quedó
  detenida, por lo que entra en servicio más rápido que una instancia nueva.
- Si una zona de disponibilidad completa falla, la otra sigue atendiendo y el ASG rebalancea su capacidad.

## 4. Comportamiento del Auto Scaling Group ante cambios de capacidad

- Capacidad base: mínimo 2, deseado 2, máximo 4.
- Las **Scheduled Actions** del stack de automatización modifican la capacidad deseada en horarios
  definidos (dos incrementos y dos reducciones, zona horaria `America/Bogota`).
- Al aumentar, el ASG toma instancias del Warm Pool o lanza nuevas según el Launch Template vigente; al
  reducir, termina instancias manteniendo el equilibrio entre zonas.

## 5. Versionado del Launch Template

- La **versión 1** se define en `alb-asg.yml`. Su UserData no incrusta la aplicación: descarga de S3 el
  `app.zip` que el workflow `deploy.yml` construye a partir del repositorio.
- La **versión 2** la crea `automation.yml` sobre el mismo Launch Template y el ASG pasa a usarla mediante
  un *instance refresh*, de modo que las instancias nuevas se lanzan con la nueva versión.
- Desde la consola de AWS también puede crearse una versión adicional y asignarla al ASG.

## 6. Seguridad

| Security Group | Entrada permitida |
|---|---|
| SG-EC2 | HTTP 80 desde internet |
| SG-ALB | HTTP 80 desde internet |
| SG-ASG | HTTP 80 únicamente desde SG-ALB |

No se abre SSH; la depuración se hace con los logs que las instancias suben a `logs/debug/`. El rol IAM de
las instancias solo puede leer `app/*` y escribir en `logs/*` del bucket del proyecto. GitHub Actions se
autentica con OIDC, sin claves de acceso permanentes.
