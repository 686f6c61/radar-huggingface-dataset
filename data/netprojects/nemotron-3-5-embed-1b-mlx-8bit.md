# netprojects/Nemotron-3.5-Embed-1B-mlx-8bit

## Resumen

Nemotron-3.5-Embed-1B-MLX-8bit es la conversion a MLX, para Apple Silicon, del modelo de embeddings de NVIDIA `nvidia/Nemotron-3.5-Embed-1B-BF16`. La build la mantiene NetProjects (sin afiliacion con NVIDIA) y cuantiza a 8 bits unicamente la torre de lenguaje, dejando el codificador visual y el proyector en bf16. El resultado es un repositorio de 2,0 GB (2,1 GB de tamano total de repo) que ocupa bastante menos que el original en BF16 y mantiene practicamente identica la salida de embeddings.

El modelo resuelve retrieval multimodal de un solo espacio vectorial: consultas de texto frente a documentos de texto o imagenes de pagina (paginas escaneadas, figuras, graficos). Admite hasta 32.768 tokens por documento, un vector por documento y pooling con normalizacion L2, ademas de truncado Matryoshka a 1024, 512 u otras dimensiones inferiores. Su relevancia practica ahora es que permite ejecutar retrieval de documentos e imagenes localmente en portatiles y estaciones con chip Apple, con un servidor compatible con `/v1/embeddings` y `/v1/rerank` sin salir del portatil.

Al estar construido sobre MLX y depender del paquete `nemotron-retrieval-mlx`, no es un GGUF generico ni un drop-in en vLLM o TGI: el publico objetivo es quien desarrolla sobre macOS con Metal. Los benchmarks publicados por NetProjects muestran nDCG@10 de 0,7643 en ViDoRe v3 Computer Science frente al 0,7642 del original, y 0,7518 en SciFact (BEIR).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje tipo Mistral + codificador visual y proyector), heredada de Ministral-3-3B-Instruct-2512-BF16 y convertida a MLX |
| Parametros totales | ~1B en el modelo base (`Nemotron-3.5-Embed-1B`); recuento sin verificar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens por documento |
| Tipos de cuantizacion | Torre de lenguaje en 8 bits affine con group size 64; vision encoder, proyector, norms, mean pooling y normalizacion L2 en bf16/float32 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW License Agreement 1.1 (`openmdw-1.1`), con aviso adicional sobre la base Apache-2.0 (Ministral-3-3B-Instruct-2512-BF16) |
| Formato de pesos | Safetensors en formato MLX (libreria `mlx`) |
| Tamano del repo | 2,1 GB (build reportada de 2,0 GB) |
| Pipeline | `feature-extraction` (embeddings, sentence-similarity, retrieval) |
| Dimension de embedding | No disponible como valor fijo; soporta truncado Matryoshka (1024, 512 y menores) |
| Entradas | Texto con prefijos `query: ` y `passage: ` via plantilla de chat de NVIDIA; una imagen por documento |
| Revision upstream | `e24ca1e346bcc53572bd7bdc02b3e8ebf66c197c` |

## Arquitectura y entrenamiento

La build es una conversion de formato y precision, no un reentrenamiento: no hay datos de entrenamiento propios de NetProjects. El modelo original de NVIDIA deriva de `mistralai/Ministral-3-3B-Instruct-2512-BF16` (Apache-2.0), de ahi su arquitectura de transformer multimodal con torre de lenguaje Mistral y torre de vision. La build cuantiza esa torre de lenguaje a 8 bits con cuantizacion affine y group size 64, mientras que el codificador visual, el proyector, las capas de normalizacion, el mean pooling y la normalizacion L2 se mantienen en bf16 o float32 para no degradar la geometria del espacio vectorial.

El modelo produce embeddings normalizados L2, con un unico vector por documento, y admite truncado Matryoshka, de modo que se pueden usar 1024 o 512 dimensiones sin reentrenar. La tokenizacion es identica a la del original en todas las entradas probadas. No hay informacion disponible sobre el corpus de entrenamiento, el numero de tokens vistos, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada; esos detalles corresponden a la model card de NVIDIA del modelo base.

## Capacidades

- Generacion de embeddings para retrieval: consultas de texto y documentos de texto o imagen de pagina comparten el mismo espacio vectorial.
- Busqueda multimodal: una imagen de pagina por documento, util para paginas escaneadas, figuras y graficos.
- Truncado Matryoshka: vectores de 1024, 512 o dimensiones menores sin reentrenar.
- Ventana de hasta 32.768 tokens por documento, apta para documentos largos (se han probado entradas de 4.000+ tokens).
- Normalizacion L2 de salida, de modo que el producto escalar equivale a similitud coseno.
- Servidor local con API estilo OpenAI (`/v1/embeddings`) y estilo Cohere/Jina (`/v1/rerank`), con imagenes aceptadas como data URL o base64.
- El modelo subyacente soporta `query: ` y `passage: ` mediante plantilla de chat de NVIDIA, lo que separa consultas y documentos.
- Idiomas: solo ingles, tanto en consultas como en documentos.
- No se ha documentado soporte de tool calling, agentes ni modo de razonamiento: es un modelo de extraccion de caracteristicas, no un generador conversacional.

## Casos de uso

- Busqueda documental local en macOS: indexar PDFs y abstracts en un buceador con el servidor de `nemotron_mlx.server` en el puerto 8095 y consultar con `/v1/embeddings`, aprovechando la ventana de 32.768 tokens para documentos largos sin fragmentar en exceso.
- Retrieval de paginas escaneadas: indexar paginas de manuales, informes o articulos como imagenes y recuperar por consulta de texto, con la misma torre que procesa texto e imagen.
- Investigacion academica: buscar en colecciones tipo SciFact (BEIR) con nDCG@10 de 0,7518, o sobre corpus propios de articulos con Recall@100 de 0,96 en ese conjunto.
- Reranking en pipelines de RAG: usar el endpoint `/v1/rerank` para reordenar los top-k devueltos por un recuperador rapido, sin salir del entorno local de Apple Silicon.
- Prototipado de indices comprimidos: usar vectores Matryoshka de 512 dimensiones (nDCG@10 de 0,7277 en ViDoRe v3 CS frente a 0,7643 con dimensionalidad completa) para reducir memoria y latencia cuando se acepta una perdida de calidad controlada.
- Busqueda en catalogo tecnico con figuras: indexar fichas de producto con texto y graficos, y consultar con preguntas en lenguaje natural, dado que la build procesa imagenes con `{"image": ...}` o `{"text": ..., "image": ...}`.
- Deduplicacion y agrupacion semantica por similitud coseno de vectores normalizados, en conjuntos solo en ingles.
- Evaluacion local rapida de un recuperador antes de mover el indice a un backend de servidor de produccion, gracias al servidor con API compatible.

## Benchmarks y rendimiento

Resultados medidos por NetProjects sobre esta build. La referencia es el codigo de transformers de NVIDIA ejecutado en float32.

| Test | Entradas | Coseno frente a NVIDIA (min / media) | Mismo top-1 | Solape top-10 |
|---|---|---|---|---|
| SciFact queries y abstracts | 200 | 0,9997 / 0,9999 | 40/40 | 0,99 |
| Documentos largos (4K+ tokens) e imagenes de pagina | 52 (3 largos, 8 imagen) | 0,9996 / 0,9999 | 10/10 | 0,99 |

| Metrica | nDCG@10 | Recall@100 |
|---|---|---|
| Esta build, ViDoRe v3 Computer Science (EN, 1.360 imagenes, rev. `fb7fb69`) | 0,7643 | 0,9719 |
| Puntuacion publicada de NVIDIA (MTEB, modelo original) | 0,7642 | — |
| Esta build, Matryoshka 1024-d | 0,7552 | — |
| Esta build, Matryoshka 512-d | 0,7277 | — |
| Esta build, SciFact (BEIR, 300 queries, 5.183 abstracts) | 0,7518 | 0,96 |

Rendimiento (texto; medido con los demas servidores de modelos detenidos; hardware de medida: Apple M5 Max de 128 GB segun la model card):

| Tokens por entrada | Batch | Docs/s | Tokens/s | Memoria pico |
|---|---|---|---|---|
| 506 | 1 | 40,32 | 20.404 | 1,75 GB |
| 506 | 16 | 53,32 | 26.978 | 2,09 GB |
| 506 | 64 | 42,38 | 21.445 | 3,4 GB |
| 4090 | 1 | 3,65 | 14.944 | 2,03 GB |
| 4090 | 16 | 3,79 | 15.490 | 5,64 GB |
| 4090 | 64 | 3,73 | 15.275 | 18,9 GB |

## Requisitos de hardware

- VRAM/RAM unificada estimada: la memoria pico medida es de 1,75 GB con batch 1 y entradas de 506 tokens, 2,09 GB con batch 16 y 3,4 GB con batch 64. Con documentos de 4.090 tokens, la memoria pico sube a 2,03 GB (batch 1), 5,64 GB (batch 16) y 18,9 GB (batch 62/64).
- GPU recomendadas: Apple Silicon con Metal (la build se probo en un M5 Max de 128 GB). En el repositorio no se indica compatibilidad con GPU CUDA; los numeros de "4090" de la tabla corresponden al tamaño de entrada, no a una GPU Nvidia.
- Cabe en GPU de consumo: si, en cualquier Mac con Apple Silicon con al menos 2-3 GB de memoria disponible para el proceso, incluso en batches pequenos.
- Despliegue: libreria `mlx` mediante el paquete `nemotron-retrieval-mlx` (import `nemotron_mlx.Embedder`) y servidor integrado `python -m nemotron_mlx.server --embed netprojects/Nemotron-3.5-Embed-1B-MLX-8bit --port 8095`. No hay instrucciones publicadas para vLLM, llama.cpp, Ollama o TGI.
- Throughput: 40,32 docs/s con batch 1 y 53,32 docs/s con batch 16 para entradas de 506 tokens; con entradas largas cae a 3,65-3,79 docs/s. Latencia por documento no publicada de forma explicita.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado en esta informacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Nemotron-3.5-Embed-1B-mlx-8bit | ~1B (recuento sin verificar) | 32.768 tokens | ViDoRe v3 CS nDCG@10 0,7643; SciFact 0,7518 | OpenMDW 1.1 | Hugging Face, formato MLX, 162 descargas |
| nvidia/Nemotron-3.5-Embed-1B-BF16 | ~1B (recuento sin verificar) | 32.768 tokens | ViDoRe v3 CS nDCG@10 0,7642 | OpenMDW 1.1 | Hugging Face, BF16 |
| Ministral-3-3B-Instruct-2512-BF16 | 3B (modelo base de la torre) | No disponible | No disponible | Apache-2.0 | Hugging Face |

No hay datos disponibles en esta informacion para comparar con otros modelos de embeddings de la competencia (por ejemplo, de la familia Qwen o BGE) en el mismo benchmark.

## Limitaciones y advertencias

- Solo ingles: el campo de idiomas de la model card y las etiquetas indican `en`. No hay datos sobre comportamiento en castellano ni en otros idiomas.
- Retrieval multimodal limitado: una sola imagen por documento; no se documenta soporte de video ni de multiples imagenes por passsage.
- No es un modelo generativo: la tarea `feature-extraction` y el uso de `query: ` y `passage: ` lo limitan a embeddings, no a respuestas en lenguaje natural.
- Depende de MLX y Apple Metal: no hay instrucciones de despliegue en servidores CUDA ni en GPUs Nvidia, lo que restringe su uso a entornos macOS.
- Cuantizacion: la torre de lenguaje en 8 bits reduce precision. La comparacion con el original muestra cosenos de 0,9996-0,9999 y solape top-10 de 0,99, pero con Matryoshka a 512 dimensiones el nDCG@10 baja de 0,7643 a 0,7277 en ViDoRe v3 CS.
- El truncado Matryoshka a 512 o menos dimensiones respecto a 1024 reduce calidad (0,7277 frente a 0,7552); hay que medir el impacto en el corpus propio.
- Licencia OpenMDW 1.1: es una licencia propia de NVIDIA que hay que revisar para uso comercial; el aviso de la model card indica que la base es Apache-2.0 (Ministral-3-3B-Instruct-2512-BF16) y que existe un archivo `NOTICE` con atribuciones.
- El recuento de parametros no esta verificado y no debe use para inferiramiento de VRAM: las estimaciones de memoria de la model card son las medidas reales.
- Conversion no oficial: NetProjects no esta afiliado a NVIDIA y el codigo de inferencia (`nemotron-retrieval-mlx`) es un proyecto externo; la reproducibilidad depende de la revision upstream `e24ca1e346bcc53572bd7bdc02b3e8ebf66c197c`.
- Sin descargas ni likes relevantes (0 likes, 162 descargas): comunidad de uso muy limitada y menos validacion independiente.
- Riesgo de alucinacion de metadatos en busqueda: si se incluye texto largos o imagenes de baja calidad, la similitud semantica puede devolver resultados plausibles pero no pertinentes; se recomienda validar con un reranker o con top-k controlado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-3.5-Embed-1B-mlx-8bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16
- Repositorio del codigo: https://github.com/internet-projects/nemotron-retrieval-mlx
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Coleccion de builds MLX de NetProjects: https://huggingface.co/collections/netprojects/netprojects-mlx-builds-6ae3b2683a59a1b4fc4c0c3a
- Todos los modelos del autor: https://huggingface.co/netprojects
- NetProjects: https://netprojects.com
- Licencia OpenMDW 1.1: archivo `LICENSE` en el repositorio del modelo
