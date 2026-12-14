# Xylolabs/Mistral-Multimodal-Embed-1B-MLX-bf16

## Resumen

Mistral Multimodal Embed 1B (nombre en clave Clipstral) es un modelo de embeddings multimodal desarrollado por Mistral AI. Se trata de un codificador dual (*dual encoder*) de 1.240 millones de parámetros que proyecta imágenes, vídeos y texto multilingüe a un mismo espacio vectorial compartido de 1.024 dimensiones, de modo que texto y elementos visuales relacionados quedan próximos entre sí. Resuelve tareas de recuperación cruzada (texto a imagen, texto a vídeo, imagen a vídeo y viceversa), clasificación zero-shot y curación de conjuntos de datos.

El repositorio que nos ocupa, `Xylolabs/Mistral-Multimodal-Embed-1B-MLX-bf16`, no es el modelo original sino una conversión a formato MLX en precisión BF16, pensada para ejecutarse en hardware Apple Silicon. El autor de la conversión es Xylolabs, que mantiene la licencia Apache-2.0 del modelo base. El paquete es autocontenido: incluye pesos, tokenizador, procesador de imágenes y código de inferencia.

Su relevancia actual radica en que permite ejecutar localmente en un Mac un modelo de embeddings multimodal de calidad competitiva frente a codificadores de hasta 4B parámetros, con una ventana de texto sin límite fijo y resolución nativa de imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual (dual encoder): torre de visión (ViT) + torre de texto transformer, con encoder espacio-temporal ligero de 4 capas para vídeo |
| Parametros totales | 1.241.620.225 (1,24B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Sin límite fijo en la torre de texto (tokenizador multilingüe de 131k entradas) |
| Tipos de cuantizacion | BF16 (este repo); 8-bit disponible en repo hermano. La conversión 4-bit se descartó por pérdida de precisión (5,7% de filas de texto por debajo de 0,95 de coseno) |
| Idiomas soportados | Multilingüe (idiomas concretos no disponibles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), librería `mlx` |

## Arquitectura y entrenamiento

Clipstral es un codificador dual: una torre de visión basada en transformer procesa cada imagen a su resolución y relación de aspecto nativas, con precisión estable entre 224 y 1036 píxeles. Para vídeo, un encoder espacio-temporal ligero de 4 capas atiende conjuntamente los tokens de parche de todos los fotogramas del clip (16 fotogramas por clip en entrenamiento y evaluación). La torre de texto emplea un tokenizador multilingüe de 131.000 entradas y no impone un límite fijo de contexto. El espacio de embedding compartido tiene 1.024 dimensiones.

El modelo se entrena con un objetivo contrastivo (tag `mistral_contrastive`). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO, por lo que esos datos deben considerarse no disponibles. La conversión MLX conserva el comportamiento del modelo original: en la comparación frente a la referencia BF16 de Transformers se obtuvo un coseno mínimo de 0,99907 en texto (57.001 filas de 13 conjuntos NanoBEIR) y de 0,99986 en imagen (50 pares imagen-caption de COCO).

## Capacidades

- Generación de embeddings multimodales en un espacio compartido de 1.024 dimensiones para texto, imagen y vídeo.
- Recuperación texto-imagen y texto-vídeo, y en sentido inverso (imagen o vídeo como consulta).
- Recuperación imagen-vídeo y vídeo-imagen.
- Clasificación zero-shot de imágenes y de vídeos.
- Curación de datos: deduplicación y filtrado de pares mal emparejados.
- Procesamiento de texto multilingüe de longitud arbitraria (sin contexto fijo).
- Procesamiento de imágenes a resolución y relación de aspecto nativas (224-1036 px).
- Procesamiento de vídeo con encoder espacio-temporal sobre 16 fotogramas por clip.
- No es un modelo generativo: no produce texto ni realiza tool calling ni razonamiento multi-paso.

## Casos de uso

- Búsqueda semántica de imágenes en bibliotecas fotográficas: indexar cada imagen con su embedding y recuperar por consulta textual en lenguaje natural; la resolución nativa evita recortes que degraden la precisión.
- Búsqueda de vídeo por texto: indexar clips de 16 fotogramas con el encoder espacio-temporal y localizar escenas concretas mediante consultas descriptivas.
- Moderación y clasificación zero-shot de contenido visual: asignar categorías a imágenes o vídeos sin entrenamiento específico, usando prototipos textuales de cada clase.
- Deduplicación de datasets multimodales: calcular similitud coseno entre embeddings para eliminar imágenes o clips repetidos antes de entrenar otros modelos.
- Filtrado de pares imagen-texto mal alineados en pipelines de curación de datos, descartando los que caen por debajo de un umbral de similitud.
- Búsqueda visual inversa: usar una imagen o un fotograma como consulta para encontrar elementos similares en un catálogo.
- Sistemas de recomendación basados en contenido: representar ítems visuales y descripciones textuales en el mismo espacio para calcular afinidades.
- Procesamiento local en Mac: al ser una conversión MLX, permite indexar colecciones privadas en un Mac Studio sin enviar datos a la nube.

## Benchmarks y rendimiento

Resultados del modelo base (Clipstral) bajo protocolo zero-shot sobre 37 benchmarks (6 de recuperación de imagen, 18 de clasificación de imagen, 5 de recuperación de vídeo, 8 de clasificación de vídeo), evaluados a 224, 336, 672 y 1036 px y conservando la mejor puntuación por dataset. Recuperación medida como R@1 promediado en ambas direcciones; clasificación como top-1.

| Modelo | Parametros | Recuperacion imagen | Clasificacion imagen | Recuperacion video | Clasificacion video |
|---|---:|---:|---:|---:|---:|
| **Clipstral** | 1,24B | **80,2** | 79,2 | **64,0** | 57,0 |
| PE-Core-L | 0,67B | 67,9 | 78,8 | 55,4 | 52,5 |
| PE-Core-G | 2,42B | 71,0 | **81,6** | 60,9 | 55,1 |
| MetaCLIP 2-H | 1,86B | 74,0 | 76,2 | no disponible | no disponible |

Entre los modelos de hasta 4B parámetros, Clipstral es el mejor en recuperación de imagen y vídeo y el segundo en clasificación, por detrás de modelos 1,7-2 veces mayores. La comparación con Qwen3-VL-Embedding-8B se menciona en la model card pero su fila no está incluida en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada: el fichero BF16 ocupa 2,50 GB; la conversión 8-bit ocupa 1,77 GB.
- Hardware validado por el autor: Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB) y M5 Ultra (512 GB), todos con BF16 y sin límite fijo de contexto.
- No se documentan requisitos para GPU NVIDIA en esta conversión; el modelo original cita que colecciones grandes de imagen y vídeo pueden indexarse en una única NVIDIA H100.
- Despliegue: `mlx-vlm >= 0.8.2` con `trust_remote_code=False`; el paquete incluye todo el código de inferencia.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Recuperacion imagen | Recuperacion video | Licencia | Formato |
|---|---:|---:|---:|---|---|
| Clipstral (este, via MLX BF16) | 1,24B | 80,2 | 64,0 | Apache-2.0 | safetensors MLX |
| PE-Core-L | 0,67B | 67,9 | 55,4 | no disponible | no disponible |
| PE-Core-G | 2,42B | 71,0 | 60,9 | no disponible | no disponible |
| MetaCLIP 2-H | 1,86B | 74,0 | no disponible | no disponible | no disponible |

Clipstral ofrece la mejor recuperación con el menor número de parámetros del grupo salvo PE-Core-L, y su licencia Apache-2.0 facilita el uso comercial. La disponibilidad en MLX es específica de esta conversión; las alternativas se distribuyen en otros formatos.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no responde preguntas ni genera texto.
- La conversión 4-bit no está disponible por pérdida de precisión (5,7% de filas de texto por debajo de 0,95 de coseno frente a la referencia).
- El rendimiento en vídeo se ha evaluado con 16 fotogramas por clip; secuencias más largas o con movimiento rápido pueden degradar la calidad del embedding.
- Los idiomas concretos soportados no están documentados; aunque el tokenizador es multilingüe, no se detalla la cobertura real.
- No se han publicado datos sobre sesgos del modelo en la información disponible.
- Riesgo de alucinación no aplica en sentido generativo, pero sí de falsos positivos en recuperación y clasificación zero-shot.
- La licencia Apache-2.0 permite uso comercial; la implementación MLX es MIT, con copyright de Mistral AI sobre el modelo y de Neywa Labs y colaboradores de mlx-vlm sobre el código.
- Esta conversión está pensada para Apple Silicon; su uso en otras plataformas requiere el modelo original o la conversión 8-bit.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-bf16
- Conversión 8-bit: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Paper: https://arxiv.org/abs/2611.40240
- Blog de Mistral AI: https://mistral.ai/news/mistral-multimodal-embed
- GitHub del modelo: https://github.com/mistralai/mistral-multimodal-embed
- Implementación MLX: https://github.com/Neywa-Labs/mlx-vlm
