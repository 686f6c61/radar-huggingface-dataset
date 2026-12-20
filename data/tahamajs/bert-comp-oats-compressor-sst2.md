# tahamajs/bert-comp-oats-compressor-sst2

## Resumen

`bert-comp-oats-compressor-sst2` es un checkpoint de clasificación de sentimiento en inglés obtenido a partir de `google-bert/bert-base-uncased` (BERT-Base, 12 capas, dimensión oculta 768) y comprimido físicamente con el motor `OATSCompressor` de la librería NeuralOps. El modelo está ajustado sobre GLUE SST-2 y serializado con rango de compresión `k=256`, lo que reduce el número de parámetros un 38,79 % (de 109,48 M a 67,02 M) manteniendo una precisión del 92,09 % en el split de validación de SST-2, ligeramente por encima del baseline del profesor (91,63 %). Lo publica el usuario `tahamajs` bajo licencia MIT.

Su interés no reside en la tarea en sí (clasificación binaria de sentimiento, un problema resuelto), sino en que demuestra una metodología reproducible de compresión de modelos: descomposición low-rank consciente de valores atípicos (`OATSCompressor`), validación del error de reconstrucción de Frobenius relativo y un mecanismo de "LoRA healing" que recupera precisión cuando la compresión agresiva degrada la métrica. El repositorio incluye además telemetría de una evaluación Pareto multi-rango (`k=256, 128, 64, 32`), lo que lo convierte en una referencia útil para quien necesite reducir el coste de despliegue de un encoder BERT en producción.

La relevancia actual es práctica: los encoders tipo BERT siguen siendo la opción por defecto en tareas de clasificación con requisitos de latencia y coste estrictos, y este tipo de checkpoints comprimidos permiten servir modelos con menos memoria y menor huella de parámetros sin reentrenar desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-Base (transformer encoder, 12 capas, dimensión oculta 768), comprimido con `OATSCompressor` (low-rank + matriz dispersa estructurada) |
| Parametros totales | 67.016.450 comprimidos (el modelo base `bert-base-uncased` tiene 109.483.778; reducción del 38,79 %, ratio de compresión 1,634x). Los metadatos del Hub declaran 151.951.106 parámetros de pesos completos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base BERT-Base usa 512 tokens) |
| Tipos de cuantizacion | No disponible (el checkpoint se distribuye en `pytorch_model.bin` con pesos comprimidos, no cuantizados a formatos de bajo bit) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado), `config.json`, `compression_summary.json`, tokenizer estándar de `bert-base-uncased` (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`). Tamaño del repo: 0,6 GB; artefacto de pesos citado: 289,9 MB |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` (encoder transformer bidireccional de 12 capas y 768 dimensiones) ajustado para clasificación binaria en GLUE SST-2. Sobre ese checkpoint se aplica `OATSCompressor`, un compresor de la familia `low_rank` de NeuralOps que combina descomposición low-rank con matriz dispersa estructurada y está diseñado para ser consciente de valores atípicos (*outlier-aware*). La compresión se realizó en el rango `k=256`, el punto seleccionado en la frontera de Pareto del estudio multi-rango. Según la model card, en este checkpoint no se aplicó recuperación LoRA (`LoRA Recovery Applied: False`), es decir, la precisión final de 92,09 % se obtiene en modo zero-shot tras la compresión.

El motor incorpora mecanismos de endurecimiento para producción: validación del error de reconstrucción de Frobenius relativo con un `max_error` configurable (por defecto 0,85), fallback seguro a los pesos originales (`fallback_to_original=True`), detección robusta de capas `Conv1D` por nombre de clase y atributo `nf`, y protección unificada de capas críticas. El estudio Pareto documentado en la model card evalúa cuatro rangos (`k=256, 128, 64, 32`) sobre el split de validación de SST-2 (872 muestras) en una NVIDIA GeForce RTX 3090 de 24 GB; cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x, NeuralOps aplica LoRA healing dirigido (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 segundos). Ese fue el caso de `k=64` (de 67,89 % zero-shot a 86,81 % con LoRA) y `k=32` (de 71,67 % a 82,00 % con LoRA).

## Capacidades

- Clasificación binaria de sentimiento en inglés (SST-2): salida de dos logits, 0 = negativo, 1 = positivo.
- Codificación contextual bidireccional de secuencias textuales en inglés, heredada de BERT-Base.
- Ejecución en modo zero-shot sobre el checkpoint comprimido, sin necesidad de reentrenamiento adicional.
- Reconstrucción del grafo comprimido mediante la API de NeuralOps (`compress_model` con `oats_compressor` y `rank=256`) y carga del state dict serializado.
- Telemetría de compresión embebida (`compression_summary.json`) con resultados de los rangos evaluados.
- No dispone de tool calling, function calling, modo de razonamiento, capacidades de agente, visión ni audio.
- No es un modelo generativo: no produce texto libre, solo etiquetas de clasificación.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios: el modelo clasifica polaridad binaria en inglés con 92,09 % de precisión en SST-2 y un 38,8 % menos de parámetros que BERT-Base, lo que reduce el coste por instancia en pipelines de alto volumen.
- Moderación de contenido basada en tono: como primera etapa de filtrado, clasificar comentarios negativos para enrutarlos a revisión humana, aprovechando la baja huella de memoria del checkpoint comprimido para desplegar muchas réplicas en una sola GPU.
- Monitorización de opinión en tiempo real: procesar flujos de menciones en redes sociales o tickets de soporte en inglés con latencias bajas, ya que el modelo es un encoder de 67 M de parámetros y no requiere decodificación autoregresiva.
- Clasificación de feedback de encuestas NPS: etiquetar respuestas abiertas como positivas o negativas para agregar métricas por segmento, usando el tokenizer estándar de `bert-base-uncased` sin cambios en el pipeline de datos existente.
- Base para destilación o ajuste fino en dominios específicos: al ser un checkpoint comprimido y con licencia MIT, puede servir como punto de partida para fine-tuning en dominios verticales (finanzas, salud) con presupuesto de cómputo reducido.
- Referencia metodológica para equipos de compresión: el repositorio documenta la curva Pareto `k=256, 128, 64, 32` con precisión zero-shot y con LoRA healing, útil para calibrar qué rango elegir antes de comprimir otros encoders BERT propios.
- Evaluación de pipelines de despliegue: al incluir `compression_summary.json` y un script de reconstrucción, sirve para validar integraciones de NeuralOps con `transformers` en entornos de CI antes de aplicar la compresión a modelos en producción.

## Benchmarks y rendimiento

Resultados declarados por el autor en el `model-index` de la model card (no verificados, `verified: false`):

| Benchmark | Split | Métrica | Valor |
|---|---|---|---|
| GLUE SST-2 | validation | Accuracy | 92,09 % |

Evaluación Pareto multi-rango reportada en la model card (RTX 3090, 872 muestras de validación de SST-2, baseline del profesor 91,63 %):

| Rango (`k`) | Ratio físico | Parámetros comprimidos (reducción) | Accuracy zero-shot | Accuracy con healing | Diferencia vs profesor |
|---|---|---|---|---|---|
| 256 (checkpoint publicado) | 1,63x | 67.016.450 (-38,8 %) | 92,09 % | 92,09 % | +0,46 % |
| 128 | 2,39x | 45.782.786 (-58,2 %) | 89,68 % | 89,68 % | -1,95 % |
| 64 | 3,11x | 35.165.954 (-67,9 %) | 67,89 % | 86,81 % (LoRA) | -4,82 % |
| 32 | 3,20x | 34.256.642 (-68,7 %) | 71,67 % | 82,00 % (LoRA) | -9,63 % |

No se han publicado en la información disponible resultados de otros benchmarks (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 289,9 MB en disco y el repo completo 0,6 GB; en FP32 los 67 M de parámetros ocupan aproximadamente 268 MB, por lo que la inferencia cabe holgadamente en cualquier GPU con 1-2 GB de VRAM libre.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente (RTX 3060, RTX 4090, etc.); para serving de alto throughput, A100 o H100 permiten batchear cientos de secuencias. La evaluación del autor se realizó en una NVIDIA GeForce RTX 3090 de 24 GB.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con al menos 2 GB de VRAM, e incluso en CPU para cargas moderadas.
- Opciones de despliegue: el flujo documentado usa `transformers` (`BertForSequenceClassification`) junto con `neuralops.core.compression_pipeline.compress_model` para reconstruir la topología comprimida antes de cargar el state dict. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI; al no ser un modelo generativo ni estar en formato GGUF, esas herramientas no aplican directamente.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (validation) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-oats-compressor-sst2` | 67,02 M (comprimido) | No disponible | 92,09 % | MIT | Hugging Face (repo de 0,6 GB) |
| `google-bert/bert-base-uncased` (base) | 109,48 M | 512 tokens | No disponible en la información | Apache 2.0 | Hugging Face |
| Baseline del profesor citado en la model card | No disponible | No disponible | 91,63 % | No disponible | No disponible |

La comparativa se limita a estos tres puntos porque la información proporcionada no incluye resultados de otros modelos de clasificación de sentimiento (RoBERTa, DistilBERT, DeBERTa) ni sus métricas en SST-2. El dato relevante es que el checkpoint comprimido supera en 0,46 puntos al baseline del profesor con un 38,8 % menos de parámetros.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no está entrenado ni evaluado en otros idiomas.
- Clasificación binaria de sentimiento: no detecta neutralidad, intensidad emocional ni emociones específicas más allá de positivo/negativo.
- Riesgo de alucinación no aplica en el sentido generativo, pero sí existe riesgo de clasificación errónea en textos ambiguos, sarcásticos o de dominio muy distinto a SST-2 (reseñas de películas).
- El resultado de 92,09 % está marcado como `verified: false` en el `model-index`; conviene reproducirlo antes de usarlo como referencia en producción.
- La carga del checkpoint requiere reconstruir primero la topología comprimida con NeuralOps (`compress_model` con `oats_compressor` y `rank=256`) y después cargar el state dict con `strict=False`; no es un checkpoint estándar de `transformers` que se pueda cargar directamente con `from_pretrained`.
- La longitud de contexto no se documenta en la información disponible; el modelo base BERT-Base admite 512 tokens, pero no se confirma en la model card.
- El checkpoint publicado corresponde al rango `k=256`; los rangos más agresivos (`k=64`, `k=32`) pierden entre 4,8 y 9,6 puntos de precisión incluso con LoRA healing.
- La licencia MIT permite uso comercial, pero se recomienda revisar también la licencia del modelo base (`google-bert/bert-base-uncased`, Apache 2.0) y las condiciones de la librería NeuralOps.
- El repositorio tiene 81 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-oats-compressor-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación de `OATSCompressor`: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/low_rank/oats_compressor.py
- Licencia MIT de NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE SST-2: https://huggingface.co/datasets/nyu-mll/glue
