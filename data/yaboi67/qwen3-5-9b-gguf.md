# yaboi67/Qwen3.5-9B-GGUF

## Resumen
`yaboi67/Qwen3.5-9B-GGUF` es una versión cuantizada en formato GGUF del modelo Qwen3.5-9B de Qwen (Alibaba), publicada por el usuario de Hugging Face yaboi67. Emplea cuantizaciones generadas con Unsloth Dynamic 2.0 y conserva el pipeline multimodal `image-text-to-text` del modelo base, por lo que admite entradas de texto e imagen. La licencia declarada es Apache 2.0.

El modelo base Qwen3.5-9B es un modelo causal con codificador visual, de 9.000 millones de parámetros, que combina redes Gated DeltaNet (atención lineal) con atención con compuertas en una disposición híbrida de 32 capas. Su contexto nativo alcanza 262.144 tokens, ampliable hasta 1.010.000, y declara soporte de 201 idiomas.

Esta ficha es relevante para desarrolladores que quieran ejecutar localmente un modelo multimodal de 9B con contexto ultralargo mediante llama.cpp u Ollama, sin depender de infraestructura de servidor, pero con la advertencia de que el repositorio presenta 0 descargas y 0 likes, y un tamaño total de 147,8 GB debido a la acumulación de múltiples ficheros de cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Causal con codificador de visión; híbrida Gated DeltaNet + Gated Attention, FFN; MoE disperso según la model card del base |
| Parámetros totales | 8.953.803.264 (metadatos del Hub) |
| Parámetros activos | no disponible |
| Longitud de contexto | 262.144 nativos; ampliable hasta 1.010.000 tokens |
| Tipos de cuantización | GGUF con esquema Unsloth Dynamic 2.0 (variantes concretas no listadas en la información) |
| Idiomas soportados | 201 idiomas y dialectos según la model card del base; no detallados en el repo |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo); safetensors en el modelo base |

Datos arquitectónicos adicionales del modelo base: dimensión oculta 4096, 32 capas, embedding de tokens 248.320 (con relleno), disposición `8 × (3 × (Gated DeltaNet → FFN) → 1 × (Gated Attention → FFN))`, 32 cabezas de atención lineal para V y 16 para QK (dimensión 128), 16 cabezas de atención Q y 4 KV (dimensión 256, RoPE 64), FFN con dimensión intermedia 12.288. El modelo base está entrenado con MTP (multi-token prediction) en varias etapas.

## Arquitectura y entrenamiento
Qwen3.5-9B se presenta como un modelo multimodal con fusión temprana sobre tokens multimodales, que según la documentación del base alcanza paridad con Qwen3 en razonamiento, código, agentes y comprensión visual, y supera a los modelos Qwen3-VL en esos benchmarks. La arquitectura combina bloques de Gated DeltaNet, orientados a atención lineal de alto rendimiento, con bloques de Gated Attention clásica. La model card cita un MoE disperso en la descripción general de las mejoras de Qwen3.5, pero no desglosa una cifra específica de parámetros activos para esta variante de 9B.

El entrenamiento se divide en preentrenamiento y postentrenamiento. Se declara un escalado de refuerzo (RL) sobre entornos con millones de agentes y una infraestructura de entrenamiento multimodal con eficiencia cercana al 100 % respecto a texto puro. No se detallan en la información proporcionada el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO para esta variante. Este repositorio concreto no entrena nada: redistribuye cuantizaciones GGUF del modelo base.

## Capacidades
- Generación de texto y razonamiento conversacional en formato multimodal (`image-text-to-text`).
- Comprensión de imágenes: descripción, respuesta a preguntas visuales y extracción de información a partir de imágenes.
- Generación y razonamiento sobre código y tareas STEM, según los benchmarks citados por el autor.
- Contexto largo: 262.144 tokens nativos y extensión hasta 1,01 M tokens, útil para documentos extensos.
- Capacidad multilingüe amplia (201 idiomas y dialectos declarados en el base).
- Soporte de tool calling y flujos agénticos de varios pasos (atribuido a Qwen3.5 en la documentación del base).
- Compatibilidad con ecosistemas de inferencia locales (llama.cpp/Ollama vía GGUF) y servidores (vLLM, SGLang, KTransformers, transformers).

## Casos de uso
- Análisis de facturas y tickets escaneados: con el codificador de visión y 262.144 tokens de contexto, se pueden enviar lote de imágenes y texto de referencia en una sola petición y extraer campos estructurados.
- Atención al cliente multimodal en local: respuestas multi-turno con historial extenso y capacidad de adjuntar capturas o fotos del producto, ejecutado en servidor propio con llama.cpp o vLLM.
- Revisión de documentación técnica y código largos: el contexto nativo de 262 K tokens permite cargar repositorios o manuales completos para preguntas y explicaciones, sin troceado agresivo.
- Asistente de accesibilidad: descripción de escenas o documentos a partir de imágenes para generar texto alternativo y resúmenes, ejecutado en una estación de trabajo con GPU consumer.
- Agentes sobre herramientas: tareas de varios pasos (consulta de API, resumen, generación de plan) con tool calling en un entorno controlado, adecuado cuando no se quiere enviar datos a un API en la nube.
- Prototipado de aplicaciones de IA en portátiles: usar la cuantización Q4 y similares en llama.cpp u Ollama para pruebas de concepto sin GPU dedicada.
- Educación y divulgación con imágenes: preguntas sobre diagramas o gráficos en un entorno local, aprovechando el multilingüismo de 201 idiomas del base.

## Benchmarks y rendimiento
La model card del autor incluye una tabla de resultados de la versión base Qwen3.5-9B comparada con GPT-OSS-120B, GPT-OSS-20B, Qwen3-Next-80B-A3B-Thinking y Qwen3-30BA3B-Thinking-2507 en categorías como Knowledge & STEM (MMLU-Pro). El texto recuperado está truncado a partir de la primera fila, por lo que no se pueden consignar valores numéricos verificables.

No se han publicado resultados de benchmarks completos y legibles en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia en GGUF, según el tamaño de fichero (no se listan cuantizaciones concretas): orientativamente 5-6 GB en Q4_K_M, 7-9 GB en Q5-Q6, 12-18 GB en Q8, 18 GB o más en F16/BF16 (cálculo aproximado a partir de 8,95 B parámetros, no confirmado por el repo).
- GPU recomendadas: para cuantizaciones bajas, RTX 3060 12 GB, RTX 4070/4080; para Q8 o contexto muy largo, RTX 4090 (24 GB), A6000, A100 40/80 GB o H100.
- Cabe en GPU consumer: sí, en la mayoría de cuantizaciones de 4-6 bits; el contexto completo de 262.144 tokens requerirá mucha más memoria de caché KV y probablemente descartar tarjetas consumer.
- Opciones de despliegue: llama.cpp, Ollama, texto con ktransformers o servidores vLLM/SGLang para el base en safetensors; la model card de este repo apunta a Unsloth para ajuste local.
- Latencia y throughput: no disponibles.
- Advertencia: el repo total suma 147,8 GB; descargar solo los ficheros GGUF correspondientes a la cuantización deseada, no el snapshot completo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen3.5-9B-GGUF (yaboi67) | 8,95 B | 262.144 / 1,01 M | Apache 2.0 | GGUF en Hub, 0 descargas |
| Qwen3.5-9B base | 9 B | 262.144 / 1,01 M | Apache 2.0 | safetensors en Qwen/… |
| Qwen3.5-4B | 4 B (aprox.) | no disponible en el extracto | Apache 2.0 | Hub Qwen |
| Qwen3-Next-80B-A3B-Thinking | 80 B (A3B) | no disponible | Apache 2.0 (base) | Hub |
| GPT-OSS-20B / 120B | 20 B / 120 B | no disponible | no disponible en la información | Hub |

El extracto de benchmarks del base no es legible, por lo que no se puede hacer una comparativa de rendimiento numérica fiable.

## Limitaciones y advertencias
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validación por parte de la comunidad ni de ficheros verificados; usar como origen experimental.
- Tamaño de 147,8 GB: el repo acumula muchas cuantizaciones y el snapshot completo puede agotar disco; descargar ficheros individuales.
- No se enumeran cuantizaciones concretas ni métricas de pérdida de precision por cuantización en la información disponible.
- Idiomas no listados en la ficha del repo; la cifra de 201 procede de la model card del base.
- No hay benchmarks numéricos verificables en el texto disponible; no extrapolar rendimiento a partir de tablas truncadas.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen3.5-9B por si hay cláusulas adicionales.
- Riesgo de alucinación inherente a modelos de 9B; en tareas de visión y extracción de datos estructurados se recomienda validación por esquema.
- Contexto extendido a 1,01 M tokens: no se documenta si la extensión requiere técnicas específicas de RoPE o entrenamiento adicional, ni la degradación asociada.
- Las afinaciones o cuantizaciones de terceros (como esta) no están auditadas por Qwen; para producción se recomienda evaluar contra el base.

## Enlaces
- Hugging Face del repo: https://huggingface.co/yaboi67/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Blog Qwen3.5: https://qwen.ai/blog?id=qwen3.5
- Guía Unsloth para Qwen3.5: https://unsloth.ai/docs/models/qwen3.5
- Ajuste fino con Unsloth: https://unsloth.ai/docs/models/qwen3.5/fine-tune
- Unsloth Dynamic 2.0 GGUF: https://unsloth.ai/docs/basics/unsloth-dynamic-v2.0-gguf
- Repo Unsloth: https://github.com/unslothai/unsloth/
- Discord Unsloth: https://discord.gg/unsloth
- Qwen Chat: https://chat.qwen.ai
