# yasutoshi-lab/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización en formato NVFP4 del modelo multimodal Qwen4-35B-A3B desarrollado por el equipo Qwen (Alibaba). La publica el usuario independiente yasutoshi-lab mediante NVIDIA Model-Optimizer, aplicando precisión de 4 bits normalizada a los pesos de los expertos enrutados del MoE. El resultado es un checkpoint de 65,68 GB que mantiene en BF16 las partes sensibles (atención, expertos compartidos, torre visual, lm_head) para preservar la calidad.

El modelo base emplea una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention), con un MoE de 256 expertos (8 enrutados + 1 compartido activos) y embeddings de n-gramas de 10 millones de entradas. Declara un contexto nativo de 1.048.576 tokens, lo que lo sitúa en la categoría de modelos de contexto ultralargo orientados a tareas agénticas de larga duración.

Es relevante ahora porque demuestra la viabilidad de servir un modelo multimodal de 35B activando solo 3B de parámetros en GPUs con memoria limitada mediante FP4, manteniendo el pipeline image-text-to-text y compatibilidad con vLLM. No obstante, el repositorio tiene cero descargas y cero likes, y no se han publicado benchmarks de la versión cuantizada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador visual |
| Parametros totales | 55.964.637.075 (safetensors, incluye 20B de embeddings n-gram y 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido de 256) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | NVFP4 (4 bits normalizado) solo en expertos enrutados; resto en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, NVFP4) |

## Arquitectura y entrenamiento

El modelo base combina 40 capas organizadas en un patrón de 10 bloques, cada uno con 3 subcapas de Gated DeltaNet seguidas de 1 subcapa de Qwen Sparse Attention, todas intercaladas con capas MoE. La dimensión oculta es 2048, con 32 cabezas de atención lineal para V y 16 para QK (dimensión 128), y 16 cabezas Q / 2 KV en la atención dispersa (dimensión 256, RoPE de 64). El indexador de la atención dispersa usa MQA con 4 cabezas de consulta y 1 compartida, con un presupuesto de 512 bloques o 2048 tokens. El MoE cuenta con 256 expertos de dimensión intermedia 512 y un sistema de residual con compuerta de 4 ramas y rango de cuello de botella 256.

La innovación principal es la combinación de atención lineal con atención dispersa para reducir drásticamente la huella de caché en secuencias largas, más embeddings de n-gramas (bigramas/trigramas en la capa 2) que mejoran la calidad sin coste computacional adicional. El modelo base pasa por preentrenamiento y postentrenamiento (RLHF/DPO no detallado). Incluye una capa MTP entrenada con múltiples pasos para decodificación especulativa, aunque esta versión NVFP4 la excluye explícitamente (existe una variante con MTP). La cuantización se calibró con 256 muestras de cnn_dailymail y 256 de Magpie-Pro-MT-300K-v0.1, con longitud de secuencia 1024, replicando el alcance de la versión FP8 oficial.

## Capacidades

- Generación de texto y razonamiento multimodal (image-text-to-text) con codificador visual integrado.
- Razonamiento de largo horizonte y tareas agénticas de múltiples pasos, favorecido por el contexto de 1M tokens.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Modo thinking con niveles de esfuerzo configurables y muestreo recomendado distinto (temperature 1.0 con thinking, 0.7 sin él).
- Soporte de tool calling y function calling (la API oficial Qwen Cloud expone herramientas integradas).
- Capacidades multilingües: no detalladas en la información disponible.
- Decodificación especulativa vía MTP en el modelo base (no incluida en esta variante NVFP4).
- Compatibilidad con transformers, vLLM, SGLang y TokenSpeed.

## Casos de uso

- Agentes de larga duración: el contexto de 1M tokens permite mantener el estado de tareas de horas o días sin truncar el historial, con un coste de caché reducido gracias a la atención lineal.
- Análisis de repositorios completos: ingerir un codebase entero y responder preguntas de arquitectura o generar parches, aprovechando la ventana ultralarga y el soporte de tool calling.
- Desarrollo frontend asistido: generar componentes visuales a partir de capturas o mockups gracias al pipeline image-text-to-text.
- Automatización documental multimodal: procesar PDFs escaneados, facturas o informes con imágenes y extraer datos estructurados en una sola pasada.
- Despliegue en GPUs con memoria limitada: la cuantización NVFP4 reduce el peso a 65,68 GB, permitiendo servir el modelo en configuraciones de 1-2 GPUs de 80 GB con vLLM.
- Asistente de investigación: resumir y cruzar decenas de papers con tablas e imágenes manteniendo coherencia a lo largo de cientos de miles de tokens.
- Generación de código en CI/CD: integración vía vLLM con tool calling para revisión automática de pull requests y generación de tests.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card del modelo base incluye una imagen de resultados (`score.png`) sin valores numéricos textuales, y la versión NVFP4 no aporta métricas propias.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 65,68 GB; en inferencia se necesita margen adicional para caché KV (no cuantizada) y activaciones. Con contexto de 32K, se estima un consumo total en torno a 80-100 GB, dependiendo del batch.
- GPU recomendadas: H100 80GB, H200, B200 o configuraciones multi-GPU (2×A100 80GB, 2×H100). Una sola A100 80GB podría ser insuficiente con contextos largos.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en RTX 5090 (32 GB) sin offloading agresivo a CPU, lo que degradaría gravemente el throughput.
- Despliegue: vLLM (main/nightly posterior al 2026-12-04, con `Qwen4MoeForConditionalGeneration`), SGLang, TokenSpeed y transformers. Requiere `--trust-remote-code`.
- Latencia y throughput: no disponibles. La activación de solo 3B parámetros y la atención lineal sugieren un throughput alto en comparación con modelos densos de tamaño similar, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 | 35B (3B activos) + 20B n-gram | 1.048.576 | Apache 2.0 | Hugging Face (yasutoshi-lab) |
| Qwen4-35B-A3B (base) | 35B (3B activos) + 20B n-gram | 1.048.576 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B-FP8 | 35B (3B activos) + 20B n-gram | 1.048.576 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-Max | No disponible | No disponible | No disponible | API / blog Qwen |

La comparativa se limita a variantes del mismo modelo base, ya que no se dispone de datos de rendimiento ni de modelos alternativos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Repositorio sin tracción: cero descargas y cero likes; no hay validación comunitaria de la calidad de la cuantización.
- Sin benchmarks de la versión NVFP4: se desconoce la degradación real frente al modelo base o a la versión FP8 oficial.
- Excluye la capa MTP, por lo que se pierde la decodificación especulativa del modelo original; existe una variante separada con MTP.
- La caché KV no está cuantizada, lo que limita el ahorro de memoria en contextos muy largos.
- La cuantización NVFP4 requiere hardware con soporte nativo (Blackwell o posteriores); en GPUs más antiguas el rendimiento puede degradarse o no ser compatible.
- Riesgo de alucinación inherente a los modelos generativos, no cuantificado en esta variante.
- Sesgos: no documentados en la información disponible.
- Idiomas soportados no especificados; conviene validar el comportamiento en castellano antes de producción.
- Licencia Apache 2.0 permite uso comercial, pero la responsabilidad sobre la calidad de la cuantización recae en el publicador independiente, no en el equipo Qwen.
- Requiere versiones muy recientes de vLLM (posteriores al 2026-12-04) y `--trust-remote-code`, lo que implica ejecutar código del repositorio.

## Enlaces

- Modelo cuantizado: https://huggingface.co/yasutoshi-lab/Qwen4-35B-A3B-NVFP4
- Variante con MTP: https://huggingface.co/yasutoshi-lab/Qwen4-35B-A3B-NVFP4-MTP
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- NVIDIA Model-Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud: https://www.qwencloud.com
- Dataset de calibración cnn_dailymail: https://huggingface.co/datasets/abisee/cnn_dailymail
- Dataset de calibración Magpie-Pro-MT-300K-v0.1: https://huggingface.co/datasets/Magpie-Align/Magpie-Pro-MT-300K-v0.1
