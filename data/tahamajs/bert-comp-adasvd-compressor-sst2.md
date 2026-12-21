# tahamajs/bert-comp-adasvd-compressor-sst2

## Resumen

`bert-comp-adasvd-compressor-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado en GLUE SST-2 y comprimido físicamente mediante el compresor `adasvd_compressor` (AdaSVDCompressor) de la librería NeuralOps, desarrollada por el usuario tahamajs. El modelo resultante tiene 102.401.663 parámetros frente a los 109.483.778 del BERT-Base original, lo que supone una reducción del 6,47 % y una ratio de compresión física de 1,069x con rango de truncamiento `k=32`.

Se distribuye como ejemplo del "Compressed & LoRA-Healed Model Zoo" de NeuralOps: un banco de checkpoints comprimidos con SVD adaptativo (blanqueado de activaciones, ALS ponderado a dos lados y absorción de sesgo de media) y, cuando procede, reparados con LoRA de rango 8. El modelo conserva una accuracy de 88,88 % en la partición de validación de GLUE SST-2 (872 muestras), frente al 91,63 % del profesor sin comprimir, con una penalización de 2,75 puntos.

Su relevancia es metodológica más que de rendimiento: sirve como referencia reproducible para evaluar técnicas de compresión de modelos transformer pequeñas sobre una tarea estándar de clasificación de sentimiento en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder bidireccional), 12 capas, dimensión oculta D=768 |
| Parametros totales | 102.401.663 (comprimido); profesor original: 109.483.778 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el BERT-Base subyacente admite 512 tokens, pero la model card no lo declara) |
| Tipos de cuantizacion | No disponible; el checkpoint se distribuye en `pytorch_model.bin` con factores de bajo rango y buffers de cuantización integrados según la model card |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`); no se ofrecen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un encoder transformer de 12 capas y D=768 con 109.483.778 parámetros, afinado previamente sobre GLUE SST-2. Sobre ese checkpoint se aplica el compresor `AdaSVDCompressor` (familia `svd`, registro `adasvd_compressor`), que implementa SVD adaptativo con blanqueado de activaciones, ALS ponderado a dos lados y absorción del sesgo de media. El rango seleccionado en la evaluación Pareto es `k=32`, lo que produce un ratio de compresión físico de 1,069x y una reducción del 6,47 % de parámetros. En este checkpoint concreto no se aplicó recuperación LoRA (`LoRA Recovery Applied: False`).

La evaluación se realizó físicamente sobre una NVIDIA GeForce RTX 3090 (24 GB) con la partición de validación de GLUE SST-2 (872 muestras). La model card documenta además un barrido de rangos `k=256, 128, 64, 32`: cuando la compresión zero-shot degrada la accuracy más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica LoRA de rango 8 (50 pasos, `lr=2e-4`, presupuesto de 45 s). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO (en una tarea de clasificación de sentimiento no es habitual).

## Capacidades

- Clasificación de sentimiento binaria en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos tipo reseña.
- Generación de logits para dos clases mediante `BertForSequenceClassification`.
- Inferencia en CPU o GPU tras reconstruir la topología comprimida con `neuralops.core.compression_pipeline.compress_model` y cargar el `state_dict` serializado.
- Carga simplificada mediante la API `neuralops.hub.load_surgeried_model`.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de pensamiento: es un modelo de clasificación, no un modelo generativo.
- Capacidad multilingüe limitada al inglés, coherente con el vocabulario `bert-base-uncased`.

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: el modelo devuelve directamente una etiqueta binaria por texto, con 88,88 % de accuracy en validación SST-2, suficiente para monitorización de opiniones a gran escala.
- Filtrado de comentarios en pipelines de moderación: clasificación rápida de quejas o valoraciones negativas antes de enrutarlas a atención al cliente, con un modelo de 102 M de parámetros desplegable en CPU.
- Investigación en compresión de modelos: referencia reproducible para comparar AdaSVD frente a otras técnicas (poda, cuantización, destilación) sobre una tarea estándar y un profesor conocido (91,63 %).
- Benchmark de motores de compresión: el repositorio incluye `compression_summary.json` con telemetría de los rangos k=256, 128, 64 y 32, útil para validar implementaciones propias de SVD adaptativo.
- Clasificación de encuestas y formularios abiertos: procesamiento por lotes de respuestas cortas en inglés para agregar polaridad, dado el bajo coste computacional del checkpoint.
- Evaluación de pipelines de "healing" con LoRA: comparar el checkpoint k=32 sin LoRA (88,88 %) frente a los rangos con LoRA aplicada (por ejemplo, k=128 con 84,06 %) para estudiar el compromiso compresión-recuperación.
- Prototipado docente de despliegue de modelos comprimidos: ejemplo mínimo de reconstrucción y carga con `neuralops` y `transformers` en un script de pocas líneas.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index (no verificados):

| Modelo / rango | Ratio físico | Parámetros comprimidos | Accuracy zero-shot SST-2 | Accuracy con LoRA | Diferencia vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor BERT-Base SST-2 | 1,00x | 109.483.778 | 91,63 % | — | 0,00 % |
| k=256 | 1,11x | 98.978.371 (-9,6 %) | 88,99 % | 82,68 % | -8,95 % |
| k=128 | 1,22x | 90.074.530 (-17,7 %) | 86,70 % | 84,06 % | -7,57 % |
| k=64 | 1,27x | 86.120.982 (-21,3 %) | 81,31 % | 83,03 % | -8,60 % |
| k=32 (checkpoint publicado) | 1,07x | 102.401.663 (-6,5 %) | 88,88 % | 88,88 % (sin LoRA) | -2,75 % |

Evaluación sobre la partición de validación de GLUE SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 (24 GB). No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 195,4 MB en `pytorch_model.bin` (tamaño del repo: 0,2 GB), por lo que la inferencia en FP32 requiere aproximadamente 0,4 GB de VRAM, holgada en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el autor evaluó la compresión en una RTX 3090 (24 GB), pero el modelo cabe en GTX 1650, RTX 3050, RTX 4090, A100 o H100 sin problema.
- Cabe en GPU consumer y también en CPU: al ser un BERT-Base de 102 M de parámetros, la inferencia en CPU es viable para lotes pequeños.
- Opciones de despliegue: la model card solo documenta la carga mediante `neuralops` (`compress_model` + `load_state_dict`) y la API `neuralops.hub.load_surgeried_model`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato `pytorch_model.bin` con topología comprimida no es directamente compatible con ellos sin reconstrucción previa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Accuracy SST-2 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| `tahamajs/bert-comp-adasvd-compressor-sst2` (k=32) | 102,4 M | No disponible | 88,88 % (validación) | MIT | Hugging Face, librería `neuralops` |
| `google-bert/bert-base-uncased` afinado en SST-2 (profesor) | 109,5 M | 512 tokens (estándar BERT) | 91,63 % (validación, según el autor) | Apache 2.0 (modelo base) | Hugging Face, `transformers` |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66,9 M | 512 tokens (estándar DistilBERT) | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, `transformers` |

No se dispone de datos de benchmarks para las alternativas en la información proporcionada más allá del profesor declarado por el autor; la comparación con DistilBERT se ofrece solo como referencia de tamaño y disponibilidad.

## Limitaciones y advertencias

- La accuracy declarada (88,88 %) no está verificada (`verified: false` en el model-index) y procede del propio autor.
- El checkpoint requiere reconstruir la topología comprimida con `neuralops` antes de cargar los pesos (`strict=False`); no es un checkpoint estándar de `transformers` y no funciona con un `from_pretrained` convencional.
- Solo admite inglés y una única tarea (clasificación de sentimiento binaria); no es un modelo generativo ni sirve para otras tareas sin reentrenamiento.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí de errores de clasificación en textos ambiguos, sarcásticos o de dominio distinto a SST-2.
- La compresión introduce una pérdida de 2,75 puntos frente al profesor; en los rangos más agresivos (k=64, k=128) la caída es mayor y la aplicación de LoRA no siempre recupera (k=256 empeora con LoRA: 82,68 % frente a 88,99 % zero-shot).
- Licencia MIT para el checkpoint, pero el modelo base `google-bert/bert-base-uncased` tiene su propia licencia (Apache 2.0) que conviene revisar en producción.
- El repositorio tiene 54 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación con poca validación comunitaria.
- No se documentan sesgos específicos, pero al derivar de BERT-Base en inglés hereda los sesgos del corpus de entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-adasvd-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps (repositorio): https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor AdaSVD: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/svd/adasvd_compressor.py
- Dataset GLUE (SST-2): https://huggingface.co/datasets/nyu-mll/glue
