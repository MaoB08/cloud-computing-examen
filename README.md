# Infraestructura como Código en AWS con CloudFormation y GitHub Actions

Examen final de **Cloud Computing** — Ingeniería de Sistemas, Universidad Francisco de Paula Santander Ocaña (UFPSO).
Docente: Wilder Andrés Duarte Neira.

| Integrante | Rol | Responsabilidades |
|---|---|---|
| Mauricio Becerra (192198) | Integrante 1 | `network.yml`, `s3.yml`, `iam.yml`, `security.yml`, `deploy.yml` |
| Ivan Amaya (`IvanUfpso`) | Integrante 2 | `app/`, `ec2.yml`, `alb-asg.yml`, `automation.yml`, `destroy.yml` |

## Descripción

La empresa ficticia *CloudComputing Electiva S.A.* migra su aprovisionamiento manual a un modelo de
Infraestructura como Código. Toda la infraestructura se define en plantillas de CloudFormation organizadas
en stacks independientes y se despliega o destruye desde GitHub Actions, únicamente desde la rama `main`.

## Estructura del repositorio

```
cloud-computing-examen/
├── .github/workflows/   deploy.yml y destroy.yml (un único Job cada uno)
├── templates/           plantillas CloudFormation, una por stack
├── app/                 aplicación web (HTML, CSS, JS) que se empaqueta en ZIP y se sube a S3
├── bootstrap/           stack manual de una sola vez: proveedor OIDC y rol para GitHub Actions
├── docs/                diagrama, explicación técnica, manuales y matriz de la rúbrica
├── evidence/            capturas de evidencia (ver evidence/INDICE.md)
├── scripts/             empaquetado, validación y borrado idempotente de stacks
├── README.md
└── .gitignore
```

## Stacks y orden de despliegue

| # | Stack | Plantilla | Responsable |
|---|---|---|---|
| 0 | Network-Mauricio-Becerra-Ivan-Amaya | `templates/network.yml` | Integrante 1 |
| 1 | S3-Mauricio-Becerra-Ivan-Amaya | `templates/s3.yml` | Integrante 1 |
| 2 | IAM-Mauricio-Becerra-Ivan-Amaya | `templates/iam.yml` | Integrante 1 |
| 3 | SecurityGroups-Mauricio-Becerra-Ivan-Amaya | `templates/security.yml` | Integrante 1 |
| 4 | EC2-Mauricio-Becerra-Ivan-Amaya | `templates/ec2.yml` | Integrante 2 |
| 5 | ALB-ASG-Mauricio-Becerra-Ivan-Amaya | `templates/alb-asg.yml` | Integrante 2 |
| 6 | Automation-Mauricio-Becerra-Ivan-Amaya | `templates/automation.yml` | Integrante 2 |

La destrucción se hace en orden inverso (6 → 0), vaciando el bucket antes de eliminar el stack de S3.

## Estrategia de ramas (GitFlow)

- `main`: rama protegida; es la única desde la que los workflows pueden desplegar en AWS.
- `develop`: rama protegida de integración.
- `feature/*`: una rama por stack, por workflow y por componente; cada una se integra a `develop`
  mediante Pull Request aprobado por el otro integrante.

## Cómo se despliega

1. **Una sola vez:** crear desde la consola el stack `Bootstrap-GitHubOIDC` con `bootstrap/github-oidc.yml`.
   Registra a GitHub como proveedor OIDC y crea el rol `GitHubActions-Deploy-Mauricio-Becerra-Ivan-Amaya`;
   su ARN se guarda en la variable del repositorio `AWS_ROLE_ARN`. No hay claves de AWS en el repositorio.
2. Configurar los entornos protegidos `aws-despliegue` y `aws-destruccion`. Cada uno exige la aprobación
   del otro integrante y solo admite la rama `main`.
3. **Deploy:** Actions › Deploy › Run workflow sobre `main`. El job valida las plantillas con `cfn-lint`,
   asume el rol por OIDC, crea los siete stacks en orden y comprueba que la EC2 y el ALB respondan
   `status.html`. Los cron de las acciones programadas y la versión de la aplicación (v2) son entradas
   del workflow.
4. **Destroy:** Actions › Destroy › Run workflow, escribiendo `DESTRUIR-Mauricio-Becerra-Ivan-Amaya`.
   Borra los stacks en orden inverso, vacía el bucket y comprueba que no queden instancias, Elastic IP,
   balanceadores, volúmenes ni el bucket.

El detalle paso a paso está en `docs/manual-aws.md` (AWS) y `docs/github-gitflow.md` (GitHub).

## Documentación

| Documento | Contenido |
|---|---|
| `docs/arquitectura.png` / `.drawio` | Diagrama de la arquitectura (también importado en Lucidchart) |
| `docs/explicacion.md` | Flujo de tráfico, respuesta ante fallos, ASG y versionado del Launch Template |
| `docs/orden-despliegue.md` | Dependencias entre stacks y orden de creación y destrucción |
| `docs/github-actions-oidc.md` | Configuración de OIDC, variable y entornos protegidos |
| `docs/github-gitflow.md` | Repositorio, colaboradores, protección de ramas y Pull Requests |
| `docs/manual-aws.md` | Manual de operación en AWS: preparación, despliegue, verificación y destrucción |
| `docs/matriz-rubrica.md` | Cada evidencia de la rúbrica y el archivo que la contiene |
| `evidence/INDICE.md` | Listado de todas las capturas con su descripción |

## Validación local

`python scripts/validate-project.py` revisa las plantillas con `cfn-lint`, las referencias entre stacks, los
workflows, los scripts y que no haya secretos en los archivos (69 comprobaciones).

## Resultado

El 10 de diciembre de 2026 el workflow Deploy creó los siete stacks en 11 minutos.
Ese mismo día se verificó en AWS lo siguiente:

- La aplicación respondió desde la EC2 estática y desde el ALB.
- El ASG pasó a la versión 2 del Launch Template mediante un instance refresh.
- Las cuatro acciones programadas se ejecutaron en hora de Bogotá.
- El Warm Pool mantuvo una instancia detenida.

Después, el workflow Destroy eliminó toda la infraestructura en 8 min 48 s; su verificación final reportó cero stacks, instancias, Elastic IP, balanceadores, volúmenes y buckets del proyecto.
Las capturas están referenciadas en `docs/matriz-rubrica.md`.
