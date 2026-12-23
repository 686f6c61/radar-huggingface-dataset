# Xylolabs/Mistral-Multimodal-Embed-1B-MLX-6bit

## Resumen

Mistral-Multimodal-Embed-1B-MLX-6bit es una version cuantizada a 6 bits del modelo de embeddings multimodales mistralai/Mistral-Multimodal-Embed-1B (nombre en clave Clipstral), publicada por Xylolabs para su uso con la libreria MLX de Apple. Se trata de un dual encoder de 1.240 millones de parametros que proyecta imagenes, videos y texto multilingue a un espacio vectorial compartido de 1.024 dimensiones, lo que permite busqueda texto-imagen, texto-video, busqueda inversa, clasificacion zero-shot y deduplicacion de datasets.

La cuantizacion afecta al embedding de tokens de texto y a las 14 capas transformer de texto (6 bits, grupo 64), mientras que la torre de vision, el encoder espacio-temporal de video, las normalizaciones y las cabezas de proyeccion se mantienen en BF16. El resultado es un paquete de 1,56 GB de pesos (frente a 1,75 GB en la variante de 8 bits) que conserva la calidad de recuperacion del modelo original: 36,76 de nDCG@10 macro en NanoBEIR frente a 36,27 del BF16 de referencia.

Es relevante porque permite ejecutar un encoder multimodal de calidad competitiva en hardware Apple Silicon sin renunciar a capacidades de video y multilingues, algo poco habitual en el ecosistema MLX, y con licencia Apache 2.0 que facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual encoder con torre de vision ViT (resolucion nativa), encoder espacio-temporal de video de 4 capas y torre de texto transformer de 14 capas |
| Parametros totales | 1,24B (1.240 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Sin limite fijo en la torre de texto segun la model card; tokenizer multilingue de 131k entradas |
| Tipos de cuantizacion | 6 bits afin (grupo 64) en embedding de tokens y capas de texto; vision, video, normas y proyecciones en BF16. Existe variante de 8 bits |
| Idiomas soportados | Multilingue (tokenizer de 131k entradas); lista concreta no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors para MLX (mlx-vlm), tamano del repo 1,6 GB |

## Arquitectura y entrenamiento

El modelo es un dual encoder contrastivo que mapea texto, imagenes y videos a un espacio compartido de 1.024 dimensiones. La torre de vision es un transformer de vision que procesa cada imagen a su resolucion y relacion de aspecto nativas, con estabilidad de precision entre 224 y 1036 px. Para video, un encoder espacio-temporal ligero de 4 capas atiende conjuntamente a los tokens de todos los fotogramas del clip (16 fotogramas en entrenamiento y evaluacion). La torre de texto usa un tokenizer multilingue de 131.000 entradas y no impone un limite fijo de contexto.

Los detalles concretos de datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. La model card menciona un articulo tecnico (paper) y un blog de Mistral que probablemente los documentan, pero no se han incluido en los datos disponibles. La cuantizacion de Xylolabs se aplico sobre el checkpoint original (hash 4d0e936674cf) mediante cuantizacion afin de grupo 64 en MLX, manteniendo en BF16 las partes sensibles a precision (vision, video y proyecciones).

## Capacidades

- Generacion de embeddings multimodales en un espacio compartido de 1.024 dimensiones para texto, imagen y video.
- Recuperacion texto-imagen y texto-video, y recuperacion inversa (imagen o video como consulta).
- Clasificacion zero-shot de imagenes y videos.
- Procesamiento de video con clips de 16 fotogramas mediante atencion espacio-temporal conjunta.
- Soporte multilingue en la torre de texto gracias al tokenizer de 131k entradas.
- Procesamiento de imagenes a resolucion y relacion de aspecto nativas (estable entre 224 y 1036 px).
- Extraccion de caracteristicas (pipeline feature-extraction) para tareas de similitud y deduplicacion.
- No es un modelo generativo: no produce texto ni respuestas conversacionales, solo representaciones vectoriales.
- No se documenta soporte de tool calling ni de agentes, al no ser un modelo de lenguaje generativo.

## Casos de uso

- Busqueda visual en catalogos de producto: indexar imagenes de un catalogo y recuperarlas mediante consultas en lenguaje natural multilingue, usando la similitud coseno en el espacio de 1.024 dimensiones. Adecuado por su precision de recuperacion (80,2 R@1 medio en imagen) y su soporte multilingue.
- Busqueda en archivos de video: indexar clips de 16 fotogramas y permitir consultas texto-video o video-video para localizar escenas concretas en bibliotecas de contenido. El encoder espacio-temporal de 4 capas hace viable indexar colecciones grandes en una sola H100.
- Clasificacion zero-shot de imagenes y videos: asignar etiquetas definidas por texto a contenidos visuales sin entrenamiento adicional, util en moderacion de contenido o etiquetado automatico de activos multimedia.
- Deduplicacion y curacion de datasets: detectar pares imagen-texto o video-texto mal emparejados y duplicados near-duplicate comparando embeddings, tal como se describe en la model card para curacion de datasets.
- Sistemas de recomendacion multimodal: representar usuarios, items y consultas en el mismo espacio vectorial para recuperar contenido visual relevante a partir de descripciones textuales o de ejemplos visuales.
- Prototipado en Apple Silicon: ejecutar un encoder multimodal de 1,24B en un Mac con MLX (1,56 GB de pesos) para demos locales de busqueda visual sin depender de GPU NVIDIA, usando mlx-vlm.
- Filtrado de contenido en pipelines de datos: puntuar la coherencia entre texto y video en grandes colecciones antes de entrenar otros modelos, aprovechando la estabilidad a distintas resoluciones.

## Benchmarks y rendimiento

La model card incluye resultados de la cuantizacion de Xylolabs frente a la referencia BF16 en Transformers, y resultados comparativos del modelo base (Clipstral) frente a otros encoders.

Evaluacion de la cuantizacion (57.001 filas en 13 conjuntos NanoBEIR y 50 pares COCO):

| Cuantizacion | Pesos (GB) | NanoBEIR nDCG@10 | Text cos (media) | Text cos (min) | Image cos (min) |
|---|---:|---:|---:|---:|---:|
| Referencia Transformers BF16 | no disponible | 36,27 | no disponible | no disponible | no disponible |
| Xylolabs MLX 8-bit | 1,75 | 36,56 | 0,99977 | 0,99578 | 0,99986 |
| Xylolabs MLX 6-bit | 1,56 | 36,76 | 0,99831 | 0,97930 | 0,99986 |

Comparativa del modelo base (protocolo zero-shot, 37 benchmarks, mejor puntuacion por dataset entre resoluciones y transformaciones):

| Modelo | Parametros | Recuperacion imagen | Clasificacion imagen | Recuperacion video | Clasificacion video |
|---|---:|---:|---:|---:|---:|
| Clipstral | 1,24B | 80,2 | 79,2 | 64,0 | 57,0 |
| PE-Core-L | 0,67B | 67,9 | 78,8 | 55,4 | 52,5 |
| PE-Core-G | 2,42B | 71,0 | no disponible | no disponible | no disponible |

La model card indica que, entre modelos de hasta 4B, Clipstral es el mejor recuperador de imagen y video y segundo en clasificacion, por detras de modelos 1,7-2 veces mayores. Los datos completos estan en BENCHMARKS.md y accuracy-by-size.csv del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,6 GB de pesos en 6 bits (1,56 GB segun la model card) mas overhead de activaciones y del runtime MLX; la variante de 8 bits ocupa 1,75 GB.
- GPU recomendadas: hardware Apple Silicon (M1/M2/M3/M4) con MLX, que es el entorno objetivo de esta cuantizacion. Para el modelo base en el ecosistema NVIDIA, la model card menciona que colecciones grandes de imagen y video pueden indexarse en una sola NVIDIA H100.
- Cabe en GPU de consumo: si, en Mac con Apple Silicon; en GPU NVIDIA consumer no se documenta esta variante MLX, aunque el modelo base de 1,24B en BF16 (unos 2,5 GB) seria manejable en tarjetas de 8 GB o superiores con frameworks estandar.
- Opciones de despliegue: mlx-vlm (>=0.8.2) con libreria mlx; el modelo base puede desplegarse con Transformers y otros runtimes estandar, aunque esta ficha solo documenta la ruta MLX.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento (recuperacion imagen) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B-MLX-6bit | 1,24B | Texto sin limite fijo, imagen 224-1036 px, video 16 fotogramas | 80,2 (modelo base) | Apache 2.0 | Hugging Face, MLX |
| PE-Core-L | 0,67B | no disponible | 67,9 | no disponible | Hugging Face |
| PE-Core-G | 2,42B | no disponible | 71,0 | no disponible | Hugging Face |
| Qwen3-VL-Embedding-8B | 8B | no disponible | no disponible | no disponible | Hugging Face |

La model card situa a Clipstral como mejor recuperador de imagen y video entre modelos de hasta 4B, superando a PE-Core-L y PE-Core-G con menos parametros que este ultimo. Qwen3-VL-Embedding-8B se usa como referencia de mayor tamano, pero no se aportan sus cifras en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo de embeddings, no generativo: no responde preguntas ni genera texto; cualquier uso conversacional requiere combinarlo con un LLM.
- La cuantizacion a 6 bits introduce una perdida minima pero medible de similitud textual: coseno minimo de 0,97930 frente a 0,99578 en 8 bits, lo que puede afectar a consultas muy cercanas o matices finos.
- La evaluacion de la cuantizacion se limita a 13 conjuntos NanoBEIR y 50 pares COCO; no hay datos publicados sobre su comportamiento en video tras la cuantizacion.
- La lista concreta de idiomas soportados no esta disponible; aunque el tokenizer es multilingue de 131k entradas, el rendimiento por idioma no se documenta.
- La torre de texto no tiene limite fijo de contexto segun la model card, pero textos muy largos pueden degradar la calidad del embedding y aumentar el coste de computo.
- El video se procesa en clips de 16 fotogramas; videos mas largos requieren segmentacion y agregacion de embeddings, con posible perdida de contexto temporal.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio para atribuciones de conversion.
- Esta variante esta ligada al runtime MLX (Apple Silicon); no es directamente portable a CUDA sin reconvertir pesos.
- Riesgo de sesgo y alucinacion en clasificacion zero-shot: las etiquetas textuales mal formuladas o ambiguas pueden producir asignaciones erroneas; no se documentan analisis de sesgo en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-6bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Variante 8 bits: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/mistral-multimodal-embed-1b-mlx-6bit/
- Repositorio mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper: https://www.alphaxiv.org/abs/2611.clipstral-mistral-multimodal-embed-1b
- Blog de Mistral: https://mistral.ai/news/mistral-multimodal-embed
- GitHub de Mistral: https://github.com/mistralai/mistral-multimodal-embed
