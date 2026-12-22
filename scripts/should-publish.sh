#!/bin/bash
# La decision pertenece a los extremos inmutables del evento push, no a
# main (que puede avanzar durante CI) ni al ultimo tag (puede quedar detras).
set -euo pipefail

: "${GITHUB_OUTPUT:?Falta el fichero de outputs}"
: "${GITHUB_SHA:?Falta el SHA validado}"
if [ "$(git rev-parse HEAD)" != "$GITHUB_SHA" ]; then
  echo "::error::El checkout no corresponde al SHA del evento"
  exit 1
fi

if [ "${GITHUB_EVENT_NAME:-}" = workflow_dispatch ]; then
  if [ "${CHECK_ONLY:-false}" = true ]; then
    if [ -n "${INPUT_TAG:-}" ]; then
      echo "::error::check_only y tag son incompatibles"
      exit 1
    fi
    echo "Validacion solo lectura: no se publica"
    echo "publish=false" >> "$GITHUB_OUTPUT"
    exit 0
  fi
  # El dispatch de un tag concreto queda excluido por el workflow.
  echo "publish=true" >> "$GITHUB_OUTPUT"
  exit 0
fi
if [ "${GITHUB_EVENT_NAME:-}" != push ]; then
  echo "publish=false" >> "$GITHUB_OUTPUT"
  exit 0
fi

: "${BEFORE_SHA:?Falta el SHA anterior del push}"
if [[ ! "$BEFORE_SHA" =~ ^[0-9a-f]{40}$ ]]; then
  echo "::error::SHA anterior invalido"
  exit 1
fi
# Primer push a una rama nueva (main): no hay commit anterior.
if [ "$BEFORE_SHA" = 0000000000000000000000000000000000000000 ]; then
  echo "publish=true" >> "$GITHUB_OUTPUT"
  exit 0
fi

# actions/checkout es shallow. Recuperar exclusivamente el commit anterior
# y sus arboles: no se necesitan blobs para comparar data/ e index.json.
if ! git cat-file -e "$BEFORE_SHA^{commit}" 2>/dev/null; then
  git fetch --no-tags --depth=1 --filter=blob:none origin "$BEFORE_SHA"
fi
status=0
git diff --quiet --no-ext-diff --no-renames "$BEFORE_SHA" "$GITHUB_SHA" -- data/ index.json || status=$?
case "$status" in
  0) echo "Sin cambios del corte en este push: no se publica"; echo "publish=false" >> "$GITHUB_OUTPUT" ;;
  1) echo "Corte cambiado en este push"; echo "publish=true" >> "$GITHUB_OUTPUT" ;;
  *) echo "::error::No se pudieron comparar los extremos del push"; exit "$status" ;;
esac
