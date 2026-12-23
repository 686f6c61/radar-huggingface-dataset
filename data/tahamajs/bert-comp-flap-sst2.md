# tahamajs/bert-comp-flap-sst2

## Resumen
`tahamajs/bert-comp-flap-sst2` es un checkpoint de `google-bert/bert-base-uncased` (encoder transformer de 12 capas, dimensión oculta 768 y 109.483.778 parámetros) afinado para clasificación de sentimiento binaria sobre GLUE SST-2 y empaquetado tras aplicar el compresor `FLAPCompressor` (pruning estructurado adaptativo basado en fluctuaciones) de la librería NeuralOps. Lo publica el usuario tahamajs dentro de su "Compressed & LoRA-Healed Model Zoo", un catálogo de checkpoints comprimidos con recuperación opcional mediante LoRA.

El punto relevante es que el checkpoint serializado corresponde al rango de showcase `k=32`, pero el propio autor reporta una ratio de compresión física de 1,00x y una reducción de parámetros del 0,0 %: el modelo empaquetado conserva los 109.483.778 parámetros del profesor y declara exactamente la misma precisión en validación (91,63 %). Es decir, a efectos prácticos es un BERT-base SST-2 sin compresión efectiva, útil como línea base reproducible y como ejemplo de uso del pipeline de compresión, no como un modelo más ligero.

La ficha se apoya exclusivamente en la model card y los metadatos del repositorio; no hay información sobre datos de entrenamiento, hiperparámetros de ajuste fino ni evaluación fuera de SST-2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT-base (encoder transformer, 12 capas, dimensión oculta 768), con cabeza de clasificación de secuencias de 2 etiquetas |
| Parametros totales | 109.483.778 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base bert-base-uncased admite 512 tokens) |
| Tipos de cuantizacion | no disponible; el repositorio distribuye pesos en `pytorch_model.bin` sin cuantización declarada |
| Idiomas soportados | inglés (`en`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`pytorch_model.bin`), más `config.json`, `compression_summary.json` y activos del tokenizador (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |
| Libreria | neuralops |
| Pipeline | text-classification |
| Tarea / dataset | GLUE SST-2, split de validación (872 muestras) |
| Metodo de compresion | FLAP (`FLAPCompressor`, familia pruning), rango de showcase `k=32` |
| Ratio de compresion | 1,00x (0,0 % de reduccion) |
| Tamano del repo | 0,2 GB |
| Modelo base | google-bert/bert-base-uncased |

## Arquitectura y entrenamiento
La arquitectura es la de `bert-base-uncased`: un encoder transformer bidireccional de 12 capas con 109.483.778 parámetros y dimensión oculta 768, adaptado con una cabeza de clasificación de dos clases para sentimiento. Sobre ese modelo se aplica `FLAPCompressor` (Fluctuation-based Adaptive Structured Pruning), un método de pruning estructurado que selecciona canales o proyecciones según su fluctuación; la implementación incluye soporte para `LoRALinear` y `Conv1D` con preservación de adaptadores, la opción `target_attention_only` para restringir el pruning a las proyecciones de atención, validación del error de reconstrucción de Frobenius relativo con un umbral `max_error` configurable y vuelta segura al módulo original si se supera ese umbral.

No se documenta el proceso de ajuste fino sobre SST-2 (tokens, épocas, optimizador, RLHF/DPO no aplican en un clasificador de este tipo). Sí se documenta el protocolo de evaluación multi-rango con `k=256, 128, 64, 32` sobre 872 muestras de validación en una RTX 3090 de 24 GB, con una política de "LoRA healing" (`r=8`, 50 pasos, `lr=2e-4`, presupuesto de 45 s) que se activa cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x. Para el rango empaquetado (`k=32`) el autor indica `LoRA Recovery Applied: False` y una ratio física de 1,00x, por lo que no hubo reducción efectiva de parámetros.

## Capacidades
- Clasificación binaria de sentimiento en inglés (0 = negativo, 1 = positivo) sobre textos cortos tipo reseña.
- Codificación contextual bidireccional mediante BERT-base, aprovechable como encoder de características si se extraen los estados ocultos.
- Inferencia en CPU o GPU con la librería estándar de Hugging Face Transformers tras reconstruir la topología con NeuralOps.
- Sin soporte de tool calling, function calling ni comportamiento de agente.
- Sin modo de razonamiento, visión, audio ni capacidades multimodales.
- Multilingüe: no; solo inglés.
- Capacidad de generación de texto: no; es un modelo de clasificación.

## Casos de uso
- Clasificación de reseñas de producto o de películas en inglés: el modelo devuelve una etiqueta binaria de sentimiento con una precisión reportada del 91,63 % en SST-2, adecuado para filtrado rápido de opiniones en pipelines de análisis.
- Línea base reproducible para experimentos de compresión: sirve como referencia "profesor" sin pérdida (parity delta +0,00 %) frente a la que medir la degradación de otros métodos de pruning o cuantización aplicados sobre BERT-base.
- Enrutado y priorización de tickets de soporte en inglés: clasificar el tono de un mensaje entrante para dirigirlo a cola prioritaria o a revisión humana, con coste de inferencia bajo en CPU.
- Moderación de comentarios en foros angloparlantes: detección de polaridad negativa como señal auxiliar en un sistema de moderación por etapas, combinada con otros clasificadores.
- Etiquetado masivo de corpus para entrenamiento posterior: generar pseudoetiquetas de sentimiento sobre grandes volúmenes de texto en inglés antes de entrenar un modelo mayor o de destilar.
- Monitorización de percepción de marca: procesar menciones o reseñas en inglés por lotes y agregar la proporción de positivos por producto o periodo.
- Validación de pipelines de despliegue: al ser un BERT-base estándar de 0,2 GB, es práctico para probar integraciones de serving (vLLM no aplica, pero sí TorchServe, FastAPI o inferencia directa con Transformers) antes de pasar a modelos mayores.

## Benchmarks y rendimiento
Los datos siguientes son los declarados por el autor en el `model-index` y en la model card (no verificados de forma independiente). Evaluación sobre GLUE SST-2, split de validación, 872 muestras, en una NVIDIA GeForce RTX 3090 de 24 GB.

| Modelo / rango | Ratio fisico | Parametros comprimidos (reduccion) | Precision zero-shot | Precision tras healing | Delta vs profesor (91,63 %) |
|---|---:|---:|---:|---:|---:|
| Profesor (BERT-base SST-2) | 1,00x | 109.483.778 | 91,63 % | — | referencia |
| `k=256` | 1,00x | 109.483.778 (-0,0 %) | 61,70 % | 61,70 % | -29,93 % |
| `k=128` | 1,00x | 109.483.778 (-0,0 %) | 51,15 % | 51,15 % | -40,48 % |
| `k=64` | 1,00x | 109.483.778 (-0,0 %) | 91,63 % | 91,63 % | +0,00 % |
| `k=32` (checkpoint empaquetado) | 1,00x | 109.483.778 (-0,0 %) | 91,63 % | 91,63 % | +0,00 % |

Métrica declarada: GLUE SST-2 Validation Accuracy = 91,63 (`verified: false`). No hay resultados publicados para otras tareas, ni comparativas frente a otros modelos en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el checkpoint pesa unos 0,2 GB en disco (109,5 M de parámetros en fp32); en memoria, con activaciones y tokenizador, cabe holgadamente en menos de 1 GB en fp32 y en torno a 0,3-0,5 GB en fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor usó una RTX 3090 (24 GB) para la evaluación, pero el modelo no la requiere.
- Cabe en GPU de consumo: sí, en cualquier RTX/GTX moderna, e incluso en CPU con latencias de milisegundos por secuencia corta.
- Opciones de despliegue: Transformers + PyTorch (con reconstrucción previa de la topología vía `neuralops.core.compression_pipeline.compress_model` y carga con `strict=False`), o la API `neuralops.hub.load_surgeried_model`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI; el formato `pytorch_model.bin` no es GGUF, por lo que llama.cpp requeriría conversión adicional.
- Latencia y throughput: no disponibles en la información proporcionada. La model card solo menciona un presupuesto de 45 s para el paso de LoRA healing durante la evaluación, no cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | SST-2 (validacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-flap-sst2` | 109.483.778 | no disponible (base: 512) | 91,63 % (autor, no verificado) | MIT | Hugging Face, librería neuralops |
| `google-bert/bert-base-uncased` (base sin ajuste SST-2) | 109.483.778 | 512 | no disponible | Apache 2.0 | Hugging Face, Transformers |
| `textattack/bert-base-uncased-SST-2` (referencia habitual para SST-2) | ~109,5 M | 512 | no disponible en la informacion proporcionada | Apache 2.0 (heredada del base) | Hugging Face, Transformers |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 | no disponible en la informacion proporcionada | Apache 2.0 | Hugging Face, Transformers |

La diferencia clave frente a las alternativas es que este checkpoint no aporta reducción de parámetros (1,00x) y depende de la librería NeuralOps para reconstruir la topología antes de cargar los pesos, mientras que los modelos equivalentes de Transformers se cargan directamente con `AutoModelForSequenceClassification`.

## Limitaciones y advertencias
- El checkpoint empaquetado no está comprimido de forma efectiva: ratio 1,00x y 0,0 % de reducción, por lo que no ofrece ventajas de tamaño o memoria frente a un BERT-base SST-2 convencional.
- Los rangos `k=256` y `k=128` del mismo estudio muestran degradaciones severas (61,70 % y 51,15 %), lo que sugiere que la configuración de FLAP en este pipeline es sensible al rango; no conviene asumir que otros rangos funcionen sin reevaluar.
- La precisión de 91,63 % está marcada como `verified: false` y procede únicamente del autor; no hay verificación independiente ni evaluación en el split de test.
- El modelo solo admite inglés y textos dentro del límite de 512 tokens del BERT-base; entradas más largas se truncan.
- Riesgo de alucinación no aplica como tal (es un clasificador), pero sí hay riesgo de clasificaciones erróneas en dominios alejados de reseñas de películas, sarcasmo, negaciones complejas o jerga.
- Sesgos heredados de `bert-base-uncased` y de los datos de ajuste fino, no auditados en la model card.
- La licencia MIT del repositorio remite al LICENSE del proyecto NeuralOps; el modelo base `google-bert/bert-base-uncased` tiene su propia licencia Apache 2.0, que conviene revisar para uso comercial.
- Dependencia de la librería NeuralOps: la carga requiere reconstruir la topología con `compress_model` antes de aplicar el `state_dict` con `strict=False`; un `load_state_dict` estricto fallará y la carga directa con `from_pretrained` no está soportada según la model card.
- El repositorio tiene 44 descargas y 0 likes, sin señales de adopción ni mantenimiento continuado; la fecha de actualización indicada es 2026-12-19.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tahamajs/bert-comp-flap-sst2
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Implementación del compresor FLAP: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/pruning/flap.py
- Licencia: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Dataset GLUE (SST-2): https://huggingface.co/datasets/nyu-mll/glue
- Resultado de búsqueda web no relevante para este modelo: https://demoniaquepixel.fr/stickers-instagram/
