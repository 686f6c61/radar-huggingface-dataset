# tahamajs/bert-comp-flap-sst2

## Resumen

`bert-comp-flap-sst2` es un checkpoint de `google-bert/bert-base-uncased` afinado para clasificación de sentimiento en GLUE SST-2 y procesado con el motor de compresión `FLAPCompressor` (Fluctuation-based Adaptive Structured Pruning) de la librería NeuralOps, desarrollada por tahamajs. El modelo se presenta como parte de un "model zoo" de modelos comprimidos y "sanados" con LoRA, con el objetivo de demostrar una tubería de compresión estructurada sobre BERT manteniendo la precisión del profesor.

El checkpoint serializado corresponde al rango de compresión `k=32`, seleccionado como configuración de exhibición (showcase). Según la model card, la compresión física aplicada es de `1.00x` (0,0 % de reducción de parámetros), es decir, el modelo conserva los `109.483.778` parámetros del BERT-base original. La precisión declarada en la validación de SST-2 es del 91,63 %, idéntica a la línea base del profesor.

La relevancia de esta ficha es acotada: no se trata de un modelo nuevo con capacidades ampliadas, sino de un artefacto de investigación sobre técnicas de compresión (pruning estructurado con validación de error de reconstrucción de Frobenius y recuperación opcional mediante LoRA). Resulta útil para quienes evalúan herramientas de compresión de modelos o reproducen experimentos de la librería NeuralOps, no como modelo de producción general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT-base, 12 capas, dimensión oculta D=768) |
| Parámetros totales | 109.483.778 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el modelo base BERT-base-uncased soporta 512 tokens, no confirmado en la model card) |
| Tipos de cuantización | No disponible (la model card menciona "quantization buffers" en los artefactos, sin especificar tipos) |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado de PyTorch); tokenizer en `vocab.txt`, `tokenizer.json`, `tokenizer_config.json` |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder de 12 capas con 768 dimensiones ocultas y 109.483.778 parámetros, preentrenado de forma no supervisada y posteriormente afinado en GLUE SST-2 (clasificación binaria de sentimiento). Sobre ese checkpoint se aplica el compresor `FLAPCompressor`, que implementa pruning estructurado adaptativo basado en fluctuaciones. La implementación incluye soporte para `LoRALinear` y `Conv1D` (con transposición y preservación de adaptadores), la opción `target_attention_only` para restringir el pruning a proyecciones de atención, validación del error relativo de reconstrucción de Frobenius con umbral `max_error` configurable y fallback seguro al módulo original si se supera el umbral.

La model card reporta una evaluación multi-rango sobre la partición de validación de SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 (24 GB). Cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica un "healing" LoRA dirigido con `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. En el checkpoint publicado (`k=32`) no se aplicó recuperación LoRA (`LoRA Recovery Applied: False`) y la compresión física resultó nula (`1.00x`, `-0.00 %` de reducción), por lo que el artefacto equivale en tamaño al BERT-base original. Los rangos `k=256` y `k=128` muestran caídas severas de precisión (61,70 % y 51,15 % respectivamente) sin reducción física de parámetros, lo que sugiere que en esta configuración el pruning no llegó a materializarse en ahorro de parámetros.

## Capacidades

- Clasificación de texto binaria (sentimiento positivo/negativo) sobre frases en inglés, con dos etiquetas de salida (`num_labels=2`).
- Inferencia mediante `BertForSequenceClassification` de Transformers tras reconstruir la topología comprimida con `compress_model` y cargar el state dict con `strict=False`.
- Carga directa desde el Hub mediante la API `neuralops.hub.load_surgeried_model` (según la model card).
- No se documentan capacidades de generación de texto, razonamiento multi-paso, código, matemáticas, visión ni audio.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes.
- Capacidad multilingüe limitada al inglés (modelo base `uncased` en inglés).
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Análisis de sentimiento de reseñas de producto en inglés: el modelo clasifica frases cortas en positivo/negativo con un 91,63 % de precisión en SST-2, adecuado para pipelines de moderación o agregación de opiniones.
- Filtrado de comentarios en foros y redes: clasificación binaria rápida de mensajes para priorizar revisión humana, con la ventaja de que el checkpoint es ligero (208,9 MB) y puede servirse en CPU.
- Reproducción de experimentos de compresión: sirve como referencia para validar la tubería `FLAPCompressor` de NeuralOps frente a la línea base del profesor, comparando los rangos `k=256, 128, 64, 32`.
- Docencia e investigación en pruning estructurado: caso de estudio de cómo el pruning adaptativo con validación de error de Frobenius puede no traducirse en reducción física efectiva de parámetros si la configuración no está bien ajustada.
- Clasificador auxiliar en sistemas de extracción de opinión: como componente de un pipeline mayor que etiqueta sentimiento antes de un modelo generativo o de resumen.
- Baseline para comparativas de eficiencia: punto de partida para medir latencia y precisión de variantes comprimidas de BERT en tareas de clasificación de frases.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados, `verified: false`):

| Tarea | Dataset | Split | Métrica | Valor |
|---|---|---|---|---|
| Clasificación de sentimiento | GLUE SST-2 | validation | Accuracy | 91,63 % |

Evaluación multi-rango reportada por el autor (RTX 3090, 872 muestras de validación):

| Rango (k) | Ratio físico | Parámetros comprimidos (reducción) | Accuracy zero-shot | Accuracy con healing | Paridad vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 61,70 % | 61,70 % | -29,93 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 51,15 % | 51,15 % | -40,48 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 91,63 % | 91,63 % | +0,00 % |
| 32 (publicado) | 1,00x | 109.483.778 (-0,0 %) | 91,63 % | 91,63 % | +0,00 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 208,9 MB en `pytorch_model.bin`; en FP32 ocupa aproximadamente 0,44 GB de memoria de pesos, con overhead adicional de activaciones y tokenizer. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre; la model card reporta evaluación en una RTX 3090 (24 GB), aunque el modelo es sobredimensionado para esa GPU.
- Cabe en GPU consumer: sí, en GTX 1060, RTX 2060, RTX 3060, RTX 4090 y similares; también puede ejecutarse en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la carga requiere la librería `neuralops` para reconstruir la topología comprimida antes de cargar el state dict; también puede usarse `transformers` con `BertForSequenceClassification` tras el paso de reconstrucción. No se documenta compatibilidad directa con vLLM, llama.cpp, Ollama ni TGI (el formato es `pytorch_model.bin`, no GGUF).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-flap-sst2` | 109.483.778 | No disponible | 91,63 % | MIT | Hugging Face (93 descargas) |
| `google-bert/bert-base-uncased` (profesor) | 109.483.778 | 512 tokens | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face |
| `distilbert-base-uncased-finetuned-sst-2-english` | 66.955.010 | 512 tokens | No disponible en la información | Apache 2.0 | Hugging Face |
| `textattack/bert-base-uncased-SST-2` | 109.483.778 | 512 tokens | No disponible en la información | Apache 2.0 | Hugging Face |

La comparativa con DistilBERT y con el checkpoint de TextAttack se ofrece como referencia de categoría; los valores de precisión de esos modelos no están incluidos en la información proporcionada y no deben asumirse.

## Limitaciones y advertencias

- El checkpoint publicado no logra reducción física de parámetros (`1.00x`, `-0.00 %`), por lo que no aporta ventajas de eficiencia frente al BERT-base original.
- Los rangos `k=256` y `k=128` muestran degradaciones severas de precisión (61,70 % y 51,15 %) sin ahorro de parámetros, lo que indica que la configuración de compresión no está calibrada de forma robusta en esta tubería.
- La precisión de 91,63 % está marcada como no verificada (`verified: false`) en el model-index; procede del propio autor.
- El modelo está limitado al inglés y a clasificación binaria de sentimiento; no es un modelo generalista.
- Riesgo de alucinación no aplica en sentido estricto (es un clasificador), pero sí existe riesgo de clasificaciones erróneas en dominios distintos de SST-2 (reseñas de películas), especialmente con sarcasmo, negaciones complejas o jerga.
- La licencia MIT permite uso comercial, pero el modelo base `google-bert/bert-base-uncased` está bajo Apache 2.0; conviene revisar la compatibilidad de ambas licencias en despliegues comerciales.
- La carga requiere la librería `neuralops` y un paso de reconstrucción de topología antes de cargar el state dict con `strict=False`, lo que añade complejidad operativa frente a un checkpoint estándar de Transformers.
- Sesgos conocidos: no documentados en la información proporcionada; al derivar de BERT-base-uncased, es esperable que herede sesgos del corpus de preentrenamiento (no confirmado en la model card).
- El repositorio tiene 93 descargas y 0 likes en el momento de la consulta, lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-flap-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor FLAP: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/flap.py
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE (nyu-mll/glue): https://huggingface.co/datasets/nyu-mll/glue
