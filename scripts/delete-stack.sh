#!/usr/bin/env bash
# Elimina un stack de CloudFormation y espera a que termine. Lo usa destroy.yml.
# Si el stack no existe, no hace nada. Si la eliminación falla (por ejemplo, porque las interfaces de red
# del ALB aún no se liberan), muestra los eventos con error y reintenta hasta 3 veces.
# Uso: bash scripts/delete-stack.sh <NombreDelStack>
set -uo pipefail
STACK="$1"

estado() {
  aws cloudformation describe-stacks --stack-name "$STACK" \
    --query 'Stacks[0].StackStatus' --output text 2>/dev/null || echo "NO_EXISTE"
}

if [ "$(estado)" = "NO_EXISTE" ]; then
  echo "El stack $STACK no existe: no hay nada que eliminar."
  exit 0
fi

for intento in 1 2 3; do
  echo "Eliminando $STACK (estado actual: $(estado), intento $intento de 3)"
  aws cloudformation delete-stack --stack-name "$STACK"
  if aws cloudformation wait stack-delete-complete --stack-name "$STACK"; then
    echo "Stack $STACK eliminado."
    exit 0
  fi
  echo "La eliminación de $STACK no terminó. Eventos con error:"
  aws cloudformation describe-stack-events --stack-name "$STACK" \
    --query "StackEvents[?ResourceStatus=='DELETE_FAILED'].[LogicalResourceId,ResourceStatusReason]" \
    --output table || true
  [ "$intento" -lt 3 ] && { echo "Nuevo intento en 90 segundos..."; sleep 90; }
done

echo "No se pudo eliminar $STACK después de 3 intentos. Revisar los eventos en la consola."
exit 1
