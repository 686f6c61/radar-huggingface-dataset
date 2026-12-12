# QUASAR-QAT/Muse-Glimmer-30B-QUASAR-Q4_0-GGUF

## Resumen

Muse-Glimmer-30B-QUASAR-Q4_0-GGUF es una cuantización de 4 bits del modelo Muse Glimmer 30B de Meta, publicada por QUASAR-QAT. A diferencia de una cuantización post-entrenamiento convencional, este checkpoint se ha producido mediante entrenamiento consciente de la cuantización (QAT) con el método QUASAR, que entrena directamente las 416 proyecciones del decodificador sobre la retícula Q4_0 estándar (INT4 con una escala por bloque de 32 pesos). El resultado es un GGUF de 19,6 GB que se ejecuta en llama.cpp, Ollama y LM Studio sin sobrecoste de inferencia respecto a un Q4_0 convencional.

El modelo base es un transformer de 30B nominales con 27.854.794.240 parámetros reales en safetensors, orientado a uso agéntico, tool calling, razonamiento con modo thinking y contexto largo. Esta variante conserva una ventana de 131.072 tokens y la plantilla de chat de Muse embebida, pero es solo texto (sin visión). La licencia es Apache 2.0, lo que facilita su uso comercial.

La relevancia de esta ficha está en la comparación directa con la cuantización oficial de Meta: el checkpoint de QUASAR declara menor divergencia KL respecto a BF16 (0,0213 frente a 0,0228) y mayor acuerdo top-1 (95,9 % frente a 95,6 %) sobre 948 prompts agénticos reservados y 1,19 millones de tokens de respuesta, además de mejores resultados en GSM8K, GPQA-Diamond, AIME 2025 y RULER hasta 128K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles internos del modelo base no disponibles) |
| Parametros totales | 27.854.794.240 (27,85B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 131.072 tokens |
| Tipos de cuantizacion | Q4_0 nativo (QAT); decodificador INT4 con una escala por bloque de 32 pesos; embeddings de tokens y cabeza de salida en F16; normas en F32 |
| Idiomas soportados | multilingue (lista de idiomas no disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (19,6 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo decoder-only de aproximadamente 27,85B parámetros. La model card no detalla la composición del dataset de preentrenamiento, el número de tokens, ni si hubo fases de RLHF o DPO; esos datos no están disponibles en la información proporcionada. Sí se documenta que el modelo soporta razonamiento con modo thinking, tool calling y conversaciones multi-turno mediante la plantilla de chat de Muse embebida en el GGUF.

La innovación técnica de esta publicación es el proceso QUASAR de entrenamiento consciente de la cuantización con reconstrucción sensible a la pérdida. En lugar de cuantizar un modelo ya entrenado, las 416 proyecciones del decodificador se entrenan directamente sobre la retícula Q4_0, y el GGUF empaqueta los códigos y escalas entrenados sin aplicar una pasada posterior de cuantización. Según el autor, esto mejora la reconstrucción en bits bajos durante el entrenamiento y exporta a formatos de despliegue estándar sin coste adicional en inferencia. El proceso de exportación está documentado en el archivo `native_q4_0_receipt.json`.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 131.072 tokens.
- Razonamiento con modo thinking mediante etiquetas think en la plantilla de chat.
- Tool calling y function calling, con etiquetas específicas de la model card para uso agéntico.
- Razonamiento multi-paso y flujos agénticos (la evaluación de fidelidad se hizo sobre prompts agénticos).
- Generación de código (etiqueta coding en la model card).
- Matemáticas y razonamiento científico (resultados en GSM8K, AIME 2025 y GPQA-Diamond).
- Capacidades multilingües (idiomas concretos no disponibles).
- Solo texto: esta variante GGUF no incluye visión.

## Casos de uso

- Agentes autónomos con tool calling: el modelo puede encadenar llamadas a funciones y razonamiento multi-paso dentro de una ventana de 131K tokens, adecuado para orquestadores que necesitan mantener el estado de la tarea y el historial de herramientas en el mismo contexto.
- Asistencia en código en local: al ejecutarse en llama.cpp u Ollama sobre hardware de consumo o estación de trabajo, permite autocompletado, revisión y generación de parches sin enviar código a servicios externos.
- Análisis de documentos largos: con 131K de contexto y un RULER 128K de 80,8, puede resumir o extraer información de contratos, informes o bases de código extensas en una sola pasada.
- Atención al cliente automatizada: conversaciones multi-turno con historial largo y soporte de function calling para consultar sistemas internos (pedidos, cuentas) desde el propio modelo.
- Razonamiento matemático y científico asistido: útil para tutoría, verificación de cálculos y resolución de problemas tipo competición (AIME 2025: 86,7 en pass@1 greedy).
- Despliegue en estaciones de trabajo sin GPU de datacenter: el GGUF de 19,6 GB cabe en GPUs de consumo de 24 GB y en Macs con memoria unificada suficiente, lo que permite prototipar agentes localmente antes de escalar.
- Evaluación y ajuste fino de pipelines de cuantización: sirve como referencia para comparar fidelidad Q4_0 frente a Q4_K_M en tareas agénticas y de contexto largo.

## Benchmarks y rendimiento

Resultados declarados por el autor, servidos ambos modelos con la misma build de llama.cpp, mismos prompts y misma decodificación:

| Tarea | QUASAR Q4_0 | Meta Q4_K_M |
|---|---:|---:|
| GSM8K, 5-shot | 93,2 | 92,4 |
| GPQA-Diamond, 0-shot CoT | 67,7 | 64,6 |
| AIME 2025, greedy pass@1 | 86,7 | 83,3 |
| RULER 32K | 87,6 | 83,0 |
| RULER 64K | 86,6 | 79,7 |
| RULER 128K | 80,8 | 77,3 |

Fidelidad respecto a BF16 (948 prompts agénticos reservados, 1,19M tokens de respuesta):

| Modelo | Formato del decodificador | KL a BF16 (menor es mejor) | Acuerdo top-1 (mayor es mejor) |
|---|---|---:|---:|
| QUASAR Q4_0 (este modelo) | 416 × Q4_0 | 0,0213 | 95,9 % |
| Meta Q4_K_M | 365 × Q4_K + 52 × Q6_K | 0,0228 | 95,6 % |

No se han publicado en la información disponible resultados del modelo base en BF16 para estas mismas tareas.

## Requisitos de hardware

- Tamaño en disco: 19,6 GB para el GGUF Q4_0.
- VRAM estimada para inferencia: aproximadamente 20-24 GB con contexto moderado; el KV cache crece con la ventana, por lo que usar 131K tokens exige bastante más memoria (el tamaño exacto del KV cache no está disponible).
- GPU de consumo: cabe en tarjetas de 24 GB (RTX 3090, RTX 4090) con contexto reducido; en 16 GB no entra completa y requeriría offload parcial a CPU.
- GPU de datacenter: A100 40/80 GB, H100 y L40S permiten contexto largo y mayor throughput.
- Apple Silicon: ejecutable vía llama.cpp/Ollama con memoria unificada de al menos 24-32 GB, según contexto.
- Despliegue: llama.cpp (build con soporte Muse Glimmer, commit `9a4843c` de septiembre de 2026 o posterior), Ollama (`ollama run hf.co/QUASAR-QAT/Muse-Glimmer-30B-QUASAR-Q4_0-GGUF`), LM Studio (buscar `QUASAR-QAT Muse-Glimmer`) y llama-server con `-c 131072 -fa on --jinja`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| QUASAR Muse-Glimmer-30B Q4_0 (este) | 27,85B | 131.072 | GGUF Q4_0 nativo (QAT) | Apache 2.0 | Mejor KL y top-1 que Q4_K_M de Meta según el autor |
| Meta Muse-Glimmer-30B Q4_K_M | mismo base (30B nominal) | no disponible en la información | GGUF Q4_K/Q6_K | Apache 2.0 | Cuantización post-entrenamiento oficial; 17 GB |
| QUASAR Muse-Glimmer-30B NVFP4 | mismo base | no disponible | NVFP4 (vLLM) | Apache 2.0 | Variante para servidores con vLLM |
| QUASAR Muse-Glimmer-30B NVFP4 W4A4 | mismo base | no disponible | NVFP4 W4A4 (Blackwell) | Apache 2.0 | Pesos y activaciones en 4 bits para GPU Blackwell |

No se dispone de datos de otros modelos de la misma categoría (30B, agénticos, multilingües) en la información proporcionada.

## Limitaciones y advertencias

- Solo texto: esta variante GGUF no procesa imágenes ni audio.
- Requiere una build reciente de llama.cpp con soporte Muse Glimmer; versiones anteriores no cargarán el modelo correctamente.
- El contexto de 131K es costoso en memoria por el KV cache; en GPUs de 24 GB habrá que reducirlo o usar offload.
- Riesgo de alucinación inherente a los modelos generativos; los benchmarks declarados son del autor y no han sido replicados de forma independiente en la información disponible.
- Sesgos conocidos: no documentados en la información proporcionada; el dataset de entrenamiento del modelo base tampoco se detalla.
- Composición idiomática no disponible; el soporte multilingüe está declarado pero sin lista de idiomas ni evaluación por idioma.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del modelo base de Meta por si imponen condiciones adicionales.
- Los resultados de fidelidad y benchmarks proceden del propio autor y de su arnés de evaluación; tómense como indicativos hasta su verificación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/QUASAR-QAT/Muse-Glimmer-30B-QUASAR-Q4_0-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- GGUF oficial Q4_K_M de Meta: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF/blob/main/Muse-Glimmer-30B-KQuant-17GB-Q4_K_M.gguf
- Variante NVFP4 / vLLM: https://huggingface.co/QUASAR-QAT/Muse-Glimmer-30B-QUASAR-NVFP4
- Variante NVFP4 W4A4 / Blackwell: https://huggingface.co/QUASAR-QAT/Muse-Glimmer-30B-QUASAR-NVFP4-W4A4
- Colección QUASAR Native 4-bit Muse Glimmer: https://huggingface.co/collections/QUASAR-QAT/quasar-native-4-bit-muse-glimmer-6aa4736ca711a87d471e807d
- Paper QUASAR (arXiv:2608.13966): https://arxiv.org/abs/2608.13966
- Página del proyecto: https://quasar-qat.github.io/
- Código en GitHub: https://github.com/vincentcounathe/quasar-qat
- Recibo de exportación: https://huggingface.co/QUASAR-QAT/Muse-Glimmer-30B-QUASAR-Q4_0-GGUF/blob/main/native_q4_0_receipt.json
- Resultados de evaluación: https://huggingface.co/QUASAR-QAT/Muse-Glimmer-30B-QUASAR-Q4_0-GGUF/tree/main/eval
