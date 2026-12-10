# GitHub Actions con OIDC: preparación antes del primer despliegue

Los workflows `deploy.yml` y `destroy.yml` no usan claves de AWS. Cada ejecución pide a GitHub un token
OIDC de corta duración y lo cambia en AWS por credenciales temporales de un rol. Para eso hay que preparar
tres cosas, una sola vez: el rol en AWS, dos entornos protegidos en GitHub y una variable con el ARN del rol.

> Ninguno de estos pasos crea recursos con costo: el proveedor OIDC y el rol IAM no se facturan.

## 1. Stack de bootstrap en AWS (Mauricio, consola de AWS)

Template: `bootstrap/github-oidc.yml`. Se despliega a mano y **no** lo tocan `deploy.yml` ni `destroy.yml`.

1. Consola de AWS → región **us-east-1 (N. Virginia)** → servicio **CloudFormation** → **Create stack** →
   **With new resources (standard)**.
2. **Upload a template file** → elegir `bootstrap\github-oidc.yml` → **Next**.
3. **Stack name:** `Bootstrap-GitHubOIDC`.
4. Parámetros: dejar los valores por defecto (`MaoB08`, `cloud-computing-examen`, `aws-despliegue`,
   `aws-destruccion`, `Mauricio-Becerra-Ivan-Amaya`, `mauricio-becerra-0192198`, `CreateOidcProvider = true`) → **Next**.
5. En la página de opciones no cambiar nada → **Next**.
6. Al final, marcar **I acknowledge that AWS CloudFormation might create IAM resources with custom names** →
   **Submit**.
7. Esperar `CREATE_COMPLETE` → pestaña **Outputs** → copiar el valor de **RoleArn**
   (`arn:aws:iam::<cuenta>:role/GitHubActions-Deploy-Mauricio-Becerra-Ivan-Amaya`).
8. 📸 `aws-00-bootstrap-oidc.png` (stack creado y Outputs; tapar el número de cuenta si se publica).

Si falla con *"Provider with url https://token.actions.githubusercontent.com already exists"*, eliminar el
stack fallido y repetir con `CreateOidcProvider = false`.

## 2. Variable del repositorio (Mauricio, GitHub)

**Settings → Secrets and variables → Actions → pestaña Variables → New repository variable**

- **Name:** `AWS_ROLE_ARN`
- **Value:** el RoleArn copiado en el paso 1.

Es una variable y no un secreto porque un ARN no da acceso por sí solo; el acceso depende de la política de
confianza del rol.

## 3. Entornos protegidos (Mauricio, GitHub)

**Settings → Environments → New environment**. Crear dos entornos con estos nombres exactos (deben coincidir
con la política de confianza del rol):

| Configuración | `aws-despliegue` | `aws-destruccion` |
|---|---|---|
| Required reviewers | ☑ `MaoB08` y `IvanUfpso` | ☑ `MaoB08` y `IvanUfpso` |
| Prevent self-review | ☑ | ☑ |
| Deployment branches and tags | **Selected branches and tags** → regla `main` | **Selected branches and tags** → regla `main` |

Con *Prevent self-review*, quien lanza el workflow no puede aprobarlo: si Mauricio ejecuta `deploy.yml`,
lo aprueba Ivan, y al revés. La restricción de ramas hace que AWS solo pueda recibir despliegues desde
`main`, aunque alguien modifique la condición del workflow.

📸 `github-12-entornos.png`, `github-13-variable-role.png`.

## 4. Cómo se ejecutan los workflows

**Deploy** (después del merge final a `main`):

1. **Actions → Deploy → Run workflow** → rama `main`.
2. Ajustar los cuatro horarios de las Scheduled Actions (por ejemplo, 10, 20, 30 y 40 minutos después de la
   hora actual, en formato `min hora * * *`, hora de Bogotá) → **Run workflow**.
3. El otro integrante abre la ejecución → **Review deployments** → marca `aws-despliegue` → **Approve and deploy**.
4. Cada stack es un Step; el último Step comprueba que la EC2 y el ALB respondan y deja las URL en el resumen.

**Destroy**:

1. **Actions → Destroy → Run workflow** → rama `main` → escribir `DESTRUIR-Mauricio-Becerra-Ivan-Amaya` → **Run workflow**.
2. El otro integrante aprueba el entorno `aws-destruccion`.
3. El último Step lista los recursos que quedan; si alguno no es cero, el workflow termina en rojo.

## 5. Qué controla cada mecanismo

| Riesgo | Control |
|---|---|
| Que alguien despliegue desde otra rama | `if: github.ref == 'refs/heads/main'` + rama permitida del entorno + `sub` del token en la política de confianza |
| Que un despliegue se ejecute sin revisión | Entorno con revisores obligatorios y sin auto-aprobación |
| Destrucción accidental | Frase de confirmación + entorno propio con aprobación |
| Dos ejecuciones al mismo tiempo | `concurrency: infraestructura-aws` |
| Claves filtradas | No existen: OIDC entrega credenciales temporales de 1 hora |
| Que el workflow amplíe sus propios permisos | El rol tiene un `Deny` explícito sobre sí mismo |
