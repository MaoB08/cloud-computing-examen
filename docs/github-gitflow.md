# GitHub y GitFlow: instrucciones paso a paso

Repositorio: `MaoB08/cloud-computing-examen` (público).
Integrante 1: Mauricio Becerra (`MaoB08`, Brave). Integrante 2: Ivan Amaya (`IvanUfpso`, Microsoft Edge).

El repositorio local ya existe en `C:\Users\gotan\Documents\cloud-computing-examen` con estas ramas:

| Rama | Autor del commit | Contenido |
|---|---|---|
| `main` | Mauricio | README, `.gitignore`, `.gitattributes` |
| `develop` | — | sale de `main` |
| `feature/estructura-base` | Mauricio | carpetas, docs, diagrama, orden de despliegue, script de verificación |
| `feature/network` | Mauricio | `templates/network.yml` |
| `feature/s3` | Mauricio | `templates/s3.yml` |
| `feature/iam` | Mauricio | `templates/iam.yml` |
| `feature/security` | Mauricio | `templates/security.yml` |
| `feature/app-web` | Ivan | `app/` y scripts de empaquetado |
| `feature/ec2` | Ivan | `templates/ec2.yml` |
| `feature/alb-asg` | Ivan | `templates/alb-asg.yml` |
| `feature/automation` | Ivan | `templates/automation.yml` |

Las ramas `feature/deploy-workflow` (Mauricio) y `feature/destroy-workflow` (Ivan) se agregan en la Etapa 7.

---

## Paso 1. Crear el repositorio (Mauricio, en Brave)

1. Ir a https://github.com/new.
2. **Repository name:** `cloud-computing-examen`.
3. **Visibility:** Public.
4. **No** marcar "Add a README", ".gitignore" ni "license": el repositorio debe quedar vacío porque el contenido sube desde el equipo.
5. Clic en **Create repository**.
6. 📸 Captura: `github-01-repositorio-creado.png`.

## Paso 2. Agregar al colaborador (Mauricio en Brave, Ivan en Edge)

1. En el repositorio: **Settings → Collaborators → Add people**.
2. Buscar `IvanUfpso` → **Add IvanUfpso to this repository**.
3. En Edge, con la cuenta de Ivan: abrir la invitación (correo o https://github.com/MaoB08/cloud-computing-examen/invitations) y **Accept invitation**.
4. 📸 Captura: `github-02-colaboradores.png` (Settings → Collaborators, con Ivan aceptado).

## Paso 3. Subir las ramas de Mauricio (PowerShell)

```powershell
cd C:\Users\gotan\Documents\cloud-computing-examen
git status
git remote add origin https://github.com/MaoB08/cloud-computing-examen.git
git push -u origin main
git push origin develop feature/estructura-base feature/network feature/s3 feature/iam feature/security
```

- `git status` debe mostrar la rama `main` y archivos sin seguimiento; no debe mostrar archivos modificados.
- Si aparece *"detected dubious ownership"*, ejecutar una vez:
  `git config --global --add safe.directory C:/Users/gotan/Documents/cloud-computing-examen`
- Al primer `push`, el administrador de credenciales de Git pedirá iniciar sesión: elegir **Sign in with your browser** y autorizar con la cuenta **MaoB08**.

## Paso 4. Subir las ramas de Ivan con la cuenta de Ivan

El usuario en la URL hace que Git pida las credenciales de `IvanUfpso` en lugar de reutilizar las de Mauricio:

```powershell
git push https://IvanUfpso@github.com/MaoB08/cloud-computing-examen.git feature/app-web feature/ec2 feature/alb-asg feature/automation
```

- En la ventana de inicio de sesión elegir **Device code** (o "Sign in with a code"). Copiar el código.
- En **Edge** (sesión de Ivan) abrir https://github.com/login/device, pegar el código y autorizar.
- No elegir "Sign in with your browser": abriría Brave, donde está la sesión de Mauricio.
- Para que los commits aparezcan en el perfil de Ivan, el correo con el que se firman sus commits debe estar verificado en su cuenta (Settings → Emails).
- 📸 Captura: `github-03-ramas.png` (pestaña **Branches** con `main`, `develop` y todas las `feature/*`).

## Paso 5. Proteger `main` y `develop` (Mauricio, en Brave)

Hacerlo después del Paso 4. En el repositorio: **Settings → Branches → Add classic branch protection rule**.

Para **`main`** (Branch name pattern: `main`), activar:

| Opción | Requisito de la rúbrica |
|---|---|
| ☑ Require a pull request before merging | Evitar modificaciones directas / exigir PR |
| └ ☑ Require approvals → **1** | Al menos una aprobación del otro integrante |
| └ ☑ Dismiss stale pull request approvals when new commits are pushed | Aprobaciones sobre la versión más reciente |
| └ ☑ Require approval of the most recent reviewable push | Quien sube el último cambio no puede aprobarlo |
| ☑ Do not allow bypassing the above settings | Las reglas aplican también al administrador (Mauricio) |
| ☐ Allow force pushes / ☐ Allow deletions (dejar sin marcar) | Nadie puede reescribir ni borrar la rama |

Clic en **Create**. Repetir exactamente igual con el patrón **`develop`**.

GitHub nunca permite que el autor de un Pull Request lo apruebe; con 1 aprobación obligatoria, el PR de
uno solo puede integrarse cuando el otro lo aprueba.

📸 Capturas: `github-04-proteccion-main.png`, `github-05-proteccion-develop.png`.

## Paso 6. Pull Requests hacia `develop`

Cada integrante abre los PR de sus ramas desde su cuenta y **el otro** los revisa y aprueba desde la suya.
Orden recomendado (el de despliegue):

| # | Rama → `develop` | Abre el PR | Aprueba |
|---|---|---|---|
| 1 | `feature/estructura-base` | Mauricio | Ivan |
| 2 | `feature/app-web` | Ivan | Mauricio |
| 3 | `feature/network` | Mauricio | Ivan |
| 4 | `feature/s3` | Mauricio | Ivan |
| 5 | `feature/iam` | Mauricio | Ivan |
| 6 | `feature/security` | Mauricio | Ivan |
| 7 | `feature/ec2` | Ivan | Mauricio |
| 8 | `feature/alb-asg` | Ivan | Mauricio |
| 9 | `feature/automation` | Ivan | Mauricio |
| 10 | `feature/deploy-workflow` (Etapa 7) | Mauricio | Ivan |
| 11 | `feature/destroy-workflow` (Etapa 7) | Ivan | Mauricio |

Para cada PR:

1. **Pull requests → New pull request**. **base:** `develop` ← **compare:** la rama feature.
2. Título igual al del commit; en la descripción, qué hace el stack y cómo se verificó (cfn-lint).
3. **Create pull request**.
4. El otro integrante: **Files changed → Review changes → Approve → Submit review**.
5. Quien abrió el PR: **Merge pull request** con la opción **Create a merge commit** (conserva el commit
   original y su autor) → **Confirm merge**.
6. **No** pulsar "Delete branch": las ramas se conservan como evidencia.

📸 Capturas: `github-06-pr-<rama>.png` (al menos uno de cada integrante con la aprobación visible) y
`github-07-merge-develop.png`.

## Paso 7. Integración final hacia `main`

Cuando los 11 PR estén en `develop`:

1. **New pull request** → **base:** `main` ← **compare:** `develop`. Abre Mauricio.
2. Ivan revisa y aprueba; Mauricio hace **Merge** con **Create a merge commit**.
3. 📸 Capturas: `github-08-pr-develop-main.png`, `github-09-merge-main.png`,
   `github-10-historial-commits.png` (**Insights → Network** o la lista de commits de `main`) y
   `github-11-contribuidores.png` (**Insights → Contributors**).

Solo después de este merge se ejecuta `deploy.yml`, que únicamente acepta la rama `main`.
