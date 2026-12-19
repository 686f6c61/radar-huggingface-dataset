# netprojects/Nemotron-3.5-Embed-1B-MLX-bf16

## Resumen

Nemotron-3.5-Embed-1B-MLX-bf16 es una conversion a formato MLX del modelo de embeddings NVIDIA Nemotron-3.5-Embed-1B-BF16, realizada por NetProjects para su ejecucion en Apple Silicon. Se trata de un modelo de recuperacion de informacion (retrieval) que proyecta consultas de texto y documentos (ya sean texto o imagenes de pagina) en un mismo espacio vectorial, lo que permite busqueda semantica multimodal con un unico modelo.

El modelo deriva de la arquitectura mistral3 (etiqueta de Hugging Face) y cuenta con 1.554.710.528 parametros en pesos completos. Soporta hasta 32.768 tokens de contexto, una imagen por documento y vectores Matryoshka (reduccion de dimensionalidad configurable, por ejemplo a 512 o 1024 dimensiones) para ajustar el coste de almacenamiento e indexacion. La licencia es OpenMDW 1.1, propiedad de NVIDIA, y el modelo base esta construido sobre mistralai/Ministral-3-3B-Instruct-2512-BF16 (Apache-2.0).

Su relevancia actual reside en que ofrece recuperacion multimodal (texto e imagen de pagina) con calidad comparable a la version original de NVIDIA en transformers (coseno minimo de 0.9999 frente a la referencia) y con un rendimiento medido en Apple Silicon de hasta 59,2 documentos por segundo en entradas de 506 tokens. Esta orientado exclusivamente a ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | mistral3 (transformer multimodal con torre de lenguaje y encoder de vision) |
| Parametros totales | 1.554.710.528 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | bf16 (esta build); pesos de vision y proyector en bf16; normas, mean pooling y normalizacion L2 en float32 |
| Idiomas soportados | ingles (en) |
| Licencia | OpenMDW 1.1 (NVIDIA); modelo base sobre Ministral-3-3B-Instruct-2512-BF16 (Apache-2.0) |
| Formato de pesos | safetensors (MLX), tamano del repo 3,1 GB |

## Arquitectura y entrenamiento

La arquitectura corresponde a mistral3, un transformer multimodal que combina una torre de lenguaje con un encoder de vision y un proyector para alinear las representaciones visuales con el espacio de texto. El modelo genera embeddings mediante mean pooling y normalizacion L2 calculados en float32 para preservar precision numerica. Soporta vectores Matryoshka, lo que permite truncar la dimensionalidad de salida (por ejemplo a 1024 o 512 dimensiones) con una degradacion controlada del rendimiento.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO en la informacion proporcionada. La build de NetProjects es una conversion de formato: mantiene la torre de lenguaje en bf16, el encoder de vision y el proyector en bf16, y conserva el mismo tokenizador y las mismas entradas que el original (consultas con prefijo `query: …` y documentos con prefijo `passage: …` a traves de la plantilla de chat de NVIDIA). La conversion se realizo desde la revision upstream `e24ca1e346bcc53572bd7bdc02b3e8ebf66c197c`.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion (pipeline feature-extraction).
- Recuperacion multimodal: consultas de texto contra documentos de texto o imagenes de pagina en el mismo espacio vectorial.
- Vectores Matryoshka: reduccion de dimensionalidad configurable (512, 1024, etc.) para equilibrar precision y coste de almacenamiento.
- Soporte de hasta una imagen por documento, con entrada de texto e imagen combinados.
- Contexto de hasta 32.768 tokens por documento.
- Servidor local con API compatible con OpenAI (`/v1/embeddings`) y estilo Cohere/Jina (`/v1/rerank`).
- No dispone de tool calling, modo de razonamiento ni generacion de texto: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica sobre documentacion tecnica: indexar articulos y manuales en ingles y recuperar fragmentos relevantes mediante similitud coseno, aprovechando el contexto de 32.768 tokens para documentos largos.
- Recuperacion sobre PDFs escaneados o paginas renderizadas: al aceptar imagenes de pagina, permite buscar directamente sobre capturas de documentos sin necesidad de OCR previo.
- Sistemas RAG (generacion aumentada por recuperacion): generar embeddings de chunks de texto y de imagenes de figuras o graficos para alimentar un LLM generador con contexto recuperado.
- Reranking de resultados de busqueda: el servidor incluye un endpoint `/v1/rerank` para reordenar candidatos recuperados por un buscador lexico o vectorial.
- Indexacion con presupuesto de almacenamiento limitado: usar vectores Matryoshka de 512 dimensiones (nDCG@10 de 0.7286 en ViDoRe v3 CS) para reducir el tamano del indice a costa de una perdida moderada de precision.
- Busqueda cientifica de literatura: el modelo obtiene nDCG@10 de 0.7501 en SciFact (BEIR) con 300 consultas y 5.183 abstracts, adecuado para recuperacion de articulos academicos en ingles.
- Despliegue local en estaciones de trabajo Apple Silicon: ejecucion en Mac con MLX sin GPU dedicada, con un consumo de memoria medido de 2,64 GB en batch 1 para entradas de 506 tokens.

## Benchmarks y rendimiento

Resultados medidos en esta build (referencia: codigo de transformers de NVIDIA en float32):

| Test | Entradas | Coseno a NVIDIA (min / mean) | Mismo top-1 | Solapamiento top-10 |
|---|---|---|---|---|
| SciFact (consultas y abstracts) | 200 | 0.9999 / 1.0000 | 40/40 | 1.00 |
| Documentos largos (4K+ tokens) e imagenes de pagina | 52 (3 largos, 8 imagen) | 0.9999 / 1.0000 | 10/10 | 1.00 |

Recuperacion de imagenes de pagina, ViDoRe v3 Computer Science (ingles), 1.360 imagenes de pagina, nDCG@10:

| Configuracion | nDCG@10 | Recall@100 |
|---|---|---|
| Esta build | 0.7645 | 0.9717 |
| Puntuacion publicada de NVIDIA (MTEB, modelo original) | 0.7642 | no disponible |
| Esta build, Matryoshka 1024-d | 0.7561 | no disponible |
| Esta build, Matryoshka 512-d | 0.7286 | no disponible |

Recuperacion de texto, SciFact (BEIR), conjunto de test completo (300 consultas, 5.183 abstracts): nDCG@10 de 0.7501 y Recall@100 de 0.96.

Velocidad (texto), documentos por segundo:

| Tokens por entrada | Batch | Docs/s | Tokens/s | Memoria pico |
|---|---|---|---|---|
| 506 | 1 | 46,7 | 23.629 | 2,64 GB |
| 506 | 16 | 59,2 | 29.956 | 3,16 GB |
| 506 | 64 | 56,25 | 28.462 | 4,47 GB |
| 4090 | 1 | 3,94 | 16.124 | 2,95 GB |
| 4090 | 16 | 3,99 | 16.307 | 6,7 GB |
| 4090 | 64 | 3,93 | 16.087 | 19,97 GB |

## Requisitos de hardware

- VRAM/memoria estimada: 2,64 GB en batch 1 con entradas de 506 tokens; 3,16 GB en batch 16; 4,47 GB en batch 64. El tamano del repo es de 3,1 GB (pesos bf16).
- GPU recomendadas: Apple Silicon (build y pruebas realizadas en Apple M5 Max de 128 GB); en el caso de NVIDIA, los datos de la model card etiquetan una fila como "4090" con 2,95 GB (batch 1), 6,7 GB (batch 16) y 19,97 GB (batch 64).
- Cabe en GPU de consumo: si, la build esta pensada para Apple Silicon; en RTX 4090 los consumos medidos van de 2,95 GB a 19,97 GB segun batch.
- Opciones de despliegue: libreria MLX (`mlx-lm`, `mlx-vlm`), paquete `nemotron-retrieval-mlx` y servidor local (`python -m nemotron_mlx.server`) con endpoints `/v1/embeddings` y `/v1/rerank`. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 46,7 docs/s (batch 1) y 59,2 docs/s (batch 16) en Apple Silicon con entradas de 506 tokens; 3,94-3,99 docs/s en la fila etiquetada como 4090.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron-3.5-Embed-1B-MLX-bf16 (esta build) | 1.554.710.528 | 32.768 tokens | Si (texto + imagen de pagina) | OpenMDW 1.1 | MLX safetensors |
| nvidia/Nemotron-3.5-Embed-1B-BF16 (original) | 1.554.710.528 (mismos pesos) | 32.768 tokens | Si | OpenMDW 1.1 | transformers (bf16) |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 (modelo base) | no disponible | no disponible | no disponible | Apache-2.0 | safetensors |

No se dispone de datos de otros modelos de embeddings comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de rendimiento multilingue en la informacion disponible.
- Es un modelo de embeddings, no de generacion: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Admite como maximo una imagen por documento.
- La licencia OpenMDW 1.1 es de NVIDIA y no es una licencia permisiva estandar; conviene revisar sus terminos antes de uso comercial en produccion.
- Esta build es una conversion de terceros (NetProjects) no afiliada a NVIDIA; la responsabilidad sobre los pesos recae en el modelo original.
- Los vectores Matryoshka reducidos pierden precision (nDCG@10 baja de 0.7645 a 0.7286 al pasar de dimensionalidad completa a 512-d en ViDoRe v3 CS).
- No se dispone de informacion sobre sesgos, tasas de alucinacion (no aplica directamente a un modelo de embeddings) ni sobre el dataset de entrenamiento.
- El rendimiento medido en Apple Silicon no es extrapolable a otras plataformas sin medicion propia.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/netprojects/Nemotron-3.5-Embed-1B-MLX-bf16
- Modelo original de NVIDIA: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16
- Codigo de conversion y servidor: https://github.com/internet-projects/nemotron-retrieval-mlx
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Coleccion de builds MLX de NetProjects: https://huggingface.co/collections/netprojects/netprojects-mlx-builds-6ae3b2683a59a1b4fc4c0c3a
- Todos los modelos de NetProjects: https://huggingface.co/netprojects
- NetProjects: https://netprojects.com
