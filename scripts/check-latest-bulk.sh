#!/bin/bash
# gh release upload --clobber borra el asset antes de subirlo. Una consulta
# exitosa sin ese asset puede coincidir con esa ventana de reemplazo.
set -euo pipefail

MAX_H=20
MAX_ATTEMPTS=9
for ((attempt=1; attempt<=MAX_ATTEMPTS; attempt++)); do
  # Una consulta fallida (auth, red, API, release inexistente) no equivale a
  # una lista de assets sin el bulk. No confundirla con la carrera.
  if ! AT=$(gh release view latest --json assets -q '.assets[] | select(.name == "models.jsonl.gz") | .updatedAt'); then
    echo "::error::No se pudieron consultar los assets de latest"
    exit 1
  fi
  if [ -n "$AT" ]; then
    break
  fi
  if [ "$attempt" -eq "$MAX_ATTEMPTS" ]; then
    echo "::error::latest sin models.jsonl.gz tras $MAX_ATTEMPTS consultas"
    exit 1
  fi
  echo "latest sin models.jsonl.gz (consulta $attempt/$MAX_ATTEMPTS); esperando 15 s por posible reemplazo"
  sleep 15
done

# Solo se tolera la ausencia transitoria. Un asset obsoleto o una fecha
# invalida siguen fallando inmediatamente.
AT_EPOCH=$(date -d "$AT" +%s) || { echo "::error::Fecha invalida del bulk"; exit 1; }
AGE_H=$(( ($(date +%s) - AT_EPOCH) / 3600 ))
echo "Bulk de latest subido hace ${AGE_H} h"
[ "$AGE_H" -le "$MAX_H" ] || { echo "::error::Bulk de latest obsoleto: ${AGE_H} h (max ${MAX_H} h)"; exit 1; }
