# netprojects/Nemotron-3.5-Embed-8B-mlx-8bit

## Resumen

Nemotron-3.5-Embed-8B-MLX-8bit es una conversion a formato MLX del modelo de embeddings NVIDIA Nemotron-3.5-Embed-8B-BF16, realizada por NetProjects para su ejecucion en Apple Silicon. El modelo original es un codificador multimodal de recuperacion (retrieval) que proyecta consultas de texto y documentos, ya sean texto o imagenes de pagina, en un mismo espacio vectorial. La conversion cuantiza a 8 bits la torre de lenguaje manteniendo el codificador de vision y el proyector en bf16.

El modelo esta pensado para tareas de busqueda y recuperacion de informacion (RAG, sentence similarity, reranking) con soporte de imagenes de pagina completas, lo que lo hace relevante para pipelines documentales que mezclan texto y escaneos. La orientacion a Apple Silicon via MLX permite ejecutar un modelo de 8B con cuantizacion de 8 bits (grupo de 64, cuantizacion afin) en hardware de consumo de Apple con memoria unificada, con un tamano de pesos de 8,7 GB.

Esta es una reconstruccion independiente: el modelo y la licencia pertenecen a NVIDIA; esta version solo cambia el formato y la precision. Segun las mediciones publicadas en la model card, la fidelidad respecto a la implementacion de referencia en float32 es alta (coseno minimo de 0,9990 en imagenes de pagina), con perdida visible al reducir la dimension de los vectores Matryoshka.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje mistral3 + codificador de vision y proyector); base Ministral-3-8B-Instruct-2512-BF16 |
| Parametros totales | 8B (segun nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens |
| Tipos de cuantizacion | 8-bit affine, group size 64 (solo torre de lenguaje); vision encoder, projector, norms, mean pooling y normalizacion L2 en bf16/float32 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW License Agreement 1.1 (base Apache-2.0) |
| Formato de pesos | safetensors (MLX), 9,3 GB de repo; build de 8,7 GB |
| Libreria | MLX (mlx, mlx-lm, mlx-vlm) |
| Revision upstream | `781e779ee4ca9c2d2a4f38321993556baeab49a1` |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura del Nemotron-3.5-Embed-8B de NVIDIA, construido sobre `mistralai/Ministral-3-8B-Instruct-2512-BF16` (Apache-2.0). El pipeline de embeddings comienza con los prefijos `query: …` para consultas y `passage: …` para documentos aplicados mediante la plantilla de chat de NVIDIA, admite hasta una imagen por documento y un limite de 32.768 tokens. El pooling es por media y las salidas se normalizan en L2 en float32. Soporta vectores Matryoshka, de modo que la dimension de salida se puede reducir (por ejemplo a 1024 o 512) con perdida medible de calidad.

La conversion MLX cuantiza unicamente la torre de lenguaje con cuantizacion afin de 8 bits y grupo de 64, dejando el codificador de vision, el proyector, las normas, el mean pooling y la normalizacion L2 en precision original. Segun la model card, la tokenizacion es identica a la del original en todas las entradas evaluadas. No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) del modelo base de NVIDIA.

## Capacidades

- Extraccion de embeddings para retrieval y sentence similarity con prefijos `query:` y `passage:`.
- Recuperacion multimodal: consultas de texto contra documentos de texto o imagenes de pagina completas, en un espacio vectorial compartido.
- Embdings de documento mixtos texto+imagen (por ejemplo `{"text": "Figure 3", "image": "chart.png"}`).
- Reduccion de dimension Matryoshka (1024, 512 o menor) para ahorrar almacenamiento y acelerar busqueda.
- Servidor local compatibles con APIs estilo OpenAI `/v1/embeddings` y estilo Cohere/Jina `/v1/rerank`, con imagenes como data URL o base64.
- Ventana de contexto longa de hasta 32.768 tokens para documentos extensos (probado con documentos de 4K+ tokens).
- No es un modelo generativo: no hace tool calling, agentes ni razonamiento multi-turno; su tarea es `feature-extraction`.

## Casos de uso

- Busqueda documental con paginas escaneadas (ViDoRe): indexar imagenes de paginas de articulos de computer science y recuperar las paginas relevantes a partir de una pregunta de texto; la model card reporta nDCG@10 = 0,7730 sobre ViDoRe v3 Computer Science (ingles) con 1.360 imagenes de pagina.
- RAG sobre corpus tecnicos y cientificos: usar la ventana de 32.768 tokens para embeber abstracts o fragmentos largos y construir un indice vectorial local sobre Apple Silicon; validado en SciFact con nDCG@10 = 0,9135 sobre un slice de 100 consultas.
- Recuperacion de figuras y tablas: embeber documentos mixtos texto+imagen para que una consulta sobre el contenido de un grafico recupere la figura correspondiente y el texto asociado, aprovechando el codificador de vision del modelo.
- Reranking local en aplicaciones de escritorio o portatiles Mac: levantar el servidor local con el endpoint `/v1/rerank` para reordenar candidatos de una primera etapa de busqueda sin depender de un servicio en la nube.
- Indexacion con vectores reducidos: usar salidas Matryoshka de 1024 o 512 dimensiones para reducir coste de almacenamiento y tiempo de busqueda, aceptando la perdida de calidad reportada (0,7459 y 0,6688 nDCG@10 respectivamente en ViDoRe v3).
- Deduplicacion y busqueda semantica de corpus en ingles: calcular similitud coseno entre documentos L2-normalizados para agrupar o filtrar contenido duplicado en pipelines dato.
- Prototipado de sistemas de recuperacion en I+D en Mac: evaluar el modelo ante de pasar a produccion en GPU mediante el snippet de `nemotron_mlx.Embedder` y mediciones de fidelidad (coseno 0,9990-0,9998 frente a la referencia de NVIDIA).

## Benchmarks y rendimiento

Fidelidad respecto a la implementacion de referencia de NVIDIA en transformers (float32):

| Conjunto de prueba | Entradas | Coseno min / medio | Top-1 igual | Solapamiento top-10 |
|---|---|---|---|---|
| SciFact (consultas y abstracts) | 200 | 0,9997 / 0,9998 | 40/40 | 0,99 |
| Documentos largos (4K+ tokens) e imagenes de pagina | 52 (3 largos, 8 imagenes) | 0,9990 / 0,9998 | 10/10 | 0,95 |

Recuperacion de imagenes de pagina (ViDoRe v3 Computer Science, ingles, 1.360 imagenes, revision del dataset `fb7fb69`):

| Modelo / configuracion | nDCG@10 | Recall@100 |
|---|---|---|
| Este build | 0,7730 | 0,9776 |
| NVIDIA (puntuacion publicada MTEB, modelo original) | 0,7736 | — |
| Este build, Matryoshka 1024-d | 0,7459 | — |
| Este build, Matryoshka 512-d | 0,6688 | — |

Recuperacion de texto (SciFact, BEIR, primeras 100 consultas de test contra 1.000 abstracts):

| Modelo | nDCG@10 |
|---|---|
| Este build | 0,9135 |
| Pesos originales, mismo codigo | 0,9134 |

Velocidad medida en texto (documentos por segundo, con otros servidores detenidos):

| Tokens por entrada | Batch | Docs/s | Tokens/s | Memoria pico |
|---|---|---|---|---|
| 506 | 1 | 5,97 | 3.019 | 8,82 GB |
| 506 | 16 | 5,05 | 2.553 | 9,73 GB |
| 506 | 64 | 5,1 | 2.579 | 12,56 GB |
| 4090 | 1 | 0,56 | 2.288 | 9,44 GB |
| 4090 | 16 | 0,55 | 2.242 | 16,76 GB |
| 4090 | 64 | 0,55 | 2.254 | 41,69 GB |

## Requisitos de hardware

- Memoria: el build ocupa 8,7 GB de pesos; en ejecucion de texto la memoria pico medida es de 8,82 GB (batch 1) a 12,56 GB (batch 64) en el entorno de pruebas, y hasta 41,69 GB con batch 64 y entradas de 4.090 tokens.
- Hardware de referencia: Apple M5 Max con 128 GB de memoria unificada, donde el modelo se desarrollo y probo.
- Cabe en Apple Silicon de gama alta con memoria unificada suficiente; no se dan datos de compatibilidad con Mac de menor RAM.
- En GPU NVIDIA con CUDA no es la via nativa de esta conversion (MLX es para Apple Silicon); no se especifican GPUs NVIDIA recomendadas para este build.
- Despliegue: libreria `nemotron-mlx` (pip desde GitHub), servidor local `python -m nemotron_mlx.server` con endpoints `/v1/embeddings` y `/v1/rerank`; construido sobre MLX, mlx-lm y mlx-vlm. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta conversion.
- Latencia y throughput (texto, 506 tokens): 5,97 docs/s y 3.019 tokens/s con batch 1; 5,1 docs/s y 2.579 tokens/s con batch 64. Para entradas de 4.090 tokens: 0,55-0,56 docs/s y ~2.250 tokens/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| netprojects/Nemotron-3.5-Embed-8B-mlx-8bit (este build) | 8B | 32.768 tokens | OpenMDW 1.1 | MLX safetensors, 8-bit | Apple Silicon; multimodal texto+imagen; Matryoshka |
| nvidia/Nemotron-3.5-Embed-8B-BF16 | 8B | 32.768 tokens | OpenMDW 1.1 | safetensors BF16 | Modelo original de NVIDIA; referencia en float32; nDCG@10 = 0,7736 en ViDoRe v3 |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible | Apache-2.0 | safetensors BF16 | Modelo base sobre el que se construye el Nemotron; no es un modelo de embeddings |
| Otros modelos de embeddings de 8B | no disponible | no disponible | no disponible | no disponible | No hay datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- Idioma: solo ingles (`en`); el rendimiento en castellano u otros idiomas no esta documentado.
- Es un modelo de embeddings, no generativo: no admite instrucciones, tool calling ni generacion de texto.
- Reducir la dimension Matryoshka degrada la precision de forma medible: de 0,7730 nDCG@10 a 0,7459 con 1024 dimensiones y a 0,6688 con 512 dimensiones en ViDoRe v3.
- La cuantizacion a 8 bits introduce una desviacion minima pero no nula frente a la referencia (coseno minimo 0,9990 en imagenes de pagina, con solapamiento top-10 de 0,95).
- Se admite como maximo una imagen por documento y un limite de 32.768 tokens; los documentos mas largos deben trocearse, con la perdida de recall que ello implica.
- Restricciones de licencia: el modelo se distribuye bajo OpenMDW License Agreement 1.1; es necesario revisar el archivo `LICENSE` y `NOTICE` (parte Apache-2.0 del modelo base) ante de usarlo comercialmente.
- Este repositorio no esta afiliado a NVIDIA; cualquier incidencia de la conversion debe reportarse a NetProjects, no a NVIDIA.
- Los datos de rendimiento se midieron en un solo equipo (Apple M5 Max, 128 GB) y en una configuracion concreta; el throughput en otra maquina puede diferir.
- No se dispone de documentacion sobre sesgos, riesgo de alucinacion (no aplica de forma directa a un modelo de embeddings) ni sobre el dataset de entrenamiento del modelo base.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Nemotron-3.5-Embed-8B-mlx-8bit
- Modelo base de NVIDIA: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Modelo base Apache-2.0 (Ministral): https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16
- Codigo y libreria de inferencia: https://github.com/internet-projects/nemotron-retrieval-mlx
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Coleccion de builds MLX de NetProjects: https://huggingface.co/collections/netprojects/netprojects-mlx-builds-6ae3b2683a59a1b4fc4c0c3a
- Perfil del autor en Hugging Face: https://huggingface.co/netprojects
- Sitio del autor: https://netprojects.com
- Licencia OpenMDW 1.1 (archivo LICENSE del repo): https://huggingface.co/netprojects/Nemotron-3.5-Embed-8B-mlx-8bit/blob/main/LICENSE
