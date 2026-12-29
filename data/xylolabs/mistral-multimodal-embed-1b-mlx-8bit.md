# Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit

## Resumen

Mistral-Multimodal-Embed-1B-MLX-8bit es una cuantizacion en 8 bits del modelo mistralai/Mistral-Multimodal-Embed-1B (nombre en clave Clipstral), un dual encoder de 1,24B de parametros desarrollado por Mistral AI que proyecta imagenes, videos y texto multilingue a un unico espacio de embeddings compartido de 1.024 dimensiones. El modelo base resuelve tareas de recuperacion texto-imagen, texto-video y viceversa, clasificacion zero-shot y curacion de datasets; esta version concreta, publicada por Xylolabs, adapta los pesos al framework MLX de Apple para su ejecucion en hardware Apple Silicon mediante la libreria mlx-vlm.

La cuantizacion aplicada es afina de 8 bits con grupo 64 sobre el embedding de tokens de texto y las 14 capas transformer del torre de texto, mientras que el torre de vision, el encoder espacio-temporal de video, las normas y las cabezas de proyeccion permanecen en BF16. El peso resultante ocupa 1,75 GB, lo que permite indexar colecciones grandes de imagenes y video en un solo equipo con Apple Silicon. La relevancia actual radica en que ofrece una alternativa abierta, compacta y bilingue/multilingue a encoders multimodales propietarios, con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual encoder multimodal: vision transformer por fotograma + encoder espacio-temporal de 4 capas para video + torre de texto transformer con 14 capas; proyeccion a espacio compartido de 1.024 dimensiones |
| Parametros totales | 1,24B (modelo base); cuantizado a 8 bits en torre de texto |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Sin limite fijo declarado en la model card; tokenizador multilingue de 131k entradas |
| Tipos de cuantizacion | MLX 8-bit afina, grupo 64 (existe tambien una variante MLX 6-bit del mismo autor) |
| Idiomas soportados | Multilingue (sin listado explicito de idiomas; tokenizador de 131k entradas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX); repo de 1,8 GB |

## Arquitectura y entrenamiento

El modelo base Clipstral es un dual encoder disenado para alinear texto, imagenes y video en un espacio comun de 1.024 dimensiones. El torre de vision procesa cada imagen a resolucion y relacion de aspecto nativas, con precision estable entre 224 y 1.036 px. Para video, un encoder espacio-temporal ligero de 4 capas atiende conjuntamente a los tokens de parche de todos los fotogramas (16 fotogramas por clip en entrenamiento y evaluacion). El torre de texto usa un tokenizador multilingue de 131k entradas y no tiene limite de contexto fijo declarado.

La version publicada por Xylolabs es una cuantizacion post-entrenamiento con MLX: los pesos del embedding de texto y de las 14 capas transformer de texto se cuantizan a 8 bits afines con grupo 64, mientras que el torre de vision, el encoder de video, las normas y las cabezas de proyeccion se conservan en BF16. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card solo menciona un protocolo de evaluacion zero-shot sobre 37 benchmarks.

## Capacidades

- Generacion de embeddings multimodales en un espacio compartido de 1.024 dimensiones para texto, imagen y video.
- Recuperacion texto-imagen y texto-video (y en sentido inverso: imagen/video como consulta).
- Clasificacion zero-shot de imagenes y video.
- Curacion de datasets: deduplicacion y filtrado de pares texto-vision mal emparejados.
- Procesamiento de imagenes a resolucion y relacion de aspecto nativas, con precision estable entre 224 y 1.036 px.
- Procesamiento de video con clips de 16 fotogramas mediante encoder espacio-temporal dedicado.
- Soporte multilingue en el torre de texto (tokenizador de 131k entradas).
- Extraccion de caracteristicas (pipeline `feature-extraction`) y ejecucion con MLX en Apple Silicon mediante mlx-vlm >= 0.8.2.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modos de pensamiento; el modelo es un encoder, no un generador.

## Casos de uso

- Busqueda semantica de imagenes en un catalogo: se indexan embeddings de imagen y se consulta en lenguaje natural; el espacio compartido devuelve las imagenes mas cercanas sin reentrenamiento.
- Recuperacion de video por consulta textual: el encoder espacio-temporal de 16 fotogramas permite indexar clips y responder consultas como "un molino al atardecer" con ranking R@1.
- Clasificacion zero-shot de imagenes sin etiquetas de entrenamiento: se comparan los embeddings de la imagen con embeddings de nombres de clase para asignar categorias.
- Deduplicacion de datasets multimodales: se calcula la similitud coseno entre pares imagen-texto para detectar duplicados o pares mal emparejados antes de entrenar otros modelos.
- Motor de busqueda visual inversa: usar una imagen o un fotograma de video como consulta para recuperar textos o clips relacionados en una base documental.
- Indexacion local en Apple Silicon: gracias a los 1,75 GB de pesos cuantizados, es viable montar un indice de imagenes y clips en un Mac con MLX sin GPU dedicada.
- Moderacion o filtrado de contenido visual por similitud con descripciones de referencia en multiples idiomas.

## Benchmarks y rendimiento

El autor de la cuantizacion evalua la version 8-bit frente a la referencia en Transformers BF16 sobre 57.001 filas de 13 conjuntos NanoBEIR de recuperacion y 50 pares imagen-caption de COCO:

| Modelo | Pesos (GB) | NanoBEIR nDCG@10 | Text cos (media) | Text cos (min) | Image cos (min) |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,75 | 36,56 | 0,99977 | 0,99578 | 0,99986 |
| Xylolabs MLX 6-bit | 1,56 | 36,76 | 0,99831 | 0,97930 | 0,99986 |
| Referencia BF16 (Transformers) | no disponible | 36,27 | — | — | — |

La model card del modelo base reporta una comparativa sobre 37 benchmarks (6 de recuperacion de imagen, 18 de clasificacion de imagen, 5 de recuperacion de video, 8 de clasificacion de video) frente a 13 encoders abiertos de hasta 4B parametros y Qwen3-VL-Embedding-8B como referencia mayor; los valores numericos completos de esa tabla no estan disponibles en la informacion proporcionada.

## Requisitos de hardware

- Peso del repo: 1,8 GB; pesos cuantizados: 1,75 GB, lo que cabe con holgura en la memoria unificada de cualquier Mac con Apple Silicon (16 GB o menos).
- Ejecucion nativa mediante MLX y mlx-vlm >= 0.8.2; no requiere CUDA ni GPUs dedicadas.
- Para indexacion a gran escala, la model card del modelo base indica que las colecciones grandes de imagen y video pueden indexarse en una sola NVIDIA H100, aunque esta cuantizacion MLX esta pensada para Apple Silicon.
- No se proporcionan cifras de latencia ni throughput en la informacion disponible.
- Opciones de despliegue: MLX (mlx-vlm) en macOS; para el modelo base sin cuantizar, el repositorio oficial de Mistral AI incluye demo Gradio y notebook de ejemplo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B-MLX-8bit (esta version) | 1,24B (8-bit en torre de texto) | Sin limite fijo; 224-1.036 px | NanoBEIR nDCG@10 36,56 | Apache 2.0 | Hugging Face, MLX |
| Mistral Multimodal Embed 1B (BF16) | 1,24B | Sin limite fijo; 224-1.036 px | NanoBEIR nDCG@10 36,27 | Apache 2.0 | Hugging Face, Transformers |
| Xylolabs MLX 6-bit | 1,24B (6-bit en torre de texto) | Igual | NanoBEIR nDCG@10 36,76; pesa 1,56 GB | Apache 2.0 | Hugging Face, MLX |
| Qwen3-VL-Embedding-8B (referencia) | 8B | no disponible | Usado como referencia mayor en la comparativa del autor | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo de embeddings, no un generador: no produce texto ni respuestas, solo vectores.
- La cuantizacion degrada ligeramente la similitud coseno minima (0,99578 en texto frente a 1 en BF16); aceptable para recuperacion, pero conviene validar en dominios sensibles.
- No se publica la composicion del dataset de entrenamiento ni el numero de tokens, por lo que los sesgos heredados no son auditables con la informacion disponible.
- El listado de idiomas soportados no esta disponible; aunque el tokenizador es multilingue, no hay evaluacion por idioma en la informacion proporcionada.
- El modelo esta empaquetado para MLX: usarlo fuera de Apple Silicon requiere convertir los pesos o recurrir al modelo base en Transformers.
- La model card menciona `trust_remote_code=False` en el ejemplo, pero el repo tiene la etiqueta `custom_code`: revisar el codigo incluido antes de desplegarlo en produccion.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de copyright de Mistral AI y el NOTICE de atribucion de la conversion.
- El recuento de parametros del repo no esta verificado segun Hugging Face; no inferir tamano de pesos ni VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit
- Variante 6-bit: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-6bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/mistral-multimodal-embed-1b-mlx-8bit/
- Libreria mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper Clipstral: https://www.alphaxiv.org/abs/2611.clipstral-mistral-multimodal-embed-1b
- Blog de Mistral AI: https://mistral.ai/news/mistral-multimodal-embed
- Repositorio GitHub oficial: https://github.com/mistralai/mistral-multimodal-embed
- Metricas de la cuantizacion: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit/blob/main/BENCHMARKS.md
- CSV de precision por tamano: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit/blob/main/accuracy-by-size.csv
