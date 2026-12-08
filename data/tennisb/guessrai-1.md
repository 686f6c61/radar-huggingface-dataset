# tennisb/guessrAI-1

## Resumen

guessrAI-1 es un modelo de código abierto para geolocalización de imágenes: dado un fotograma, predice sus coordenadas (latitud, longitud). Lo desarrolla el usuario independiente tennisb (TennisBowling) y se distribuye con licencia Apache 2.0, pesos completos y el índice de recuperación de 14,82 millones de localizaciones. El modelo combina tres codificadores visuales congelados (DINOv3-ViT-L/16, SigLIP2-SO400M y StreetCLIP) con un conjunto de proyección geográfica y un módulo de flow matching sobre la esfera S², más un sistema de recuperación y reordenación.

El interés principal reside en que, según el autor, supera a modelos cerrados como PIGEOTTO en todos los benchmarks fotográficos estándar (OSV-5M, IM2GPS3K y YFCC4K) y queda cerca de Pinpoint en OSV-5M, todo ello entrenado en una única GPU RTX 2080 Ti de 22 GB. La relevancia actual está en la publicación completa de pesos e índice, algo poco habitual en geolocalización, lo que permite reproducibilidad y despliegue local.

El modelo tiene unos 371 millones de parámetros entrenados (~1,41 mil millones en total contando los codificadores congelados). No se especifica la longitud de contexto ni los idiomas soportados, ya que la tarea es de extracción de características visuales y predicción de coordenadas, no de generación de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ensemble de codificadores visuales congelados + proyección geográfica + flow matching esférico + recuperación FAISS y reordenación GBDT/SetTransformer |
| Parametros totales | ~1,41 mil millones (incluye codificadores congelados) |
| Parametros activos | ~371 millones entrenados (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible |
| Tamano del repo | 1,5 GB |
| Pipeline | image-feature-extraction |

## Arquitectura y entrenamiento

La arquitectura es un sistema híbrido de visión y recuperación geográfica. Tres codificadores visuales congelados (DINOv3-ViT-L/16, SigLIP2-SO400M y StreetCLIP) extraen características de la imagen. Un ensemble de proyección geográfica de tres codificadores de 66 millones de parámetros cada uno mapea esas características a un espacio de embedding geográfico compartido. Dos módulos de flow matching de 82 millones de parámetros cada uno generan hipótesis continuas de (lat, lon) directamente sobre la esfera S² mediante flujo riemanniano. Finalmente, un sistema de recuperación multicanal sobre un índice FAISS compacto de 14,82 millones de localizaciones se combina con las hipótesis del flow matching y se reordena mediante un ensemble GBDT + SetTransformer de 2,2 millones de parámetros.

El autor indica que el entrenamiento se realizó en una sola GPU RTX 2080 Ti de 22 GB, aunque no detalla el número de tokens, la composición exacta del dataset ni si hubo RLHF o DPO (no aplicable a esta tarea). Los benchmarks están filtrados contra fugas: se eliminan solapamientos exactos de ID de Flickr en IM2GPS3K/YFCC4K y se aplica un búfer espacial de 1 km en OSV-5M `04.zip`. Existe un modo autónomo sin galería (solo Spherical Flow) que obtiene 3756 GS en OSV-5M, 3628 en IM2GPS3K y 3175 en YFCC4K.

## Capacidades

- Predicción de coordenadas geográficas (latitud, longitud) a partir de una imagen.
- Extracción de características visuales para geolocalización (pipeline image-feature-extraction).
- Recuperación sobre un índice de 14,82 millones de localizaciones (modo full).
- Modo autónomo sin índice de galería (modo standalone, ~600 MB de pesos, 8-12 GB de GPU).
- Soporte de cinco recortes (five_crop) para mejorar la precisión.
- Reordenación de hipótesis mediante ensemble GBDT + SetTransformer.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües de texto.

## Casos de uso

- Geolocalización de fotografías de archivo: el modelo predice coordenadas a partir de una imagen y permite etiquetar automáticamente grandes colecciones fotográficas sin metadatos GPS.
- Verificación de ubicación en redes sociales: dado un fotograma publicado, el sistema estima la localización para tareas de moderación o análisis periodístico.
- Investigación en visión por computador: el índice FAISS y los pesos completos permiten reproducir experimentos y comparar con otros métodos de geolocalización.
- Sistemas de alerta y respuesta ante catástrofes: la geolocalización automática de imágenes ciudadanas ayuda a situar eventos sobre el terreno.
- Catalogación de patrimonio y turismo: identificación de la ubicación de fotografías históricas o de colecciones sin georreferenciar.
- Análisis de imágenes de vehículos y flotas: estimación de la posición aproximada a partir de fotogramas de cámara, útil cuando no hay GPS disponible.
- Despliegue en entornos con recursos limitados: el modo standalone (~600 MB, 8-12 GB de GPU) permite ejecutar el modelo en estaciones de trabajo con GPUs de consumo.

## Benchmarks y rendimiento

El autor publica resultados en tres benchmarks estándar de geolocalización, con filtrado de fugas. No se dispone de la tabla numérica completa en el texto proporcionado, solo de los valores del modo autónomo (Spherical Flow) y la afirmación de superioridad frente a PIGEOTTO y cercanía a Pinpoint en OSV-5M.

| Benchmark | Modo autónomo (GS) | Modo completo | Comparativa |
|---|---|---|---|
| OSV-5M | 3756 | no disponible en el texto | Cerca de Pinpoint; supera a PIGEOTTO |
| IM2GPS3K | 3628 | no disponible en el texto | Supera a PIGEOTTO |
| YFCC4K | 3175 | no disponible en el texto | Supera a PIGEOTTO |

No se han publicado en la información disponible los valores numéricos del modo completo ni los de los modelos comparados.

## Requisitos de hardware

- Modo standalone: ~600 MB de pesos, requiere GPU de 8-12 GB de VRAM según el autor.
- Modo completo: incluye el índice FAISS de 14,82 millones de localizaciones y los pesos completos (repo de 1,5 GB); requiere más memoria que el modo standalone (no se especifica la VRAM exacta).
- GPU recomendadas: el autor entrenó en una RTX 2080 Ti de 22 GB; para inferencia se indica que el modo standalone cabe en GPUs de consumo de 8-12 GB (por ejemplo, RTX 3060, RTX 4060 Ti, RTX 4070).
- Despliegue: paquete Python `guessrai` instalable desde GitHub, con CLI (`guessrai predict`) y API Python (`GuessRAI.from_pretrained`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|
| guessrAI-1 | ~371M entrenados (~1,41B total) | no disponible | Apache 2.0 | Pesos e índice públicos | Supera a PIGEOTTO; cerca de Pinpoint en OSV-5M |
| PIGEOTTO | no disponible | no disponible | no disponible | Modelo cerrado | Inferior a guessrAI-1 según el autor |
| Pinpoint | no disponible | no disponible | no disponible | Modelo cerrado | Ligeramente superior en OSV-5M según el autor |

No se dispone de datos detallados de parámetros, contexto ni licencia de los modelos comparados en la información proporcionada.

## Limitaciones y advertencias

- Modelo de un solo autor con 0 descargas y 1 like en Hugging Face; madurez y soporte limitados.
- Los benchmarks están filtrados por el propio autor; no hay validación independiente publicada.
- No se especifican sesgos conocidos, pero al entrenarse con datasets fotográficos (OSV-5M, IM2GPS3K, YFCC4K) puede heredar sesgos geográficos y de representación.
- Riesgo de alucinación geográfica: el modelo siempre devuelve coordenadas, incluso para imágenes no localizables.
- No se detallan limitaciones de idioma ni de contexto (no aplicables a la tarea visual, pero no documentadas).
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El modo completo depende de un índice FAISS de 14,82 millones de localizaciones; su actualización y mantenimiento no están garantizados.
- No se especifican requisitos exactos de VRAM para el modo completo ni latencias en producción.

## Enlaces

- Hugging Face: https://huggingface.co/tennisb/guessrAI-1
- Repositorio GitHub (instalación): https://github.com/TennisBowling/guessrAI-1
- Índice FAISS y pesos: incluidos en el repositorio de Hugging Face
