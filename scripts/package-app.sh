#!/usr/bin/env bash
# Empaqueta la aplicación web en dist/app.zip con los archivos en la raíz del ZIP,
# que es como los espera el UserData (unzip directo sobre /var/www/html).
# Uso: bash scripts/package-app.sh   (desde la raíz del repositorio)
set -euo pipefail

RAIZ="$(cd "$(dirname "$0")/.." && pwd)"
DESTINO="$RAIZ/dist/app.zip"

for archivo in index.html styles.css script.js; do
  [ -f "$RAIZ/app/$archivo" ] || { echo "Falta app/$archivo" >&2; exit 1; }
done

mkdir -p "$RAIZ/dist"
rm -f "$DESTINO"
(cd "$RAIZ/app" && zip -q -X "$DESTINO" index.html styles.css script.js)

echo "ZIP generado: $DESTINO"
unzip -l "$DESTINO"
