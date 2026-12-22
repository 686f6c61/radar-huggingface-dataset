# SZLHOLDINGS/START-HERE

## Resumen

SZLHOLDINGS/START-HERE no es un modelo de IA, sino una pagina de entrada e indice de la organizacion SZLHOLDINGS en Hugging Face. El repositorio contiene unicamente documentacion y no incluye pesos, codigo ejecutable ni artefactos cargables, tal como declara explicitamente su model card bajo la etiqueta `szl-kind:card-only`.

El proposito de esta pagina es orientar a los visitantes sobre como interpretar los 400 repositorios de la organizacion, que mezclan modelos completos, adaptadores, documentacion, registros de auditoria y repositorios de kernels. La organizacion publica modelos como SZL-Khipu-1.5B (en versiones base, GGUF y abstain) y SZL-Forge-1.5B-ReceiptAgent, que son los que realmente contienen pesos descargables.

Es relevante ahora porque la organizacion ha hecho publica una auditoria reproducible de su catalogo (149,7 GB totales, 175 repositorios publicos y 225 privados) y un linter horario que detecta regresiones, como tarjetas que afirman contener pesos que no existen. Para un desarrollador que evalue modelos, este repositorio sirve como guia de navegacion, no como modelo a desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio no contiene modelo) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ninguno (repositorio card-only, sin pesos) |

## Arquitectura y entrenamiento

No aplica. El repositorio START-HERE es una pagina de indice y documentacion de la organizacion SZLHOLDINGS; no contiene arquitectura de red neuronal, datos de entrenamiento ni proceso de ajuste. La model card describe el sistema de etiquetado `szl-kind:*` que clasifica cada repositorio de la organizacion en cinco categorias: `full-weights` (pesos completos cargables con transformers), `adapter` (pesos de adaptador con `adapter_config.json`, cargables con peft), `card-only` (solo documentacion), `adapter-config-only` (configuracion sin pesos) y `receipts-backup` (copias de respaldo de entrenamiento y evidencias).

La innovacion tecnica destacable de esta pagina es el sistema de trazabilidad: la organizacion publica una auditoria reproducible en `SZLHOLDINGS/wave-logs` (ruta `mesh/2026-12-21/org-model-audit/`) con un CSV por repositorio, un manifiesto JSON y un linter horario que verifica que las tarjetas no afirmen pesos inexistentes, que los adaptadores conserven su bloque de carga y que los pesos tengan archivo de licencia.

## Capacidades

- Indexacion y clasificacion de los 400 repositorios de la organizacion mediante etiquetas `szl-kind:*`.
- Documentacion de como cargar adaptadores con `peft`, incluyendo el parametro `subfolder` para adaptadores ubicados en subcarpetas como `final/` o `ckpt/step-N/`.
- Listado de los repositorios que realmente contienen pesos: SZL-Khipu-1.5B-GGUF (15.063 descargas), SZL-Khipu-1.5B (1.718), SZL-Khipu-1.5B-abstain (1.666) y SZL-Forge-1.5B-ReceiptAgent (1.359).
- Inventario de 14 repositorios de kernels, compiladores o drivers, todos declarados como CPU-only y sin kernel GPU funcional.
- Referencia al sistema de evaluacion con umbrales bloqueados y recibos de ejecucion (hash del codigo de scoring, hash del dataset y control del modelo base).
- No ofrece generacion de texto, razonamiento, codigo ni ninguna capacidad de inferencia: no es un modelo.

## Casos de uso

- Navegacion del catalogo de la organizacion: un desarrollador que llega a Hugging Face y encuentra 400 repositorios bajo SZLHOLDINGS puede consultar esta pagina para saber cual contiene pesos reales y cual es solo documentacion, evitando intentos fallidos de carga.
- Integracion de adaptadores en pipelines de ajuste: la pagina documenta el patron exacto de carga con `PeftModel.from_pretrained(..., subfolder=...)` y el ejemplo de codigo con `transformers` y `peft`, util para quien vaya a aplicar un adaptador sobre un modelo base como Qwen/Qwen3.5-9B.
- Auditoria de procedencia en entornos regulados: el sistema de etiquetas `szl-kind:*` y los recibos de evaluacion permiten verificar que un artefacto es lo que dice ser antes de incorporarlo a un entorno de produccion.
- Revision de repositorios de kernels: quien busque kernels GPU puede consultar el listado de los 14 repositorios para comprobar que ninguno es ejecutable en GPU y que solo `szl-lambda-gate` contiene una implementacion de referencia de 7,7 KB en `reference/szl_lambda_v1.py`.
- Monitorizacion de regresiones del catalogo: el linter horario descrito en `PRODUCTION_LINT_20261221.md` sirve como referencia para equipos que quieran replicar un control de calidad de repositorios en su propia organizacion.
- Punto de contacto y soporte: la pagina centraliza el correo del propietario (stephen@szlholdings.com) para incidencias sobre cualquier repositorio de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Este repositorio no contiene modelo ni datos de rendimiento; la model card menciona que las evaluaciones de los modelos de la organizacion se publican en `SZLHOLDINGS/wave-logs` bajo `eval/`, pero no incluye cifras.

## Requisitos de hardware

- VRAM para inferencia: no aplica; el repositorio no contiene pesos ni requiere GPU.
- GPU recomendadas: ninguna; no hay artefactos ejecutables.
- Cabe en GPU consumer: no aplica.
- Opciones de despliegue: no aplica. No es cargable con vLLM, llama.cpp, Ollama, TGI ni transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No existe una categoria de "modelos similares" para un repositorio de indice y documentacion sin pesos. Como referencia de los artefactos reales de la misma organizacion:

| Repositorio | Tipo | Descargas | Cargable |
|---|---|---|---|
| SZL-Khipu-1.5B-GGUF | Pesos completos (GGUF) | 15.063 | Si |
| SZL-Khipu-1.5B | Pesos completos | 1.718 | Si |
| SZL-Khipu-1.5B-abstain | Pesos completos | 1.666 | Si |
| SZL-Forge-1.5B-ReceiptAgent | Pesos completos | 1.359 | Si |
| SZLHOLDINGS/START-HERE | Card-only (indice) | 0 | No |

## Limitaciones y advertencias

- El repositorio no contiene pesos ni codigo; cualquier intento de cargarlo como modelo fallara, y ese fallo es esperado segun la propia model card.
- La model card advierte de que el espacio de nombres de la organizacion esta mezclado: hay 400 repositorios y no todos son modelos. Hay que leer la etiqueta `szl-kind:*` antes de intentar cargar cualquier repositorio.
- Si una tarjeta describe pesos pero la etiqueta indica `card-only`, prevalece la etiqueta; la tarjeta tambien lo indica en su cabecera.
- 304 de los 400 repositorios no se han descargado nunca, lo que sugiere que buena parte del catalogo no ha sido validado por la comunidad.
- De los 400 repositorios, 225 son privados y 292 tienen archivo LICENSE; el resto son recibos internos sin licencia publica.
- Los 14 repositorios de kernels declaran soporte CPU-only y ninguno incluye kernel GPU funcional; 13 no contienen artefactos compilados.
- La licencia Apache 2.0 se aplica a la documentacion de esta pagina, no a los pesos de otros repositorios, que deben verificarse individualmente.
- Los datos de la auditoria corresponden a la fecha 2026-12-21 y pueden haber cambiado; el linter horario mitiga pero no elimina este desfase.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SZLHOLDINGS/START-HERE
- SZL-Khipu-1.5B-GGUF: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-GGUF
- SZL-Khipu-1.5B: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B
- SZL-Khipu-1.5B-abstain: https://huggingface.co/SZLHOLDINGS/SZL-Khipu-1.5B-abstain
- SZL-Forge-1.5B-ReceiptAgent: https://huggingface.co/SZLHOLDINGS/SZL-Forge-1.5B-ReceiptAgent
- Repositorio de registros y auditoria: https://huggingface.co/SZLHOLDINGS/wave-logs
- Repositorios de kernels citados: https://huggingface.co/SZLHOLDINGS/szl-kernels, https://huggingface.co/SZLHOLDINGS/szl-govsign, https://huggingface.co/SZLHOLDINGS/szl-lambda-gate, https://huggingface.co/SZLHOLDINGS/szl-governed-norm, https://huggingface.co/SZLHOLDINGS/szl-blocked, https://huggingface.co/SZLHOLDINGS/szl-block-kv, https://huggingface.co/SZLHOLDINGS/szl-invariants, https://huggingface.co/SZLHOLDINGS/szl-formulas, https://huggingface.co/SZLHOLDINGS/szl-maskmod, https://huggingface.co/SZLHOLDINGS/szl-ouroboros, https://huggingface.co/SZLHOLDINGS/szl-provctl, https://huggingface.co/SZLHOLDINGS/szl-receipt-attn, https://huggingface.co/SZLHOLDINGS/YARQA-ATTN, https://huggingface.co/SZLHOLDINGS/governed-inference-meter
- Contacto: stephen@szlholdings.com
