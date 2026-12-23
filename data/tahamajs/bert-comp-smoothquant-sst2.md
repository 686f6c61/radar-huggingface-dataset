# tahamajs/bert-comp-smoothquant-sst2

## Resumen

`bert-comp-smoothquant-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, dimensión oculta 768) y ajustado sobre GLUE SST-2. Lo publica el usuario tahamajs dentro del proyecto NeuralOps, una librería de compresión de modelos que agrupa un "compressor zoo" con técnicas como cuantización, poda y recuperación mediante LoRA.

El checkpoint se ha procesado con el compresor `SmoothQuantCompressor` (cuantización W8A8 con soporte de compressed-tensors) en el rango Pareto seleccionado `k=32`. A pesar de la etiqueta de compresión, el recuento de parámetros físicos no cambia (109.483.778, ratio 1.00x, 0,0 % de reducción), por lo que el interés del modelo es metodológico: sirve como referencia reproducible de cómo se comporta SmoothQuant sobre BERT-Base sin pérdida de precisión en SST-2 (91,74 % frente al 91,63 % del profesor).

Su relevancia práctica es limitada: es un clasificador binario de sentimiento en inglés, con licencia MIT, publicado en noviembre de 2026 y con 42 descargas. Resulta útil para quien quiera evaluar el pipeline de compresión de NeuralOps o necesite un clasificador SST-2 ligero y de código abierto, no como modelo de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder bidireccional), 12 capas, dimensión oculta 768, cabeza de clasificación de secuencia con 2 etiquetas |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (BERT-Base estándar admite 512 tokens) |
| Tipos de cuantizacion | SmoothQuant W8A8 (activaciones y pesos a 8 bits) mediante `SmoothQuantCompressor`; compatibilidad con compressed-tensors |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch, 291,0 MB); no se distribuye GGUF ni safetensors |

Datos adicionales del repositorio: tamaño del repo 0,3 GB, librería `neuralops`, pipeline `text-classification`, modelo base `google-bert/bert-base-uncased`, dataset `nyu-mll/glue` (configuración `sst2`).

## Arquitectura y entrenamiento

La arquitectura subyacente es BERT-Base uncased: un transformer encoder de 12 capas con atención multi-cabeza bidireccional, dimensión oculta 768 y alrededor de 109,5 millones de parámetros, al que se añade una cabeza de clasificación de secuencia para dos clases (negativo/positivo). Sobre el checkpoint base se aplica el compresor `smoothquant` de NeuralOps, que implementa SmoothQuant W8A8: reescala las activaciones y los pesos para mitigar los valores atípicos antes de cuantizar a 8 bits, manteniendo el grafo de ejecución en PyTorch.

El proceso de evaluación descrito por el autor se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre el split de validación de GLUE SST-2 (872 muestras). Se evaluaron cuatro rangos Pareto (`k=256, 128, 64 y 32`) y, según la model card, NeuralOps aplica "LoRA healing" (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) cuando la compresión zero-shot degrada más de 2,0 puntos porcentuales con una reducción superior a 1,10x. En este caso no se activó recuperación LoRA (`LoRA Recovery Applied: False`) y los cuatro rangos producen resultados idénticos: 1,00x de ratio físico y 91,74 % de precisión, sin reducción de parámetros. El checkpoint empaquetado corresponde a `k=32`.

## Capacidades

- Clasificación binaria de sentimiento en inglés (positivo/negativo) sobre textos cortos, orientada a la tarea GLUE SST-2.
- Generación de logits por secuencia para dos clases; no es un modelo generativo.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe nula: solo inglés (`bert-base-uncased`).
- No dispone de modo thinking, visión, audio ni otras modalidades.
- Inferencia estándar en PyTorch; requiere reconstruir la topología de compresión con `neuralops` antes de cargar los pesos.

## Casos de uso

- Análisis de opiniones en inglés para productos o reseñas: el modelo devuelve una etiqueta binaria por texto, adecuado para clasificar volúmenes moderados de reseñas cortas con un coste de cómputo bajo (109 M de parámetros).
- Filtrado previo en pipelines de datos: como clasificador rápido para separar menciones positivas y negativas antes de un modelo mayor, aprovechando que la cuantización W8A8 reduce el coste de memoria y cómputo en inferencia.
- Evaluación de técnicas de compresión: sirve como referencia reproducible para comparar SmoothQuant frente a otros compresores del zoo de NeuralOps sobre una tarea con métrica bien definida (exactitud en SST-2).
- Monitorización de satisfacción en encuestas abiertas en inglés: clasificación por lotes de respuestas de texto libre con un modelo MIT sin restricciones de uso comercial.
- Línea base en investigación académica: punto de partida para experimentos de cuantización o destilación sobre BERT-Base en GLUE SST-2, con un profesor documentado al 91,63 %.
- Docencia y demostraciones de cuantización: ejemplo mínimo para explicar cómo se reconstruye un modelo comprimido con `compress_model` y se carga un state dict con `strict=False`.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Modelo | Dataset | Split | Métrica | Valor |
|---|---|---|---|---|
| bert-comp-smoothquant-sst2 | GLUE SST-2 | validation | Accuracy | 91,74 % |
| Profesor (BERT-Base SST-2, referencia del autor) | GLUE SST-2 | validation | Accuracy | 91,63 % |

Evaluación multi-rango reportada por el autor (RTX 3090, 872 muestras de validación):

| Rank (k) | Ratio físico | Parámetros comprimidos (reducción) | Acc. zero-shot | Acc. tras healing | Delta vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 91,74 % | 91,74 % | +0,11 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 91,74 % | 91,74 % | +0,11 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 91,74 % | 91,74 % | +0,11 % |
| 32 (checkpoint publicado) | 1,00x | 109.483.778 (-0,0 %) | 91,74 % | 91,74 % | +0,11 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,3-0,5 GB en FP32 para los pesos (291 MB de checkpoint) más las activaciones; con cuantización W8A8 el consumo de memoria de pesos baja aproximadamente a la mitad del equivalente FP32.
- GPU recomendadas: cualquier GPU con 1 GB o más de VRAM es suficiente; el autor evaluó en NVIDIA GeForce RTX 3090 (24 GB), pero es sobredimensionada para este modelo.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (GTX 1650, RTX 3060, RTX 4090, etc.), e incluso en CPU para lotes pequeños.
- Opciones de despliegue: PyTorch con `transformers` (`BertForSequenceClassification`) más la librería `neuralops` para reconstruir la topología comprimida; el autor no documenta soporte para vLLM, llama.cpp, Ollama ni TGI. La API `neuralops.hub.load_surgeried_model` permite carga en una línea.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-smoothquant-sst2 (este) | 109.483.778 | no disponible | 91,74 % (autor) | MIT | Hugging Face, librería `neuralops` |
| google-bert/bert-base-uncased (base, sin ajuste SST-2) | 109.483.778 | 512 tokens (estándar) | no disponible | Apache 2.0 | Hugging Face, `transformers` |
| BERT-Base ajustado en SST-2 (profesor de referencia del autor) | 109.483.778 | 512 tokens (estándar) | 91,63 % (autor) | Apache 2.0 (modelo base) | Hugging Face |

La comparativa con otros clasificadores SST-2 de terceros (RoBERTa, DeBERTa, DistilBERT) no está disponible en la información proporcionada. En términos de licencia, MIT es más permisiva que Apache 2.0 en cuanto a obligaciones de atribución, aunque ambas permiten uso comercial.

## Limitaciones y advertencias

- El checkpoint no reduce parámetros físicos (ratio 1,00x, 0,0 % de ahorro): la etiqueta de "compresión" es metodológica y no implica un modelo más pequeño que el BERT-Base original.
- Solo admite inglés y clasificación binaria de sentimiento; no es apto para otras tareas sin reentrenamiento de la cabeza.
- Riesgo de alucinación no aplicable como modelo generativo, pero sí hay riesgo de clasificaciones erróneas en textos ambiguos, sarcásticos o de dominio distinto a SST-2 (reseñas de películas).
- Los resultados de benchmarks están declarados por el autor con `verified: false`; conviene reproducirlos antes de usarlos como referencia en producción.
- La carga requiere la librería `neuralops` y reconstruir la topología de compresión antes de aplicar el state dict con `strict=False`; no es un checkpoint estándar de `transformers` cargable directamente.
- No se documentan sesgos específicos más allá de los conocidos en BERT-Base uncased (sesgos de género, raza y dominio del corpus de entrenamiento original).
- Licencia MIT: permite uso comercial sin restricciones relevantes, pero el modelo base `google-bert/bert-base-uncased` tiene licencia Apache 2.0, cuyas condiciones de atribución deben respetarse igualmente.
- Sin soporte documentado para cuantizaciones GGUF ni para motores de inferencia de alto rendimiento (vLLM, TGI, llama.cpp); el despliegue en producción queda limitado a PyTorch.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-smoothquant-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia MIT del proyecto: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación de SmoothQuantCompressor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/quantization/smoothquant.py
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
