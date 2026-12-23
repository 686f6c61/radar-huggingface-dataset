# tahamajs/bert-comp-hashed-net-compressor-sst2

## Resumen

`bert-comp-hashed-net-compressor-sst2` es un checkpoint experimental de `google-bert/bert-base-uncased` (109.483.778 parámetros, 12 capas, dimensión oculta 768) ajustado para clasificación de sentimiento en GLUE SST-2 y empaquetado por el autor `tahamajs` mediante la librería NeuralOps. El modelo aplica el compresor `hashed_net_compressor` (familia `hashed_net_factory`), que proyecta las matrices de pesos sobre una tabla de parámetros compartidos mediante proyecciones hash pseudoaleatorias.

A pesar de la etiqueta de "modelo comprimido", el checkpoint publicado en el rango de exhibición `k=32` reporta una ratio de compresión física de 1.00x y una reducción de parámetros del 0.00 %, es decir, conserva el recuento íntegro de 109.483.778 parámetros del BERT-base original. La precisión declarada en la partición de validación de GLUE SST-2 (872 muestras) es del 91,63 %, idéntica a la línea base del profesor, con un delta de paridad de +0,00 %.

Su relevancia es metodológica más que de rendimiento: sirve como ejemplo reproducible del flujo de compresión y "curación" con LoRA de NeuralOps, con telemetría publicada para los rangos k=256, 128, 64 y 32. El repositorio ocupa 0,2 GB, está etiquetado como experimental y acumula 33 descargas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT-base (transformer encoder bidireccional), 12 capas, D=768; compresor HashedNet con proyecciones hash sobre tabla de parámetros compartidos |
| Parámetros totales | 109.483.778 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (BERT-base estándar: 512 tokens) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | MIT |
| Formato de pesos | `pytorch_model.bin` (state dict serializado), `config.json`, `compression_summary.json`, assets de tokenizer (`vocab.txt`, `tokenizer.json`, `tokenizer_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de `google-bert/bert-base-uncased` y se ajusta a la tarea de clasificación binaria de sentimiento de GLUE SST-2. Sobre esa base, NeuralOps aplica el compresor `hashed_net_compressor`, implementado en `neuralops/compression/experimental/hashed_net_compressor.py`: un mecanismo de compresión por compartición de parámetros que colapsa matrices de pesos en un bucket compartido mediante proyecciones hash pseudoaleatorias.

La evaluación multi-rango se realizó físicamente en una NVIDIA GeForce RTX 3090 (24 GB) sobre las 872 muestras de validación de SST-2. La política de NeuralOps contempla aplicar LoRA de curación (r=8, 50 pasos, lr=2e-4, presupuesto de 45 s) cuando la compresión zero-shot degrada la precisión más de 2,0 puntos con una reducción superior a 1,10x. En este checkpoint, el rango de exhibición `k=32` no requirió recuperación LoRA (`LoRA Recovery Applied: False`) y no se produjo reducción de parámetros efectiva. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Clasificación de texto binaria de sentimiento (positivo/negativo) sobre texto en inglés, con `num_labels=2` y salida de logits.
- Codificación contextual bidireccional propia de BERT-base, aprovechable para tareas derivadas de representación de texto.
- Inferencia en CPU o GPU mediante PyTorch y `transformers` (`BertForSequenceClassification`), reconstruyendo la topología comprimida con `compress_model`.
- Carga a través de la API de NeuralOps Hub (`load_surgeried_model`).
- No dispone de tool calling, function calling, modo agente, razonamiento multi-paso, visión, audio ni modo "thinking" (etiquetas think).
- Capacidad multilingüe limitada al inglés, coherente con el vocabulario `bert-base-uncased`.

## Casos de uso

- Análisis de sentimiento en reseñas de producto o comentarios de usuarios en inglés: el modelo clasifica cada texto en positivo o negativo con una precisión declarada del 91,63 % en SST-2, suficiente para monitorización de opiniones a escala moderada.
- Moderación de tono en foros y comunidades: filtrado previo de mensajes con carga negativa para priorizar la revisión humana, aprovechando la ventana de 512 tokens de BERT-base para mensajes individuales.
- Enrutado de tickets de soporte: clasificación automática de la polaridad del mensaje para asignar prioridad o escalar quejas, integrable en un pipeline con `transformers`.
- Investigación en compresión de modelos: referencia reproducible para comparar el compresor `hashed_net_compressor` con otras técnicas (poda, cuantización, destilación) usando la telemetría publicada en `compression_summary.json`.
- Validación de pipelines de curación LoRA: caso de estudio de la política de NeuralOps que decide cuándo aplicar LoRA de recuperación tras compresión, útil para diseñar experimentos propios.
- Docencia y demostraciones de ajuste fino de BERT: ejemplo completo de fine-tuning sobre GLUE SST-2 con artefactos de tokenizer y configuración incluidos.
- Baseline de evaluación de sentimiento en inglés: punto de partida para comparar modelos más pequeños o cuantizados en la misma tarea.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Sentiment Classification | GLUE SST-2 (validación, 872 muestras) | Accuracy | 91,63 % |

Evaluación multi-rango publicada en la model card:

| Rango (k) | Ratio físico | Parámetros comprimidos (reducción) | Accuracy zero-shot | Accuracy curada | Paridad vs profesor (91,63 %) |
|---|---|---|---|---|---|
| 256 | 1,00x | 109.483.778 (-0,0 %) | 91,63 % | 91,63 % | +0,00 % |
| 128 | 1,00x | 109.483.778 (-0,0 %) | 91,63 % | 91,63 % | +0,00 % |
| 64 | 1,00x | 109.483.778 (-0,0 %) | 91,63 % | 91,63 % | +0,00 % |
| 32 (checkpoint publicado) | 1,00x | 109.483.778 (-0,0 %) | 91,63 % | 91,63 % | +0,00 % |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4-0,5 GB en FP32 (109,5 M de parámetros, ~438 MB de pesos) más overhead de activaciones; alrededor de 0,2-0,3 GB en FP16/BF16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM es suficiente; el autor evaluó en una NVIDIA GeForce RTX 3090 (24 GB), pero el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU moderna; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: PyTorch con `transformers` (`BertForSequenceClassification`) reconstruyendo la topología con `neuralops.core.compression_pipeline.compress_model`; API de NeuralOps Hub (`load_surgeried_model`). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el formato `pytorch_model.bin` con topología comprimida requiere la reconstrucción previa del modelo.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | SST-2 (validación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `tahamajs/bert-comp-hashed-net-compressor-sst2` | 109.483.778 | No disponible (BERT-base: 512) | 91,63 % (declarado, no verificado) | MIT | Hugging Face, librería `neuralops` |
| `google-bert/bert-base-uncased` (línea base del profesor) | 109.483.778 | 512 | 91,63 % (referencia del autor) | Apache 2.0 | Hugging Face, `transformers` |
| `textattack/bert-base-uncased-SST-2` | ~109,5 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, `transformers` |
| `distilbert-base-uncased-finetuned-sst-2-english` | ~66 M | 512 | No disponible en la información proporcionada | Apache 2.0 | Hugging Face, `transformers` |

La comparativa se limita a los datos disponibles: el checkpoint de NeuralOps replica exactamente el rendimiento del BERT-base ajustado del que parte, sin ganancia de compresión física en el rango publicado.

## Limitaciones y advertencias

- El checkpoint se etiqueta como `experimental`; no hay evidencia de validación independiente de los resultados (el campo `verified` del model-index es `false`).
- La compresión anunciada es nominal: la ratio física es 1,00x y la reducción de parámetros es del 0,00 %, por lo que no se obtiene ahorro de memoria ni de cómputo respecto al BERT-base original.
- El modelo solo soporta inglés y está especializado en clasificación binaria de sentimiento; no es adecuado para generación de texto ni para tareas fuera de SST-2 sin reajuste.
- Riesgo de alucinación no aplica en sentido generativo, pero sí existe riesgo de clasificaciones erróneas en dominios distintos al de reseñas (textos irónicos, negaciones complejas, jerga).
- La carga requiere reconstruir la topología comprimida con `compress_model` antes de aplicar `load_state_dict(..., strict=False)`; un uso directo con `AutoModelForSequenceClassification.from_pretrained` puede fallar o cargar pesos de forma incompleta.
- Sesgos heredados de `bert-base-uncased` y de los datos de GLUE SST-2 (reseñas de películas), no evaluados en la información disponible.
- La licencia MIT permite uso comercial, pero el modelo base `google-bert/bert-base-uncased` está bajo Apache 2.0, cuyos términos también deben respetarse.
- El repositorio tiene 33 descargas y 0 likes; no hay evidencia de uso en producción ni mantenimiento continuado.

## Enlaces

- Hugging Face: https://huggingface.co/tahamajs/bert-comp-hashed-net-compressor-sst2
- Repositorio NeuralOps: https://github.com/tahamajs/NeuralOps
- Licencia NeuralOps: https://github.com/tahamajs/NeuralOps/blob/main/LICENSE
- Implementación del compresor: https://github.com/tahamajs/NeuralOps/blob/main/neuralops/compression/experimental/hashed_net_compressor.py
- Modelo base: https://huggingface.co/google-bert/bert-base-uncased
- Dataset GLUE: https://huggingface.co/datasets/nyu-mll/glue

Nota: los resultados de búsqueda web proporcionados no contienen enlaces relevantes al modelo (corresponden a páginas de un portal de jubilación francés y se descartan).
