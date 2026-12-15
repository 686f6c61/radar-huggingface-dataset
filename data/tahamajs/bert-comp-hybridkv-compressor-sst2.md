# tahamajs/bert-comp-hybridkv-compressor-sst2

## Resumen

`tahamajs/bert-comp-hybridkv-compressor-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased`, comprimido físicamente mediante el motor `hybridkv_compressor` (`HybridKVCompressor`) de la librería NeuralOps y ajustado con LoRA healing tras la compresión. El modelo está especializado en la tarea GLUE SST-2 (clasificación binaria de sentimiento) y se distribuye como un state dict comprimido con 95 332 610 parámetros, un 12,93 % menos que el BERT-Base original (109 483 778 parámetros), lo que supone una ratio de compresión física de 1,148x.

La relevancia de esta ficha es metodológica más que de rendimiento bruto: documenta un flujo de compresión de modelos con recuperación mediante LoRA de bajo rango (`r=8`, 50 pasos, `lr=2e-4`) y evalúa el compromiso entre ratio de compresión y precisión en un rango de ranks (`k=256, 128, 64, 32`). El checkpoint serializado corresponde al rank `k=128`, seleccionado como punto de Pareto, y alcanza un 89,68 % de accuracy en la partición de validación de SST-2, frente al 91,63 % del profesor sin comprimir (delta de paridad de -1,95 puntos porcentuales).

El modelo es de uso ligero (repo de 0,2 GB), licencia MIT y solo soporta inglés. No es un modelo generativo ni conversacional: es un encoder BERT de 12 capas y dimensión 768 orientado a clasificación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas, D=768) con compresión HybridKVCompressor |
| Parametros totales | 95 332 610 (comprimido; base original 109 483 778) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (limitada por el tokenizador `bert-base-uncased`, típicamente 512 tokens; no confirmado en la información proporcionada) |
| Tipos de cuantizacion | No disponible (el autor menciona buffers de cuantización genéricos en los artefactos, sin especificar formatos) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict comprimido con factores de bajo rango y adaptadores LoRA integrados) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con dimensión oculta 768 y 109 483 778 parámetros, ajustado previamente en GLUE SST-2. Sobre esa base se aplica el compresor `hybridkv_compressor` de NeuralOps, cuya descripción oficial indica que clasifica las cabeceras de proyección en tipos estáticos y dinámicos y adjunta instancias de `HybridKVCache` a las capas de atención sin modificar los pesos del modelo. El resultado es una reducción física del 12,93 % de parámetros (ratio 1,148x) en el rank `k=128`.

El proceso de recuperación combina compresión zero-shot con LoRA healing: cuando la compresión degrada la accuracy más de 2,0 puntos porcentuales con una reducción superior a 1,10x, NeuralOps aplica LoRA de rango `r=8` durante 50 pasos con `lr=2e-4` y un presupuesto de 45 segundos. En el rank `k=128`, la accuracy zero-shot cae al 84,40 % y el healing la recupera hasta el 89,68 %, frente al 91,63 % del profesor. La evaluación se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validación de GLUE SST-2. No se detallan en la información disponible los datos de preentrenamiento originales de BERT ni si hubo RLHF o DPO (no aplica a un encoder de clasificación).

## Capacidades

- Clasificación binaria de sentimiento en inglés (etiquetas 0 = negativo, 1 = positivo) sobre textos de la tarea GLUE SST-2.
- Codificación de texto con el vocabulario estándar `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`).
- Inferencia en modo evaluación con logits de dos clases, compatible con `BertForSequenceClassification` de Transformers tras reconstruir la topología comprimida con `compress_model`.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, function calling, capacidades de agente, visión ni audio.
- Soporte multilingüe: no; únicamente inglés.
- No se documentan modos especiales como thinking mode ni decodificación especulativa.

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: el modelo clasifica polaridad binaria sobre textos cortos con la precisión reportada del 89,68 % en SST-2, adecuado para pipelines de moderación o agregación de opiniones donde se prioriza un modelo de 95 M de parámetros.
- Filtrado de comentarios en foros y redes: al ser un encoder ligero (repo de 0,2 GB), puede desplegarse en CPU o GPU de gama media para puntuar grandes volúmenes de mensajes en inglés con baja latencia.
- Investigación en compresión de modelos: sirve como referencia reproducible del compromiso compresión-precisión con `hybridkv_compressor` en ranks `k=256, 128, 64, 32`, útil para comparar técnicas de poda y recuperación LoRA.
- Validación de pipelines de despliegue NeuralOps: el checkpoint incluye `compression_summary.json` con telemetría de todos los ranks evaluados, lo que facilita pruebas de integración de la librería NeuralOps en entornos de producción.
- Clasificación de encuestas y feedback interno: para formularios abiertos en inglés donde se necesita etiquetar automáticamente respuestas positivas o negativas sin depender de APIs externas.
- Benchmark de referencia en experimentos de destilación o cuantización: al partir de un BERT-Base conocido y documentar el profesor (91,63 %), es un punto de comparación controlado para nuevas técnicas de compresión.
- Detección de polaridad en titulares y tuits en inglés: tarea de clasificación corta donde el modelo base BERT-Base ofrece un rendimiento sólido y el checkpoint comprimido reduce el coste de almacenamiento y memoria.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index y la model card (no verificados externamente):

| Rank (k) | Ratio fisico | Parametros comprimidos (reduccion) | Accuracy zero-shot | Accuracy con LoRA healing | Paridad vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,15x | 95 332 610 (-12,9 %) | 84,40 % | 89,68 % | -1,95 % |
| 128 (checkpoint publicado) | 1,15x | 95 332 610 (-12,9 %) | 84,40 % | 89,68 % | -1,95 % |
| 64 | 1,19x | 91 791 362 (-16,2 %) | 72,59 % | 85,09 % | -6,54 % |
| 32 | 1,22x | 90 020 738 (-17,8 %) | 56,31 % | 79,93 % | -11,70 % |

Métrica principal del checkpoint: GLUE SST-2 Validation Accuracy = 89,68 % (split `validation`, 872 muestras). Profesor sin comprimir: 91,63 %. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 0,2 GB en disco; en FP32 el modelo comprimido ocupa del orden de 380 MB de pesos, por lo que la inferencia cabe holgadamente en cualquier GPU con 2 GB o más de VRAM (estimación basada en el número de parámetros, no reportada por el autor).
- GPU recomendadas: la evaluación del autor se realizó en una NVIDIA GeForce RTX 3090 (24 GB), aunque el modelo es sobradamente pequeño para GPUs de gama baja.
- Cabe en GPU de consumo: sí, en cualquier RTX o GTX moderna con al menos 2 GB de VRAM; también es viable en CPU para lotes pequeños.
- Opciones de despliegue: el flujo documentado usa `neuralops.core.compression_pipeline.compress_model` junto con `transformers.BertForSequenceClassification` y `huggingface_hub`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no disponibles para este formato de checkpoint comprimido).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 Acc | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-hybridkv-compressor-sst2` (k=128) | 95 332 610 (comprimido) | No disponible | 89,68 % | MIT | Hugging Face, librería NeuralOps |
| `google-bert/bert-base-uncased` (profesor SST-2) | 109 483 778 | No disponible | 91,63 % | Apache 2.0 (modelo base) | Hugging Face, Transformers |
| Rank k=64 del mismo zoo | 91 791 362 | No disponible | 85,09 % | MIT | Hugging Face (mismo zoo) |
| Rank k=32 del mismo zoo | 90 020 738 | No disponible | 79,93 % | MIT | Hugging Face (mismo zoo) |

No se dispone de datos de otros modelos comparables de terceros (por ejemplo, DistilBERT o TinyBERT ajustados en SST-2) en la información proporcionada, por lo que la comparativa se limita a las variantes del mismo zoo y al profesor.

## Limitaciones y advertencias

- El checkpoint requiere reconstruir la topología comprimida con `compress_model` de NeuralOps antes de cargar el state dict; no es un checkpoint estándar cargable directamente con `from_pretrained` de Transformers.
- La accuracy reportada (89,68 %) es inferior a la del profesor (91,63 %); la pérdida de paridad es de 1,95 puntos porcentuales y no está verificada externamente (`verified: false` en el model-index).
- Solo soporta inglés; no debe usarse en textos en castellano u otros idiomas.
- Es un modelo de clasificación binaria de sentimiento, no un modelo generativo: no admite preguntas abiertas, razonamiento ni tool calling.
- La compresión HybridKVCompressor modifica la topología de atención; el comportamiento fuera de la tarea SST-2 no está documentado y podría degradarse más que en la tarea de ajuste.
- Riesgo de sesgos heredados de `bert-base-uncased` y del corpus de SST-2 (reseñas de películas en inglés), no evaluados en la model card.
- La licencia MIT se aplica al artefacto comprimido; el modelo base `google-bert/bert-base-uncased` tiene su propia licencia (Apache 2.0) que debe respetarse en uso comercial.
- El autor advierte que los datos de benchmarks son declarados por él mismo y no han sido verificados por terceros.
- La longitud de contexto no está especificada en la información disponible; asumir 512 tokens sin confirmación puede provocar truncamientos inesperados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-hybridkv-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/kv_cache/hybridkv_compressor.py
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue
