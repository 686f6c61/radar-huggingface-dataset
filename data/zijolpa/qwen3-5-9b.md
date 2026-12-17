# Zijolpa/qwen3.5-9b

## Resumen

Qwen3.5-9B es un modelo multimodal de tipo imagen-texto-a-texto desarrollado por el equipo Qwen (Alibaba). Esta ficha corresponde a la réplica publicada por el usuario Zijolpa en Hugging Face (`Zijolpa/qwen3.5-9b`), que reproduce los pesos y la configuración del modelo post-entrenado oficial `Qwen/Qwen3.5-9B` sobre la base `Qwen/Qwen3.5-9B-Base`. El modelo combina un codificador de visión con un modelo de lenguaje causal de 9.000 millones de parámetros y una arquitectura híbrida que alterna capas de atención lineal (Gated DeltaNet) con capas de atención completa (Gated Attention).

La propuesta de Qwen3.5 es unificar visión y lenguaje mediante entrenamiento con fusión temprana de tokens multimodales, de modo que el modelo iguala o supera a la generación Qwen3 en razonamiento, código y agentes, y mejora a los Qwen3-VL en comprensión visual. Su contexto nativo es de 262.144 tokens, extensible hasta 1.010.000, y declara soporte para 201 idiomas y dialectos. La licencia Apache 2.0 y la compatibilidad con Transformers, vLLM, SGLang y KTransformers lo hacen relevante para despliegues de producción que necesitan multimodalidad con un coste de inferencia contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida: Gated DeltaNet (atención lineal) + Gated Attention, con codificador de visión |
| Parametros totales | 9.653.104.368 (~9B) |
| Parametros activos | no disponible (la model card no describe un MoE en la variante 9B) |
| Longitud de contexto | 262.144 tokens nativos; extensible hasta 1.010.000 |
| Tipos de cuantizacion | no disponible en la información proporcionada |
| Idiomas soportados | 201 idiomas y dialectos (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo es un LM causal con codificador de visión. La disposición de capas descrita en la model card es `8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))`, es decir, 32 capas en total con una proporción de tres capas de atención lineal por cada capa de atención completa. La dimensión oculta es 4096, la dimensión intermedia del FFN es 12288, el vocabulario es de 248.320 tokens (con padding) y la salida LM también es de 248.320. Las cabezas de Gated DeltaNet son 32 para V y 16 para QK con dimensión 128; las de Gated Attention son 16 para Q y 4 para KV con dimensión 256 y RoPE de dimensión 64. Incluye MTP (multi-token prediction) entrenado con múltiples pasos.

El entrenamiento cubre pre-entrenamiento y post-entrenamiento, con fusión temprana de tokens multimodales y escalado de aprendizaje por refuerzo en entornos de millones de agentes. La model card menciona una eficiencia de entrenamiento multimodal cercana al 100 % respecto al entrenamiento solo de texto y marcos de RL asíncronos para orquestación de agentes. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se usaron RLHF o DPO de forma explícita.

## Capacidades

- Generación de texto y razonamiento en dominios de conocimiento y STEM.
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`).
- Generación de código y tareas de programación.
- Razonamiento matemático y resolución de problemas.
- Soporte multilingüe declarado para 201 idiomas y dialectos.
- Capacidades de agentes y razonamiento multi-paso, reforzadas mediante RL en entornos multiagente.
- Compatibilidad con marcos de despliegue de alto rendimiento (vLLM, SGLang, KTransformers).
- Contexto largo de hasta 262.144 tokens nativos, extensible a más de un millón.
- No se especifica en la información disponible si existe modo de pensamiento (etiquetas think) ni soporte de audio o tool calling explícito.

## Casos de uso

- Atención al cliente multimodal: el modelo puede gestionar conversaciones multi-turno con imágenes adjuntas (capturas, facturas, fotos de producto) gracias a su ventana de 262.144 tokens, lo que permite mantener historiales largos sin truncar.
- Análisis documental con OCR implícito: extracción de información de documentos escaneados y formularios combinando el codificador de visión con el LM para responder preguntas sobre el contenido.
- Generación de código asistida: integración en editores y pipelines de CI/CD para revisión de código, generación de pruebas y explicación de errores, aprovechando su rendimiento en benchmarks de código y su compatibilidad con vLLM y SGLang.
- Agentes autónomos multi-paso: uso como cerebro de agentes que planifican y ejecutan tareas con observaciones visuales y textuales, respaldado por el entrenamiento en RL con entornos multiagente.
- Asistentes de accesibilidad: descripción de imágenes, lectura de pantallas y resumen de contenido visual para usuarios con discapacidad visual.
- Moderación y clasificación de contenido multimodal: análisis de publicaciones con imagen y texto para detectar contenido inapropiado en plataformas sociales.
- Razonamiento científico y educativo: resolución de problemas de matemáticas y ciencias con apoyo de diagramas o figuras, gracias a su rendimiento en MMLU-Pro y MMLU-Redux.
- Despliegue multilingüe global: servicios de traducción y asistencia en 201 idiomas y dialectos con un único modelo.

## Benchmarks y rendimiento

La model card incluye resultados parciales de benchmarks de lenguaje. La tabla se reproduce con los valores disponibles:

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80.8 | 74.8 | 82.7 | 80.9 | 82.5 | 79.1 |
| MMLU-Redux | 91.0 | 87.8 | 92.5 | 91.4 | no disponible | no disponible |

El resto de la tabla de benchmarks (código, matemáticas, agentes, visión) no está incluido en la información proporcionada y no se han publicado resultados adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 9.653 millones de parámetros, en FP16/BF16 se necesitan aproximadamente 19,3 GB solo para pesos, más KV cache y activaciones; en cuantización de 8 bits, unos 10 GB; en 4 bits, unos 5-6 GB (estimaciones basadas en el tamaño del repo de 19,3 GB).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para FP16 con contexto largo; RTX 4090 (24 GB) es suficiente para FP16 en contextos moderados y para cuantizaciones de 8 y 4 bits.
- Cabe en GPU de consumo: sí, en RTX 4090, RTX 3090 y GPUs con 16-24 GB usando cuantización de 8 o 4 bits; en GPUs de 8-12 GB solo con cuantizaciones agresivas y contextos reducidos.
- Opciones de despliegue: Hugging Face Transformers, vLLM, SGLang, KTransformers (según la model card).
- Latencia y throughput estimados: no disponible en la información proporcionada. La arquitectura híbrida con atención lineal reduce el coste del KV cache en contextos largos, pero no se aportan cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B | ~9B | 262.144 (ext. 1.010.000) | 82.5 | Apache 2.0 | Hugging Face |
| Qwen3.5-4B | ~4B | no disponible | 79.1 | Apache 2.0 | Hugging Face |
| GPT-OSS-20B | ~20B | no disponible | 74.8 | no disponible | no disponible |
| GPT-OSS-120B | ~120B | no disponible | 80.8 | no disponible | no disponible |
| Qwen3-30BA3B-Thinking-2507 | 30B (MoE) | no disponible | 80.9 | no disponible | Hugging Face |
| Qwen3-Next-80B-A3B-Thinking | 80B (MoE) | no disponible | 82.7 | no disponible | Hugging Face |

Según la model card, Qwen3.5-9B supera en MMLU-Pro a GPT-OSS-120B (82,5 frente a 80,8) y a Qwen3-30BA3B-Thinking-2507 (80,9) con un número de parámetros muy inferior, y se queda a 0,2 puntos de Qwen3-Next-80B-A3B-Thinking.

## Limitaciones y advertencias

- La réplica `Zijolpa/qwen3.5-9b` tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria ni de integridad verificada de los pesos.
- La model card no detalla los sesgos conocidos del modelo ni la composición del dataset de entrenamiento.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado tasas de alucinación en la información disponible.
- El soporte de 201 idiomas es una declaración del autor; no se aportan métricas por idioma.
- Aunque la licencia es Apache 2.0, la model card enlaza a la licencia del repositorio oficial `Qwen/Qwen3.5-9B`; conviene verificar los términos exactos antes de uso comercial.
- El contexto extensible a 1.010.000 tokens no está respaldado por benchmarks de recuperación en la información proporcionada.
- No se especifican requisitos de cuantización ni formatos GGUF, lo que limita el despliegue en herramientas como llama.cpp u Ollama sin conversión previa.
- Al tratarse de un modelo multimodal, el rendimiento en visión depende de la resolución de entrada y no se documentan límites de imagen.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Zijolpa/qwen3.5-9b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Modelo oficial: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
