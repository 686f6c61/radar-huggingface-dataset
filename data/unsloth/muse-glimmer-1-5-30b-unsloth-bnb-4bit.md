# unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit

## Resumen

Muse Glimmer 1.5 30B es un modelo de lenguaje multimodal de tipo causal, desarrollado por Meta Superintelligence Labs y publicado en diciembre de 2026 bajo licencia Apache 2.0. Se trata de un transformer denso de aproximadamente 29,6 mil millones de parámetros que incorpora un codificador de percepción dedicado (ViT-G/14 de unos 1,8B de parámetros) para aceptar entradas de texto, imagen y vídeo, generando únicamente texto como salida. Su contexto supera el millón de tokens, lo que lo orienta a flujos agénticos y de programación de larga duración.

La ficha que nos ocupa no es el modelo original, sino la conversión a 4 bits realizada por Unsloth mediante bitsandbytes (`Muse-Glimmer-1.5-30B-unsloth-bnb-4bit`), con un tamaño de repositorio de 22,2 GB. El modelo original destaca por su enfoque en despliegue local: incorpora dos esquemas de cuantización entrenados mediante destilación con conciencia de cuantización (QAD), un borrador de decodificación especulativa DFlash-2 de unos 2,8B de parámetros y un motor de inferencia propio (`muse-inference`) compatible con tool calling y múltiples sesiones.

Es relevante ahora porque combina contexto de 1M+ tokens, capacidades multimodales nativas y un diseño explícitamente optimizado para hardware de consumo, algo poco habitual en modelos de esta escala. Además, la licencia Apache 2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal denso con codificador de percepción (ViT-G/14) |
| Parametros totales | ~29,6B (incluye codificador de visión de ~1,8B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1M+ tokens |
| Tipos de cuantizacion | BF16 (original); NVFP4 e INT4 (INT4w/INT8a) mediante QAD; 4-bit bitsandbytes en esta conversión de Unsloth |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (transformers); esta conversión usa bitsandbytes 4-bit |

Datos adicionales de arquitectura: dimensión oculta 6656, 52 capas, patrón de atención [Local, Local, Local, Global] repetido, ventana deslizante de 2048, atención con compuerta (gated attention), 32 cabezas Q y 2 KV (GQA 16:1), dimensión de cabeza 128, FFN SwiGLU con dimensión intermedia 19.968, RoPE con θ = 500.000 solo en capas locales, vocabulario de 202.048 tokens (200.000 BPE + 2.048 especiales), máximo de 4.096 tokens visuales por imagen y fecha de corte de conocimiento 2026-02-28.

## Arquitectura y entrenamiento

El modelo es un transformer causal denso con un patrón de atención híbrido que alterna tres capas locales con ventana deslizante de 2048 tokens y una capa global, lo que reduce el coste computacional en contextos largos. La codificación posicional RoPE se aplica únicamente en las capas locales, con una base θ de 500.000. La atención usa GQA con ratio 16:1 (32 cabezas de consulta y 2 de clave/valor), lo que reduce drásticamente la memoria de la caché KV. El codificador de percepción es un ViT-G/14 de 50 capas y anchura 1536, con parches de 14 píxeles, que aporta hasta 4.096 tokens visuales por imagen.

Los datos de entrenamiento provienen de contenido multimodal de fuentes públicas, datos de terceros e información de productos y servicios de Meta, curados por proveedores externos y personal de Meta. La model card no detalla el número de tokens ni si hubo fases de RLHF o DPO. La innovación técnica principal es la destilación con conciencia de cuantización (QAD) aplicada a dos esquemas (NVFP4 e INT4), junto con borradores DFlash-2 de decodificación especulativa y codificadores de percepción con cuantización post-entrenamiento mixta. Según la model card, NVFP4 presenta una pérdida media de precisión del 1,3% frente al 2,0% de INT4.

## Capacidades

- Generación de texto y razonamiento de múltiples pasos con trazas de razonamiento más concisas que la versión 1.0.
- Programación y tareas de código complejas, con secuencias de llamadas a herramientas más cortas.
- Comprensión multimodal nativa: entrada de texto, imagen y vídeo; salida solo de texto.
- Soporte de tool calling y function calling, con gestión de múltiples sesiones en el motor `muse-inference`.
- Flujos agénticos de larga duración gracias al contexto de 1M+ tokens.
- Decodificación especulativa mediante el borrador DFlash-2 (~2,8B, 5 capas, QAT W4A16).
- Capacidades multilingües: no detalladas en la información disponible.

## Casos de uso

- Asistente de programación en local: el modelo puede mantener conversaciones sobre repositorios completos gracias a su ventana de 1M+ tokens y su soporte de tool calling, integrándose en editores o pipelines de CI/CD para revisión de código y generación de parches.
- Agentes autónomos de múltiples pasos: con trazas de razonamiento concisas y secuencias de llamadas a herramientas reducidas, es adecuado para orquestar tareas encadenadas (consulta de APIs, ejecución de comandos, verificación de resultados) con menor coste computacional.
- Análisis de documentación técnica con imágenes: al aceptar imagen y texto, puede procesar diagramas de arquitectura, capturas de pantalla de errores o documentación escaneada junto con el código asociado.
- Procesamiento de vídeo para extracción de información: la entrada de vídeo permite resumir tutoriales, detectar pasos en grabaciones de pantalla o extraer texto de vídeos técnicos.
- Atención al cliente multimodal: gestión de conversaciones multi-turno con contexto largo y capacidad de interpretar imágenes enviadas por el usuario (capturas, recibos, productos) sin cambiar de modelo.
- Despliegue en estación de trabajo con GPU de consumo: la variante 4-bit de Unsloth y los esquemas INT4/NVFP4 permiten ejecutar el modelo en hardware local, útil para prototipado y entornos con requisitos de privacidad.
- Generación aumentada por recuperación (RAG) sobre corpus extensos: el contexto de 1M+ tokens permite incluir muchos documentos recuperados en una sola pasada sin truncar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio 4-bit de Unsloth ocupa 22,2 GB, por lo que se necesita al menos esa cantidad de memoria para cargar los pesos, más la caché KV y los buffers de activación. La model card indica que NVFP4 e INT4 tienen un consumo de memoria similar.
- GPU recomendadas: NVIDIA Blackwell para NVFP4 nativo; hardware con operaciones INT8 nativas (Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, GPU AMD/Intel y CPU) para el esquema INT4. Los runtimes sin aceleración nativa pueden servir ambos formatos en W4A16 con activaciones BF16/FP16.
- GPU de consumo: el diseño está orientado a despliegue local, pero no se especifican modelos concretos de GPU de consumo compatibles.
- Opciones de despliegue: motor `muse-inference` (PyTorch, ExecuTorch, Helion), servidor HTTP local con soporte de tool calling y multi-sesión; esta conversión de Unsloth usa transformers con bitsandbytes. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. La model card afirma aceleración mediante decodificación especulativa (DFlash-2) en hardware de consumo compatible, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse Glimmer 1.5 30B | ~29,6B denso | 1M+ | Texto, imagen, vídeo → texto | Apache 2.0 | Hugging Face, `muse-inference` |
| Qwen3.6-35B-A3B | 35B (MoE, 3B activos) | No disponible | Imagen-texto → texto | No disponible | Hugging Face (GGUF, FP8) |
| Qwen4-35B-A3B | 35B (MoE) | No disponible | No disponible | No disponible | Hugging Face (GGUF, FP8) |

La comparación con alternativas de la misma categoría es limitada porque la información disponible solo menciona los modelos de Qwen de la cuenta de Unsloth, sin datos de contexto, licencia ni benchmarks. Muse Glimmer 1.5 se diferencia por su contexto de 1M+ tokens, su licencia Apache 2.0 explícita y su soporte nativo de vídeo; los modelos Qwen citados son MoE con 3B de parámetros activos, lo que implica un perfil de cómputo distinto.

## Limitaciones y advertencias

- Sesgos conocidos: no se detallan en la información disponible; al entrenarse con datos de productos y servicios de Meta y de terceros, es esperable que herede sesgos de esas fuentes.
- Riesgo de alucinación: no se cuantifica; como todo modelo generativo, puede producir contenido incorrecto, especialmente en tareas de código o agentes con muchas llamadas encadenadas.
- Limitaciones de contexto o idioma: aunque el contexto es de 1M+ tokens, no se especifica la degradación de calidad en longitudes extremas ni el listado de idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: la model card advierte de que el soporte nativo de Muse Glimmer 1.5 aún no está en los motores upstream y remite a una guía temporal de inicio. Esta conversión de Unsloth es de 4 bits con bitsandbytes, por lo que la calidad puede diferir de los esquemas QAD oficiales (NVFP4 con 1,3% de pérdida e INT4 con 2,0%). El recuento de parámetros del repositorio no está verificado y no debe usarse para inferir tamaño de pesos ni VRAM.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-unsloth-bnb-4bit
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de inicio: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Motor muse-inference: https://github.com/meta-models/muse-inference
- Paper del codificador de percepción: https://arxiv.org/abs/2504.13181
- Paper sobre cuantización de caché KV: https://arxiv.org/abs/2609.19969
- Blog sobre DFlash-2: https://inco.ai/blog/dflash2/
- Blog de NVIDIA sobre QAD: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Unsloth: https://unsloth.ai/
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Documentación de Unsloth Desktop: https://unsloth.ai/docs/desktop
- Modelos de Unsloth en Hugging Face: https://huggingface.co/unsloth/models
