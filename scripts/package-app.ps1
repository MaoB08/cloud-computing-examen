# Empaqueta la aplicación web en dist\app.zip (equivalente en Windows de package-app.sh).
# Uso: powershell -ExecutionPolicy Bypass -File scripts\package-app.ps1   (desde la raíz del repositorio)
$ErrorActionPreference = "Stop"

$raiz = Split-Path -Parent $PSScriptRoot
$destino = Join-Path $raiz "dist\app.zip"
$archivos = "index.html", "styles.css", "script.js" | ForEach-Object { Join-Path $raiz "app\$_" }

foreach ($a in $archivos) { if (-not (Test-Path $a)) { throw "Falta $a" } }

New-Item -ItemType Directory -Force -Path (Join-Path $raiz "dist") | Out-Null
if (Test-Path $destino) { Remove-Item $destino }
Compress-Archive -Path $archivos -DestinationPath $destino

Write-Host "ZIP generado: $destino"
