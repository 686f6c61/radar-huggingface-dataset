# Xylolabs/Mistral-Multimodal-Embed-1B-MLX-bf16

## Resumen

Mistral Multimodal Embed 1B (nombre en clave Clipstral) es un codificador dual de pesos abiertos desarrollado por Mistral AI que proyecta imagenes, videos y texto multilingue a un unico espacio de embeddings compartido de 1.024 dimensiones. Con 1.241.620.225 parametros totales, resuelve el problema de la busqueda y clasificacion multimodal unificada: un mismo vector sirve para recuperacion texto-imagen, texto-video, imagen-imagen y clasificacion zero-shot, sin necesidad de cabezales especificos por tarea.

La relevancia de esta publicacion concreta radica en que el repositorio de Xylolabs es una conversion a formato MLX en BF16 del modelo original de Mistral, pensada para ejecucion eficiente en hardware Apple Silicon (chips de la serie M). La model card documenta una fidelidad numerica muy alta frente a la referencia en Transformers: coseno minimo de 0,99907 en texto (sobre 57.001 filas de 13 conjuntos NanoBEIR) y 0,99986 en imagen (sobre 50 pares imagen-caption de COCO).

El modelo procesa imagenes a resolucion y relacion de aspecto nativas, con precision estable entre 224 y 1036 px, y videos de 16 fotogramas por clip mediante un codificador espacio-temporal ligero de 4 capas. El tokenizador de texto multilingue tiene 131.000 entradas y el modelo no impone un limite fijo de contexto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual (dual encoder) contrastivo, vision transformer + torre de texto, con codificador espacio-temporal para video |
| Parametros totales | 1.241.620.225 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | sin limite fijo declarado (tokenizador de 131.000 entradas) |
| Tipos de cuantizacion | BF16 (este repo), 8 bits (repo hermano, 1,77 GB); la cuantizacion a 4 bits se descarto por perdida de fidelidad |
| Idiomas soportados | multilingue (tokenizador de 131.000 entradas); lista concreta de idiomas no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |
| Dimension del embedding | 1.024 |
| Resolucion de imagen | nativa, estable de 224 a 1036 px |
| Video | 16 fotogramas por clip, codificador espacio-temporal de 4 capas |
| Tamano del repo | 2,5 GB |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

Clipstral es un codificador dual contrastivo: una torre de vision y una torre de texto independientes que se entrenan para alinear sus representaciones en un espacio comun de 1.024 dimensiones, de modo que texto e imagen/video correspondientes quedan proximos. La torre de vision es un vision transformer que procesa cada imagen a su tamano y relacion de aspecto nativos, lo que evita el recorte o el reescalado forzado y mantiene la precision entre 224 y 1036 px. Para video, se anade un codificador espacio-temporal ligero de 4 capas que atiende conjuntamente a los tokens de parche de los 16 fotogramas del clip. La torre de texto emplea un tokenizador multilingue de 131.000 entradas y no declara un limite fijo de contexto.

El entrenamiento es de tipo contrastivo (tag `mistral_contrastive`), orientado a retrieval y clasificacion zero-shot. La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron fases de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada. La innovacion tecnica destacable es la resolucion nativa con relacion de aspecto variable y el bajo coste del modulo de video (solo 4 capas adicionales sobre el transformer de vision por fotograma), lo que permite indexar colecciones grandes de imagen y video en una sola NVIDIA H100.

## Capacidades

- Generacion de embeddings multimodales en un espacio compartido de 1.024 dimensiones para texto, imagen y video.
- Recuperacion texto-imagen y texto-video, y en sentido inverso (imagen o video como consulta).
- Busqueda visual usando una imagen o un video como query.
- Clasificacion zero-shot de imagenes y de videos.
- Deduplicacion y curacion de datasets: deteccion de duplicados y filtrado de pares mal emparejados.
- Procesamiento de texto multilingue de longitud larga gracias al tokenizador de 131.000 entradas y a la ausencia de limite fijo de contexto.
- Procesamiento de imagenes a resolucion y relacion de aspecto nativas, con precision estable de 224 a 1036 px.
- Procesamiento de video a 16 fotogramas por clip mediante codificador espacio-temporal.
- Extraccion de caracteristicas (pipeline `feature-extraction`).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling ni modo thinking; el modelo es exclusivamente un extractor de embeddings.

## Casos de uso

- Busqueda semantica de imagenes en un catalogo de producto: se indexan las imagenes con la torre de vision y se consulta en lenguaje natural; el espacio compartido permite recuperar por similitud coseno sin entrenamiento adicional.
- Recuperacion de fragmentos de video en un archivo audiovisual: se trocea el material en clips de 16 fotogramas, se embeben y se consulta con texto ("una persona cruzando un paso de cebra"); el codificador espacio-temporal ligero hace viable indexar horas de video en una sola H100.
- Clasificacion zero-shot de imagenes para moderacion o etiquetado: se comparan los embeddings de las imagenes contra embeddings de las etiquetas textuales candidatas, sin necesidad de un clasificador entrenado por categoria.
- Curacion y deduplicacion de datasets multimodales: se calculan embeddings de todo el corpus y se eliminan pares imagen-texto con baja similitud o imagenes casi identicas, reduciendo ruido antes del entrenamiento de otros modelos.
- Busqueda visual inversa (image-to-image): el usuario sube una foto y el sistema devuelve articulos, escenas o documentos visualmente similares usando la misma torre de vision.
- Motor de recomendacion de contenido visual: se embeben los elementos del catalogo y el historial del usuario para recuperar por vecindad en el espacio de 1.024 dimensiones.
- Indexacion local en equipos Apple Silicon: la conversion MLX BF16 permite ejecutar el modelo en un Mac Studio con memoria unificada, util para prototipado y busqueda privada sin enviar datos a la nube.

## Benchmarks y rendimiento

Resultados publicados por Mistral AI en la model card del modelo base, bajo un protocolo zero-shot unico (37 benchmarks: 6 de retrieval de imagen, 18 de clasificacion de imagen, 5 de retrieval de video, 8 de clasificacion de video), evaluando cada modelo a 224, 336, 672 y 1036 px y conservando la mejor puntuacion por dataset. Retrieval es R@1 promediado en ambas direcciones; clasificacion es top-1.

| Modelo | Parametros | Retrieval imagen | Clasificacion imagen | Retrieval video | Clasificacion video |
|---|---:|---:|---:|---:|---:|
| Clipstral | 1,24B | 80,2 | 79,2 | 64,0 | 57,0 |
| PE-Core-L | 0,67B | 67,9 | 78,8 | 55,4 | 52,5 |
| PE-Core-G | 2,42B | 71,0 | 81,6 | 60,9 | 55,1 |
| MetaCLIP 2-H | 1,86B | 74,0 | 76,2 | 46,0 | 48,1 |
| MetaCLIP 2-bigG | 3,63B | 75,5 | 79,1 | 46,6 | 49,7 |
| SigLIP2-So400m | 1,14B | 73,1 | 77,9 | 46,7 | no disponible |

Entre los modelos de hasta 4B parametros, Clipstral es el mejor recuperador de imagen y video y el segundo en clasificacion, por detras de modelos 1,7-2 veces mayores. La model card menciona ademas Qwen3-VL-Embedding-8B como referencia de mayor tamano, pero su fila no esta completa en la informacion disponible.

Fidelidad de la conversion MLX BF16 frente a la referencia en Transformers BF16:

| Formato | Tamano | Coseno texto (minimo) | Coseno imagen (minimo) |
|---|---:|---:|---:|
| MLX BF16 | 2,50 GB | 0,99907 | 0,99986 |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: aproximadamente 2,5 GB de pesos en BF16, mas overhead de activaciones y procesador; el repo ocupa 2,5 GB.
- La model card solo documenta hardware Apple Silicon: Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB) y Mac Studio M5 Ultra (512 GB), todos sin limite fijo de contexto.
- Cabe en GPU de consumo por tamano de pesos, pero la conversion de este repositorio es especifica de MLX y esta pensada para memoria unificada de Apple Silicon; para CUDA habria que usar el modelo base en Transformers.
- Despliegue: `mlx-vlm>=0.8.2` con `mlx.core` (instrucciones incluidas en la model card). Opciones como vLLM, llama.cpp, Ollama o TGI no estan documentadas para esta conversion.
- La model card afirma que colecciones grandes de imagen y video pueden indexarse en una sola NVIDIA H100, en referencia al modelo base.
- Latencia y throughput concretos: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Retrieval imagen | Clasificacion imagen | Retrieval video | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Clipstral (este repo, MLX BF16) | 1,24B | 80,2 | 79,2 | 64,0 | Apache-2.0 | Hugging Face, MLX; base en Transformers |
| PE-Core-G | 2,42B | 71,0 | 81,6 | 60,9 | no disponible en la informacion | no disponible |
| MetaCLIP 2-bigG | 3,63B | 75,5 | 79,1 | 46,6 | no disponible en la informacion | no disponible |
| SigLIP2-So400m | 1,14B | 73,1 | 77,9 | 46,7 | no disponible en la informacion | no disponible |

Clipstral ofrece el mejor retrieval de imagen y video del grupo con el segundo menor numero de parametros, a costa de ceder en clasificacion de imagen frente a PE-Core-G, que casi duplica su tamano. Los datos de licencia y disponibilidad de los competidores no estan en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion a 4 bits se descarto porque el 5,7% de las filas de texto quedaron por debajo de 0,95 de coseno respecto a la referencia BF16; solo hay BF16 y 8 bits.
- Esta conversion es especifica de MLX: no es directamente usable en CUDA, vLLM o llama.cpp sin recurrir al modelo base.
- Es un extractor de embeddings, no un modelo generativo: no produce texto, codigo ni respuestas.
- La lista concreta de idiomas soportados no esta disponible; solo se declara soporte multilingue.
- No se documentan sesgos conocidos ni tasas de alucinacion en la informacion disponible; al ser un modelo de similitud, los errores se manifiestan como recuperaciones irrelevantes, no como texto inventado.
- El video se evalua a 16 fotogramas por clip; clips mas largos o con cambios rapidos de escena pueden degradar la recuperacion.
- La ficha de Hugging Face registra 53 descargas y 0 likes en el momento de la consulta, lo que indica adopcion temprana y poca validacion comunitaria independiente.
- Licencia Apache-2.0 permite uso comercial, pero la implementacion MLX es de Neywa Labs y colaboradores de mlx-vlm bajo licencia MIT, con condiciones propias que conviene revisar.
- La fecha de creacion del repositorio (2026-12-02) y el identificador arXiv (2611.40240) deben verificarse antes de citarlos en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-bf16
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Conversion 8 bits: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit
- Paper: https://arxiv.org/abs/2611.40240
- Blog de Mistral: https://mistral.ai/news/mistral-multimodal-embed
- GitHub del modelo: https://github.com/mistralai/mistral-multimodal-embed
- MLX: https://github.com/ml-explore/mlx
- mlx-vlm (implementacion): https://github.com/Neywa-Labs/mlx-vlm
- Licencia del modelo: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B/blob/main/LICENSE
