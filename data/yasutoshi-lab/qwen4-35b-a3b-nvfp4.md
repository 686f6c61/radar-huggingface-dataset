# yasutoshi-lab/Qwen4-35B-A3B-NVFP4

## Resumen

Qwen4-35B-A3B-NVFP4 es una cuantización en formato NVFP4 del modelo multimodal Qwen4-35B-A3B, desarrollada por el usuario yasutoshi-lab mediante NVIDIA Model-Optimizer. El modelo base, creado por el equipo Qwen de Alibaba, es un modelo de lenguaje causal con codificador de visión que combina una arquitectura híbrida de atención lineal (Gated DeltaNet) y atención dispersa (Qwen Sparse Attention) con una capa de mezcla de expertos (MoE) de 256 expertos.

El modelo base tiene 35B parámetros totales con 3B activos por token, más 20B de embeddings n-gram y 2B de predicción multi-token (MTP), sumando 56.823.261.843 parámetros reales en el checkpoint. Su ventana de contexto nativa alcanza 1.048.576 tokens, lo que lo posiciona en la categoría de modelos de contexto ultralargo con inferencia eficiente.

La relevancia de esta versión NVFP4 reside en que reduce el peso de los pesos del repositorio a 67,40 GB (72,7 GB de repo total), manteniendo en BF16 las capas críticas (atención, expertos compartidos, visión, lm_head y MTP). Está pensada para despliegue en vLLM con decodificación especulativa MTP, lo que la hace atractiva para inferencia local y autoalojada en hardware con soporte de FP4.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Gated DeltaNet (atención lineal) + Qwen Sparse Attention + MoE, con codificador de visión y MTP |
| Parametros totales | 56.823.261.843 (35B LM + 20B n-gram embeddings + 2B MTP) |
| Parametros activos | 3B (8 expertos enrutados + 1 compartido por token) |
| Longitud de contexto | 1.048.576 tokens nativos |
| Tipos de cuantizacion | NVFP4 (expertos enrutados: gate, up, down y entradas); resto en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers, modelopt, nvfp4) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida de 40 capas organizadas en 10 bloques de la forma 3 × (Gated DeltaNet → MoE) → 1 × (Qwen Sparse Attention → MoE). La Gated DeltaNet usa 32 cabezas de atención lineal para V y 16 para QK con dimensión de cabeza 128; la Qwen Sparse Attention usa 16 cabezas para Q y 2 para KV con dimensión 256, RoPE de 64 dimensiones y un indexador MQA con presupuesto de 512 bloques o 2048 tokens. La MoE tiene 256 expertos con 8 enrutados + 1 compartido activados, dimensión intermedia de experto 512, y un residual con 4 ramas y rango de cuello de botella 256.

Incluye embeddings n-gram (bigramas/trigramas en la capa 2) con 10.000.000 de entradas, que mejoran la calidad sin coste adicional de cómputo ni memoria de acelerador. La dimensión oculta es 2048, el embedding de tokens es 248.320 (con padding) y la salida LM es 248.320. Dispone de una capa MTP entrenada con múltiples pasos, actualizada en diciembre de 2026 para mejorar la velocidad de generación sin alterar los pesos principales.

La cuantización NVFP4 aplicada por yasutoshi-lab se limita a los pesos y entradas de los expertos enrutados (40 capas × 256 expertos), replicando el alcance de la versión oficial FP8 de Qwen. La caché KV no se cuantiza. El proceso usó NVIDIA Model-Optimizer (commit d63def4) sobre la revisión c93e56b del modelo base. No se dispone de información sobre la composición del dataset de entrenamiento ni sobre las etapas de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y razonamiento con modo thinking configurable (niveles de esfuerzo diferenciados).
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante codificador de visión.
- Generación de código, incluido desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Capacidades agénticas de horizonte largo: tareas sostenidas con múltiples pasos e interacción prolongada.
- Soporte de tool calling / function calling (integrado en el servicio oficial Qwen Cloud; en local depende del stack de inferencia).
- Contexto ultralargo nativo de 1.048.576 tokens, adecuado para documentos extensos y conversaciones multi-turno prolongadas.
- Decodificación especulativa mediante MTP (multi-token prediction) para acelerar la generación.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Análisis de documentación extensa: el modelo puede procesar contratos, informes técnicos o expedientes completos de hasta 1M de tokens en una sola pasada, gracias a su ventana de contexto nativa y a la atención lineal que reduce el coste de caché.
- Agentes autónomos de horizonte largo: tareas de productividad que requieren decenas de pasos de razonamiento y uso de herramientas, donde el modo thinking con niveles de esfuerzo permite ajustar latencia y coste por ronda.
- Desarrollo de software asistido: generación y revisión de código en pipelines de CI/CD, con soporte de tool calling para invocar linters, tests o APIs, y capacidad para frontend y prototipado visual.
- Atención al cliente automatizada: conversaciones multi-turno con historial largo y contexto de producto, donde la ventana de 1M tokens evita truncar el historial y la cuantización NVFP4 reduce el coste por instancia.
- Procesamiento de documentos con imágenes: extracción y razonamiento sobre PDFs escaneados, capturas o diagramas gracias al codificador de visión, combinado con el contexto largo para lotes de documentos.
- Inferencia autoalojada en vLLM: despliegue en clústeres con GPU Blackwell que soportan FP4, usando decodificación especulativa MTP para mejorar el throughput en serving de producción.
- Investigación sobre cuantización: referencia práctica para estudiar el impacto de NVFP4 en un MoE de 256 expertos manteniendo capas críticas en BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del modelo base incluye una imagen con resultados comparativos, pero los valores numéricos no están disponibles en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 67,40 GB en NVFP4, por lo que se necesita al menos ~70 GB de VRAM para los pesos, más overhead de caché KV y activaciones. La caché KV no está cuantizada y crece con el contexto; a 1M tokens el consumo es significativo pese a la atención lineal.
- GPU recomendadas: GPU con soporte nativo de FP4 (arquitectura Blackwell, p. ej. B200/B100/GB200). Las GPU Hopper (H100/H200) y Ampere no ejecutan NVFP4 de forma nativa y requerirán de-cuantización o kernels emulados, con penalización de rendimiento.
- GPU de consumo: no cabe en GPU de consumo típicas (RTX 4090 con 24 GB) por el tamaño de pesos; se requeriría una GPU con ≥80 GB o multi-GPU.
- Opciones de despliegue: vLLM (main/nightly posterior al 2026-12-04, con `Qwen4MoeForConditionalGeneration` y `--speculative-config '{"method":"mtp","num_speculative_tokens":2}'`), SGLang, TokenSpeed y Hugging Face Transformers. No se indica soporte de llama.cpp u Ollama para NVFP4.
- Latencia y throughput estimados: no disponibles. La decodificación especulativa MTP con 2 tokens especulativos está pensada para mejorar la velocidad de generación.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-NVFP4 (este) | 56,8B (35B LM) | 3B | 1.048.576 | NVFP4 + BF16 | Apache 2.0 | Hugging Face, 48 descargas |
| Qwen4-35B-A3B (base) | 56,8B (35B LM) | 3B | 1.048.576 | BF16 | Apache 2.0 | Hugging Face, oficial |
| Qwen4-35B-A3B-FP8 (oficial) | 56,8B (35B LM) | 3B | 1.048.576 | FP8 + BF16 | Apache 2.0 | Hugging Face, oficial |

La comparativa se limita a las variantes del mismo modelo base, ya que no se dispone de datos de rendimiento de alternativas en la información proporcionada. La diferencia principal entre las tres versiones es el formato de cuantización y el consiguiente tamaño en disco y requisitos de hardware: NVFP4 (67,40 GB, requiere Blackwell), FP8 (mayor tamaño, compatible con Hopper) y BF16 (referencia sin pérdida de precisión).

## Limitaciones y advertencias

- La cuantización NVFP4 introduce pérdida de precisión en los expertos enrutados; no se han publicado evaluaciones del impacto en calidad respecto al modelo base.
- Requiere GPU con soporte nativo de FP4 (Blackwell); en hardware anterior el rendimiento se degrada o la ejecución no es viable.
- El tamaño de pesos (67,40 GB) impide el despliegue en GPU de consumo de 24 GB o 48 GB sin multi-GPU.
- La caché KV no está cuantizada, por lo que contextos de 1M tokens consumen VRAM adicional considerable pese a la atención lineal.
- Requiere una versión de vLLM posterior al 2026-12-04 (main/nightly) con soporte de `Qwen4MoeForConditionalGeneration`; versiones estables anteriores no funcionarán.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de alucinación.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados: no disponibles; la model card no detalla cobertura lingüística.
- Licencia Apache 2.0 permite uso comercial, pero el autor de la cuantización no ofrece garantías sobre la calidad del proceso.
- El repositorio tiene solo 48 descargas y 0 likes, por lo que la validación comunitaria es mínima; se recomienda verificar el modelo antes de usarlo en producción.
- El modelo base referencia una API gestionada (Qwen Cloud) con herramientas oficiales integradas; en local esas herramientas no están incluidas.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/yasutoshi-lab/Qwen4-35B-A3B-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Versión FP8 oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- NVIDIA Model-Optimizer: https://github.com/NVIDIA/Model-Optimizer
- Blog Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
- Qwen Cloud (servicio gestionado): https://www.qwencloud.com
- Página del modelo en Qwen Cloud: https://www.qwencloud.com/models/qwen4-35b-a3b
- Imagen de benchmarks del modelo base: https://qianwen-res.oss-cn-beijing.aliyuncs.com/qwen4-35ba3b/score.png
