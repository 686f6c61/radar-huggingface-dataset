# tahamajs/bert-comp-asvd-sst2

## Resumen

`tahamajs/bert-comp-asvd-sst2` es un checkpoint de `google-bert/bert-base-uncased` ajustado a la tarea GLUE SST-2 (clasificacion binaria de sentimiento en ingles) y comprimido fisicamente mediante el compresor ASVD (`ASVDCompressor`) de la libreria NeuralOps. El autor publica el checkpoint serializado en el rango `k=256` del barrido Pareto que evaluo en `k=256, 128, 64 y 32`, con un ratio de compresion fisica de 1.09x y una reduccion de parametros del 8.6% (de 109.483.778 a 100.058.882 parametros).

El modelo conserva una precision de 90.14% en la validacion de SST-2, frente al 91.63% del profesor sin comprimir, lo que supone una perdida de 1.49 puntos porcentuales. Es relevante como ejemplo reproducible de compresion por descomposicion en valores singulares aplicada a un transformer encoder, con telemetria publicada por rango y artefactos de configuracion que permiten reconstruir la topologia comprimida.

No es un modelo generativo ni un LLM: es un clasificador de secuencias BERT-base de 12 capas y dimension oculta 768, con licencia MIT y solo idioma ingles. Su interes practico esta en la investigacion sobre compresion de modelos y en despliegues de clasificacion de sentimiento con requisitos de huella reducida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base encoder (transformer bidireccional), 12 capas, D=768 |
| Parametros totales | 100.058.882 comprimidos (base sin comprimir: 109.483.778) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (BERT-base estandar: 512 tokens) |
| Tipos de cuantizacion | no disponible (compresion por SVD/ASVD, no cuantizacion) |
| Idiomas soportados | en (ingles) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado); no se distribuye GGUF ni safetensors |

## Arquitectura y entrenamiento

La arquitectura base es `google-bert/bert-base-uncased`: un transformer encoder bidireccional de 12 capas con dimension oculta 768 y 109.483.778 parametros, preentrenado por Google y posteriormente ajustado en GLUE SST-2. Sobre ese checkpoint, NeuralOps aplica el compresor `asvd` (`ASVDCompressor`, familia `svd`), que reduce el rango de las matrices mediante descomposicion en valores singulares con ganchos de compresion de KV-cache y formato de E/S `compressed_tensors`.

El autor evaluo cuatro rangos (`k=256, 128, 64 y 32`) fisicamente en una NVIDIA GeForce RTX 3090 de 24 GB sobre las 872 muestras de validacion de GLUE SST-2. La politica de "LoRA healing" (adaptadores `r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) solo se activa cuando la compresion zero-shot degrada la precision mas de 2.0 puntos con una reduccion superior a 1.10x. En el rango publicado `k=256` no se aplico LoRA (`LoRA Recovery Applied: False`); en `k=128, 64 y 32` si se aplico, con resultados notablemente peores que el zero-shot en `k=128` (69.95% frente a 84.98%) y `k=64` (49.08% frente a 71.79%). No se detalla la composicion exacta del dataset de ajuste ni el numero de tokens de entrenamiento.

## Capacidades

- Clasificacion de texto binaria de sentimiento en ingles (etiquetas 0=negativo, 1=positivo) sobre el esquema SST-2.
- Codificacion contextual bidireccional de secuencias, apta para extraccion de representaciones y fine-tuning posterior.
- Inferencia con topologia comprimida reconstruida via `compress_model` y carga de pesos con `strict=False`.
- No soporta generacion de texto, tool calling, function calling, razonamiento multi-paso ni modo agente.
- No dispone de capacidades de vision, audio ni multimodalidad.
- No incluye modo "thinking" ni etiquetas think.
- Capacidad multilingue limitada al ingles (vocabulario `bert-base-uncased`).

## Casos de uso

- Clasificacion de resenas de producto o comentarios en ingles: el modelo devuelve una etiqueta binaria de sentimiento con 90.14% de precision en SST-2, suficiente para monitorizacion de reputacion o enrutado de tickets.
- Filtrado de retroalimentacion de usuarios en pipelines de analitica: al ser un encoder de 100 M de parametros, se puede ejecutar en lote sobre grandes volumenes de texto con coste de inferencia bajo.
- Base para fine-tuning ligero en dominios especificos: el checkpoint comprimido sirve como punto de partida para ajustar tareas de clasificacion en ingles con menos memoria que el BERT-base original.
- Investigacion en compresion de modelos: reproduccion del barrido Pareto `k=256/128/64/32` y comparacion de politicas de LoRA healing frente a compresion zero-shot.
- Despliegue en entornos con VRAM limitada: la reduccion del 8.6% de parametros y el formato `pytorch_model.bin` de 191 MB permiten servir el clasificador en GPUs de gama media o incluso en CPU.
- Validacion de pipelines NeuralOps: el repo incluye `compression_summary.json` y la API `load_surgeried_model` para probar carga modular de pesos quirurgicos en un flujo de MLOps.
- Moderacion de contenido textual en ingles como senal auxiliar de polaridad, combinada con otros clasificadores.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` y en la model card (no verificados):

| Metrica | Valor |
|---|---|
| GLUE SST-2 validation accuracy (checkpoint publicado, `k=256`) | 90.14% |
| GLUE SST-2 validation accuracy (profesor sin comprimir) | 91.63% |
| Parity delta frente al profesor | -1.49% |

Barrido Pareto declarado por el autor en RTX 3090 (872 muestras de validacion):

| Rank (`k`) | Ratio fisico | Parametros comprimidos (reduccion) | Zero-shot acc | Healed acc | Parity vs profesor |
|:---:|:---:|---:|---:|---:|---:|
| 256 (publicado) | 1.09x | 100.058.882 (-8.6%) | 90.14% | 90.14% | -1.49% |
| 128 | 1.21x | 90.615.554 (-17.2%) | 84.98% | 69.95% (LoRA) | -21.68% |
| 64 | 1.27x | 85.893.890 (-21.5%) | 71.79% | 49.08% (LoRA) | -42.55% |
| 32 | 1.31x | 83.533.058 (-23.7%) | 47.82% | 50.92% (LoRA) | -40.71% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 191.0 MB en `pytorch_model.bin`; en FP32 ocupa aproximadamente 0.4 GB de pesos, por lo que cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: cualquier NVIDIA consumer (RTX 3060, RTX 3090, RTX 4090) o profesional (A100, H100); el autor evaluo en RTX 3090 de 24 GB.
- Cabe en GPU consumer: si, sin restricciones practicas por tamano.
- Opciones de despliegue: el flujo documentado usa `transformers` (`BertForSequenceClassification`) junto con `neuralops.core.compression_pipeline.compress_model` para reconstruir la topologia y `neuralops.hub.load_surgeried_model` para carga directa. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-asvd-sst2` | 100.058.882 (comprimido) | no disponible | 90.14% | MIT | Hugging Face |
| `google-bert/bert-base-uncased` (profesor) | 109.483.778 | 512 tokens | 91.63% (declarado por el autor) | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | ~109 M | 512 tokens | no disponible en la informacion | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 tokens | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa se limita a los datos disponibles; no se han publicado cifras de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: el tokenizador y el ajuste corresponden a `bert-base-uncased`; el rendimiento en otros idiomas no esta soportado ni evaluado.
- Riesgo de alucinacion no aplicable en sentido generativo, pero si de clasificaciones erroneas en dominios distintos de SST-2 (resenas de cine); no hay evaluacion fuera de dominio.
- La metrica de 90.14% esta marcada como `verified: false` en el `model-index`; procede del propio autor.
- El checkpoint publicado en `k=256` no lleva LoRA healing; los rangos mas agresivos (`k=128, 64, 32`) muestran degradaciones severas, y en `k=128` y `k=64` el LoRA healing empeora el resultado zero-shot, lo que indica una politica de recuperacion poco fiable en esos rangos.
- La carga requiere reconstruir la topologia comprimida con `compress_model` antes de aplicar `load_state_dict(..., strict=False)`; no es un checkpoint `transformers` estandar y no se garantiza compatibilidad con herramientas que esperen safetensors o arquitectura sin comprimir.
- Dependencia de la libreria NeuralOps (`neuralops`), cuyo mantenimiento y soporte a largo plazo no se detallan en la informacion disponible.
- Licencia MIT: permite uso comercial, pero el modelo base `bert-base-uncased` tiene licencia Apache 2.0, por lo que conviene revisar ambas condiciones en produccion.
- El repositorio tiene 49 descargas y 0 likes; no hay evidencia de validacion independiente por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-asvd-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementacion del compresor ASVD: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/asvd_compressor.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
