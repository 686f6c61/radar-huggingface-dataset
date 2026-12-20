# Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit

## Resumen

Mistral-Multimodal-Embed-1B-MLX-8bit es una cuantizacion en 8 bits del modelo Mistral Multimodal Embed 1B (nombre en clave Clipstral), un codificador dual de pesos abiertos desarrollado por Mistral AI que proyecta imagenes, videos y texto multilingue en un unico espacio de embeddings compartido de 1.024 dimensiones. La version aqui descrita la publica Xylolabs como pesos MLX cuantizados en 8 bits con cuantizacion afina por grupos de 64, pensados para ejecutarse en Apple Silicon mediante la libreria mlx-vlm.

El modelo base tiene 1,24B de parametros y resuelve tareas de recuperacion texto-imagen, texto-video, imagen-imagen y clasificacion zero-shot, ademas de curacion de datasets como deduplicacion y filtrado de pares mal emparejados. Su relevancia actual radica en que ofrece una alternativa compacta (1,77 GB en esta cuantizacion) a codificadores multimodales de 2B a 8B, con una torre de vision que procesa imagenes a resolucion nativa y una torre de texto con tokenizador multilingue de 131.000 entradas y sin limite fijo de contexto.

La cuantizacion afecta solo al embedding de tokens y a las 14 capas de texto del transformer; la torre de vision, el codificador temporal de video, las normalizaciones y las cabezas de proyeccion permanecen en BF16. Segun la model card, la precision en recuperacion (NanoBEIR nDCG@10 de 36,56) es equivalente o ligeramente superior a la referencia en BF16 (36,27).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador dual (dual encoder) con torre de texto transformer y torre de vision ViT con codificador espacio-temporal de video |
| Parametros totales | 1,24B (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Sin limite fijo declarado en la model card (tokenizador multilingue de 131.000 entradas) |
| Tipos de cuantizacion | MLX 8-bit afin (grupo 64) en esta version; existe tambien version MLX 6-bit de Xylolabs |
| Idiomas soportados | Multilingue (no se detalla la lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX), cuantizacion 8-bit; tamano de repo 1,8 GB |
| Dimension del embedding | 1.024 |
| Libreria | mlx, mlx-vlm >= 0.8.2 |
| Modelo base | mistralai/Mistral-Multimodal-Embed-1B (revision 4d0e936674cf) |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

Clipstral es un codificador dual disenado para alinear texto, imagenes y video en un espacio vectorial comun de 1.024 dimensiones. La torre de vision es un transformer de vision que procesa cada imagen a su resolucion y relacion de aspecto nativas, con precision estable entre 224 y 1036 pixeles. Para video, un codificador espacio-temporal ligero de 4 capas atiende conjuntamente a los tokens de parche de todos los fotogramas (16 fotogramas por clip en entrenamiento y evaluacion). La torre de texto emplea un tokenizador multilingue de 131.000 entradas y no impone un limite fijo de contexto.

En esta version de Xylolabs, el embedding de tokens de texto y las 14 capas del transformer de texto estan cuantizados a 8 bits con cuantizacion afin por grupos de 64; el resto de componentes (torre de vision, codificador temporal, normalizaciones y cabezas de proyeccion) se mantienen en BF16. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO, por lo que esos datos se consideran no disponibles.

## Capacidades

- Generacion de embeddings multimodales en un espacio compartido de 1.024 dimensiones para texto, imagen y video.
- Recuperacion texto-imagen, texto-video, video-texto e imagen-texto (retrieval bidireccional).
- Busqueda visual usando una imagen o un video como consulta.
- Clasificacion zero-shot de imagenes y videos.
- Curacion de datasets: deduplicacion, filtrado de pares texto-imagen mal emparejados y ordenacion por similitud.
- Procesamiento de imagenes a resolucion y relacion de aspecto nativas, con precision estable de 224 a 1036 px.
- Procesamiento de video con 16 fotogramas por clip.
- Texto multilingue con tokenizador de 131.000 entradas y sin limite fijo de contexto.
- Extraccion de caracteristicas (pipeline feature-extraction) mediante `get_text_features` y las funciones multimodales de mlx-vlm.
- No es un modelo generativo: no produce texto, codigo ni razonamiento; solo embeddings.

## Casos de uso

- Busqueda semantica de imagenes en catalogos de producto: indexar las imagenes con `get_image_features` y consultar con texto en lenguaje natural; la resolucion nativa y la precision estable entre 224 y 1036 px evitan perder detalle en fotos de alta resolucion.
- Recuperacion de video por descripcion textual: el codificador espacio-temporal de 4 capas procesa clips de 16 fotogramas y permite buscar momentos concretos en archivos de video mediante consultas de texto.
- Clasificacion zero-shot de imagenes y videos: comparar el embedding de una imagen o clip con los embeddings de etiquetas candidatas para clasificar sin entrenamiento adicional, util en moderacion de contenido o etiquetado automatico.
- Deduplicacion y curacion de datasets de entrenamiento: calcular embeddings de millones de imagenes y detectar duplicados o pares texto-imagen mal emparejados por similitud coseno, tarea para la que el modelo fue disenado explicitamente.
- Busqueda visual inversa: usar una imagen o un video como consulta para encontrar elementos similares en una coleccion, por ejemplo en control de calidad industrial o en archivos fotograficos.
- Sistemas de recomendacion multimodal: generar embeddings de contenido (imagenes, videos, titulos y descripciones) y calcular similitudes para sugerir elementos relacionados.
- Recuperacion multilingue en documentos con imagenes: el tokenizador de 131.000 entradas y la ausencia de limite fijo de contexto permiten indexar descripciones largas en varios idiomas junto a sus imagenes asociadas.

## Benchmarks y rendimiento

La model card de la version cuantizada incluye resultados de precision frente a la referencia en BF16:

| Modelo | Tamano | NanoBEIR nDCG@10 | Text cos (media) | Text cos (min) | Image cos (min) |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 1,77 GB | 36,56 | 0,99977 | 0,99578 | 0,99986 |
| Xylolabs MLX 6-bit | 1,57 GB | 36,76 | 0,99831 | 0,97930 | 0,99986 |
| Referencia Transformers BF16 | no disponible | 36,27 | no disponible | no disponible | no disponible |

Evaluacion sobre 57.001 filas en 13 conjuntos NanoBEIR de recuperacion y 50 pares imagen-caption de COCO.

La model card del modelo base incluye resultados comparativos bajo un protocolo zero-shot de 37 benchmarks (6 de recuperacion de imagen, 18 de clasificacion de imagen, 5 de recuperacion de video y 8 de clasificacion de video), evaluados a 224, 336, 672 y 1036 px:

| Modelo | Parametros | Recuperacion imagen | Clasificacion imagen | Recuperacion video | Clasificacion video |
|---|---:|---:|---:|---:|---:|
| Clipstral | 1,24B | 80,2 | 79,2 | 64,0 | 57,0 |
| PE-Core-L | 0,67B | 67,9 | 78,8 | 55,4 | 52,5 |
| PE-Core-G | 2,42B | 71,0 | no disponible | no disponible | no disponible |

Los datos de PE-Core-G y del resto de los 13 codificadores comparados estan truncados en la informacion disponible. Segun la model card, Clipstral es el mejor recuperador de imagen y video entre modelos de hasta 4B parametros y queda segundo en clasificacion, por detras de modelos 1,7 a 2 veces mas grandes.

## Requisitos de hardware

- VRAM estimada: 1,77 GB de pesos en esta cuantizacion MLX 8-bit; con activaciones y buffers de inferencia, el consumo real sera algo mayor, aunque no se proporciona una cifra exacta.
- GPU recomendadas: el modelo esta empaquetado para MLX, es decir, Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra). La model card del modelo base menciona que colecciones grandes de imagen y video pueden indexarse en una unica NVIDIA H100, pero esta version MLX 8-bit concreta no incluye datos de rendimiento en GPU NVIDIA.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon, dado que el tamano de pesos es de 1,77 GB.
- Opciones de despliegue: mlx-vlm >= 0.8.2 (libreria oficial de esta version); el modelo base puede desplegarse con Transformers y, presumiblemente, con servidores compatibles, aunque la model card no detalla opciones como vLLM, llama.cpp, Ollama o TGI para esta cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / texto | Recuperacion imagen | Recuperacion video | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Mistral-Multimodal-Embed-1B-MLX-8bit (Clipstral) | 1,24B | Sin limite fijo, tokenizador 131k | 80,2 | 64,0 | Apache 2.0 | Hugging Face, MLX |
| PE-Core-L | 0,67B | No disponible | 67,9 | 55,4 | No disponible | No disponible |
| PE-Core-G | 2,42B | No disponible | 71,0 | No disponible | No disponible | No disponible |
| Qwen3-VL-Embedding-8B | 8B | No disponible | No disponible | No disponible | No disponible | No disponible |

Clipstral supera a PE-Core-L y PE-Core-G en recuperacion de imagen con menos parametros que PE-Core-G, y la model card lo situa como mejor recuperador de imagen y video entre modelos de hasta 4B parametros. Qwen3-VL-Embedding-8B se cita como referencia de mayor tamano, pero los resultados comparativos estan truncados en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no puede responder preguntas ni generar texto.
- La cuantizacion 8-bit introduce una pequena deriva en los embeddings de texto (similitud coseno minima de 0,99578 frente a la referencia BF16); en aplicaciones sensibles a la similitud exacta conviene validar con el modelo base.
- La evaluacion de la cuantizacion se limita a 13 conjuntos NanoBEIR y 50 pares de COCO; no hay datos de degradacion en video ni en clasificacion zero-shot para esta version cuantizada.
- El modelo esta empaquetado exclusivamente para MLX (Apple Silicon); no se proporcionan pesos GGUF ni safetensors estandar para otras plataformas en este repositorio.
- La lista de idiomas soportados no esta detallada; solo se indica que es multilingue con un tokenizador de 131.000 entradas.
- No se han publicado datos sobre sesgos, tasa de alucinacion (no aplica a un modelo de embeddings) ni comportamiento en dominios especializados.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio para la atribucion de la conversion.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el; usar el tamano de repo (1,8 GB) como referencia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Version MLX 6-bit: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-6bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/mistral-multimodal-embed-1b-mlx-8bit/
- Libreria mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Paper: https://www.alphaxiv.org/abs/2611.clipstral-mistral-multimodal-embed-1b
- Blog post de Mistral: https://mistral.ai/news/mistral-multimodal-embed
- GitHub de Mistral: https://github.com/mistralai/mistral-multimodal-embed
