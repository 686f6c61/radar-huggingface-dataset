# Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit

## Resumen

Mistral-Multimodal-Embed-1B-MLX-8bit es una cuantizacion en 8 bits del modelo Mistral Multimodal Embed (nombre en clave Clipstral), un codificador dual de 1,24B parametros desarrollado por Mistral AI que proyecta imagenes, videos y texto multilingue a un mismo espacio de embeddings de 1.024 dimensiones. Esta version concreta la publica Xylolabs en formato MLX, pensada para ejecutarse en hardware de Apple Silicon mediante la libreria `mlx-vlm`.

El modelo base resuelve tareas de recuperacion cruzada (texto-imagen, texto-video y viceversa), clasificacion zero-shot y curacion de datasets (deduplicacion, filtrado de pares mal emparejados). Su relevancia actual radica en que ofrece capacidades multimodales competitivas con un tamano reducido, lo que permite indexar colecciones grandes de imagenes y videos en una sola GPU NVIDIA H100.

Esta variante cuantizada reduce el peso a 1,75 GB (frente a los pesos BF16 originales) cuantizando a 8 bits con grupos de 64 los embeddings de tokens de texto y las 14 capas de transformer de texto, mientras que la torre de vision, el codificador temporal de video, las normalizaciones y las cabezas de proyeccion se mantienen en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual (dual encoder) contrastivo con torre de texto transformer y torre de vision ViT; codificador espacio-temporal adicional de 4 capas para video |
| Parametros totales | 1,24B (modelo base); el recuento de parametros del repo cuantizado no esta verificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Sin limite fijo de contexto en la torre de texto (tokenizador multilingue de 131k entradas) |
| Tipos de cuantizacion | 8-bit affine con grupo de 64 (MLX); existe tambien una variante de 6 bits del mismo autor |
| Idiomas soportados | Multilingue (tokenizador de 131k entradas); lista concreta de idiomas no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), repositorio de 1,8 GB |

## Arquitectura y entrenamiento

El modelo es un codificador dual de tipo contrastivo: una torre de texto y una torre de vision (vision transformer) procesan cada modalidad por separado y proyectan sus salidas a un espacio compartido de 1.024 dimensiones, de modo que texto y contenido visual relacionados quedan proximos. La torre de vision trabaja a resolucion y relacion de aspecto nativas de cada imagen, con precision estable entre 224 y 1036 px. Para video se anade un codificador espacio-temporal ligero de 4 capas que atiende conjuntamente a los tokens de parche de todos los fotogramas (16 fotogramas por clip en entrenamiento y evaluacion).

El entrenamiento es contrastivo (la etiqueta del repo es `mistral_contrastive`). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de tecnicas de alineacion adicionales como RLHF o DPO. En esta version cuantizada, la cuantizacion afecta al embedding de tokens de texto y a las 14 capas de transformer de texto; el resto de componentes permanece en BF16. La evaluacion del autor reporta que la cuantizacion a 8 bits mantiene la calidad del modelo BF16 de referencia (nDCG@10 macro de 36,56 frente a 36,27 en NanoBEIR) con una similitud coseno media de 0,99977 en texto y minima de 0,99986 en imagen.

## Capacidades

- Generacion de embeddings multimodales en un espacio compartido de 1.024 dimensiones para texto, imagen y video.
- Recuperacion texto-imagen y texto-video, y en sentido inverso (imagen o video como consulta).
- Recuperacion visual usando una imagen o un video como consulta.
- Clasificacion zero-shot de imagenes y videos.
- Curacion de datasets: deduplicacion y filtrado de pares texto-visual mal emparejados.
- Procesamiento de texto multilingue con tokenizador de 131k entradas y sin limite fijo de contexto.
- Procesamiento de imagenes a resolucion y relacion de aspecto nativas (estable de 224 a 1036 px).
- Procesamiento de video con clips de 16 fotogramas mediante codificador espacio-temporal.
- No es un modelo generativo: no produce texto ni imagenes, solo representaciones vectoriales (pipeline `feature-extraction`).
- No se documenta soporte de tool calling ni de agentes.

## Casos de uso

- Busqueda semantica de imagenes en un catalogo: indexar las imagenes de un e-commerce con la torre de vision y consultar en lenguaje natural; el espacio compartido de 1.024 dimensiones permite recuperar por significado y no solo por palabras clave.
- Busqueda de video por descripcion: indexar clips de 16 fotogramas con el codificador espacio-temporal y recuperar fragmentos por consultas textuales, util en archivos audiovisuales o plataformas de contenido.
- Clasificacion zero-shot de imagenes: definir etiquetas en texto y asignar categorias a imagenes sin entrenamiento especifico, adecuado para moderacion de contenido o etiquetado rapido de catalogos.
- Deduplicacion y curacion de datasets: calcular embeddings de pares texto-imagen y detectar duplicados o pares mal emparejados antes de entrenar otros modelos, aprovechando la similitud coseno del espacio compartido.
- Recuperacion visual inversa: usar una imagen o un video como consulta para encontrar texto o contenido visual similar, por ejemplo para localizar productos parecidos a partir de una foto.
- Despliegue local en Apple Silicon: al estar en formato MLX 8-bit con 1,75 GB de pesos, permite ejecutar inferencia de embeddings en portatiles y equipos Mac sin GPU dedicada, integrandose en pipelines de `mlx-vlm`.
- Indexacion a gran escala en servidor: el modelo base de 1,24B parametros permite indexar colecciones grandes de imagenes y videos en una sola NVIDIA H100 segun el autor.

## Benchmarks y rendimiento

Resultados del modelo base Clipstral (BF16) frente a otros codificadores open-weight, bajo protocolo zero-shot en 37 benchmarks (6 de recuperacion de imagen, 18 de clasificacion de imagen, 5 de recuperacion de video, 8 de clasificacion de video), con R@1 promediado en ambas direcciones para recuperacion y top-1 para clasificacion:

| Modelo | Parametros | Recuperacion imagen | Clasificacion imagen | Recuperacion video | Clasificacion video |
|---|---:|---:|---:|---:|---:|
| Clipstral | 1,24B | 80,2 | 79,2 | 64,0 | 57,0 |
| PE-Core-L | 0,67B | 67,9 | 78,8 | 55,4 | 52,5 |
| PE-Core-G | 2,42B | 71,0 | no disponible | no disponible | no disponible |

Resultados de la cuantizacion MLX 8-bit frente a BF16 de referencia y a la variante de 6 bits, evaluados en 57.001 filas de 13 conjuntos NanoBEIR y 50 pares imagen-caption de COCO:

| Cuantizacion | Pesos (GB) | NanoBEIR nDCG@10 | Coseno texto (media) | Coseno texto (min) | Coseno imagen (min) |
|---|---:|---:|---:|---:|---:|
| MLX 8-bit (este repo) | 1,75 | 36,56 | 0,99977 | 0,99578 | 0,99986 |
| MLX 6-bit | 1,56 | 36,76 | 0,99831 | 0,97930 | 0,99986 |
| Transformers BF16 (referencia) | no disponible | 36,27 | no disponible | no disponible | no disponible |

## Requisitos de hardware

- Peso del repositorio: 1,8 GB; pesos cuantizados de 1,75 GB.
- Inferencia orientada a Apple Silicon mediante MLX y `mlx-vlm>=0.8.2`; no requiere GPU NVIDIA para esta variante.
- VRAM/unified memory estimada para inferencia: no disponible de forma explicita; el peso en disco de 1,75 GB sirve como cota inferior orientativa, sin contar activaciones.
- GPU recomendadas: hardware Apple Silicon para la variante MLX; para el modelo base, el autor indica que colecciones grandes de imagen y video pueden indexarse en una sola NVIDIA H100.
- Encaje en GPU consumer: no se documenta; para la variante MLX el requisito es un Mac con Apple Silicon.
- Opciones de despliegue: `mlx-vlm` (libreria oficial del repo), con el codigo de inferencia personalizado incluido en el paquete; el modelo base es compatible con Transformers.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Recuperacion imagen | Clasificacion imagen | Recuperacion video | Clasificacion video | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---:|---|---|
| Clipstral (Mistral Multimodal Embed 1B) | 1,24B | 80,2 | 79,2 | 64,0 | 57,0 | Apache 2.0 | Hugging Face |
| PE-Core-L | 0,67B | 67,9 | 78,8 | 55,4 | 52,5 | no disponible | Hugging Face |
| PE-Core-G | 2,42B | 71,0 | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Qwen3-VL-Embedding-8B | 8B | referencia mayor, cifras no disponibles | no disponible | no disponible | no disponible | no disponible | no disponible |

Segun el autor, entre los modelos de hasta 4B parametros Clipstral es el mejor recuperador de imagen y video y queda segundo en clasificacion, por detras de modelos entre 1,7 y 2 veces mas grandes.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no responde preguntas ni genera texto; cualquier uso debe ser de recuperacion, clasificacion o curacion.
- La cuantizacion de 8 bits introduce pequenas divergencias frente a BF16 (coseno minimo de 0,99578 en texto), aceptables para recuperacion pero a considerar si se exige maxima precision.
- Los resultados de cuantizacion se evaluaron en NanoBEIR y COCO; podrian variar en dominios fuera de esos conjuntos.
- El codigo de inferencia es personalizado (`custom_code`) e incluido en el repo; conviene revisarlo antes de usarlo en produccion.
- El recuento de parametros del repo cuantizado no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Lista concreta de idiomas soportados no disponible, aunque el tokenizador es multilingue de 131k entradas.
- No se documentan sesgos especificos ni tasas de alucinacion (no aplica en sentido estricto al ser un modelo de embeddings).
- Licencia Apache 2.0: uso comercial permitido con atribucion; se recomienda revisar el archivo NOTICE de atribucion de la conversion.
- El modelo esta ligado al ecosistema MLX; para servidores con GPU NVIDIA debe usarse el modelo base en Transformers, no esta variante.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-6bit
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/mistral-multimodal-embed-1b-mlx-8bit/
- Libreria mlx-vlm (Neywa-Labs): https://github.com/Neywa-Labs/mlx-vlm
- Paper: https://www.alphaxiv.org/abs/2611.clipstral-mistral-multimodal-embed-1b
- Blog de Mistral AI: https://mistral.ai/news/mistral-multimodal-embed
- GitHub de Mistral: https://github.com/mistralai/mistral-multimodal-embed
