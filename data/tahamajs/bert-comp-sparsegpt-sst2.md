# tahamajs/bert-comp-sparsegpt-sst2

## Resumen

`tahamajs/bert-comp-sparsegpt-sst2` es un checkpoint de `google-bert/bert-base-uncased` (109.483.778 parametros, 12 capas, dimension oculta 768) afinado para clasificacion de sentimiento en GLUE SST-2 y publicado dentro del "Compressed & LoRA-Healed Model Zoo" de la libreria NeuralOps. El modelo aplica el compresor `SparseGPTCompressor`, que realiza poda por capas de segundo orden con compensacion de pesos basada en Optimal Brain Surgeon (OBS), con soporte para esparsidad no estructurada, por bloques y 2:4 estructurada.

El checkpoint serializado corresponde al rango de Pareto `k=256`, que en la practica no reduce parametros (ratio de compresion 1,00x, 0,0 % ahorrado) y obtiene un 87,27 % de accuracy en la particion de validacion de GLUE SST-2, frente al 91,63 % del modelo profesor sin comprimir (delta de -4,36 puntos). Su interes es fundamentalmente metodologico: sirve como referencia reproducible de una tuberia de compresion y evaluacion multi-rango (k=256, 128, 64, 32) sobre un encoder BERT clasico, con artefactos de telemetria (`compression_summary.json`) y pesos en formato PyTorch (`pytorch_model.bin`).

Es un modelo pequeno (repo de 0,5 GB), solo para ingles, con licencia MIT y pensado para tareas de clasificacion binaria de sentimiento, no para generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder), 12 capas, D=768 |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (BERT-base estandar: 512 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (el checkpoint se distribuye en precision completa, `pytorch_model.bin`) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), requiere reconstruccion de topologia con NeuralOps |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas y 768 dimensiones de ocultacion, afinado previamente en GLUE SST-2. Sobre ese checkpoint se aplica `SparseGPTCompressor` (familia `pruning`, clave de registro `sparsegpt`), que ejecuta poda capa por capa de segundo orden con compensacion de pesos OBS. La model card indica soporte para esparsidad no estructurada, por bloques y 2:4 estructurada, aunque el checkpoint publicado en `k=256` no reporta reduccion fisica de parametros (ratio 1,00x).

El proceso de evaluacion se realizo fisicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validacion de GLUE SST-2. La tuberia incluye una fase de "LoRA healing" (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) que se activa cuando la compresion zero-shot degrada la accuracy mas de 2,0 puntos con una reduccion superior a 1,10x. En el rango `k=256` publicado, la columna de accuracy curada coincide con la zero-shot (87,27 %), lo que sugiere que no se aplico recuperacion LoRA en este checkpoint concreto. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Clasificacion binaria de sentimiento en ingles (etiquetas 0 = negativo, 1 = positivo) sobre textos de tipo SST-2.
- Inferencia de encoder con representaciones contextuales de 768 dimensiones, reutilizables para tareas derivadas.
- Compatible con el ecosistema Hugging Face Transformers (`AutoTokenizer`, `BertForSequenceClassification`) tras reconstruir la topologia comprimida con NeuralOps.
- Carga en una linea mediante la API `load_surgeried_model` de `neuralops.hub`.
- No soporta generacion de texto, tool calling, function calling, agentes, razonamiento multi-paso, vision ni audio.
- Capacidad multilingue: no; solo ingles.

## Casos de uso

- Analisis de sentimiento en resenas de producto: clasificacion binaria de opiniones en ingles con un encoder de 109 M de parametros, adecuado para lotes grandes en CPU o GPU de gama media.
- Monitorizacion de redes sociales: filtrado de menciones positivas y negativas en tiempo casi real gracias al bajo coste computacional de un BERT-base.
- Enrutamiento de tickets de soporte: preclasificacion de quejas frente a comentarios positivos antes de pasar a un agente humano o a un modelo mayor.
- Investigacion en compresion de modelos: referencia reproducible para comparar el efecto de SparseGPT en distintos rangos (k=256, 128, 64, 32) sobre una misma tarea y dataset.
- Banco de pruebas de tuberias NeuralOps: validacion de la reconstruccion de topologia comprimida, carga de `state_dict` con `strict=False` y telemetria de `compression_summary.json`.
- Docencia y experimentacion: ejemplo didactico de poda de segundo orden y evaluacion Pareto en GLUE SST-2 con presupuesto de computo reducido.
- Clasificacion por lotes en entornos sin GPU: el checkpoint de 0,5 GB puede ejecutarse en CPU para volumenes moderados de inferencia offline.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en la particion de validacion de GLUE SST-2 (872 muestras):

| Modelo / rango | Ratio fisico | Parametros comprimidos | Accuracy SST-2 (val) | Delta vs profesor |
|---|---:|---:|---:|---:|
| Profesor (`bert-base-uncased` afinado) | 1,00x | 109.483.778 | 91,63 % | — |
| `k=256` (checkpoint publicado) | 1,00x | 109.483.778 | 87,27 % | -4,36 |
| `k=128` | 1,00x | 109.483.778 | 75,57 % | -16,06 |
| `k=64` | 1,00x | 109.483.778 | 62,84 % | -28,79 |
| `k=32` | 1,00x | 109.483.778 | 58,03 % | -33,60 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,45 GB en fp32 solo para pesos; alrededor de 1 GB considerando activaciones con batches moderados.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el autor evaluo en NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe sobradamente en RTX 3060, RTX 4090, A100 o H100.
- Cabe en GPU de consumo sin problemas, e incluso en CPU para inferencia por lotes.
- Opciones de despliegue: requiere la libreria NeuralOps para reconstruir la topologia comprimida antes de cargar `pytorch_model.bin`; no se indica compatibilidad directa con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| `tahamajs/bert-comp-sparsegpt-sst2` | 109,5 M | no disponible | 87,27 % | MIT | Hugging Face (NeuralOps) |
| `google-bert/bert-base-uncased` (profesor afinado) | 109,5 M | 512 | 91,63 % (segun el autor) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109,5 M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66 M | 512 | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa con `textattack/bert-base-uncased-SST-2` y `distilbert-base-uncased-finetuned-sst-2-english` se ofrece como referencia de categoria; sus metricas exactas no estan en la informacion proporcionada.

## Limitaciones y advertencias

- Perdida de accuracy de 4,36 puntos frente al profesor (87,27 % vs 91,63 %), sin ganancia de compresion fisica en el rango publicado (1,00x).
- Los rangos k=128, k=64 y k=32 muestran degradaciones severas (hasta -33,60 puntos), lo que evidencia que la tuberia de compresion no escala bien en este checkpoint.
- Solo soporta ingles y clasificacion binaria de sentimiento; no es un modelo generativo ni multilingue.
- Riesgo de alucinacion no aplicable en sentido estricto, pero si de clasificaciones erroneas en dominios alejados de SST-2 (resenas de pelicula).
- La carga no es directa con `from_pretrained`: exige reconstruir la topologia con `neuralops.core.compression_pipeline.compress_model` antes de cargar el `state_dict`, lo que anade dependencia de una libreria externa.
- Los resultados de benchmark estan declarados por el autor y marcados como no verificados (`verified: false`).
- Licencia MIT en el modelo; el codigo de NeuralOps se distribuye bajo su propia licencia en el repositorio del proyecto.
- Para produccion conviene validar el modelo en el dominio objetivo, dado el delta de accuracy frente al profesor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-sparsegpt-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementacion de SparseGPTCompressor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/sparsegpt.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
