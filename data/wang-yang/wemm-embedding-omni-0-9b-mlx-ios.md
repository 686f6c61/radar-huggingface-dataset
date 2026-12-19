# wang-yang/WeMM-Embedding-Omni-0.9B-MLX-iOS

## Resumen

WeMM-Embedding-Omni-0.9B-MLX-iOS es una conversion cuantizada en formato MLX del modelo multimodal de embeddings Tencent/WeMM-Embedding-Omni-0.9B, publicada por el usuario wang-yang. Su proposito es ejecutar busqueda texto→imagen e imagen→imagen directamente en dispositivos Apple (iPhone, Mac) mediante mlx-swift, sin necesidad de servidores externos. El modelo original tiene aproximadamente 0,9B de parametros y combina una torre de vision (ViT) con un modelo de lenguaje basado en la arquitectura qwen3_5, produciendo embeddings de 256 dimensiones a partir de la ultima capa oculta del token especial de embedding.

La relevancia de esta variante radica en su estrategia de cuantizacion mixta por componente: la torre de vision se cuantiza a 6 bits, la tabla de embeddings de tokens a 3 bits y el modelo de lenguaje a 4 bits, todo con grupos de 64. Los tensores no cuantizados se convierten a float16 porque las GPU A15 y anteriores no soportan bf16 de forma nativa. El resultado pesa 477,5 MB en total (392 MB el modelo de lenguaje y 85 MB la torre de vision), lo que lo hace viable en memoria de un iPhone. Segun la model card, la perdida de calidad frente al modelo base en BF16 es minima: R@1 de 78,60 frente a 80,00 en Flickr30K-CN, con similitud coseno de 0,979 en embeddings de imagen y 0,981 en texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de vision ViT + modelo de lenguaje qwen3_5) para generacion de embeddings |
| Parametros totales | Aproximadamente 0,9B (segun el nombre del modelo; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Mixta: 6 bits (ViT, grupo 64), 3 bits (token embedding, grupo 64), 4 bits (LLM, grupo 64); tensores no cuantizados en float16 |
| Idiomas soportados | No disponibles (el benchmark de referencia es Flickr30K-CN, lo que sugiere soporte de chino e ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (MLX): model.safetensors y vision.safetensors |
| Tamano del repo | 0,5 GB (477,5 MB de pesos: 392 MB LLM + 85 MB vision) |
| Modelo base | Tencent/WeMM-Embedding-Omni-0.9B |
| Libreria | mlx (consumo via mlx-swift) |
| Dimension del embedding | 256 dimensiones (primeros 256 dims del ultimo hidden state del token de embedding, normalizadas L2) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura multimodal compuesta por una torre de vision (ViT) y un modelo de lenguaje de la familia qwen3_5, disenada para producir representaciones vectoriales compartidas entre texto e imagen. El embedding se extrae de la ultima capa oculta del token especial de embedding situado al final de la secuencia, tomando las primeras 256 dimensiones y aplicando normalizacion L2. Esta variante no ha sido reentrenada: los cambios respecto al modelo base consisten exclusivamente en la cuantizacion de pesos, la conversion de tensores no cuantizados a float16, la separacion de la torre de vision en un archivo independiente y la inclusion de prompt_ids.json con los identificadores fijos de tokens especiales del prompt de imagen, lo que permite embeber imagenes sin cargar el tokenizer.

La cuantizacion es deliberadamente heterogenea: se asignan 6 bits a la torre de vision para preservar la calidad de las representaciones visuales, 4 bits al modelo de lenguaje y solo 3 bits a la tabla de embeddings de tokens, que ademas esta pensada para leerse fila a fila desde el archivo mapeado en memoria en lugar de cargarse completa. Segun la model card, no se dispone de informacion sobre el dataset de entrenamiento original, el numero de tokens ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

## Capacidades

- Generacion de embeddings multimodales para busqueda texto→imagen e imagen→imagen.
- Extraccion de representaciones de 256 dimensiones normalizadas L2, adecuadas para busqueda por similitud coseno.
- Procesamiento conjunto de texto e imagen mediante torre ViT y modelo de lenguaje.
- Inferencia en dispositivo (on-device) en iPhone y Mac mediante mlx-swift.
- Carga independiente de la torre de vision (vision.safetensors), lo que permite liberar memoria cuando no se necesita.
- Embedding de imagenes sin cargar el tokenizer, usando prompt_ids.json con los tokens especiales fijos.
- Lectura de la tabla de embeddings de tokens fila a fila desde memoria mapeada, reduciendo el pico de memoria.
- No se documentan capacidades de generacion de texto libre, tool calling, razonamiento multi-paso ni agentes; el modelo esta orientado a recuperacion.

## Casos de uso

- Busqueda visual en el carrete de fotos del iPhone: la aplicacion indexa las imagenes del usuario con el modelo en local y responde a consultas en lenguaje natural ("playa al atardecer") mediante similitud coseno entre el embedding de texto y los de imagen, sin enviar datos a la nube.
- Clasificacion y agrupacion de imagenes en el dispositivo: embeddings de 256 dimensiones permiten clustering (k-means) de fotos por contenido para organizar albums automaticamente en apps de galeria.
- Deteccion de duplicados y near-duplicates visuales: la comparacion de embeddings imagen→imagen con umbral de coseno permite identificar fotos repetidas o similares en bibliotecas grandes, con inferencia local y coste cero de servidor.
- Busqueda en catalogos de producto en apps de comercio movil: el usuario fotografia un objeto y la app recupera productos similares del catalogo preindexado, usando el modelo para embeber tanto las fotos del catalogo como la consulta.
- Moderacion y filtrado de contenido en apps UGC: comparar el embedding de una imagen subida contra un conjunto de referencia de contenido no permitido permite un primer filtro on-device antes de la revision en servidor.
- Accesibilidad en iOS: descripcion y recuperacion de imagenes por voz en apps de asistencia, donde el usuario dicta una consulta y el modelo recupera las fotos relevantes de su biblioteca local.
- Prototipado de sistemas RAG multimodales en Mac: con mlx-swift se puede construir un indice vectorial local de imagenes y documentos escaneados para demos y pruebas de concepto sin infraestructura GPU.

## Benchmarks y rendimiento

Datos publicados en la model card sobre Flickr30K-CN (1000 imagenes, 5000 captions, embeddings de 256 dimensiones):

| Modelo | Text→image R@1 | cos vs BF16 (imagen) | cos vs BF16 (texto) |
|---|---|---|---|
| Modelo base, BF16 (referencia) | 80,00 | 1 | 1 |
| Esta variante, mlx-swift en Mac | 78,60 | 0,979 | 0,981 |

La caida de R@1 es de 1,4 puntos porcentuales respecto al modelo base en BF16, con similitud coseno superior a 0,97 en ambos tipos de embedding. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: los pesos ocupan 477,5 MB en disco; en ejecucion, la tabla de embeddings de tokens se lee desde memoria mapeada fila a fila, por lo que el pico de memoria es inferior a la carga completa de los pesos. No se especifica un requisito exacto de RAM.
- GPU recomendadas: Apple Silicon (serie M) para Mac y chips A15 o posteriores para iPhone; los tensores no cuantizados se convierten a float16 precisamente porque A15 y anteriores no tienen bf16 nativo.
- Compatibilidad con GPU consumer: si, en hardware Apple; no esta pensado para GPU NVIDIA.
- Opciones de despliegue: mlx-swift en iOS y macOS; la libreria mlx en Python para Mac. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-0.9B-MLX-iOS | ~0,9B | No disponible | R@1 78,60 en Flickr30K-CN (text→image) | Apache-2.0 | Hugging Face (MLX) |
| Tencent/WeMM-Embedding-Omni-0.9B (base, BF16) | ~0,9B | No disponible | R@1 80,00 en Flickr30K-CN | Apache-2.0 | Hugging Face |
| Otros modelos de embedding multimodal de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa documentada es frente al modelo base en BF16, del que esta variante pierde 1,4 puntos de R@1 a cambio de reducir el peso a 477,5 MB y habilitar la inferencia en iPhone. No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en recuperacion (embeddings); no es un modelo generativo y no debe usarse para tareas de generacion de texto o codigo.
- La cuantizacion a 3 bits de la tabla de embeddings de tokens y a 4 bits del LLM introduce una perdida medible de calidad (R@1 78,60 frente a 80,00; coseno ~0,98), aceptable para busqueda pero no identica al modelo base.
- El recuento de parametros de 0,9B procede del nombre del modelo y no esta verificado; no debe inferirse tamano de pesos ni VRAM a partir de el.
- La longitud de contexto no esta documentada, lo que limita el diseno de prompts largos o consultas con muchas imagenes.
- Los idiomas soportados no estan declarados; el unico benchmark publicado es en chino (Flickr30K-CN), por lo que el rendimiento en castellano no esta verificado.
- La licencia Apache-2.0 permite uso comercial, pero el aviso de copyright corresponde a Tencent (2026) y deben mantenerse las atribuciones del modelo base.
- Al ser una conversion de un modelo base de terceros, cualquier sesgo o riesgo de alucinacion del modelo original se hereda sin cambios; no se documentan sesgos conocidos.
- Depende del ecosistema MLX y de hardware Apple; no es portable a CUDA sin reconvertir los pesos.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/wang-yang/WeMM-Embedding-Omni-0.9B-MLX-iOS
- Modelo base: https://huggingface.co/Tencent/WeMM-Embedding-Omni-0.9B
