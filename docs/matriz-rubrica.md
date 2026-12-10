# Matriz de cumplimiento de la rúbrica

Relaciona cada evidencia que pide la rúbrica del examen final con el archivo que la contiene. Las rutas son relativas a
`evidence/` (ver `evidence/INDICE.md`). Las capturas de `final/` corresponden al despliegue definitivo del 10 de
diciembre de 2026, con la nomenclatura `Mauricio-Becerra-Ivan-Amaya`.

Estados: **Cumple** (la evidencia existe), **Parcial** (existe, pero de la primera prueba o de forma indirecta) y
**Pendiente** (falta tomarla).

## 1. Diagrama y comprensión de la arquitectura

| Evidencia pedida | Archivo | Estado |
|---|---|---|
| Captura del diagrama en la interfaz de Lucidchart | — | Pendiente |
| Imagen exportada del diagrama | `final/local-72-arquitectura-exportada.png`, `../docs/arquitectura.png` | Cumple |
| Explicación escrita de la arquitectura | `../docs/explicacion.md` (secciones 1, 2 y 6) | Cumple |
| Explicación de la autorrecuperación con el ASG | `../docs/explicacion.md` (secciones 3 y 4) | Cumple |

El diagrama incluye flujo de tráfico, dos AZ, ALB, Target Group, ASG, Warm Pool, EC2, S3, IAM, Security Groups,
Internet Gateway, VPC y subredes.

## 2. Stack 1 – S3 Storage (`S3-Mauricio-Becerra-Ivan-Amaya`)

| Evidencia pedida | Archivo | Estado |
|---|---|---|
| Archivo `s3.yml` | `codigo/codigo-02-s3-01.jpg`, `codigo-02-s3-02.jpg` | Cumple |
| Sección Resources y configuración del bucket | `codigo/codigo-02-s3-01.jpg` (líneas 23-52) | Cumple |
| Sección Outputs | `codigo/codigo-02-s3-02.jpg` (líneas 73-94) | Cumple |
| Step exitoso en GitHub Actions | `final/github-03-step-deploy-s3-y-carpetas.png` | Cumple |
| Bucket creado | `final/aws-08-s3-bucket-creado.png` | Cumple |
| Archivos de la aplicación en `app/` | `final/aws-09-s3-app-zip.png` | Cumple |
| Carpetas `logs/deploy/` y `logs/debug/` | `final/aws-29-s3-logs-deploy.png`, `final/aws-30-s3-logs-debug.png` | Cumple |
| Stack creado correctamente | `final/aws-46-cfn-outputs-s3.png`, `final/github-26-deploy-summary-accesos.png` | Cumple |

Complementarias: `final/aws-49-s3-politica-bucket.png` (solo TLS) y `final/aws-50-s3-propiedad-objetos.png`
(ACL deshabilitadas, sin acceso público).

## 3. Stack 2 – IAM Security (`IAM-Mauricio-Becerra-Ivan-Amaya`)

| Evidencia pedida | Archivo | Estado |
|---|---|---|
| Archivo `iam.yml` | `codigo/codigo-03-iam-01.jpg`, `codigo-03-iam-02.jpg` | Cumple |
| Política IAM | `codigo/codigo-03-iam-01.jpg` (líneas 16-37) | Cumple |
| Rol IAM e Instance Profile | `codigo/codigo-03-iam-01.jpg` y `codigo-03-iam-02.jpg` (líneas 39-61) | Cumple |
| Outputs | `codigo/codigo-03-iam-02.jpg` (líneas 63-83) | Cumple |
| Step exitoso en GitHub Actions | `prueba-1/github-11-steps-iam-security.png` | Parcial |
| Política creada | `final/aws-12-iam-politica-creada.png`, `final/aws-52-iam-politica-json.png` | Cumple |
| Rol IAM y sus permisos | `final/aws-14-iam-rol-ec2-instance-profile.png`, `final/aws-13-iam-politica-permisos.png` | Cumple |
| Instance Profile | `final/aws-14-iam-rol-ec2-instance-profile.png` (ARN del perfil) | Cumple |
| Stack creado correctamente | `final/aws-45-cfn-outputs-iam.png` | Cumple |

La política solo concede `s3:GetObject` sobre `app/*` y `s3:PutObject` sobre `logs/*` (mínimo privilegio).

## 4. Stack 3 – Security (`SecurityGroups-Mauricio-Becerra-Ivan-Amaya`)

| Evidencia pedida | Archivo | Estado |
|---|---|---|
| Archivo `security.yml` | `codigo/codigo-04-security-01.jpg`, `codigo-04-security-02.jpg` | Cumple |
| Sección Resources | `codigo/codigo-04-security-01.jpg` y `-02.jpg` (líneas 19-88) | Cumple |
| Sección Outputs | `codigo/codigo-04-security-02.jpg` (líneas 90-102) | Cumple |
| Step exitoso en GitHub Actions | `prueba-1/github-11-steps-iam-security.png` | Parcial |
| Security Group de la EC2 | `final/aws-20-security-groups.png`; reglas en `prueba-1/aws-32-sg-ec2-reglas.png` | Cumple |
| Security Group del ALB | `final/aws-20-security-groups.png`; reglas en `prueba-1/aws-31-sg-alb-reglas.png` | Cumple |
| Reglas configuradas | `final/aws-21-security-group-asg-reglas.png` | Cumple |
| Stack creado correctamente | `final/aws-44-cfn-outputs-security.png` | Cumple |

## 5. Stack 4 – EC2 estática (`EC2-Mauricio-Becerra-Ivan-Amaya`)

| Evidencia pedida | Archivo | Estado |
|---|---|---|
| Archivo `ec2.yml` | `codigo/codigo-05-ec2-01.jpg` a `codigo-05-ec2-05.jpg` | Cumple |
| Recurso EC2 | `codigo/codigo-05-ec2-01.jpg` (líneas 28-42) | Cumple |
| Recurso Elastic IP | `codigo/codigo-05-ec2-05.jpg` (líneas 203-215) | Cumple |
| Bloque UserData | `codigo/codigo-05-ec2-01.jpg` a `codigo-05-ec2-05.jpg` (líneas 43-201) | Cumple |
| Outputs | `codigo/codigo-05-ec2-05.jpg` (líneas 217-237) | Cumple |
| Step exitoso | `prueba-1/github-12-steps-ec2-alb-asg.png` | Parcial |
| Instancia creada y Elastic IP asociada | `final/aws-16-ec2-estatica-elastic-ip.png`, `final/aws-22-elastic-ips.png` | Cumple |
| Rol IAM asignado a la EC2 | `final/aws-18-ec2-estatica-rol-iam.png` | Cumple |
| Sitio web funcionando | `final/aws-17-ec2-estatica-sitio-web.png` | Cumple |
| Archivo `status.html` | `final/aws-28-ec2-estatica-status-html.png` | Cumple |
| ZIP almacenado en S3 | `final/aws-09-s3-app-zip.png` | Cumple |
| `logs/deploy/` y `logs/debug/` con archivos | `final/aws-29-s3-logs-deploy.png`, `final/aws-30-s3-logs-debug.png`, `final/aws-70-s3-contenido-log-deploy.png` | Cumple |
| Stack completado | `final/aws-43-cfn-outputs-ec2.png` | Cumple |

El log de `final/aws-70-s3-contenido-log-deploy.png` registra Instance ID, zona, IP privada, IP pública y fecha.

## 6. Stack 5 – Balanceo y escalabilidad (`ALB-ASG-Mauricio-Becerra-Ivan-Amaya`)

| Evidencia pedida | Archivo | Estado |
|---|---|---|
| Archivo `alb-asg.yml` | `codigo/codigo-06-alb-asg-01.jpg` a `codigo-06-alb-asg-08.jpg` | Cumple |
| Recurso Launch Template | `codigo/codigo-06-alb-asg-03.jpg` a `-06.jpg` (líneas 100-281) | Cumple |
| Recurso Target Group | `codigo/codigo-06-alb-asg-02.jpg` (líneas 67-88) | Cumple |
| Recurso ALB | `codigo/codigo-06-alb-asg-01.jpg` y `-02.jpg` (líneas 52-65) | Cumple |
| Recurso ASG | `codigo/codigo-06-alb-asg-06.jpg` y `-07.jpg` (líneas 283-306) | Cumple |
| Recurso Warm Pool | `codigo/codigo-06-alb-asg-07.jpg` (líneas 308-317) | Cumple |
| Outputs | `codigo/codigo-06-alb-asg-07.jpg` y `-08.jpg` (líneas 319-350) | Cumple |
| Step exitoso | `prueba-1/github-12-steps-ec2-alb-asg.png` | Parcial |
| ALB creado | `final/aws-32-alb-detalle-dns.png`, `final/aws-35-alb-mapa-de-recursos.png` | Cumple |
| DNS público | `final/aws-32-alb-detalle-dns.png`, `final/aws-27-alb-status-html.png` | Cumple |
| Target Group | `final/aws-33-target-group-reemplazo.png` | Cumple |
| Instancias Healthy | `final/aws-34-target-group-healthy.png` | Cumple |
| ASG | `final/aws-31-asg-detalle-lt-v2.png` | Cumple |
| Warm Pool | `final/aws-48-asg-warm-pool.png` | Cumple |
| Stack completado | `final/aws-42-cfn-outputs-alb-asg.png` | Cumple |

El balanceo entre zonas se ve en `final/aws-34-target-group-healthy.png`, con un destino en us-east-1a y otro en
us-east-1b. No hay captura de la página servida desde la instancia de us-east-1b.

## 7. Stack 6 – Automatización y escalabilidad programada (`Automation-Mauricio-Becerra-Ivan-Amaya`)

| Evidencia pedida | Archivo | Estado |
|---|---|---|
| Archivo `automation.yml` | `codigo/codigo-07-automation-01.jpg` a `codigo-07-automation-06.jpg` | Cumple |
| Scheduled Actions | `codigo/codigo-07-automation-02.jpg` (líneas 57-89) | Cumple |
| Versión 2 del Launch Template | `codigo/codigo-07-automation-02.jpg` a `-05.jpg` (Lambda y recurso `LaunchTemplateVersion2`) | Cumple |
| Outputs | `codigo/codigo-07-automation-06.jpg` (líneas 247-274) | Cumple |
| Step exitoso | `final/github-25-deploy-run-exitoso.png` (run completo) | Parcial |
| Scheduled Actions creadas | `final/aws-36-asg-acciones-programadas.png` | Cumple |
| Launch Template versión 2 | `final/aws-24-launch-template-version-2.png` | Cumple |
| Actividades del ASG | `final/aws-68-asg-historial-actividad.png`, `final/aws-69-asg-instance-refresh.png` | Cumple |
| Nuevas instancias con la nueva versión | `final/aws-40-asg-sitio-web-v2.png`, `final/aws-31-asg-detalle-lt-v2.png` | Cumple |
| Stack completado | `final/aws-41-cfn-outputs-automation.png` | Cumple |

Las acciones programadas cambiaron la capacidad del ASG a 3, luego a 4, después a 3 y finalmente a 2
(`final/aws-60` a `aws-67`).

## 8. Workflows

| Evidencia | Archivo | Estado |
|---|---|---|
| `deploy.yml` con un único Job `Deploy` | `codigo/codigo-08-deploy-01.jpg` a `-04.jpg` | Cumple |
| `destroy.yml` con un único Job `Destroy` | `codigo/codigo-09-destroy-01.jpg` a `-03.jpg` | Cumple |
| Deploy ejecutado con éxito | `final/github-25-deploy-run-exitoso.png`, `final/github-26-deploy-summary-accesos.png` | Cumple |
| Destroy ejecutado con éxito y sin recursos restantes | `final/github-71-destroy-run-exitoso.png` | Cumple |
| Autenticación OIDC (sin claves guardadas) | `codigo/codigo-10-bootstrap-oidc-01.jpg` a `-04.jpg`, `prueba-1/aws-04-bootstrap-stack-creado.png` | Cumple |

## 9. Gestión del código fuente (GitFlow)

| Evidencia pedida | Archivo | Estado |
|---|---|---|
| Repositorio creado | `final/github-53-repositorio.png` | Cumple |
| Configuración de colaboradores | — | Pendiente |
| Ramas `main`, `develop` y `feature/*` | `final/github-59-ramas.png` | Cumple |
| Historial de commits | `final/github-55-network-graph.png` | Parcial |
| Pull Requests realizados | `final/github-56-pull-requests.png` | Cumple |
| Merge final hacia `develop` | `final/github-58-merge-feature-a-develop.png` | Cumple |
| Merge final hacia `main` | `final/github-57-merge-develop-a-main.png` | Cumple |
| Commits de ambos integrantes | `final/github-54-contributors.png` | Cumple |
| Aprobación de cada PR por el otro integrante | `final/github-56-pull-requests.png` (columna Approved), `final/github-58-merge-feature-a-develop.png` | Cumple |
| Reglas de protección de `main` y `develop` | — | Pendiente |
| Despliegue restringido a `main` (entornos protegidos) | `codigo/codigo-08-deploy-01.jpg` (línea 45, `if: github.ref == 'refs/heads/main'`) | Parcial |

## Pendientes antes de armar el informe PDF

1. Captura del diagrama dentro de la interfaz de Lucidchart.
2. Steps expandidos del último run de Deploy: IAM, Security, EC2, ALB-ASG y Automation. El historial de GitHub
   Actions conserva el run, así que se pueden capturar aunque la infraestructura ya no exista.
3. GitHub: Settings › Collaborators, Settings › Branches (o Rulesets) de `main` y `develop`,
   Settings › Environments (`aws-despliegue` y `aws-destruccion`) y la página Commits.
4. Comprobar en EC2 › Direcciones IP elásticas que la lista está vacía tras el Destroy.
