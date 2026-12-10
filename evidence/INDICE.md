# Índice de evidencias

Cada captura se renombró con el prefijo de su categoría (`codigo-`, `aws-`, `github-`, `local-`) y un número que respeta el orden en que se tomó. La última columna conserva el nombre original del archivo.

| Carpeta | Contenido | ¿Se versiona? |
|---|---|---|
| `codigo/` | Capturas de los YAML abiertos en VS Code | Sí |
| `local/` | Pruebas locales de la aplicación y estructura del proyecto | Sí |
| `final/` | Despliegue definitivo del 10 de diciembre (nomenclatura `Mauricio-Becerra-Ivan-Amaya`) | No (ver nota) |
| `prueba-1/` | Primera prueba del 9 de diciembre (nomenclatura anterior `Mauricio-Becerra`) | No (ver nota) |

> **Nota.** Las capturas de la consola de AWS muestran el ID de la cuenta en los ARN. Como el repositorio es público, `final/` y `prueba-1/` quedan fuera de Git (`.gitignore`) y solo se usan en el informe PDF que se entrega en la UVIRTUAL.

## codigo/

| Archivo | Archivo fuente |
|---|---|
| `codigo-01-network-01.jpg` | `templates/network.yml` (página 1) |
| `codigo-01-network-02.jpg` | `templates/network.yml` (página 2) |
| `codigo-01-network-03.jpg` | `templates/network.yml` (página 3) |
| `codigo-01-network-04.jpg` | `templates/network.yml` (página 4) |
| `codigo-01-network-05.jpg` | `templates/network.yml` (página 5) |
| `codigo-02-s3-01.jpg` | `templates/s3.yml` (página 1) |
| `codigo-02-s3-02.jpg` | `templates/s3.yml` (página 2) |
| `codigo-03-iam-01.jpg` | `templates/iam.yml` (página 1) |
| `codigo-03-iam-02.jpg` | `templates/iam.yml` (página 2) |
| `codigo-04-security-01.jpg` | `templates/security.yml` (página 1) |
| `codigo-04-security-02.jpg` | `templates/security.yml` (página 2) |
| `codigo-05-ec2-01.jpg` | `templates/ec2.yml` (página 1) |
| `codigo-05-ec2-02.jpg` | `templates/ec2.yml` (página 2) |
| `codigo-05-ec2-03.jpg` | `templates/ec2.yml` (página 3) |
| `codigo-05-ec2-04.jpg` | `templates/ec2.yml` (página 4) |
| `codigo-05-ec2-05.jpg` | `templates/ec2.yml` (página 5) |
| `codigo-06-alb-asg-01.jpg` | `templates/alb-asg.yml` (página 1) |
| `codigo-06-alb-asg-02.jpg` | `templates/alb-asg.yml` (página 2) |
| `codigo-06-alb-asg-03.jpg` | `templates/alb-asg.yml` (página 3) |
| `codigo-06-alb-asg-04.jpg` | `templates/alb-asg.yml` (página 4) |
| `codigo-06-alb-asg-05.jpg` | `templates/alb-asg.yml` (página 5) |
| `codigo-06-alb-asg-06.jpg` | `templates/alb-asg.yml` (página 6) |
| `codigo-06-alb-asg-07.jpg` | `templates/alb-asg.yml` (página 7) |
| `codigo-06-alb-asg-08.jpg` | `templates/alb-asg.yml` (página 8) |
| `codigo-07-automation-01.jpg` | `templates/automation.yml` (página 1) |
| `codigo-07-automation-02.jpg` | `templates/automation.yml` (página 2) |
| `codigo-07-automation-03.jpg` | `templates/automation.yml` (página 3) |
| `codigo-07-automation-04.jpg` | `templates/automation.yml` (página 4) |
| `codigo-07-automation-05.jpg` | `templates/automation.yml` (página 5) |
| `codigo-07-automation-06.jpg` | `templates/automation.yml` (página 6) |
| `codigo-08-deploy-01.jpg` | `.github/workflows/deploy.yml` (página 1) |
| `codigo-08-deploy-02.jpg` | `.github/workflows/deploy.yml` (página 2) |
| `codigo-08-deploy-03.jpg` | `.github/workflows/deploy.yml` (página 3) |
| `codigo-08-deploy-04.jpg` | `.github/workflows/deploy.yml` (página 4) |
| `codigo-09-destroy-01.jpg` | `.github/workflows/destroy.yml` (página 1) |
| `codigo-09-destroy-02.jpg` | `.github/workflows/destroy.yml` (página 2) |
| `codigo-09-destroy-03.jpg` | `.github/workflows/destroy.yml` (página 3) |
| `codigo-10-bootstrap-oidc-01.jpg` | `bootstrap/github-oidc.yml` (página 1) |
| `codigo-10-bootstrap-oidc-02.jpg` | `bootstrap/github-oidc.yml` (página 2) |
| `codigo-10-bootstrap-oidc-03.jpg` | `bootstrap/github-oidc.yml` (página 3) |
| `codigo-10-bootstrap-oidc-04.jpg` | `bootstrap/github-oidc.yml` (página 4) |

## final/ — Despliegue final (10 de diciembre)

| Archivo | Qué muestra | Nombre original |
|---|---|---|
| `github-00-deploy-run-steps-iniciales.png` | Run de deploy: validar templates, OIDC, identidad y Network | Captura de pantalla 2026-12-10 133153.png |
| `aws-01-cfn-stacks-en-creacion.png` | Stacks de CloudFormation en creación | Captura de pantalla 2026-12-10 133215.png |
| `github-02-step-empaquetar-subir-app.png` | Step Empaquetar y subir la aplicación a S3 | Captura de pantalla 2026-12-10 133254.png |
| `github-03-step-deploy-s3-y-carpetas.png` | Steps Deploy S3 Stack y Crear estructura de carpetas | Captura de pantalla 2026-12-10 133303.png |
| `aws-04-vpc-subred-publica-a.png` | Detalle de la subred pública A | Captura de pantalla 2026-12-10 133328.png |
| `aws-05-vpc-tablas-de-rutas.png` | Tablas de rutas pública y privada | Captura de pantalla 2026-12-10 133351.png |
| `aws-06-vpc-internet-gateway.png` | Internet Gateway asociado a la VPC | Captura de pantalla 2026-12-10 133410.png |
| `aws-07-vpc-subredes.png` | Cuatro subredes del proyecto en dos AZ | Captura de pantalla 2026-12-10 133445.png |
| `aws-08-s3-bucket-creado.png` | Bucket mauricio-becerra-0192198 creado | Captura de pantalla 2026-12-10 133509.png |
| `aws-09-s3-app-zip.png` | app.zip almacenado en app/ | Captura de pantalla 2026-12-10 133535.png |
| `aws-10-s3-carpetas-app-logs.png` | Carpetas app/ y logs/ del bucket | Captura de pantalla 2026-12-10 133544.png |
| `aws-11-iam-roles.png` | Roles IAM (Role-EC2 y rol de GitHub Actions) | Captura de pantalla 2026-12-10 133656.png |
| `aws-12-iam-politica-creada.png` | Política Policy-S3-EC2 creada | Captura de pantalla 2026-12-10 133720.png |
| `aws-13-iam-politica-permisos.png` | Permisos de la política (S3: leer y escribir) | Captura de pantalla 2026-12-10 133731.png |
| `aws-14-iam-rol-ec2-instance-profile.png` | Rol Role-EC2 con su Instance Profile | Captura de pantalla 2026-12-10 133752.png |
| `aws-15-ec2-instancias.png` | Instancias EC2 (estática y ASG) | Captura de pantalla 2026-12-10 133904.png |
| `aws-16-ec2-estatica-elastic-ip.png` | EC2 estática con Elastic IP asociada | Captura de pantalla 2026-12-10 133921.png |
| `aws-17-ec2-estatica-sitio-web.png` | Sitio web servido por la EC2 estática | Captura de pantalla 2026-12-10 133954.png |
| `aws-18-ec2-estatica-rol-iam.png` | Pestaña Seguridad: rol IAM de la EC2 estática | Captura de pantalla 2026-12-10 134030.png |
| `aws-19-ec2-estatica-redes.png` | Pestaña Redes de la EC2 estática | Captura de pantalla 2026-12-10 134043.png |
| `aws-20-security-groups.png` | Security Groups EC2, ALB y ASG | Captura de pantalla 2026-12-10 134117.png |
| `aws-21-security-group-asg-reglas.png` | Reglas de entrada del SG del ASG (solo desde el ALB) | Captura de pantalla 2026-12-10 134129.png |
| `aws-22-elastic-ips.png` | Direcciones IP elasticas | Captura de pantalla 2026-12-10 134141.png |
| `aws-23-launch-templates.png` | Launch Templates de la cuenta | Captura de pantalla 2026-12-10 134211.png |
| `aws-24-launch-template-version-2.png` | LT-Mauricio-Becerra-Ivan-Amaya versión 2 predeterminada | Captura de pantalla 2026-12-10 134222.png |
| `github-25-deploy-run-exitoso.png` | Run de deploy exitoso (11 min) y resumen | Captura de pantalla 2026-12-10 134312.png |
| `github-26-deploy-summary-accesos.png` | Resumen del deploy: stacks y URLs | Captura de pantalla 2026-12-10 134322.png |
| `aws-27-alb-status-html.png` | status.html a traves del ALB | Captura de pantalla 2026-12-10 134333.png |
| `aws-28-ec2-estatica-status-html.png` | status.html de la EC2 estática | Captura de pantalla 2026-12-10 134346.png |
| `aws-29-s3-logs-deploy.png` | Archivos en logs/deploy/ | Captura de pantalla 2026-12-10 134439.png |
| `aws-30-s3-logs-debug.png` | Archivos en logs/debug/ | Captura de pantalla 2026-12-10 134450.png |
| `aws-31-asg-detalle-lt-v2.png` | ASG usando la versión 2 del Launch Template | Captura de pantalla 2026-12-10 134542.png |
| `aws-32-alb-detalle-dns.png` | ALB activo con su DNS público | Captura de pantalla 2026-12-10 134613.png |
| `aws-33-target-group-reemplazo.png` | Target Group durante el reemplazo de instancias | Captura de pantalla 2026-12-10 134632.png |
| `aws-34-target-group-healthy.png` | Target Group con 2 destinos Healthy en us-east-1a y us-east-1b | Captura de pantalla 2026-12-10 134800.png |
| `aws-35-alb-mapa-de-recursos.png` | Mapa de recursos del ALB | Captura de pantalla 2026-12-10 134830.png |
| `aws-36-asg-acciones-programadas.png` | Cuatro acciones programadas (America/Bogota) | Captura de pantalla 2026-12-10 134909.png |
| `aws-37-lambda-lt-updater.png` | Función Lambda LT-Updater | Captura de pantalla 2026-12-10 134940.png |
| `aws-38-lambda-codigo.png` | Código de la Lambda en la consola | Captura de pantalla 2026-12-10 135000.png |
| `aws-39-launch-template-version-1.png` | Versión 1 del Launch Template (alb-asg.yml) | Captura de pantalla 2026-12-10 135102.png |
| `aws-40-asg-sitio-web-v2.png` | Instancia del ASG mostrando v2 y Launch Template v2 | Captura de pantalla 2026-12-10 135432.png |
| `aws-41-cfn-outputs-automation.png` | Outputs del stack Automation | Captura de pantalla 2026-12-10 135505.png |
| `aws-42-cfn-outputs-alb-asg.png` | Outputs del stack ALB-ASG | Captura de pantalla 2026-12-10 135521.png |
| `aws-43-cfn-outputs-ec2.png` | Outputs del stack EC2 | Captura de pantalla 2026-12-10 135530.png |
| `aws-44-cfn-outputs-security.png` | Outputs del stack SecurityGroups | Captura de pantalla 2026-12-10 135542.png |
| `aws-45-cfn-outputs-iam.png` | Outputs del stack IAM | Captura de pantalla 2026-12-10 135553.png |
| `aws-46-cfn-outputs-s3.png` | Outputs del stack S3 | Captura de pantalla 2026-12-10 135603.png |
| `aws-47-cfn-outputs-network.png` | Outputs del stack Network | Captura de pantalla 2026-12-10 135612.png |
| `aws-48-asg-warm-pool.png` | Warm Pool con una instancia Warmed:Stopped | Captura de pantalla 2026-12-10 140134.png |
| `aws-49-s3-politica-bucket.png` | Política del bucket (solo TLS) | Captura de pantalla 2026-12-10 140226.png |
| `aws-50-s3-propiedad-objetos.png` | Propiedad de objetos y ACL deshabilitadas | Captura de pantalla 2026-12-10 140236.png |
| `aws-51-s3-log-detalle.png` | Detalle de un log en logs/deploy/ | Captura de pantalla 2026-12-10 140307.png |
| `aws-52-iam-politica-json.png` | Política IAM en JSON (GetObject app/*, PutObject logs/*) | Captura de pantalla 2026-12-10 140354.png |
| `github-53-repositorio.png` | Repositorio cloud-computing-examen | Captura de pantalla 2026-12-10 140548.png |
| `github-54-contributors.png` | Contribuciones de ambos integrantes | Captura de pantalla 2026-12-10 140610.png |
| `github-55-network-graph.png` | Grafo de ramas y merges | Captura de pantalla 2026-12-10 140709.png |
| `github-56-pull-requests.png` | 14 Pull Requests cerrados con aprobacion | Captura de pantalla 2026-12-10 140739.png |
| `github-57-merge-develop-a-main.png` | Merge final de develop a main (PR #14) | Captura de pantalla 2026-12-10 140800.png |
| `github-58-merge-feature-a-develop.png` | Merge de feature/security a develop con aprobacion | Captura de pantalla 2026-12-10 140825.png |
| `github-59-ramas.png` | Ramas main, develop y feature/* | Captura de pantalla 2026-12-10 140844.png |
| `aws-60-asg-escalado-programado-3.png` | ASG tras la primera acción programada (3) | Captura de pantalla 2026-12-10 141011.png |
| `aws-61-ec2-instancias-escalado.png` | Instancias durante el escalado programado | Captura de pantalla 2026-12-10 141031.png |
| `aws-62-asg-actualizando-capacidad.png` | ASG actualizando capacidad | Captura de pantalla 2026-12-10 141831.png |
| `aws-63-asg-capacidad-3.png` | ASG en capacidad 3 | Captura de pantalla 2026-12-10 142630.png |
| `aws-64-asg-capacidad-4.png` | ASG en capacidad 4 | Captura de pantalla 2026-12-10 142830.png |
| `aws-65-asg-capacidad-2.png` | ASG de vuelta a capacidad 2 | Captura de pantalla 2026-12-10 143651.png |
| `aws-66-ec2-instancias-final-a.png` | Instancias al final de las reducciones | Captura de pantalla 2026-12-10 143708 - copia.png |
| `aws-67-ec2-instancias-final-b.png` | Instancias al final de las reducciones (2) | Captura de pantalla 2026-12-10 143708.png |
| `aws-68-asg-historial-actividad.png` | Actividad del ASG: 4 acciones programadas ejecutadas | Captura de pantalla 2026-12-10 143939.png |
| `aws-69-asg-instance-refresh.png` | Instance refresh al 100 % | Captura de pantalla 2026-12-10 144018.png |
| `aws-70-s3-contenido-log-deploy.png` | Contenido de un log de despliegue | Captura de pantalla 2026-12-10 144053.png |
| `github-71-destroy-run-exitoso.png` | Run de destroy exitoso y recursos restantes en 0 | Captura de pantalla 2026-12-10 145345.png |
| `local-72-arquitectura-exportada.png` | Diagrama exportado con los nombres nuevos | arquitectura nueva.png |

## prueba-1/ — Primera prueba (9 de diciembre)

| Archivo | Qué muestra | Nombre original |
|---|---|---|
| `github-00-pull-requests.png` | Pull Requests cerrados (12) | Captura de pantalla 2026-12-09 221957.png |
| `aws-01-bootstrap-crear-pila.png` | Crear la pila Bootstrap-GitHubOIDC | Captura de pantalla 2026-12-09 223446.png |
| `aws-02-bootstrap-cargar-plantilla.png` | Carga de github-oidc.yml | Captura de pantalla 2026-12-09 223555.png |
| `aws-03-bootstrap-parametros.png` | Parámetros del bootstrap | Captura de pantalla 2026-12-09 223712.png |
| `aws-04-bootstrap-stack-creado.png` | Stack Bootstrap-GitHubOIDC creado | Captura de pantalla 2026-12-09 224024.png |
| `aws-05-bootstrap-outputs.png` | Outputs del bootstrap (RoleArn) | Captura de pantalla 2026-12-09 224110.png |
| `github-06-error-oidc.png` | Error OIDC (sub inmutable) antes de corregir la confianza | Captura de pantalla 2026-12-09 225552.png |
| `aws-07-bootstrap-conjunto-cambios.png` | Conjunto de cambios para corregir el bootstrap | Captura de pantalla 2026-12-09 230305.png |
| `github-08-deploy-en-progreso.png` | Deploy en progreso | Captura de pantalla 2026-12-09 230613.png |
| `github-09-steps-validar-oidc-network.png` | Steps: validar, OIDC, identidad, Network | Captura de pantalla 2026-12-09 230707.png |
| `github-10-steps-s3-carpetas-app.png` | Steps: S3, carpetas, empaquetado | Captura de pantalla 2026-12-09 230730.png |
| `github-11-steps-iam-security.png` | Steps: IAM y Security | Captura de pantalla 2026-12-09 231029.png |
| `github-12-steps-ec2-alb-asg.png` | Steps: EC2 y ALB-ASG | Captura de pantalla 2026-12-09 231652.png |
| `aws-13-cfn-stacks.png` | Stacks creados | Captura de pantalla 2026-12-09 231723.png |
| `aws-14-cfn-stacks-automation.png` | Stack Automation en progreso (falló cfnresponse) | Captura de pantalla 2026-12-09 231738.png |
| `aws-15-ec2-instancias.png` | Instancias EC2 | Captura de pantalla 2026-12-09 231808.png |
| `aws-16-alb.png` | Balanceador de carga | Captura de pantalla 2026-12-09 231821.png |
| `aws-17-asg-detalle.png` | Detalle del ASG | Captura de pantalla 2026-12-09 231845.png |
| `aws-18-target-groups.png` | Target Groups | Captura de pantalla 2026-12-09 231903.png |
| `aws-19-s3-buckets.png` | Buckets | Captura de pantalla 2026-12-09 231940.png |
| `aws-20-s3-carpetas.png` | Carpetas app/ y logs/ | Captura de pantalla 2026-12-09 231948.png |
| `aws-21-s3-logs.png` | Carpeta logs/ | Captura de pantalla 2026-12-09 232004.png |
| `aws-22-s3-logs-deploy.png` | logs/deploy/ | Captura de pantalla 2026-12-09 232014.png |
| `aws-23-s3-logs-debug.png` | logs/debug/ | Captura de pantalla 2026-12-09 232024.png |
| `aws-24-s3-app-zip.png` | app.zip en app/ | Captura de pantalla 2026-12-09 232041.png |
| `aws-25-vpc.png` | VPC | Captura de pantalla 2026-12-09 232112.png |
| `aws-26-vpc-detalle.png` | Detalle de la VPC | Captura de pantalla 2026-12-09 232126.png |
| `aws-27-vpc-subredes.png` | Subredes | Captura de pantalla 2026-12-09 232138.png |
| `aws-28-iam-roles.png` | Roles IAM | Captura de pantalla 2026-12-09 232220.png |
| `aws-29-iam-politica.png` | Política IAM | Captura de pantalla 2026-12-09 232259.png |
| `aws-30-security-groups.png` | Security Groups | Captura de pantalla 2026-12-09 232347.png |
| `aws-31-sg-alb-reglas.png` | Reglas del SG del ALB | Captura de pantalla 2026-12-09 232404.png |
| `aws-32-sg-ec2-reglas.png` | Reglas del SG de la EC2 | Captura de pantalla 2026-12-09 232416.png |
| `aws-33-sg-asg-reglas.png` | Reglas del SG del ASG | Captura de pantalla 2026-12-09 232429.png |
| `aws-34-ec2-estatica-detalle.png` | EC2 estática con Elastic IP | Captura de pantalla 2026-12-09 232527.png |
| `aws-35-ec2-estatica-sitio-web.png` | Sitio web de la EC2 estática | Captura de pantalla 2026-12-09 232616.png |
| `aws-36-ec2-estatica-sitio-web-2.png` | Sitio web de la EC2 estática (2) | Captura de pantalla 2026-12-09 232630.png |
| `aws-37-asg-instancia-detalle.png` | Instancia del ASG en subred privada | Captura de pantalla 2026-12-09 232711.png |
| `aws-38-ec2-estatica-detalle-2.png` | EC2 estática (2) | Captura de pantalla 2026-12-09 232759.png |
| `aws-39-target-group-healthy.png` | Target Group con destinos Healthy | Captura de pantalla 2026-12-09 232842.png |
| `aws-40-target-group-destinos.png` | Destinos registrados | Captura de pantalla 2026-12-09 232850.png |
| `aws-41-alb-detalle.png` | Detalle del ALB | Captura de pantalla 2026-12-09 232954.png |
| `aws-42-asg-acciones-programadas.png` | Acciones programadas | Captura de pantalla 2026-12-09 233021.png |
| `aws-43-asg-capacidad.png` | Capacidad del ASG | Captura de pantalla 2026-12-09 233033.png |
| `aws-44-launch-template-v1.png` | Launch Template v1 | Captura de pantalla 2026-12-09 233155.png |
| `aws-45-ec2-instancias-2.png` | Instancias EC2 (2) | Captura de pantalla 2026-12-09 233547.png |
| `aws-46-asg-acciones-programadas-2.png` | Acciones programadas (2) | Captura de pantalla 2026-12-09 233638.png |
| `aws-47-asg-acciones-programadas-3.png` | Acciones programadas (3) | Captura de pantalla 2026-12-09 233651.png |
| `local-48-arquitectura-v1.png` | Diagrama exportado con los nombres anteriores | arquitectura.png |

## local/ — Pruebas locales

| Archivo | Qué muestra | Nombre original |
|---|---|---|
| `local-etapa2-estructura-proyecto.jpg` | Estructura local del proyecto | local-etapa2-estructura-proyecto.jpg |
| `local-etapa3-app-con-datos.png` | Aplicacion web con datos de ejemplo | local-etapa3-app-con-datos.png |
| `local-etapa3-app-modo-local.png` | Aplicacion web en modo local | local-etapa3-app-modo-local.png |
