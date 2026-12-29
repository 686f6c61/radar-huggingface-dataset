# seanlab007/gemma-4-E4B-it

## Resumen
Gemma 4 E4B it es la variante instruction-tuned del modelo E4B de la familia Gemma 4, desarrollada por Google DeepMind y publicada con pesos abiertos bajo licencia Apache 2.0. El identificador `seanlab007/gemma-4-E4B-it` corresponde a una réplica o espejo del modelo base `google/gemma-4-E4B`, alojado en el Hub de Hugging Face con 0 descargas y 1 like en el momento de la consulta.

El modelo es multimodal de tipo any-to-any: procesa texto, imagen y audio, y genera texto. Según la model card, emplea una arquitectura híbrida de atención con ventanas deslizantes locales (512 tokens) intercaladas con atención global, contexto de 128K tokens y soporte nativo de más de 140 idiomas. Su relevancia radica en que combina razonamiento configurable (modo think), function calling y capacidades agénticas en un tamaño diseñado para ejecución en portátiles y dispositivos móviles.

El E4B se caracteriza por incorporar Per-Layer Embeddings (PLE): el peso completo almacenado es de aproximadamente 8.000 millones de parámetros (los metadatos del Hub indican 7.996.156.490), pero el número efectivo de parámetros es de unos 4,5B, lo que reduce el coste computacional en inferencia.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only multimodal con atención híbrida (sliding window local + atención global) y Per-Layer Embeddings (PLE) |
| Parametros totales | ~8B (7.996.156.490 según metadatos del Hub); ~4,5B efectivos |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Más de 140 idiomas (según la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 16,0 GB) |

## Arquitectura y entrenamiento
El modelo sigue una arquitectura transformer decoder-only con 42 capas y un mecanismo de atención híbrido: intercala ventanas deslizantes locales de 512 tokens con capas de atención global, garantizando que la última capa sea siempre global. Las capas globales emplean Keys y Values unificados junto con Proportional RoPE (p-RoPE) para optimizar el consumo de memoria en contextos largos. El vocabulario es de 262K tokens.

El procesamiento multimodal se apoya en un codificador de visión de aproximadamente 150M de parámetros y un codificador de audio de aproximadamente 300M de parámetros. La model card no detalla el volumen de tokens de entrenamiento, la composición del dataset ni si se aplicaron etapas de RLHF o DPO. Tampoco se especifica información sobre innovaciones adicionales como decodificación especulativa. Los datos de entrenamiento concretos no están disponibles en la información proporcionada.

## Capacidades
- Generación de texto y razonamiento con modos think configurable (la model card menciona etiquetas think).
- Procesamiento de entrada de texto, imagen (con soporte de relación de aspecto y resolución variable), vídeo y audio.
- Generación de código y mejoras declaradas en benchmarks de programación.
- Soporte nativo de function calling / tool calling.
- Capacidades agénticas y razonamiento multi-paso orientadas a agentes autónomos.
- Soporte nativo del rol `system` para conversaciones estructuradas.
- Multilingüe en más de 140 idiomas.
- Salida únicamente en texto (el modelo genera texto, no otras modalidades).

## Casos de uso
- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto de 128K tokens, manteniendo el hilo de conversaciones extensas y el rol `system` para controlar el comportamiento.
- Análisis de documentos multimedia: extracción de información de imágenes y audio junto con texto, útil en tareas de accesibilidad o procesamiento de archivos mixtos.
- Agentes autónomos con tool calling: integración en flujos donde el modelo invoca APIs y herramientas externas en varios pasos para resolver tareas complejas.
- Asistente de código en local: generación y revisión de código en portátiles, aprovechando el tamaño efectivo reducido (~4,5B) y el soporte de function calling para integrarse en pipelines de desarrollo.
- Transcripción y comprensión de audio en dispositivos: el codificador de audio (~300M) permite aplicaciones de notas de voz, resúmenes de reuniones o asistencia por voz en entornos locales.
- Razonamiento con modo think en tareas analíticas: activando el modo de razonamiento configurable para problemas matemáticos, lógicos o de planificación antes de emitir la respuesta final.
- Despliegue en dispositivos móviles y edge: la arquitectura PLE y el tamaño reducido lo hacen adecuado para entornos con memoria y cómputo limitados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no se proporcionan cifras concretas en la información; con 4,5B parámetros efectivos y pesos en safetensors de 16 GB, la huella en FP16 rondaría los 16 GB y en cuantización de 4 bits podría reducirse sustancialmente, aunque estos valores no están confirmados por la model card.
- GPU recomendadas: no disponibles en la información suministrada. Dado que la model card indica que los modelos pequeños se diseñan para portátiles y móviles, es esperable que funcione en GPUs de consumo, pero no se especifican modelos concretos.
- Cabida en GPU de consumo: no confirmado explícitamente; el diseño "optimized for on-device" de la model card sugiere que sí en configuraciones cuantizadas.
- Opciones de despliegue: la librería indicada es `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma 4 E4B it (este) | ~8B totales / ~4,5B efectivos | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face |
| Gemma 4 E2B | 2,3B efectivos (5,1B con embeddings) | 128K | Texto, imagen, audio | Apache 2.0 | Hugging Face |
| Gemma 4 12B Unified | 11,95B | 256K | Texto, imagen, audio | Apache 2.0 | Hugging Face |
| Gemma 4 26B A4B MoE | 25,2B totales / 3,8B activos | 256K | Texto, imagen | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias
- La información proporcionada no detalla sesgos conocidos; conviene evaluar sesgos de idioma, género y dominio antes de uso en producción.
- Riesgo de alucinación: no evaluado en la información disponible; como en todo LLM, el modelo puede generar contenido incorrecto.
- La salida es únicamente de texto, pese a aceptar entradas multimodales.
- El identificador `seanlab007/gemma-4-E4B-it` es una réplica no oficial; la licencia Apache 2.0 declarada debe verificarse frente a la licencia real de Google DeepMind del modelo base.
- El repositorio tiene 0 descargas y 1 like, por lo que no existe evidencia comunitaria de uso o validación.
- Limitaciones de idioma: la model card declara más de 140 idiomas, pero no se aportan métricas por idioma.
- No hay benchmarks publicados para respaldar afirmaciones de rendimiento.
- Restricciones de licencia comercial: Apache 2.0 permite uso comercial, pero la model card enlaza a la licencia específica de Gemma 4, que debe revisarse.

## Enlaces
- Hugging Face: https://huggingface.co/seanlab007/gemma-4-E4B-it
- Colección Gemma 4: https://huggingface.co/collections/google/gemma-4
- GitHub: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentación: https://ai.google.dev/gemma/docs/core
- Technical Report: https://arxiv.org/abs/2607.02770
- Licencia: https://ai.google.dev/gemma/docs/gemma_4_license
- Página de autores: https://deepmind.google/models/gemma/
