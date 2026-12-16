# Xylolabs/Qwen3.5-2B-MLX-6bit

## Resumen

Xylolabs/Qwen3.5-2B-MLX-6bit es una cuantización de 6 bits en formato MLX affine del modelo Qwen/Qwen3.5-2B, publicada por Xylolabs para su ejecución en Apple Silicon mediante la librería mlx-lm. El modelo base es un transformer causal híbrido de 2.000 millones de parámetros con arquitectura Gated DeltaNet combinada con atención con compuertas, entrenado con un MTP (multi-token prediction) de varios pasos y con una ventana de contexto nativa de 262.144 tokens.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 2B con contexto de 256K en hardware Apple Silicon con un peso de solo 1,530 GB (6,48 bits por peso), cuantizado con OBS/GPTQ en lugar de la cuantización round-to-nearest (RTN) habitual. La model card reporta una divergencia KL de 0,003406 en WikiText-2 y un 95,65 % de acuerdo top-1 frente al modelo BF16, lo que sitúa esta cuantización en un punto intermedio entre la 8-bit (2,000 GB, KL 0,000400) y la 4-bit (1,079 GB, KL 0,044418).

El modelo está pensado para prototipado, ajuste fino específico de tarea y desarrollo o investigación, según indica la propia model card del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal híbrido: Gated DeltaNet (atención lineal) + Gated Attention, con FFN; layout 6 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN)) |
| Parametros totales | 2B (modelo base) |
| Parametros activos | no disponible (no es MoE en el modelo base de 2B; la familia Qwen3.5 usa MoE disperso en escalas mayores) |
| Longitud de contexto | 262.144 tokens nativos |
| Tipos de cuantizacion | MLX affine 6-bit (grupo 64) con OBS/GPTQ; embeddings y LM head en 8-bit affine (grupo 64); RMSNorms en BF16 |
| Idiomas soportados | 201 idiomas y dialectos según el modelo base; lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (model.safetensors), 1,530 GB, 6,48 bpw |

Datos adicionales del modelo base: dimensión oculta 2048, 24 capas, embedding de tokens de 248.320 (con padding), dimensión intermedia del FFN de 6144, Gated DeltaNet con 16 cabezas lineales para V y 16 para QK (dimensión de cabeza 128), Gated Attention con 8 cabezas Q y 2 KV (dimensión de cabeza 256, RoPE de 64), y LM head atado al embedding de tokens.

## Arquitectura y entrenamiento

El modelo base Qwen3.5-2B emplea una arquitectura híbrida que combina Gated DeltaNet (una forma de atención lineal recurrente con compuertas) con capas de Gated Attention clásica. El layout repite seis bloques, cada uno con tres sub-bloques de Gated DeltaNet más FFN seguidos de un sub-bloque de Gated Attention más FFN. Esta mezcla busca reducir el coste de la atención cuadrática en contextos largos manteniendo la calidad de recuperación de la atención completa. El modelo se entrenó con MTP (multi-token prediction) en varios pasos, lo que permite decodificación especulativa con el propio modelo como draft.

Según la model card del modelo base, Qwen3.5 se entrenó con fusión temprana de tokens multimodales (visión y lenguaje), con paridad respecto a Qwen3 en texto y superando a Qwen3-VL en razonamiento, código, agentes y comprensión visual. El entrenamiento incluyó RL escalado en entornos de agentes con distribuciones de tareas progresivamente más complejas, y la infraestructura de entrenamiento reporta cerca del 100 % de eficiencia multimodal respecto a entrenamiento solo de texto. No se detallan el número exacto de tokens de preentrenamiento ni la composición del dataset en la información disponible.

La cuantización de esta ficha se realizó con OBS/GPTQ sobre el commit fijado `15852e8c1636` del modelo base, con un mapa de precisión mixto: proyecciones de atención y GDN en 6-bit affine (grupo 64), proyecciones MLP (gate/up/down_proj) en 6-bit affine (grupo 64), embeddings y LM head atados en 8-bit affine (grupo 64) y RMSNorms en BF16.

## Capacidades

- Generación de texto y conversación multi-turno en inglés y en el resto de idiomas cubiertos por el modelo base (hasta 201 idiomas y dialectos según la model card de Qwen).
- Razonamiento, código, matemáticas y comprensión visual heredados del modelo base Qwen3.5-2B (que incluye codificador de visión en su arquitectura original).
- Soporte de tool calling y function calling según las capacidades del modelo base Qwen3.5.
- Soporte de agentes y razonamiento multi-paso, respaldado por el entrenamiento con RL en entornos de agentes del modelo base.
- Modo de razonamiento con etiquetas think, siempre que el modelo base lo soporte; la model card de esta cuantización no lo detalla.
- Decodificación especulativa mediante MTP (multi-token prediction) entrenado en varios pasos en el modelo base.
- Capacidades multilingües amplias (201 idiomas y dialectos en el modelo base).

## Casos de uso

- Prototipado local en Apple Silicon: ejecutar el modelo con `mlx_lm.generate` en un Mac con chip de la serie M para probar prompts, evaluar calidad y validar flujos antes de pasar a producción, con solo 1,530 GB de pesos.
- Asistentes conversacionales con contexto largo: aprovechar la ventana nativa de 262.144 tokens para mantener conversaciones extensas o procesar documentos largos (contratos, informes, código) sin truncar, algo inusual en un modelo de 2B.
- Generación y revisión de código en local: usar el modelo como asistente de programación en el editor o en scripts de línea de comandos, con tool calling para ejecutar acciones y con la ventana de contexto amplia para incluir varios ficheros.
- Ajuste fino específico de tarea: partir de esta cuantización o del modelo base para fine-tuning en dominios concretos (soporte, extracción de información, clasificación) en entornos con recursos limitados, tal como recomienda la model card del modelo base.
- Procesamiento de documentos multilingües: resumir, traducir o extraer datos de documentos en cualquiera de los 201 idiomas y dialectos soportados por el modelo base, con contexto de 256K para documentos completos.
- Agentes de automatización con herramientas: construir agentes que encadenen llamadas a funciones (APIs, búsqueda, cálculo) aprovechando el soporte de tool calling y el entrenamiento en entornos de agentes del modelo base.
- Evaluación de cuantizaciones: usar esta ficha como referencia para comparar calidad (KL, acuerdo top-1) frente a las variantes 8-bit, 4-bit y 3-bit del mismo modelo en tareas reales de generación.

## Benchmarks y rendimiento

La model card de esta cuantización reporta métricas de fidelidad frente al modelo base Qwen/Qwen3.5-2B en BF16 (step=1024), no benchmarks de tarea estándar como MMLU o HumanEval.

| Cuantizacion | Tamano (GB) | WikiText-2 KL | WikiText-2 top-1 (%) | Chat KL | Chat top-1 (%) | Held-out KL | Held-out top-1 (%) | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 2,000 | 0,000400 | 98,77 | 0,000457 | 98,88 | 0,000563 | 98,22 | 5/7 |
| Xylolabs MLX 6-bit | 1,530 | 0,003406 | 95,65 | 0,003778 | 96,65 | 0,004244 | 95,57 | 6/7 |
| Xylolabs MLX 4-bit | 1,079 | 0,044418 | 87,91 | 0,044917 | 88,22 | 0,056776 | 86,12 | 6/7 |
| Xylolabs MLX 3-bit | 0,824 | 0,202989 | 75,69 | 0,234034 | 75,14 | 0,286883 | 69,39 | 6/7 |

La model card indica que la comparación completa, incluyendo rivales de la comunidad y líneas base RTN, está en BENCHMARKS.md del repositorio. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB de pesos en disco (1,530 GB de pesos + ficheros de configuración); en memoria unificada de Apple Silicon se necesita espacio adicional para la caché KV y buffers de activación, que crecen con la longitud de contexto (no se reporta cifra exacta).
- GPU recomendadas: Apple Silicon (serie M) es el objetivo de esta cuantización, ya que usa la librería MLX; el modelo base en BF16 es compatible con Hugging Face Transformers, vLLM, SGLang y KTransformers según la model card upstream.
- Cabe en GPU de consumo: sí, en cualquier Mac con chip de la serie M por el tamaño de 1,530 GB; para el modelo base en BF16 se requieren alrededor de 4 GB de memoria, asequibles en GPUs de consumo con 8 GB o más (estimación basada en el tamaño de parámetros, no reportada por el autor).
- Opciones de despliegue: mlx-lm (comando `mlx_lm.generate`) para Apple Silicon; el modelo base admite vLLM, SGLang, KTransformers y Hugging Face Transformers, aunque esta cuantización MLX concreta no es directamente compatible con esos motores.
- Latencia y throughput estimados: no disponible; la model card no reporta cifras de rendimiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-2B-MLX-6bit | 2B | 262.144 | MLX 6-bit (1,530 GB) | Apache 2.0 | Hugging Face, 284 descargas |
| Xylolabs/Qwen3.5-2B-MLX-8bit | 2B | 262.144 | MLX 8-bit (2,000 GB) | Apache 2.0 | Hugging Face |
| Xylolabs/Qwen3.5-2B-MLX-4bit | 2B | 262.144 | MLX 4-bit (1,079 GB) | Apache 2.0 | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | 262.144 | BF16 safetensors | Apache 2.0 | Hugging Face |

La comparativa se limita a las variantes del mismo modelo y al modelo base, que son las alternativas documentadas en la información disponible. No se dispone de datos de modelos comparables de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- La cuantización introduce pérdida de calidad medible: la 6-bit tiene una KL de 0,003406 en WikiText-2 frente a 0,000400 de la 8-bit, es decir, aproximadamente 8,5 veces más divergencia respecto al BF16, con un 95,65 % de acuerdo top-1.
- El modelo base está orientado a prototipado, ajuste fino específico de tarea e investigación, no a despliegues de producción de alta exigencia, según la propia model card de Qwen.
- Riesgo de alucinación inherente a los modelos de 2B parámetros; la cuantización añade un error adicional que puede agravarse en contextos largos o tareas de razonamiento complejo.
- La cuantización 6-bit usa un mapa de precisión mixto (6-bit en proyecciones, 8-bit en embeddings y LM head, BF16 en RMSNorms); no es una cuantización uniforme y puede comportarse de forma distinta según la capa.
- Restricción de plataforma: esta ficha está en formato MLX y solo es ejecutable en Apple Silicon con mlx-lm; no es directamente utilizable en GPUs NVIDIA ni en vLLM, SGLang o KTransformers.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B, también Apache 2.0 según la información disponible.
- Idiomas: la model card del modelo base declara 201 idiomas y dialectos, pero no se detalla la lista ni el rendimiento por idioma en esta cuantización; el rendimiento en idiomas minoritarios no está verificado.
- El contexto de 262.144 tokens es nativo del modelo base, pero la memoria necesaria para la caché KV a longitudes máximas puede superar ampliamente el tamaño de los pesos en hardware de consumo.
- No se reportan benchmarks de tarea (MMLU, HumanEval, GSM8K) para esta cuantización, por lo que la evaluación de calidad se limita a métricas de fidelidad frente al BF16.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Variante MLX 8-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-8bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-4bit
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/Qwen3.5-2B-MLX-3bit
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y gráficas de precisión: referenciados en la model card del repositorio, sin URL directa disponible en la información proporcionada.
