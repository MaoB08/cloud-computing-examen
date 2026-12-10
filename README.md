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
├── docs/                diagrama de arquitectura y explicación técnica
├── evidence/            capturas de evidencia (código, AWS y GitHub)
├── scripts/             utilidades locales (empaquetado y validación)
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

## Estado

Proyecto en desarrollo por etapas. Ver `docs/explicacion.md` para las decisiones de arquitectura.
