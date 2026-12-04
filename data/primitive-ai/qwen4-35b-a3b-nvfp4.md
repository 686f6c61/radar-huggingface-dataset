# primitive-ai/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una versión cuantizada del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por primitive-ai. Se trata de un modelo multimodal (image-text-to-text) de arquitectura MoE con 35B parámetros totales y 3B activos, que incorpora una tabla de embeddings n-gram de 20B parámetros y una capa MTP (multi-token prediction) de 2B. El build reduce el peso de 113,65 GB (BF16) a 46,88 GB mediante cuantización NVFP4 de los expertos enrutados, manteniendo el resto de módulos en BF16.

La innovación principal de este checkpoint es la cuantización selectiva: solo los 256 expertos enrutados de cada una de las 40 capas se almacenan en NVFP4 (E2M1 con escala E4M3 por cada 16 valores y escala global FP32), mientras que atención, expertos compartidos, routers, hiperconexiones, capa MTP, embeddings, LM head y encoder de visión permanecen en BF16 byte a byte idénticos al release original. La tabla de embeddings n-gram se copia del checkpoint FP8 oficial de Qwen.

El resultado es un modelo que cabe en una sola GPU de 96 GB con un pool KV de 4.434.027 tokens a ventana de 32.768, frente a 1.331.415 del BF16. El drift medido es de +38,38×10⁻³ nats por token respecto a BF16, con un acuerdo top-1 del 93,2%, lo que lo hace relevante para despliegues en producción con restricciones de VRAM sin renunciar a la mayor parte de la calidad del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida: 30 capas Gated DeltaNet (atención lineal) + 10 capas de atención dispersa, con hiperconexiones de 4 flujos |
| Parámetros totales | 56.823.261.843 (incluye 20B de tabla n-gram y 2B de capa MTP) |
| Parámetros activos | 3B (top-8 de 256 expertos enrutados por capa + 1 experto compartido) |
| Longitud de contexto | 32.768 tokens (configurado en los benchmarks; ventana nativa no disponible) |
| Tipos de cuantización | NVFP4 (W4A4) en expertos enrutados; FP8 en tabla n-gram; BF16 en resto de módulos |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors con compressed-tensors; compatible con vLLM |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas: 30 capas de atención lineal Gated DeltaNet y 10 capas de atención dispersa. Cada capa contiene 256 expertos enrutados (top-8) más un experto compartido, con hiperconexiones de 4 flujos que conectan las capas. Adicionalmente incorpora una tabla de embeddings n-gram de 20B parámetros, una capa MTP de 2B para decodificación especulativa y un encoder de visión de 27 bloques. Los detalles de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) no están disponibles en la información proporcionada.

La modificación de primitive-ai consiste en cuantizar a NVFP4 los pesos de las proyecciones gate, up y down de los expertos enrutados en las 40 capas, con activaciones también en NVFP4 en tiempo de ejecución. Cada experto comparte una escala global entre gate y up porque vLLM fusiona ambas proyecciones. La tabla n-gram se sustituye por la versión FP8 del checkpoint oficial Qwen4-35B-A3B-FP8, y `text_config.ple_embedding_dtype` se establece en `float8_e4m3fn`. El resto de módulos se mantiene byte-idéntico al release BF16. El checkpoint usa el formato compressed-tensors y requiere la imagen `vllm/vllm-openai:qwen4` de Qwen.

## Capacidades

- Generación de texto y razonamiento multi-paso, con modo thinking activable (parámetros de muestreo distintos con thinking on/off).
- Comprensión de imágenes y texto (pipeline image-text-to-text) mediante encoder de visión de 27 bloques.
- Tool calling y function calling, con parsers dedicados (`--reasoning-parser qwen4 --tool-call-parser qwen4 --enable-auto-tool-choice`).
- Capacidad de abstención: el modelo puede declinar responder, medido en la suite de evaluación (63,3 puntos en el build NVFP4).
- Decodificación especulativa mediante capa MTP (hasta 3 tokens especulativos configurables).
- Soporte de contexto largo: pool KV de 4.434.027 tokens a ventana de 32.768 en una GPU de 96 GB.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Despliegue en una sola GPU de 96 GB: el modelo cabe en una RTX PRO 6000 Blackwell con ventana de 32.768 tokens y pool KV de 4,4M tokens, lo que permite servir cargas concurrentes (hasta 64 secuencias) sin clúster multi-GPU.
- Atención al cliente multimodal: el pipeline image-text-to-text permite procesar capturas, documentos escaneados o imágenes junto a texto en conversaciones multi-turno con contexto largo.
- Agentes con tool calling: los parsers de razonamiento y tool calling de Qwen permiten integrar el modelo en flujos agénticos que invocan APIs externas, con abstención calibrada (63,3 en la suite de abstención) para evitar acciones no deseadas.
- Generación de código en pipelines: con 3B parámetros activos y decodificación especulativa MTP, el throughput por token es bajo en cómputo, adecuado para autocompletado y revisión en CI/CD.
- Razonamiento con presupuesto de tokens: el modo thinking con presupuesto de 16.384 tokens y temperatura 1.0 permite tareas de análisis que requieren cadenas de razonamiento largas.
- Procesamiento de documentos largos: la ventana de 32.768 tokens y el pool KV masivo permiten analizar contratos, informes o expedientes completos en una sola pasada.
- Evaluación comparativa de cuantizaciones: el checkpoint sirve como referencia para medir el impacto de NVFP4 W4A4 frente a BF16 (drift +38,38×10⁻³ nats/token, top-1 93,2%) en cargas reales.

## Benchmarks y rendimiento

Medidos en una RTX PRO 6000 Blackwell (96 GB). La suite de conocimiento tiene 1.170 ítems y la de tool calling 200 ítems, a temperatura 0,6 / top_p 0,95 / top_k 20, thinking on, presupuesto de 16.384 tokens y concurrencia 32. El drift se calcula sobre 400 trazas de razonamiento (142.894 tokens de completion).

| Build | Formato | Tamaño | Drift (×10⁻³ nats/token) | Acuerdo top-1 | Conocimiento | Tool calling | Abstención | Finalización | tok/s @1 | tok/s @32 |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (release Qwen) | BF16 | 113,65 GB | 0 (referencia) | 100% | 92,1 | 83,1 | 66,7 | 99,6% | 139,0 | pendiente |
| Este repo | NVFP4 W4A4 expertos enrutados, tabla n-gram FP8, resto BF16 | 46,88 GB | +38,38 | 93,2% | pendiente | 80,6 | 63,3 | pendiente | pendiente | pendiente |
| NVFP4A16 | NVFP4 W4A16 expertos enrutados, tabla n-gram FP8, resto BF16 | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |
| Mixed NVFP4/FP8 | NVFP4 W4A4 expertos enrutados, proyecciones de atención y tabla n-gram en FP8 | 45,60 GB | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente | pendiente |

El error estándar del drift sobre trazas es de 2,28 para este build. El tool calling se midió con tres ejecuciones por build, con variación de hasta 1,5 puntos entre ejecuciones del mismo build. El conocimiento es una sola ejecución por build.

## Requisitos de hardware

- VRAM estimada: 46,88 GB de pesos; con `--gpu-memory-utilization 0.92` en una GPU de 96 GB se obtiene un pool KV de 4.434.027 tokens a ventana de 32.768. La tabla n-gram (unos 20,5 GB) se mantiene en memoria host por defecto en la imagen de vLLM.
- GPU recomendadas: RTX PRO 6000 Blackwell (96 GB), validada por el autor; A100 80 GB y H100 80 GB son candidatas por capacidad, aunque no están validadas en la información disponible.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en GPUs de 48 GB con la ventana completa; requeriría reducir contexto o particionar.
- Opciones de despliegue: vLLM con la imagen `vllm/vllm-openai:qwen4` (obligatoria por el soporte de qwen4_moe y compressed-tensors NVFP4). El autor no menciona soporte en llama.cpp, Ollama ni TGI.
- Latencia y throughput: 139,0 tok/s a concurrencia 1 en BF16 como referencia; el throughput de este build NVFP4 está pendiente de medición en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Drift vs BF16 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B BF16 (Qwen) | 35B (3B activos) + 20B n-gram + 2B MTP | 32.768 (configurado) | 0 (referencia) | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4 (este repo) | 35B (3B activos) + 20B n-gram + 2B MTP | 32.768 (configurado) | +38,38×10⁻³ nats/token | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-NVFP4A16 (primitive-ai) | 35B (3B activos) + 20B n-gram + 2B MTP | no disponible | pendiente | Apache-2.0 | Hugging Face |
| Qwen4-35B-A3B-mixed-NVFP4-FP8 (primitive-ai) | 35B (3B activos) + 20B n-gram + 2B MTP | no disponible | pendiente | Apache-2.0 | Hugging Face |

No se dispone de datos de benchmarks frente a modelos de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El drift de +38,38×10⁻³ nats/token respecto a BF16 y el acuerdo top-1 del 93,2% implican una pérdida de calidad medible; el score de conocimiento de este build está pendiente, por lo que no se puede cuantificar la degradación en esa suite.
- El tool calling baja de 83,1 (BF16) a 80,6 y la abstención de 66,7 a 63,3, con variación de hasta 1,5 puntos entre ejecuciones del mismo build.
- Requiere la imagen de vLLM específica `vllm/vllm-openai:qwen4`; no hay evidencia de soporte en otros runtimes (llama.cpp, Ollama, TGI).
- La tabla n-gram de 20,5 GB se mantiene en memoria host por defecto, lo que exige RAM suficiente además de la VRAM.
- Sesgos conocidos del modelo base: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; la suite de abstención sugiere que el modelo declina responder en aproximadamente dos tercios de los casos diseñados para ello.
- Idiomas soportados: no disponibles; no se puede confirmar cobertura multilingüe.
- Licencia Apache-2.0 permite uso comercial, pero al ser una versión modificada del modelo base, se deben cumplir las condiciones de atribución de Qwen.
- El checkpoint está marcado con 0 descargas y 0 likes en el momento de la consulta; es un build reciente (creado el 2026-12-04) sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Checkpoint FP8 del que se copia la tabla n-gram: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Variante NVFP4A16: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-NVFP4A16
- Variante mixed NVFP4/FP8: https://huggingface.co/primitive-ai/Qwen4-35B-A3B-mixed-NVFP4-FP8
- Web del autor: https://primitive.com
