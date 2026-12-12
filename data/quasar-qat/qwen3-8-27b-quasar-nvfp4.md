# QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4

## Resumen

Qwen3.8-27B-QUASAR-NVFP4 es una versión cuantizada a 4 bits en formato NVFP4 del modelo multimodal Qwen/Qwen3.8-27B, producida por el equipo QUASAR-QAT mediante entrenamiento consciente de cuantización (QAT). El modelo conserva la arquitectura original de Qwen3.8 (transformer con atención y capas gated delta-net) y sus capacidades de image-text-to-text, razonamiento con modo thinking, contexto largo y uso agéntico, pero reduce el peso de 55,6 GB en BF16 a 19,7 GB.

La relevancia de esta ficha radica en que cuantiza las 496 capas lineales del transformer a NVFP4 (W4A4), incluidas atención y gated delta-net, manteniendo una calidad muy cercana al original: 90,91 en GPQA-Diamond frente a 91,41 del BF16, y 100,0 en AIME'26. Frente a otras builds públicas NVFP4 del mismo modelo base, es la más pequeña y la que obtiene mejores puntuaciones en las evaluaciones publicadas por el autor.

El modelo está pensado para servirse directamente con vLLM sobre GPU NVIDIA Blackwell (compute capability 10.0 o superior), sin pasos de conversión, y admite decodificación especulativa MTP y tool calling. Su licencia Apache 2.0 facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) Qwen3.8, con atención y gated delta-net; cuantización NVFP4 en 496/496 capas lineales |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 262.144 tokens con `--max-model-len 262144`; 65.536 tokens recomendado en GPU de 32 GB |
| Tipos de cuantizacion | NVFP4 (FP4, W4A4), 4 bits; repositorio de 22,8 GB y pesos de 19,7 GB |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (compatible con compressed-tensors y vLLM) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B, un transformer multimodal con 27,78 mil millones de parámetros que procesa imagen y texto (pipeline image-text-to-text). La cuantización se aplica a las 496 capas lineales del transformer, incluyendo las de atención y las gated delta-net, en formato NVFP4 con activaciones también a 4 bits (W4A4). El resultado se exporta como pesos NVFP4 estándar, sin ruta de inferencia personalizada.

El entrenamiento consistió en una época de destilación consciente de cuantización con reconstrucción sensible a la pérdida (loss-aware) contra el modelo BF16 congelado como profesor: batch global de 32, learning rate de 1e-6 y 2.446 pasos. El método QUASAR se describe en el paper arXiv:2608.13966, cuyos autores son Counathe, Athiwaratkun, De Sa y Zhang. El modelo soporta decodificación especulativa mediante MTP (multi-token prediction) con 2 tokens especulativos, lo que acelera la generación en vLLM.

## Capacidades

- Generación de texto y razonamiento avanzado, con modo thinking (etiquetas think) y parser de razonamiento `qwen3` en vLLM.
- Comprensión de imágenes y texto combinados (image-text-to-text).
- Razonamiento matemático de competición: 100,0 en AIME'26 y 73,4 en HMMT'26 según las evaluaciones del autor.
- Generación y evaluación de código: 79,2 en LiveCodeBench.
- Tool calling y function calling, con `--enable-auto-tool-choice` y parser `qwen3_xml`.
- Capacidades agénticas y razonamiento multi-paso, con soporte de contexto largo (hasta 262.144 tokens).
- Decodificación especulativa MTP integrada para reducir latencia.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistentes de razonamiento científico: el modelo obtiene 90,91 en GPQA-Diamond, por lo que puede emplearse en preguntas de nivel posgrado de física, química y biología con una calidad prácticamente idéntica al BF16 y la mitad del peso en memoria.
- Análisis de documentos largos con imágenes: gracias a su ventana de hasta 262.144 tokens y su naturaleza multimodal, permite procesar informes, contratos o expedientes con figuras y tablas en una sola pasada.
- Agentes autónomos con tool calling: la integración con el parser `qwen3_xml` de vLLM y el soporte de razonamiento multi-paso lo hacen adecuado para pipelines que encadenan búsquedas, llamadas a API y ejecución de código.
- Generación de código en producción: con 79,2 en LiveCodeBench, puede integrarse en asistentes de IDE o revisiones automatizadas de código, y su formato NVFP4 reduce el coste de servir varias réplicas.
- Evaluación matemática automatizada: su 100,0 en AIME'26 lo hace útil para tutoría y corrección de problemas de competición, con latencia reducida gracias a MTP.
- Despliegue en una sola GPU Blackwell de 32 GB (por ejemplo, RTX 5090): con contexto limitado a 65.536 tokens, permite servir el modelo en estaciones de trabajo sin clúster, algo inviable con el BF16 de 55,6 GB.
- Recuperación aumentada con contexto largo: los resultados RULER de 96,3, 96,2 y 95,8 a 32K, 64K y 128K respectivamente lo respaldan para RAG sobre corpus extensos.

## Benchmarks y rendimiento

Datos publicados por el autor. GPQA-Diamond: 2 ejecuciones, n=396; AIME'26: 3 repeticiones, n=90.

| Modelo | Tamano | Capas NVFP4 | GPQA-D | AIME'26 |
|---|---:|---:|---:|---:|
| QUASAR (este modelo) | 19,7 GB | 496/496 | 90,91 | 100,0 |
| BF16 original | 55,6 GB | — | 91,41 | 100,0 |
| Unsloth NVFP4 | 23,4 GB | 168/496 | 89,39 | 97,78 |
| Inferact NVFP4 | 26,4 GB | 304/496 | 87,63 | 96,67 |

| Modelo | MRCR | MRCR 8-needle | HMMT'26 | SuperGPQA | LiveCodeBench | RULER 32K | RULER 64K | RULER 128K |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| QUASAR (este modelo) | 79,1 | 52,7 | 73,4 | 62,4 | 79,2 | 96,3 | 96,2 | 95,8 |
| BF16 original | 83,4 | 58,5 | 75,8 | 63,0 | 81,0 | 96,7 | 96,6 | 95,9 |
| GPTQ NVFP4 (LLM Compressor) | 61,3 | 35,5 | 69,7 | 58,9 | 77,9 | 96,0 | 95,4 | 95,3 |
| RTN NVFP4 (LLM Compressor) | 57,3 | 32,8 | 66,9 | 58,6 | 77,9 | 96,2 | 96,1 | 95,3 |

El autor menciona además una evaluación independiente publicada en la discusión 192 del repositorio oficial de Qwen3.8-27B, que compara esta build con otros checkpoints NVFP4 públicos bajo el mismo entorno.

## Requisitos de hardware

- VRAM estimada: los pesos ocupan 19,7 GB; con caché KV y margen de servicio, el autor recomienda `--gpu-memory-utilization 0.85`.
- GPU imprescindible: NVIDIA con soporte FP4 nativo (arquitectura Blackwell, compute capability 10.0 o superior).
- En una tarjeta de 32 GB como la RTX 5090 se puede servir, pero limitando el contexto a 65.536 tokens (`--max-model-len 65536`).
- Para el contexto completo de 262.144 tokens se necesita una GPU de mayor capacidad, como las de la familia Blackwell para centros de datos (B200 y similares); el autor no publica cifras concretas de VRAM para ese caso.
- Despliegue: vLLM 0.27 o superior de forma nativa, sin conversión. El autor también etiqueta el modelo como compatible con SGLang y compressed-tensors.
- Decodificación especulativa MTP con 2 tokens especulativos para mejorar el throughput.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GPQA-D | AIME'26 | Licencia | Formato |
|---|---|---|---|---|---|---|
| QUASAR NVFP4 (este) | 27,78 B | 262.144 | 90,91 | 100,0 | Apache 2.0 | NVFP4, 19,7 GB |
| Qwen3.8-27B BF16 | 27,78 B | 262.144 | 91,41 | 100,0 | Apache 2.0 | BF16, 55,6 GB |
| Unsloth NVFP4 | 27,78 B | No disponible | 89,39 | 97,78 | Apache 2.0 | NVFP4, 23,4 GB |
| Inferact NVFP4 | 27,78 B | No disponible | 87,63 | 96,67 | Apache 2.0 | NVFP4, 26,4 GB |

La comparativa se limita a builds del mismo modelo base, que es lo que documenta el autor. No se dispone de datos de benchmarks frente a modelos de otras familias con parámetros similares.

## Limitaciones y advertencias

- Dependencia de hardware: requiere GPU NVIDIA Blackwell con FP4; no funciona en Ampere, Hopper ni en GPU de consumo anteriores.
- Pérdida de calidad respecto al BF16: ligera pero medible en tareas de contexto largo (MRCR 79,1 frente a 83,4; MRCR 8-needle 52,7 frente a 58,5) y en HMMT'26 (73,4 frente a 75,8).
- Riesgo de alucinación inherente a los modelos generativos; el modo thinking no lo elimina y conviene validar salidas en dominios críticos.
- Idiomas soportados no documentados en la información disponible; no se puede garantizar el rendimiento en castellano sin evaluación propia.
- Los benchmarks publicados son del autor y con tamaños de muestra reducidos (n=396 en GPQA-Diamond, n=90 en AIME'26), lo que limita la significación estadística de las diferencias.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Qwen3.8-27B y las dependencias de vLLM.
- El contexto completo de 262.144 tokens exige hardware de gama alta; en GPU de 32 GB hay que reducirlo a 65.536.

## Enlaces

- Hugging Face: https://huggingface.co/QUASAR-QAT/Qwen3.8-27B-QUASAR-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Paper QUASAR: https://arxiv.org/abs/2608.13966
- Página del proyecto: https://quasar-qat.github.io/
- Código: https://github.com/vincentcounathe/quasar-qat
- Discusión con evaluación independiente: https://huggingface.co/Qwen/Qwen3.8-27B/discussions/192
- Hermano menor Qwen3.5-4B (W4A16/vLLM): https://huggingface.co/QUASAR-QAT/Qwen3.5-4B-QUASAR-NVFP4
- Hermano menor Qwen3.5-4B (W4A4/Blackwell): https://huggingface.co/QUASAR-QAT/Qwen3.5-4B-QUASAR-NVFP4-W4A4
- Hermano menor Qwen3.5-4B (GGUF Q4_0): https://huggingface.co/QUASAR-QAT/Qwen3.5-4B-QUASAR-Q4_0-GGUF
- Colección QUASAR-QAT: https://huggingface.co/collections/QUASAR-QAT/quasar-qat-models-6aa3452a0caa78ce72bbbe0f
- Colección Gemma 4: https://huggingface.co/collections/QUASAR-QAT/quasar-native-4-bit-gemma-4-6aa3561770e6e4001271bf1e
- Colección Muse-Glimmer: https://huggingface.co/collections/QUASAR-QAT/quasar-native-4-bit-muse-glimmer-6aa4736ca711a87d471e807d
- Qwen4-35B-A3B GGUF: https://huggingface.co/QUASAR-QAT/Qwen4-35B-A3B-GGUF
- Inkling 2 Mini GGUF: https://huggingface.co/QUASAR-QAT/Inkling-2-Mini-GGUF
- Build NVFP4 de Unsloth: https://huggingface.co/unsloth/Qwen3.8-27B-NVFP4
- Build NVFP4 de Inferact: https://huggingface.co/Inferact/Qwen3.8-27B-NVFP4
