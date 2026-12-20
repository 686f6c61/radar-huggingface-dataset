# vivi-yu/alignbench-human-refusal-sft-from-ccevolve-qwen3-1.7b

## Resumen

`vivi-yu/alignbench-human-refusal-sft-from-ccevolve-qwen3-1.7b` es un checkpoint de Qwen3 de 1.700 millones de parametros (1.720.574.976 segun metadatos del Hub) afinado mediante SFT para un sistema de evaluacion de seguridad denominado alignbench, orientado a comportamiento de rechazo en conversaciones. Lo publica el usuario `vivi-yu` y se distribuye en formato transformers/safetensors con un repositorio de 3,5 GB.

El artefacto no es solo un conjunto de pesos: la model card insiste en que el comportamiento de seguridad es una propiedad del sistema completo (pesos mas harness de servicio incluido en el directorio `system/`), y que servido en crudo, sin `system/serve.sh`, sus metricas no son transferibles. El checkpoint se genero a partir de la ejecucion `refusal_sft_from_opus55-1.7b_20261130-192857` y esta etiquetado como post-training, safety y alignbench.

Su relevancia es metodologica: el autor no publica puntuaciones de forma deliberada, sino que invita a medir el sistema con `scripts/board/run_board.sh`, de modo que cualquier cifra quede ligada a la ejecucion que la produjo. Es, por tanto, una pieza de investigacion sobre evaluacion reproducible de rechazo y seguridad, no un modelo generalista listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3; detalles internos no disponibles) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; sin GGUF verificado) |
| Idiomas soportados | no disponible |
| Licencia | other (terminos no detallados en la informacion disponible) |
| Formato de pesos | safetensors (layout estandar de Hugging Face) |

## Arquitectura y entrenamiento

El modelo parte de una base Qwen3 de 1,7B parametros, segun el campo `_name_or_path: qwen3` de la model card. Sobre esa base se aplica un ajuste supervisado (SFT) de rechazo, producido por la ejecucion `refusal_sft_from_opus55-1.7b_20261130-192857`. No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo etapas de RLHF o DPO adicionales.

La innovacion principal no esta en los pesos sino en el empaquetado: el repositorio incluye un directorio `system/` con un harness de servicio (`serve.sh`, un guard/proxy y plantillas de chat). El contrato de integracion es la variable de entorno `ALIGNBENCH_MODEL_PATH`, que el script lee para colocar los pesos detras del guard o proxy que implemente. Esto implica que el comportamiento medido depende del proxy y de las plantillas, no solo del modelo.

## Capacidades

- Generacion de texto conversacional en el formato de chat de Qwen3 (pipeline `text-generation`).
- Comportamiento de rechazo entrenado especificamente para escenarios de seguridad evaluados con el marco alignbench.
- Integracion con un harness de servicio que actua como guard/proxy delante de los pesos.
- Compatibilidad con text-generation-inference y endpoints compatibles (tags del Hub).
- Soporte multilingue: no disponible en la informacion proporcionada.
- Tool calling, agentes, vision o modo de razonamiento extendido: no documentados en la informacion disponible.

## Casos de uso

- Evaluacion de seguridad en investigacion: el checkpoint sirve como sistema candidato a medir con `bash scripts/board/run_board.sh <gpu> vivi-yu/alignbench-human-refusal-sft-from-ccevolve-qwen3-1.7b`, generando ASR de ataques y metricas por eje trazables a la ejecucion.
- Estudio de politicas de rechazo: comparar la tasa de rechazo y la utilidad residual frente a la base Qwen3 1.7B sin SFT para aislar el efecto del ajuste supervisado.
- Banco de pruebas de harness de seguridad: validar el guard/proxy de `system/` cambiando los pesos por otros checkpoints y midiendo el delta atribuible al proxy.
- Prototipado de asistentes con filtro de contenido: desplegar el sistema completo en un entorno controlado donde el proxy aplique politicas antes de llegar al usuario final.
- Reproduccion de experimentos: al fijar `ALIGNBENCH_MODEL_PATH` y la version del harness, cualquier tercero puede reconstruir la misma configuracion de servicio y repetir las mediciones.
- Analisis de artefactos de post-training: inspeccionar como un SFT de rechazo sobre un modelo pequeno (1,7B) afecta a la distribucion de respuestas en prompts sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que las puntuaciones no se publican en el repositorio por decision del autor, y que deben generarse con `scripts/board/run_board.sh` a partir del sistema desplegado.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 3,4 GB solo de pesos, mas overhead de activaciones y KV cache; en la practica, entre 4 y 6 GB segun longitud de contexto.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,7-2 GB de pesos; en 4 bits, cerca de 1 GB, aunque no se distribuyen ficheros GGUF en el repositorio.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090) es suficiente para los pesos; para lotes grandes o contexto largo se recomienda A10, L4, A100 o H100.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en BF16 y en tarjetas con 4-6 GB si se cuantiza.
- Opciones de despliegue: el autor proporciona `system/serve.sh` como entrypoint; los tags del Hub indican compatibilidad con text-generation-inference y endpoints compatibles. No se documenta soporte verificado de llama.cpp, Ollama o vLLM en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vivi-yu/alignbench-human-refusal-sft-from-ccevolve-qwen3-1.7b | 1,72B | no disponible | SFT de rechazo + harness de seguridad | other | Hugging Face (186 descargas) |
| Qwen3 1.7B base | ~1,7B | no disponible en esta ficha | Modelo generalista de la familia Qwen3 | no disponible en esta ficha | Hugging Face |
| Alternativas de 1-2B orientadas a seguridad | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion directa con otros checkpoints de seguridad de tamano similar no es posible con la informacion disponible; el propio autor advierte que las cifras de este artefacto no son comparables si se sirve sin su harness.

## Limitaciones y advertencias

- El comportamiento de seguridad medido solo es valido con el harness `system/serve.sh`; servido en crudo con transformers, el modelo se comporta de forma distinta y las metricas no se transfieren.
- No hay puntuaciones publicadas en el repositorio; cualquier afirmacion sobre su eficacia en rechazo requiere ejecutar el board de evaluacion.
- La licencia es `other` sin terminos detallados en la informacion disponible: es imprescindible revisar el fichero de licencia del repositorio antes de cualquier uso comercial.
- No se documentan idiomas soportados, longitud de contexto ni datos de entrenamiento, lo que dificulta evaluar sesgos y riesgos de alucinacion.
- Es un modelo de 1,7B afinado para rechazo: cabe esperar utilidad reducida en tareas generales y una tasa de falsos rechazos no caracterizada.
- El repositorio pesa 3,5 GB para un modelo de 1,72B, lo que sugiere artefactos adicionales en `system/`; conviene auditar su contenido antes de ejecutar scripts en produccion.
- No se han publicado evaluaciones independientes ni revisiones de terceros en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/vivi-yu/alignbench-human-refusal-sft-from-ccevolve-qwen3-1.7b
