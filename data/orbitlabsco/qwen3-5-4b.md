# OrbitLabsCo/Qwen3.5-4B

## Resumen

Qwen3.5-4B es un modelo de lenguaje causal con codificador de visión desarrollado por el equipo Qwen (Alibaba). Esta ficha corresponde a la réplica publicada por OrbitLabsCo en Hugging Face bajo el identificador `OrbitLabsCo/Qwen3.5-4B`, un fine-tuning del modelo base `Qwen/Qwen3.5-4B-Base`. El modelo integra comprensión de imagen y texto en una única arquitectura, lo que lo sitúa en la categoría de modelos visión-lenguaje (VLM) de uso general.

La relevancia de esta variante radica en su arquitectura híbrida eficiente: combina capas de atención lineal (Gated DeltaNet) con capas de atención completa (Gated Attention) y una red feed-forward de tipo Mixture-of-Experts dispersa. Con 4.000 millones de parámetros y una ventana de contexto nativa de 262.144 tokens, extensible hasta 1.010.000, el modelo apunta a despliegues con requisitos de latencia y coste bajos sin renunciar a tareas de razonamiento, código y agentes.

El modelo soporta 201 idiomas y dialectos según la model card, y se distribuye con licencia Apache 2.0, lo que facilita su uso comercial. Esta réplica concreta no presenta descargas ni likes en el momento de la consulta y su repositorio aparece con un tamaño de 0,0 GB, lo que sugiere que los pesos podrían no estar disponibles o que el repositorio se encuentra en un estado inicial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal Language Model con codificador de visión; híbrida Gated DeltaNet + Gated Attention con FFN tipo MoE dispersa |
| Parámetros totales | 4B |
| Parámetros activos | no disponible (la model card no desglosa los activos de la capa MoE) |
| Longitud de contexto | 262.144 tokens nativo; extensible hasta 1.010.000 tokens |
| Tipos de cuantización | no disponible |
| Idiomas soportados | 201 idiomas y dialectos |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato Hugging Face Transformers) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura híbrida de 32 capas con un patrón de disposición `8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))`. Las capas de Gated DeltaNet utilizan atención lineal con 32 cabezas para V y 16 para QK, dimensión de cabeza 128. Las capas de Gated Attention usan 16 cabezas para Q y 4 para KV, con dimensión de cabeza 256 y RoPE de 64 dimensiones. La dimensión oculta es 2560, la dimensión intermedia del FFN es 9216 y el vocabulario (con padding) es de 248.320 tokens, atado a la salida del LM. Incorpora entrenamiento con multi-token prediction (MTP) en varios pasos.

El entrenamiento combina pre-entrenamiento y post-entrenamiento con fusión temprana de tokens multimodales, lo que permite paridad con la generación Qwen3 en tareas de razonamiento, código, agentes y comprensión visual. La model card menciona escalado de RL sobre entornos con millones de agentes y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto al entrenamiento solo de texto. No se detalla el número exacto de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Comprensión de imágenes y texto combinados (pipeline `image-text-to-text`).
- Generación y razonamiento sobre código.
- Razonamiento matemático y tareas STEM.
- Soporte multilingüe amplio (201 idiomas y dialectos).
- Capacidades de agente y orquestación de tareas complejas.
- Entrenamiento con multi-token prediction (MTP).
- Compatibilidad con tool calling / function calling: no confirmado explícitamente en la información disponible.
- Modo de razonamiento extendido (thinking): no confirmado explícitamente en la información disponible.

## Casos de uso

- **Atención al cliente multimodal**: el modelo puede procesar capturas de pantalla o imágenes enviadas por el usuario junto con texto, manteniendo conversaciones multi-turno gracias a su ventana de 262.144 tokens, adecuada para historiales largos.
- **Análisis de documentos e imágenes**: extracción de información de facturas, formularios o gráficos combinando el codificador de visión con razonamiento textual, útil en pipelines de digitalización.
- **Generación de código en producción**: integración en asistentes de IDE o pipelines de CI/CD para revisión de código y generación de parches, aprovechando su rendimiento en benchmarks de código.
- **Agentes autónomos de navegación y automatización**: el modelo puede formar parte de scaffolds de agentes que interpretan capturas de pantalla y ejecutan acciones, gracias a su entrenamiento con RL en entornos multiagente.
- **Razonamiento matemático y tutoría educativa**: resolución de problemas STEM paso a paso y explicación de resultados a partir de enunciados textuales o imágenes de ejercicios.
- **Despliegue multilingüe en mercados globales**: atención y generación en 201 idiomas y dialectos para productos con base de usuarios internacional, con un único modelo de 4B que reduce costes de infraestructura.
- **Procesamiento de contexto largo**: análisis de contratos, informes o bases de código extensas con la ventana extensible hasta 1.010.000 tokens.

## Benchmarks y rendimiento

Resultados publicados en la model card para la variante Qwen3.5-4B frente a modelos comparables:

| Benchmark | GPT-OSS-120B | GPT-OSS-20B | Qwen3-Next-80B-A3B-Thinking | Qwen3-30BA3B-Thinking-2507 | Qwen3.5-9B | Qwen3.5-4B |
|---|---|---|---|---|---|---|
| MMLU-Pro | 80,8 | 74,8 | 82,7 | 80,9 | 82,5 | 79,1 |
| MMLU-Redux | 91,0 | 87,8 | 92,5 | 91,4 | no disponible en el extracto | no disponible en el extracto |

La model card incluye una imagen con resultados adicionales (`qwen3.5_small_size_score.png`) y tablas de lenguaje y visión que no se han podido extraer completas en la información proporcionada. No se han publicado en la información disponible resultados de HumanEval ni GSM8K.

## Requisitos de hardware

- **VRAM estimada para inferencia**: con 4B parámetros, en FP16 se requieren aproximadamente 8 GB de VRAM; en cuantización de 8 bits, unos 4-5 GB; en 4 bits, unos 2,5-3 GB (estimación orientativa, no confirmada en la model card).
- **GPU recomendadas**: A100, H100 o L40S para despliegues de producción con contexto largo; RTX 4090 o RTX 3090 para inferencia en FP16.
- **Consumer GPU**: sí cabe en GPUs de consumo con 8 GB o más de VRAM en cuantizaciones de 4-8 bits; en FP16 requiere al menos 8-10 GB.
- **Opciones de despliegue**: Hugging Face Transformers, vLLM, SGLang y KTransformers, según la model card. No se mencionan llama.cpp ni Ollama.
- **Latencia y throughput**: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B | 4B | 262.144 (ext. 1.010.000) | 79,1 | Apache 2.0 | Hugging Face |
| Qwen3.5-9B | 9B | no disponible en el extracto | 82,5 | no disponible en el extracto | Hugging Face |
| Qwen3-30BA3B-Thinking-2507 | 30B (3B activos) | no disponible | 80,9 | no disponible | Hugging Face |
| GPT-OSS-20B | 20B | no disponible | 74,8 | no disponible | no disponible |

El modelo de 4B se sitúa por debajo del Qwen3.5-9B y del Qwen3-30BA3B en MMLU-Pro, pero supera al GPT-OSS-20B con una fracción de los parámetros. Su ventaja competitiva es la relación entre tamaño, contexto y capacidades multimodales.

## Limitaciones y advertencias

- **Repositorio vacío o incompleto**: el tamaño del repo es 0,0 GB y no hay descargas ni likes, lo que indica que los pesos podrían no estar subidos o que la réplica es un placeholder. Verificar antes de usar en producción.
- **Sesgos**: no documentados en la información disponible; cabe esperar sesgos heredados del corpus de pre-entrenamiento de Qwen.
- **Alucinación**: riesgo inherente a los modelos generativos; no se han publicado evaluaciones de fidelidad en la información disponible.
- **Idiomas**: aunque se declaran 201 idiomas, el rendimiento por idioma no está desglosado; los idiomas de baja资源 pueden tener calidad inferior.
- **Licencia**: Apache 2.0 permite uso comercial, pero conviene revisar la licencia del modelo base original en el enlace proporcionado.
- **Contexto largo**: la extensión hasta 1.010.000 tokens puede degradar la calidad y aumentar el coste computacional; no se han publicado evaluaciones específicas de recuperación en contexto largo.
- **Cuantización**: no se documentan formatos GGUF ni cuantizaciones oficiales; la disponibilidad de pesos cuantizados dependerá de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OrbitLabsCo/Qwen3.5-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Licencia: https://huggingface.co/Qwen/Qwen3.5-4B/blob/main/LICENSE
- Blog de Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Qwen Chat: https://chat.qwen.ai
