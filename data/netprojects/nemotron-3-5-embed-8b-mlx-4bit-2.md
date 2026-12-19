# netprojects/Nemotron-3.5-Embed-8B-MLX-4bit

## Resumen

Nemotron-3.5-Embed-8B-MLX-4bit es una conversion a formato MLX del modelo de embeddings NVIDIA Nemotron-3.5-Embed-8B-BF16, realizada por NetProjects para su ejecucion en Apple Silicon. El modelo original es un modelo de retrieval multimodal que proyecta consultas de texto y documentos (texto o imagenes de pagina) en un mismo espacio vectorial, con soporte de Matryoshka para generar embeddings de dimension reducida. La conversion cuantiza la torre de lenguaje a 4 bits (cuantizacion afin, grupo de 64) mientras mantiene el encoder de vision, el projector, las normas y el pooling en bf16/float32.

La relevancia de este build es que reduce el peso a 5,0 GB, permitiendo ejecutar un modelo de embeddings de 8B en Macs con Apple Silicon sin renunciar a la fidelidad del original: segun las mediciones del autor, la similitud coseno minima frente a la implementacion de NVIDIA en float32 es 0,9702 (imagenes de pagina) y 0,9940 (documentos de mas de 4K tokens), con una superposicion top-10 de 0,95. No esta afiliado a NVIDIA y la licencia del modelo base es OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje Mistral3/Ministral-3-8B + encoder de vision y projector); no disponible el detalle completo de capas |
| Parametros totales | No disponible (el recuento del repo no esta verificado; tamano del repo: 5,4 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens |
| Tipos de cuantizacion | 4-bit afin, group size 64 (torre de lenguaje); vision encoder, projector, normas, mean pooling y normalizacion L2 en bf16/float32 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW License Agreement 1.1 (modelo base de NVIDIA); el modelo base se construye sobre mistralai/Ministral-3-8B-Instruct-2512-BF16 (Apache-2.0) |
| Formato de pesos | MLX safetensors (libreria mlx) |

## Arquitectura y entrenamiento

El modelo es una adaptacion de NVIDIA Nemotron-3.5-Embed-8B-BF16, un modelo de embeddings de retrieval multimodal construido sobre Mistral3/Ministral-3-8B-Instruct-2512-BF16. Incluye una torre de lenguaje y un encoder de vision con projector que permite procesar imagenes de pagina junto con texto, de modo que consultas y documentos (texto o imagen) se proyectan al mismo espacio vectorial. El pooling es mean pooling y los vectores se normalizan en L2 en float32. Soporta Matryoshka, es decir, embeddings truncables a dimensiones menores (512, 1024, etc.) sin reentrenar.

La conversion de NetProjects no modifica el entrenamiento: solo cambia el formato (MLX) y la precision (4-bit en la torre de lenguaje, con group size 64). Se convirtio desde la revision upstream `781e779ee4ca9c2d2a4f38321993556baeab49a1` y se valido frente al codigo de transformers de NVIDIA en float32, con tokenizacion identica en todas las entradas probadas. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens, ni si hubo RLHF/DPO en el modelo original.

## Capacidades

- Generacion de embeddings de texto para retrieval y sentence-similarity.
- Embeddings multimodales: consultas de texto contra documentos de texto o imagenes de pagina (una imagen por documento).
- Soporte de Matryoshka: vectores truncables a 512, 1024, etc. dimensiones.
- Procesamiento de documentos largos de hasta 32.768 tokens.
- Interfaz de servidor local con endpoints estilo OpenAI `/v1/embeddings` y estilo Cohere/Jina `/v1/rerank`.
- Soporte de imagenes como data URLs o base64 en el servidor.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Busqueda semantica sobre documentacion tecnica: indexar manuales y articulos en ingles con embeddings de 8B y recuperar por similitud coseno; el contexto de 32K permite indexar documentos largos sin trocear agresivamente.
- Retrieval de paginas escaneadas (ViDoRe): consultas de texto contra imagenes de pagina, util en repositorios de informes, papers o archivos PDF convertidos a imagen; el build mantiene un nDCG@10 de 0,7732 en ViDoRe v3 Computer Science.
- Reranking de resultados de busqueda: usar el endpoint `/v1/rerank` para reordenar candidatos de un motor BM25 o vectorial antes de pasar a un LLM.
- RAG en local para desarrolladores en Mac: ejecutar el pipeline completo de embeddings en Apple Silicon con 5,0 GB de peso, sin depender de APIs externas.
- Clasificacion y deduplicacion de documentos: comparar embeddings de abstracts o articulos (SciFact nDCG@10 de 0,9080 en el slice medido) para agrupar o detectar duplicados.
- Sistemas de recomendacion de contenido: calcular similitud entre descripciones de productos o articulos en ingles usando vectores Matryoshka de 512 dimensiones para reducir memoria en el indice.
- Extraccion de informacion de graficos y figuras: indexar imagenes de graficos junto con su pie de texto (`{"text": "Figure 3", "image": "chart.png"}`) para busqueda posterior.

## Benchmarks y rendimiento

Resultados medidos por el autor del build frente a la implementacion de NVIDIA en float32:

| Test | Entradas | Coseno a NVIDIA (min / mean) | Mismo top-1 | Solapamiento top-10 |
|---|---|---|---|---|
| SciFact (queries y abstracts) | 200 | 0,9786 / 0,9836 | 39/40 | 0,95 |
| Documentos largos (4K+ tokens) e imagenes de pagina | 52 (3 largos, 8 imagen) | 0,9702 / 0,9831 | 10/10 | 0,95 |

Retrieval de imagenes de pagina (ViDoRe v3 Computer Science, ingles, 1.360 imagenes, nDCG@10):

| Variante | nDCG@10 | Recall@100 |
|---|---|---|
| Este build | 0,7732 | 0,9783 |
| Puntuacion publicada de NVIDIA (MTEB, modelo original) | 0,7736 | no disponible |
| Este build, Matryoshka 1024-d | 0,7479 | no disponible |
| Este build, Matryoshka 512-d | 0,6678 | no disponible |

Retrieval de texto (SciFact BEIR, primeras 100 queries contra 1.000 abstracts): nDCG@10 de 0,9080 (el original con el mismo codigo: 0,9134).

Velocidad (texto, medido en Apple M5 Max de 128 GB):

| Tokens por entrada | Batch | Docs/s | Tokens/s | Memoria pico |
|---|---|---|---|---|
| 506 | 1 | 6,36 | 3.221 | 5,04 GB |
| 506 | 16 | 5,34 | 2.704 | 5,75 GB |
| 506 | 64 | 5,35 | 2.709 | 8,59 GB |
| 4090 | 1 | 0,58 | 2.384 | 5,46 GB |
| 4090 | 16 | 0,58 | 2.379 | 12,78 GB |
| 4090 | 64 | 0,58 | 2.363 | 37,71 GB |

## Requisitos de hardware

- VRAM/memoria unificada estimada: 5,04 GB en pico con batch 1 y entradas de 506 tokens; 5,75 GB con batch 16; 8,59 GB con batch 64.
- Documentos largos (4.096 tokens): 5,46 GB con batch 1; 12,78 GB con batch 16; 37,71 GB con batch 64.
- GPU recomendadas: Apple Silicon (probado en M5 Max de 128 GB); el modelo es MLX, por lo que no se ejecuta en GPUs NVIDIA con este formato.
- Cabe en Macs con Apple Silicon con al menos 16 GB de memoria unificada para inferencia con batch 1; para lotes grandes o documentos de 4K+ tokens se recomienda 32 GB o mas.
- Opciones de despliegue: libreria `nemotron_mlx` (instalable desde `git+https://github.com/internet-projects/nemotron-retrieval-mlx`), servidor local `python -m nemotron_mlx.server` con endpoints `/v1/embeddings` y `/v1/rerank`; construido sobre MLX, mlx-lm y mlx-vlm.
- Throughput medido: 6,36 docs/s (3.221 tokens/s) con batch 1 y 506 tokens; 0,58 docs/s (2.384 tokens/s) con entradas de 4.096 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Embed-8B-MLX-4bit (este build) | No disponible (repo 5,4 GB) | 32.768 | Si (texto + imagen de pagina) | OpenMDW 1.1 | Hugging Face, MLX |
| nvidia/Nemotron-3.5-Embed-8B-BF16 (original) | No disponible | 32.768 | Si | OpenMDW 1.1 | Hugging Face, transformers |
| Mistral3/Ministral-3-8B-Instruct-2512-BF16 (base) | 8B | No disponible | No | Apache-2.0 | Hugging Face |

No se dispone de datos de otros modelos de embeddings comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado.
- Es un modelo de embeddings, no generativo: no sirve para chat, generacion de texto ni agentes.
- La cuantizacion a 4 bits introduce una perdida medible: coseno minimo de 0,9702 en imagenes de pagina y caida de nDCG@10 a 0,7479 (1024-d) y 0,6678 (512-d) con Matryoshka en ViDoRe v3.
- El modelo es de NetProjects, no de NVIDIA; la licencia OpenMDW 1.1 debe revisarse antes de uso comercial y el repositorio incluye un archivo NOTICE por la base Apache-2.0.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente ejecutable en GPUs NVIDIA ni en servidores x86 con CUDA.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la similitud coseno puede dar falsos positivos en retrieval; se recomienda validar con un reranker o umbral.
- El recuento de parametros del repo no esta verificado; no se deben inferir tamanos de pesos ni VRAM a partir de el.
- Construido y probado solo en Apple M5 Max de 128 GB; el rendimiento en otros chips Apple Silicon no esta medido.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Nemotron-3.5-Embed-8B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Codigo de conversion y servidor: https://github.com/internet-projects/nemotron-retrieval-mlx
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Coleccion de builds MLX de NetProjects: https://huggingface.co/collections/netprojects/netprojects-mlx-builds-6ae3b2683a59a1b4fc4c0c3a
- Perfil de NetProjects: https://huggingface.co/netprojects
- Web de NetProjects: https://netprojects.com
