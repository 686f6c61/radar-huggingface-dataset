# Xylolabs/Mistral-Multimodal-Embed-1B-MLX-6bit

## Resumen

Mistral-Multimodal-Embed-1B-MLX-6bit es una conversión cuantizada a 6 bits, en formato MLX, del modelo de embeddings multimodales Mistral-Multimodal-Embed-1B (cuyo nombre en clave es Clipstral), desarrollado por Mistral AI y convertido por Xylolabs. El modelo base es un codificador dual (dual encoder) de 1.240 millones de parámetros que proyecta texto multilingüe, imágenes y vídeos a un único espacio compartido de 1.024 dimensiones, de modo que texto y contenido visual relacionados quedan próximos entre sí.

Su relevancia reside en que permite usar un mismo espacio vectorial para recuperación texto-imagen y texto-vídeo (y la inversa), clasificación zero-shot de imágenes y vídeos, y curación de conjuntos de datos como deduplicación o detección de pares mal emparejados. La conversión de Xylolabs reduce el peso del repositorio a 1,6 GB y está pensada para su uso con la librería mlx-vlm sobre Apple Silicon.

Esta ficha describe, por una parte, la conversión cuantizada de Xylolabs (detalles de cuantización, métricas de fidelidad y rápido despliegue) y, por otra, las características del modelo base original de Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual (dual encoder) con torre de texto transformer, torre de visión y codificador espacio-temporal de vídeo de 4 capas |
| Parametros totales | 1,24B (el repositorio cuantizado tiene 1,6 GB de tamaño) |
| Parametros activos | No es MoE, no aplica |
| Longitud de contexto | Sin límite fijo de contexto en la torre de texto (tokenizador multilingüe de 131k entradas); 16 fotogramas por clip en vídeo |
| Tipos de cuantizacion | 6 bits afín con grupo de 64 en MLX; existente también versión de 8 bits de Xylolabs |
| Idiomas soportados | Multilingüe (sin lista detallada disponible) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (librería mlx) |

## Arquitectura y entrenamiento

El modelo base es un codificador dual que alinea tres modalidades en un espacio común de 1.024 dimensiones. La torre de visión es un transformer de visión que procesa cada imagen a su resolución y relación de aspecto nativas, con precisión estable entre 224 y 1036 px. Para vídeo, un codificador espacio-temporal ligero de 4 capas atiende conjuntamente a los tokens de parche de todos los fotogramas (16 por clip en entrenamiento y evaluación). La torre de texto emplea un tokenizador multilingüe de 131k entradas y no impone un límite fijo de contexto.

En la conversión de Xylolabs, la embedding de tokens de texto y las 14 capas transformer de texto se cuantizan a 6 bits (grupo 64), mientras que la torre de visión, el codificador temporal de vídeo, las normalizaciones y las cabezas de proyección permanecen en BF16. No se dispone de detalles sobre el dataset de entrenamiento (número de tokens, composición, uso de RLHF/DPO) ni sobre innovaciones adicionales no recogidas en la información proporcionada.

## Capacidades

- Generación de embeddings multimodales compartidos para texto, imagen y vídeo.
- Recuperación texto-imagen, texto-vídeo, imagen-texto y vídeo-texto (video-text-retrieval y text-to-video-retrieval).
- Clasificación zero-shot de imágenes y vídeos mediante similitud en el espacio de embeddings.
- Búsqueda visual usando una imagen o vídeo como consulta.
- Procesamiento de texto multilingüe con tokenizador de 131k entradas.
- Manejo de resolución y relación de aspecto nativas en imagen (estabilidad entre 224 y 1036 px).
- Extracción de características (pipeline feature-extraction).
- No es un modelo generativo de texto: no dispone de decodificación autoregresiva ni, según la información disponible, de tool calling o modo de razonamiento.

## Casos de uso

- Búsqueda texto-imagen y texto-vídeo en producción: se indexan imágenes y clips de vídeo con el modelo y se consulta con descripciones en lenguaje natural; la naturaleza dual encoder y el espacio compartido de 1.024 dimensiones permiten escalar el índice con una única GPU NVIDIA H100 según los datos de Mistral.
- Clasificación zero-shot de contenidos visuales: se calculan embeddings de etiquetas textuales y de imágenes/vídeos y se asigna la clase de mayor similitud, evitando entrenamiento supervisado en dominios nuevos.
- Curación y deduplicación de datasets multimodales: se detectan pares imagen-texto mal emparejados o elementos casi duplicados comparando distancias coseno en el espacio común; es el uso explícito indicado por Mistral para el modelo base.
- Moderación y filtrado de catálogos de vídeo: un pipeline puede comparar cada clip con descripciones de contenido no permitido usando búsqueda texto-vídeo; el codificador temporal de 16 fotogramas cubre clips cortos representativos.
- Búsqueda visual en bancos de imágenes (reverse image search): usar una imagen o un fotograma como consulta y recuperar texto o medios relacionados en el índice común.
- Inferencia en Apple Silicon: la conversión MLX de 6 bits (1,56 GB de pesos) permite ejecutar extracción de embeddings en Mac sin GPU dedicada, usando mlx-vlm 0.8.2 o superior según la guía del autor.
- Evaluación de fidelidad de compresión en equipos de ML: la conversión viene acompañada de métricas frente a la referencia BF16, lo que facilita comparar el impacto de la cuantización en tareas propias de NanoBEIR.

## Benchmarks y rendimiento

Métricas de la conversión cuantizada de Xylolabs evaluadas sobre 57.001 filas de 13 conjuntos públicos NanoBEIR (recuperación) y 50 pares imagen-texto de COCO. La referencia Transformers en BF16 obtiene un nDCG@10 macro de 36,27 en NanoBEIR.

| Variante | Peso (GB) | NanoBEIR nDCG@10 | Coseno texto (media) | Coseno texto (mín.) | Coseno imagen (mín.) |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,75 | 36,56 | 0,99977 | 0,99578 | 0,99986 |
| Xylolabs MLX 6-bit | 1,56 | 36,76 | 0,99831 | 0,97930 | 0,99986 |

En cuanto al modelo base, Mistral AI indica que, entre modelos de hasta 4B de parámetros, Clipstral es el mejor recuperador de imagen y vídeo y el segundo en clasificación de imagen y vídeo, dentro de un protocolo zero-shot de 37 benchmarks (6 de recuperación de imagen, 18 de clasificación de imagen, 5 de recuperación de vídeo y 8 de clasificación de vídeo), evaluados a 224, 336, 672 y 1036 px. La tabla comparativa completa de esos resultados no está disponible en la información proporcionada, por lo que no se reproducen números concretos adicionales.

## Requisitos de hardware

- Peso del repositorio cuantizado: 1,6 GB totales; los pesos MLX de 6 bits ocupan 1,56 GB frente a 1,75 GB en la versión de 8 bits.
- Destinado a Apple Silicon mediante la librería MLX y el paquete mlx-vlm (>= 0.8.2 según la guía del autor); el modelo base se describe para indexación de grandes colecciones en una sola NVIDIA H100.
- No se dispone de requisitos de VRAM explícitos para la variante MLX; por el tamaño de pesos, el modelo cuantizado cabe en equipos de consumo con memoria unificada de Apple Silicon, pero no se especifican modelos concretos en la información disponible.
- Opciones de despliegue: mlx-vlm para la variante MLX; el modelo base dispone de código de inferencia propio empaquetado en el repositorio, además de un demo Gradio en el repositorio GitHub de Mistral.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en recuperación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B-MLX-6bit (esta ficha) | 1,24B | Texto sin límite fijo; vídeo 16 fotogramas | NanoBEIR nDCG@10 36,76 (cuantizado 6 bits) | Apache 2.0 | Hugging Face, MLX |
| Xylolabs MLX 8-bit (mismo modelo) | 1,24B | Igual | NanoBEIR nDCG@10 36,56 | Apache 2.0 | Hugging Face, MLX |
| mistralai/Mistral-Multimodal-Embed-1B (base BF16) | 1,24B | Igual | NanoBEIR nDCG@10 36,27 (referencia) | Apache 2.0 | Hugging Face |
| Qwen3-VL-Embedding-8B | 8B (referencia más grande citada por Mistral) | No disponible | No disponible en esta información | No disponible | No disponible |

Mistral AI compara Clipstral con 13 codificadores open-weight de hasta 4B de parámetros, además de Qwen3-VL-Embedding-8B como referencia mayor, en 37 benchmarks; sin embargo, la tabla completa no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo de embeddings y extracción de características: no genera texto ni mantiene conversaciones, por lo que no debe usarse como modelo de chat.
- La cuantización a 6 bits introduce pequeñas diferencias frente a BF16; el coseno mínimo en texto baja a 0,97930 en la evaluación del autor, aunque el nDCG@10 en NanoBEIR no empeora.
- No hay una lista detallada de idiomas soportados, solo la etiqueta multilingüe y el tokenizador de 131k entradas.
- El codificador de vídeo se entrenó y evaluó con 16 fotogramas por clip; no hay datos sobre el comportamiento con clips más largos.
- Las capacidades de recuperación y clasificación se han evaluado en un protocolo zero-shot; el rendimiento fuera de los dominios evaluados no está garantizado.
- Licencia Apache 2.0, igual que el modelo base de Mistral AI, con atribución de conversión a Xylolabs incluida en el fichero NOTICE; permite uso comercial con las obligaciones habituales de la licencia.
- La variante MLX depende de mlx-vlm y de hardware Apple; para despliegue en GPUs NVIDIA deberá usarse el modelo base o su conversión en otro formato no disponible en esta información.
- No se dispone de análisis de sesgos del modelo base en la información proporcionada.

## Enlaces

- Repositorio Hugging Face (conversión MLX 6 bits): https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-6bit
- Repositorio Hugging Face (versión MLX 8 bits): https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/mistral-multimodal-embed-1b-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper de Clipstral: https://www.alphaxiv.org/abs/2611.clipstral-mistral-multimodal-embed-1b
- Blog de Mistral AI: https://mistral.ai/news/mistral-multimodal-embed
- Repositorio GitHub de Mistral: https://github.com/mistralai/mistral-multimodal-embed
- Métricas detalladas de la conversión: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-6bit/blob/main/BENCHMARKS.md y https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-6bit/blob/main/accuracy-by-size.csv
