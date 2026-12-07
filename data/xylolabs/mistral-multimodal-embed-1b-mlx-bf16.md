# Xylolabs/Mistral-Multimodal-Embed-1B-MLX-bf16

## Resumen

Mistral Multimodal Embed 1B (nombre en clave Clipstral) es un modelo de embeddings multimodal de tipo dual encoder desarrollado por Mistral AI. Proyecta imagenes, videos y texto multilingue a un espacio compartido de 1.024 dimensiones, de modo que texto e imagen/video correspondientes quedan proximos entre si. Con 1.241.620.225 parametros, resuelve tareas de recuperacion texto-imagen, texto-video, busqueda visual inversa, clasificacion zero-shot y curacion de datasets (deduplicacion y filtrado de pares mal emparejados).

Esta ficha corresponde a la conversion a MLX en BF16 publicada por Xylolabs, que permite ejecutar el modelo de forma nativa en hardware Apple Silicon. El repositorio incluye pesos, tokenizer, procesador de imagenes y codigo de inferencia propio, con un tamano de 2,5 GB. La conversion 4-bit se omitio porque el 5,7 % de las filas de texto cayeron por debajo de 0,95 de similitud coseno respecto a la referencia BF16 de Transformers.

El modelo es relevante porque ofrece un unico espacio de embeddings para imagen, video y texto multilingue con resolucion y relacion de aspecto nativas, manteniendo precision estable entre 224 y 1036 px. El tower de texto emplea un tokenizer multilingue de 131.000 entradas sin limite fijo de contexto, y el encoder de video anade solo 4 capas sobre el transformer de vision por fotograma, lo que permite indexar grandes colecciones en una sola NVIDIA H100.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual encoder contrastivo (transformer de vision + tower de texto); encoder espaciotemporal ligero de 4 capas para video |
| Parametros totales | 1.241.620.225 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | sin limite fijo en el tower de texto |
| Tipos de cuantizacion | BF16 (este repo); 8-bit disponible en repo separado (1,77 GB); 4-bit descartado por perdida de precision |
| Idiomas soportados | multilingue (tokenizer de 131.000 entradas); lista concreta no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX, BF16) |
| Dimension del embedding | 1.024 |
| Resolucion de imagen | nativa, estable entre 224 y 1036 px |
| Fotogramas por clip de video | 16 |
| Tamano del repo | 2,5 GB |
| Libreria | mlx (mlx-vlm >= 0.8.2) |

## Arquitectura y entrenamiento

Clipstral es un dual encoder contrastivo: un transformer de vision procesa cada imagen a su resolucion y relacion de aspecto nativas, y un tower de texto independiente con tokenizer multilingue de 131.000 entradas genera embeddings de texto. Ambos towers se alinean en un espacio compartido de 1.024 dimensiones mediante entrenamiento contrastivo (la etiqueta del repo indica `mistral_contrastive`). Para video, se anade un encoder espaciotemporal ligero de 4 capas que atiende conjuntamente a los tokens de parche de todos los fotogramas del clip (16 fotogramas en entrenamiento y evaluacion), en lugar de un modelo de video independiente.

El diseno busca eficiencia: al reutilizar el transformer de vision por fotograma y anadir solo 4 capas para la agregacion temporal, el coste de indexar video se mantiene bajo y permite procesar colecciones grandes en una sola NVIDIA H100. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; el modelo es un encoder de embeddings, por lo que no genera texto.

## Capacidades

- Recuperacion texto-imagen y texto-video (text-to-image, text-to-video retrieval).
- Recuperacion inversa: busqueda visual usando una imagen o un video como consulta.
- Clasificacion zero-shot de imagenes y de video.
- Curacion de datasets: deduplicacion y filtrado de pares texto-imagen mal emparejados.
- Embeddings de texto multilingue en el mismo espacio que las modalidades visuales.
- Procesamiento de imagenes a resolucion y relacion de aspecto nativas, con precision estable de 224 a 1036 px.
- Procesamiento de clips de video de 16 fotogramas mediante encoder espaciotemporal.
- Extraccion de caracteristicas (`feature-extraction`) como pipeline principal.
- No soporta generacion de texto, tool calling ni razonamiento multi-paso: es un modelo de embeddings, no un LLM generativo.

## Casos de uso

- Motor de busqueda visual en catalogo de productos: indexar las imagenes del catalogo con el tower de vision y permitir consultas en lenguaje natural multilingue, aprovechando el espacio compartido de 1.024 dimensiones.
- Busqueda de video por descripcion: indexar clips de 16 fotogramas con el encoder espaciotemporal y recuperar fragmentos por texto, util en archivos audiovisuales y plataformas de contenido.
- Moderacion y clasificacion zero-shot de contenido visual: clasificar imagenes o videos en categorias definidas en el momento sin entrenamiento adicional, usando similitud con prompts textuales.
- Deduplicacion de datasets multimodales: detectar imagenes o videos casi duplicados comparando embeddings, y filtrar pares texto-imagen mal emparejados antes de entrenar otros modelos.
- Busqueda inversa de imagen (image-to-image): usar una imagen como consulta para encontrar visualmente similares en una coleccion, gracias a la resolucion nativa y a la estabilidad entre 224 y 1036 px.
- Recuperacion multilingue en bases de conocimiento visuales: consultar en distintos idiomas un corpus de imagenes o videos, apoyandose en el tokenizer multilingue de 131.000 entradas.
- Despliegue local en Apple Silicon: ejecutar la conversion MLX BF16 en Mac Studio M5 Max o M5 Ultra para prototipado e indexacion local sin GPU dedicada.

## Benchmarks y rendimiento

Resultados publicados por el autor del modelo base (protocolo zero-shot, 37 benchmarks: 6 de recuperacion de imagen, 18 de clasificacion de imagen, 5 de recuperacion de video y 8 de clasificacion de video; recuperacion como R@1 promediado en ambas direcciones, clasificacion como top-1):

| Modelo | Parametros | Recuperacion imagen | Clasificacion imagen | Recuperacion video | Clasificacion video |
|---|---:|---:|---:|---:|---:|
| Clipstral | 1,24B | 80,2 | 79,2 | 64,0 | 57,0 |
| PE-Core-L | 0,67B | 67,9 | 78,8 | 55,4 | no disponible |

Entre los modelos de hasta 4B parametros, Clipstral es el mejor recuperador de imagen y video y el segundo en clasificacion de imagen y video, por detras de modelos entre 1,7 y 2 veces mas grandes. La comparativa completa con los 13 encoders open-weight y con Qwen3-VL-Embedding-8B no esta disponible en la informacion proporcionada.

Precision de la conversion MLX BF16 frente a la referencia BF16 de Transformers (medida sobre 57.001 filas de 13 conjuntos NanoBEIR y 50 pares imagen-caption de COCO):

| Formato | Tamano | Coseno texto (min) | Coseno imagen (min) |
|---|---:|---:|---:|
| Xylolabs MLX BF16 | 2,50 GB | 0,99907 | 0,99986 |

## Requisitos de hardware

- VRAM estimada: el repo BF16 ocupa 2,5 GB; la version 8-bit ocupa 1,77 GB. La inferencia requiere memoria adicional para activaciones segun el tamano del lote y la resolucion de imagen.
- Hardware documentado por el autor de la conversion: Mac Studio M5 Max (128 GB), Mac Studio M5 Ultra (256 GB) y Mac Studio M5 Ultra (512 GB), todos con BF16 y sin limite fijo de contexto.
- GPU recomendadas para el modelo base: una sola NVIDIA H100 es suficiente para indexar grandes colecciones de imagen y video, segun el autor del modelo.
- Cabe en GPU de consumo: si, por el tamano de pesos (2,5 GB en BF16); no se detallan modelos concretos de GPU de consumo en la informacion disponible.
- Opciones de despliegue: MLX mediante `mlx-vlm >= 0.8.2` (documentado); el modelo base es compatible con Transformers en BF16 como referencia. Soporte de vLLM, llama.cpp, Ollama o TGI no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Recuperacion imagen | Recuperacion video | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| Clipstral (Mistral Multimodal Embed 1B) | 1,24B | sin limite fijo (texto) | 80,2 | 64,0 | Apache-2.0 | Hugging Face (BF16 MLX, 8-bit) |
| PE-Core-L | 0,67B | no disponible | 67,9 | 55,4 | no disponible | no disponible |
| Qwen3-VL-Embedding-8B | 8B | no disponible | no disponible | no disponible | no disponible | no disponible |

PE-Core-L y Qwen3-VL-Embedding-8B se citan como referencias en la model card; sus datos de licencia, contexto y disponibilidad no se detallan en la informacion proporcionada. Qwen3-VL-Embedding-8B se emplea como referencia de mayor tamano, pero sus resultados concretos no estan disponibles.

## Limitaciones y advertencias

- La conversion 4-bit no se publico: el 5,7 % de las filas de texto quedaron por debajo de 0,95 de coseno respecto a la referencia BF16, por lo que solo se ofrece BF16 y 8-bit.
- Es un modelo de embeddings: no genera texto ni soporta razonamiento, tool calling o agentes.
- La lista concreta de idiomas soportados no esta disponible; solo se indica que el tokenizer es multilingue con 131.000 entradas.
- El rendimiento en video se ha evaluado con clips de 16 fotogramas; no se documenta el comportamiento con clips mas largos.
- La evaluacion de la conversion MLX se limita a similitud coseno frente a la referencia BF16, no a metricas de recuperacion o clasificacion end-to-end.
- No se documentan sesgos conocidos ni tasas de alucinacion (no aplica generacion de texto, pero si posibles errores de recuperacion o clasificacion).
- Licencia Apache-2.0, que permite uso comercial; el copyright del modelo base es de Mistral AI y la implementacion MLX es de Neywa Labs y colaboradores de mlx-vlm bajo licencia MIT.
- El despliegue documentado se centra en Apple Silicon con MLX; el soporte en otras plataformas de serving no esta detallado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-bf16
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Conversion 8-bit: https://huggingface.co/Xylolabs/Mistral-Multimodal-Embed-1B-MLX-8bit
- Paper: https://arxiv.org/abs/2611.40240
- Blog de Mistral AI: https://mistral.ai/news/mistral-multimodal-embed
- GitHub del modelo: https://github.com/mistralai/mistral-multimodal-embed
- MLX: https://github.com/ml-explore/mlx
- mlx-vlm (Neywa Labs): https://github.com/Neywa-Labs/mlx-vlm
- Licencia Apache-2.0: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B/blob/main/LICENSE
