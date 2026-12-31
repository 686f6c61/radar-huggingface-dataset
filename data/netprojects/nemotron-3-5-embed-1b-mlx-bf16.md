# netprojects/Nemotron-3.5-Embed-1B-mlx-bf16

## Resumen

Nemotron-3.5-Embed-1B es un modelo de embeddings de NVIDIA disenado para recuperacion de informacion (retrieval), capaz de proyectar consultas de texto y documentos de texto o imagenes de pagina en un mismo espacio vectorial. Esta ficha cubre la conversion a MLX realizada por NetProjects para Apple Silicon, que mantiene la torre de lenguaje y el codificador de vision en bf16 y reproduce el comportamiento del modelo original.

El modelo resuelve el problema de la busqueda multimodal y de documentos largos: admite hasta 32.768 tokens de contexto, una imagen por documento y vectores de dimensionalidad reducible mediante Matryoshka, lo que permite ajustar el coste de almacenamiento e indexacion sin reentrenar. Su relevancia actual radica en que permite ejecutar retrieval de calidad sobre hardware de consumo de Apple (probado en un M5 Max de 128 GB) con una huella de memoria de 2,64-4,47 GB en texto.

La arquitectura es de tipo mistral3 (transformer multimodal con torre de texto y codificador de vision), con 1.554.710.528 parametros totales. La licencia es OpenMDW 1.1 y el modelo base es nvidia/Nemotron-3.5-Embed-1B-BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal mistral3 (torre de lenguaje + codificador de vision + proyector) |
| Parametros totales | 1.554.710.528 (1,55 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 32.768 tokens |
| Tipos de cuantizacion | bf16 (build MLX); no se documentan otras variantes en esta build |
| Idiomas soportados | en (ingles) |
| Licencia | openmdw-1.1 (OpenMDW License Agreement v1.1) |
| Formato de pesos | safetensors (formato MLX, libreria mlx) |
| Tamano del repositorio | 3,1 GB (build de 3,0 GB) |
| Tipo de pipeline | feature-extraction (embeddings) |
| Tarea | sentence-similarity, retrieval multimodal |

## Arquitectura y entrenamiento

Se trata de un modelo de embeddings de arquitectura mistral3, segun los tags del repositorio, estructurado en dos torres: una torre de lenguaje y un codificador de vision con proyector, ambos en bf16. La recuperacion se basa en normas por token, mean pooling y normalizacion L2 calculadas en float32, lo que garantiza que las similitudes coseno sean estables. El modelo procesa consultas con el prefijo `query: …` y documentos con `passage: …` a traves de la plantilla de chat de NVIDIA, admitiendo una imagen por documento.

La build MLX conserva la precision original del codificador de vision, del proyector, de las normas y de las operaciones de pooling y normalizacion; solo cambia el formato de los pesos. Se convirtio desde la revision upstream `e24ca1e346bcc53572bd7bdc02b3e8ebf66c197c` y la tokenizacion es identica a la original en todas las entradas probadas. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. El modelo base de la linea es mistralai/Ministral-3-3B-Instruct-2512-BF16 (Apache-2.0), segun el NOTICE del repositorio.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion (retrieval).
- Embeddings multimodales: consultas de texto contra documentos de texto o imagenes de pagina en un mismo espacio vectorial.
- Soporte de documentos largos, hasta 32.768 tokens.
- Matryoshka: truncado de vectores a dimensiones menores (probado con 1024 y 512 dimensiones) para reducir costes de indexacion.
- Normalizacion L2 de los vectores, de modo que el producto escalar equivale a similitud coseno.
- Reranking: el servidor local expone un endpoint `/v1/rerank` al estilo Cohere/Jina.
- Servidor local con API compatible con OpenAI (`/v1/embeddings`) y soporte de imagenes como data URLs o base64.
- Un unico idioma declarado: ingles.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar manuales y articulos largos (hasta 32.768 tokens por documento) y recuperar fragmentos relevantes mediante similitud coseno, sin trocear agresivamente.
- Recuperacion sobre paginas escaneadas o PDF: el modelo acepta imagenes de pagina directamente, de modo que se puede construir un indice vectorial de documentos escaneados sin OCR previo.
- RAG multimodal: alimentar un pipeline de generacion aumentada con fragmentos de texto e imagenes de figuras o graficos, usando el endpoint `/v1/embeddings` para la fase de recuperacion.
- Reranking de resultados: tras una recuperacion inicial por palabra clave o BM25, reordenar los candidatos con el endpoint `/v1/rerank` para mejorar la precision de los primeros resultados.
- Clonacion de busqueda a bajo coste en Mac: ejecutar la indexacion y la consulta en un portatil Apple Silicon con 2,6-4,5 GB de memoria en texto, evitando servidores GPU dedicados para prototipos y desarrollos locales.
- Evaluacion y prototipado de sistemas de recuperacion: reproducir puntuaciones de benchmarks (nDCG@10 en SciFact y ViDoRe v3) en local antes de desplegar en produccion.
- Reduccion de almacenamiento en indices vectoriales: usar vectores Matryoshka de 512 dimensiones para indices mas pequenos con una perdida medida de 0,03-0,04 en nDCG@10 en ViDoRe v3.

## Benchmarks y rendimiento

Resultados medidos en esta build frente al codigo de referencia de NVIDIA en float32:

| Prueba | Entradas | Coseno minimo / medio | Top-1 identico | Solapamiento top-10 |
|---|---|---|---|---|
| SciFact (consultas y resumenes) | 200 | 0,9999 / 1,0000 | 40/40 | 1,00 |
| Documentos largos (4K+ tokens) e imagenes de pagina | 52 (3 largos, 8 imagenes) | 0,9999 / 1,0000 | 10/10 | 1,00 |

Recuperacion de imagenes de pagina, ViDoRe v3 Computer Science (ingles, 1.360 imagenes, revision `fb7fb69`):

| Variante | nDCG@10 | Recall@100 |
|---|---|---|
| Esta build | 0,7645 | 0,9717 |
| Puntuacion publicada por NVIDIA (MTEB) | 0,7642 | no disponible |
| Esta build, Matryoshka 1024 d | 0,7561 | no disponible |
| Esta build, Matryoshka 512 d | 0,7286 | no disponible |

Recuperacion de texto, SciFact (BEIR): conjunto completo de 300 consultas y 5.183 resumenes, nDCG@10 de 0,7501 y Recall@100 de 0,96.

Velocidad en texto (documentos por segundo, con el resto de servidores detenidos):

| Tokens por entrada | Lote | Docs/s | Tokens/s | Memoria pico |
|---|---|---|---|---|
| 506 | 1 | 46,7 | 23.629 | 2,64 GB |
| 506 | 16 | 59,2 | 29.956 | 3,16 GB |
| 506 | 64 | 56,25 | 28.462 | 4,47 GB |
| 4090 | 1 | 3,94 | 16.124 | 2,95 GB |
| 4090 | 16 | 3,99 | 16.307 | 6,7 GB |
| 4090 | 64 | 3,93 | 16.087 | 19,97 GB |

## Requisitos de hardware

- VRAM/memoria estimada en inferencia de texto: 2,64 GB de pico con lote 1 y 506 tokens; 3,16 GB con lote 16; 4,47 GB con lote 64. Para entradas de 4.096 tokens: 2,95 GB (lote 1), 6,7 GB (lote 16) y 19,97 GB (lote 64).
- Hardware probado: Apple M5 Max de 128 GB con MLX; el rendimiento de 59,2 docs/s (lote 16, 506 tokens) se midio en esta configuracion.
- Caben en GPU de consumo: si, al menos en Apple Silicon mediante MLX; los requisitos exactos de una GPU NVIDIA no se detallan, aunque la memoria pico medida con lote 1 (2,64-2,95 GB) sugiere que cabe en GPU consumer de 8 GB o mas.
- Opciones de despliegue: libreria MLX (`mlx-lm`, `mlx-vlm`) con el paquete `internet-projects/nemotron-retrieval-mlx`; servidor local con `python -m nemotron_mlx.server` en el puerto 8095. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: 46,7 docs/s y 23.629 tokens/s (lote 1, 506 tokens); 59,2 docs/s y 29.956 tokens/s (lote 16); 56,25 docs/s y 28.472 tokens/s (lote 64).

## Comparativa con modelos similares

No se han proporcionado datos de OTROS modelos de embeddings en la informacion disponible, por lo que la comparativa numerica no esta disponible.

| Aspecto | Nemotron-3.5-Embed-1B (esta build) | Alternativa de texto puro | Alternativa de vision |
|---|---|---|---|
| Parametros | 1,55 mil millones | no disponible | no disponible |
| Contexto | 32.768 tokens | no disponible | no disponible |
| Multimodal | si (una imagen por documento) | no disponible | no disponible |
| Licencia | OpenMDW 1.1 | no disponible | no disponible |
| Rendimiento | nDCG@10 0,7501 en SciFact | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles de forma declarada; el rendimiento en castellano u otros idiomas no esta medido.
- No esta afiliado a NVIDIA: la calidad del modelo es responsabilidad del modelo base y esta build solo cambia el formato.
- La licencia OpenMDW 1.1 impone condiciones de uso; debe revisarse el archivo LICENSE antes de un uso comercial.
- Riesgo de alucinacion: como modelo de embeddings no genera texto, pero la recuperacion puede devolver documentos irrelevantes si las consultas quedan fuera de distribucion.
- La tokenizacion y el comportamiento se validaron con revisiones concretas del modelo base; cambios en el upstream pueden no estar reflejados.
- No se documentan cuantizaciones mas alla de bf16 en esta build, lo que limita el ahorro de memoria en hardware muy justo.
- La dimensionalidad Matryoshka reduce el nDCG@10 (0,7286 a 512 d frente a 0,7645 con dimensionalidad completa en ViDoRe v3), por lo que exige evaluar el compromiso calidad-almacenamiento.
- El servidor local es de proposito general y no se documentan garantias de concurrencia ni de despliegue en produccion.
- Los tiempos medidos son con el resto de servidores detenidos y en un unico hardware, por lo que no son extrapolables a otras configuraciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-3.5-Embed-1B-mlx-bf16
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16
- Repositorio de codigo: https://github.com/internet-projects/nemotron-retrieval-mlx
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Web de NetProjects: https://netprojects.com
- Coleccion de builds MLX de NetProjects: https://huggingface.co/collections/netprojects/netprojects-mlx-builds-6ae3b2683a59a1b4fc4c0c3a
- Perfil de NetProjects en Hugging Face: https://huggingface.co/netprojects
