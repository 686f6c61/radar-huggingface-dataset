#!/bin/bash
# Ejecutar solo despues de validar el dataset y construir el bulk.
set -euo pipefail

: "${GITHUB_SHA:?Falta el SHA validado por CI}"
HEAD_SHA=$(git rev-parse HEAD)
if [ "$HEAD_SHA" != "$GITHUB_SHA" ]; then
  echo "::error::El checkout no corresponde al SHA validado"
  exit 1
fi
gzip -t dist/models.jsonl.gz

# Copia inmutable primero: gh release upload latest --clobber puede borrar
# el asset anterior y fallar durante la subida. No perder el corte numerado.
publish_numbered() {
  local NEXT TOTAL
  NEXT=$(bash scripts/next-version.sh "${FORCED_SLOT:-auto}") || return
  if [ -z "$NEXT" ]; then
    echo "No toca release"
    return 0
  fi
  TOTAL=$(node -p "require('./index.json').models") || return
  # El worker puede haber avanzado main mientras se construia este bulk.
  # El tag nuevo debe apuntar al commit validado, no a la punta movil de main.
  gh release create "$NEXT" dist/models.jsonl.gz \
    --target "$GITHUB_SHA" \
    --title "$NEXT" \
    --notes "Snapshot del dataset: $TOTAL modelos ($(date -u +%Y-%m-%d)). El release \`latest\` siempre apunta a la version mas reciente." || return
  echo "Release $NEXT creada ($TOTAL modelos)"
}

publish_floating() {
  if gh release view latest >/dev/null 2>&1; then
    gh release upload latest dist/models.jsonl.gz --clobber
  else
    gh release create latest dist/models.jsonl.gz --target "$GITHUB_SHA" --latest=false --title latest --notes "Bulk mas reciente del dataset"
  fi
}

# Si falla la numerada, conservar latest previo. No se debe ofrecer un
# cut flotante sin correspondiente snapshot inmutable cuando tocaba crearlo.
if ! publish_numbered; then
  echo "::error::Fallo al crear la release numerada; latest no se modifica"
  exit 1
fi
if ! publish_floating; then
  echo "::error::Fallo al actualizar el bulk de latest; la numerada se conserva"
  exit 1
fi
