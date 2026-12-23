# tahamajs/bert-comp-mlorq-compressor-sst2

## Resumen

`bert-comp-mlorq-compressor-sst2` es un checkpoint de clasificación de sentimiento en inglés derivado de `google-bert/bert-base-uncased` (109,5 M de parámetros, 12 capas, dimensión oculta 768) y comprimido físicamente mediante el motor `mlorq_compressor` (`MLoRQCompressor`, familia `low_rank`) de la librería NeuralOps, desarrollada por el autor tahamajs. El modelo está ajustado sobre GLUE SST-2 y serializado con rango de compresión `k=32`.

El interés del checkpoint no reside en su tarea —clasificación binaria de sentimiento— sino en la metodología: reduce el recuento de parámetros de 109,48 M a 24,55 M (una reducción del 77,58 %, ratio de compresión físico de 4,46x) manteniendo una precisión de validación en SST-2 del 91,86 %, ligeramente superior al profesor original (91,63 %). El autor documenta una evaluación tipo Pareto en rangos `k=256, 128, 64, 32`, con resultados idénticos entre 256, 64 y 32 y un fallo (`FAIL_CRASH`) en `k=128`.

Es relevante para quien investiga compresión de modelos de lenguajes bajo presupuesto de memoria: el repositorio incluye telemetría de compresión (`compression_summary.json`) y un flujo de reconstrucción reproducible a través de la API de NeuralOps. El modelo es de uso puramente de inferencia para clasificación, no un generador de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768 |
| Parámetros totales | 24.549.122 (comprimidos; base original 109.483.778) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (tokenizador bert-base-uncased, estándar 512 tokens) |
| Tipos de cuantización | no disponible (compresión low-rank; el autor menciona buffers de cuantización en el state dict sin detallar) |
| Idiomas soportados | en |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), más `config.json`, `compression_summary.json` y assets del tokenizador |
| Librería | neuralops |
| Modelo base | google-bert/bert-base-uncased |
| Tarea | text-classification (sentimiento binario, 0=negativo, 1=positivo) |
| Rango de compresión serializado | k=32 |
| Ratio de compresión | 4,46x (-77,6 % de parámetros) |
| Tamaño del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased`, un transformer encoder bidireccional de 12 capas y dimensión 768, ajustado previamente para clasificación de secuencias en GLUE SST-2. Sobre ese checkpoint se aplica `MLoRQCompressor` (Multi-Layer Optimal Rank and Quantization under Memory Budget), un compresor de rango bajo que reduce las matrices de peso a factores de bajo rango bajo una restricción de presupuesto de memoria.

Según la model card, la compresión se aplica de forma física y se evalúa en el split de validación de SST-2 (872 muestras) sobre una RTX 3090 de 24 GB. El autor indica que cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica un "LoRA healing" dirigido de `r=8`, 50 pasos, `lr=2e-4` y un presupuesto de 45 segundos. Para el rango serializado `k=32`, la model card marca `LoRA Recovery Applied: False`, es decir, la precisión de 91,86 % se obtiene en modo zero-shot sin curación LoRA. No se documentan el número de tokens de entrenamiento ni la composición del dataset más allá de GLUE SST-2.

## Capacidades

- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre texto de entrada.
- Inferencia sobre frases y párrafos cortos con el tokenizador `bert-base-uncased`.
- Reconstrucción del modelo comprimido mediante la API `compress_model` de NeuralOps y carga del state dict con `strict=False`.
- Carga directa desde el Hub con la utilidad `load_surgeried_model` de NeuralOps.
- No dispone de generación de texto, razonamiento multi-paso, tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Análisis de opiniones de clientes en inglés: clasificar reseñas o comentarios en positivos y negativos para alimentar paneles de satisfacción, aprovechando que el modelo ocupa 24,5 M de parámetros y cabe en CPU para volúmenes moderados.
- Moderación de contenido basada en tono: filtrar mensajes hostiles o negativos en foros y chats en inglés como primera capa de un pipeline de moderación antes de un modelo más grande.
- Monitorización de redes sociales: puntuar en tiempo real el sentimiento de menciones de marca en inglés con latencia baja y sin necesidad de GPU de gama alta.
- Enrutamiento de tickets de soporte: etiquetar automáticamente tickets como quejas o comentarios positivos para priorizar colas de atención.
- Investigación en compresión de modelos: usar el checkpoint y su `compression_summary.json` como referencia reproducible para comparar técnicas de low-rank, cuantización o LoRA healing en tareas de clasificación.
- Despliegue en entornos con recursos limitados: servir el modelo en dispositivos edge o contenedores pequeños donde el BERT-base original (109 M) resultaría demasiado pesado, gracias al ratio de compresión de 4,46x.
- Evaluación de pipelines de NeuralOps: validar la integración de `compress_model` y `load_surgeried_model` en flujos de compresión y despliegue propios.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados por terceros):

| Modelo / configuración | Dataset | Métrica | Valor |
|---|---|---|---|
| bert-comp-mlorq-compressor-sst2 (k=32) | GLUE SST-2, validación | Accuracy | 91,86 % |
| Profesor `bert-base-uncased` (referencia del autor) | GLUE SST-2, validación | Accuracy | 91,63 % |
| Delta frente al profesor | GLUE SST-2, validación | Accuracy | +0,23 pp |

Evaluación multi-rango publicada por el autor (mismas 872 muestras de validación, RTX 3090):

| Rango (k) | Ratio físico | Parámetros comprimidos | Zero-shot Acc | Healed Acc | Paridad vs profesor |
|---|---|---|---|---|---|
| 256 | 4,46x | 24.549.122 (-77,6 %) | 91,86 % | 91,86 % | +0,23 % |
| 128 | — | — | FAIL_CRASH | — | — |
| 64 | 4,46x | 24.549.122 (-77,6 %) | 91,86 % | 91,86 % | +0,23 % |
| 32 (serializado) | 4,46x | 24.549.122 (-77,6 %) | 91,86 % | 91,86 % | +0,23 % |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, ni comparaciones con modelos externos.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa aproximadamente 0,2 GB en disco; en FP32 el modelo de 24,5 M de parámetros ocupa del orden de 100 MB de pesos, más activaciones mínimas para secuencias de hasta 512 tokens. Cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier tarjeta con 4 GB o más es suficiente (RTX 3060, RTX 4090, A100, H100, etc.).
- Cabe en GPU consumer: sí, en todas las gamas actuales, incluidas integradas con suficiente memoria compartida.
- Opciones de despliegue: el flujo documentado es PyTorch con `transformers` más la librería `neuralops` para reconstruir la topología comprimida. No se documentan exportaciones a ONNX, GGUF, vLLM, TGI ni Ollama; al estar comprimido con un esquema propio de NeuralOps, la carga requiere esa librería.
- Latencia y throughput estimados: no disponibles en la información proporcionada. El autor menciona un presupuesto de 45 segundos para el paso de LoRA healing durante la compresión, no para inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| bert-comp-mlorq-compressor-sst2 (k=32) | 24,5 M (comprimido) | no disponible (tokenizador BERT, 512 estándar) | 91,86 % (autor) | MIT | Hugging Face (neuralops) |
| google-bert/bert-base-uncased (profesor, ajustado a SST-2) | 109,5 M | 512 tokens estándar | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face (transformers) |
| DistilBERT-base-uncased ajustado a SST-2 | 66 M | 512 tokens estándar | no disponible en esta ficha | Apache 2.0 | Hugging Face (transformers) |

La comparación con DistilBERT se incluye como referencia de categoría (encoder comprimido para clasificación), pero no se dispone de cifras de SST-2 verificadas en la información proporcionada. El checkpoint de NeuralOps destaca por combinar un recuento de parámetros menor que DistilBERT con una precisión declarada superior al BERT-base original, a costa de requerir la librería NeuralOps para su carga.

## Limitaciones y advertencias

- Solo inglés: el tokenizador y el ajuste son de `bert-base-uncased`; no hay soporte multilingüe.
- Tarea única: clasificación binaria de sentimiento; no genera texto ni responde preguntas.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios alejados de SST-2 (reseñas de películas), especialmente con sarcasmo, negaciones complejas o jerga.
- Los resultados de benchmarks son declarados por el autor y están marcados como `verified: false`; no hay verificación independiente.
- La evaluación se realizó sobre 872 muestras de validación de SST-2; no se reportan métricas en test ni en otros dominios.
- El rango `k=128` falló (`FAIL_CRASH`) durante la evaluación del autor; no se explica la causa, lo que sugiere inestabilidad del pipeline de compresión en ciertos rangos.
- La carga del modelo requiere la librería `neuralops` y reconstruir la topología con `compress_model` antes de cargar el state dict con `strict=False`; no es un checkpoint estándar de `transformers` cargable directamente con `from_pretrained`.
- La licencia MIT se aplica al repositorio del autor; el modelo base `bert-base-uncased` tiene su propia licencia (Apache 2.0) que conviene respetar en uso comercial.
- El repositorio tiene 35 descargas y 0 likes en el momento de la consulta; es un artefacto de investigación con poca validación comunitaria.
- No se documentan tipos de cuantización ni formatos alternativos (GGUF, ONNX) para despliegue fuera de PyTorch.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-mlorq-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Librería NeuralOps (GitHub): https://github.com/tahamajs/NeuralOps
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/mlorq_compressor.py
- Licencia MIT: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
