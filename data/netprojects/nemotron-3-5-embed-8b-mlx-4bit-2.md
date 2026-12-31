# netprojects/Nemotron-3.5-Embed-8B-MLX-4bit

## Resumen

Nemotron-3.5-Embed-8B-MLX-4bit es una conversion a MLX (Apple Silicon) del modelo de embeddings NVIDIA Nemotron-3.5-Embed-8B-BF16, realizada por NetProjects. El modelo original es un embedding multimodal para recuperacion (retrieval): genera vectores normalizados para consultas de texto y para documentos que pueden ser texto o imagenes de pagina, de modo que ambos caen en el mismo espacio vectorial. La torre de lenguaje se ha cuantizado a 4 bits (cuantizacion afin, grupo de 64), mientras que el codificador de vision, el proyector, las normalizaciones, el mean pooling y la normalizacion L2 se mantienen en precision original.

El modelo base se anuncia como un modelo de 8.000 millones de parametros construido sobre mistralai/Ministral-3-8B-Instruct-2512-BF16 (Apache-2.0). El build de MLX ocupa 5,0 GB (repo de 5,4 GB), acepta entradas de hasta 32.768 tokens y soporta vectores Matryoshka (reduccion de dimensionalidad sin reentrenar). Es relevante porque permite ejecutar un modelo de embeddings de calidad de produccion, con vision y ventana larga, sobre hardware Apple Silicon con memoria unificada, sin depender de CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje Mistral3 + codificador de vision y proyector), orientado a embeddings |
| Parametros totales | 8B (segun nomenclatura del modelo base); recuento no verificado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | Torre de lenguaje en 4-bit afin (grupo 64); vision, proyector, norms y pooling en bf16/float32 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW License Agreement 1.1 (licencia de NVIDIA) |
| Formato de pesos | safetensors (formato MLX); repo 5,4 GB, build 5,0 GB |

## Arquitectura y entrenamiento

El modelo es un modelo de embeddings (pipeline feature-extraction) basado en la arquitectura Mistral3, derivado de NVIDIA Nemotron-3.5-Embed-8B-BF16. El build original combina una torre de lenguaje con un codificador de vision y un proyector para manejar imagenes de pagina (documentos escaneados) ademas de texto. Las consultas se formatean con el prefijo `query:` y los documentos con `passage:` usando la plantilla de chat de NVIDIA; se admite una imagen por documento. Los vectores se obtienen mediante mean pooling y normalizacion L2 en float32. El modelo soporta embeddings Matryoshka (se pueden truncar las dimensiones de salida, p. ej. a 1024 o 512).

No se proporcionan datos de entrenamiento (numero de tokens, composicion del dataset, si hubo RLHF/DPO) en la informacion disponible. La conversion a MLX solo cambia el formato y la precision: la tokenizacion es identica a la del original en todas las entradas probadas y los pesos se convirtieron desde la revision upstream `781e779ee4ca9c2d2a4f38321993556baeab49a1`.

## Capacidades

- Generacion de embeddings de texto para recuperacion y similitud semantica (sentence-similarity).
- Embeddings multimodales: consultas de texto contra documentos de texto o imagenes de pagina; un documento puede combinar texto e imagen.
- Recuperacion de documentos largos: soporta entradas de hasta 32.768 tokens.
- Vectores Matryoshka: permite reducir la dimensionalidad (por ejemplo a 1024 o 512) manteniendo calidad util.
- Reranking: el servidor incluido expone un endpoint `/v1/rerank` con formato Cohere/Jina, ademas de `/v1/embeddings` de estilo OpenAI.
- Salida L2-normalizada; similitud coseno mediante producto matricial (`q @ docs.T`).
- Capacidad multilingue: no disponible (solo ingles).

## Casos de uso

- Recuperacion de documentos escaneados (RAG sobre PDFs): el modelo indexa imagenes de pagina directamente y permite queries de texto contra ellas; adecuado para archivos historicos o informes escaneados donde el OCR es costoso.
- Busqueda semantica en base documental tecnica en ingles: embeddings de hasta 32.768 tokens permiten indexar documentos largos sin trocear agresivamente, reduciendo perdida de contexto.
- Reranking de resultados de busqueda: el servidor `/v1/rerank` permite reordenar candidatos de un primer retriever para mejorar precision en pipelines RAG.
- Asistente de investigacion cientifica: los resultados medidos en SciFact (nDCG@10 de 0,9080 en un corte de 100 queries) muestran utilidad en recuperacion de literatura cientifica; se usaria para indexar resumenes y articulos.
- Clasificacion y deduplicacion de contenido: comparacion de embeddings con similitud coseno para detectar duplicados o agrupar documentos similares en pipelines de ingesta.
- Recuperacion multimodal de figuras y graficos: embedding de imagenes de paginas o graficos junto con texto (`{"text": "Figure 3", "image": "chart.png"}`) para localizar evidencias visuales por consulta textual.
- Ejecucion local en Mac de desarrollo: gracias al build MLX, un desarrollador puede ejecutar indexacion y busqueda sobre Apple Silicon (probado en M5 Max con 128 GB) mientras mide picos de memoria de 5,04 GB con batch 1.

## Benchmarks y rendimiento

Resultados medidos en este build (referencia: codigo transformers de NVIDIA en float32):

| Test | Entradas | Coseno a NVIDIA (min / media) | Top-1 identico | Solapamiento top-10 |
|---|---|---|---|---|
| SciFact queries y abstracts | 200 | 0,9786 / 0,9836 | 39/40 | 0,95 |
| Documentos largos (4K+ tokens) e imagenes de pagina | 52 (3 largos, 8 imagenes) | 0,9702 / 0,9831 | 10/10 | 0,95 |

ViDoRe v3 Computer Science (ingles), preguntas de texto contra 1.360 imagenes de pagina, nDCG@10:

| Version | nDCG@10 | Recall@100 |
|---|---|---|
| Este build | 0,7732 | 0,9783 |
| Puntuacion publicada de NVIDIA (MTEB, modelo original) | 0,7736 | — |
| Este build, vectores Matryoshka de 1024d | 0,7479 | — |
| Este build, vectores Matryoshka de 512d | 0,6678 | — |

Text retrieval (SciFact, corte BEIR de 100 queries, 1.000 candidatos): nDCG@10 de 0,9080 frente a 0,9134 del original con el mismo codigo.

Rendimiento de velocidad (texto, docs/s):

| Tokens por entrada | Batch | Docs/s | Tokens/s | Memoria pico |
|---|---|---|---|---|
| 506 | 1 | 6,36 | 3.221 | 5,04 GB |
| 506 | 16 | 5,34 | 2.704 | 5,75 GB |
| 506 | 64 | 5,35 | 2.709 | 8,59 GB |
| 4090 | 1 | 0,58 | 2.384 | 5,46 GB |
| 4090 | 16 | 0,58 | 2.379 | 12,78 GB |
| 4090 | 64 | 0,58 | 2.363 | 37,71 GB |

## Requisitos de hardware

- Orientado a Apple Silicon mediante MLX; probado en Apple M5 Max con 128 GB de memoria unificada.
- Memoria pico medida en texto: 5,04 GB (batch 1, 506 tokens), 5,75 GB (batch 16) y 8,59 GB (batch 64).
- Con entradas de 4.096 tokens la memoria pico sube: 5,46 GB (batch 1), 12,78 GB (batch 16) y 37,71 GB (batch 64).
- Cabe en Mac con 16 GB o mas para textos cortos y batch pequeno; para documentos de 4K+ tokens y batches grandes se requiere memoria unificada amplia (32-64 GB o mas).
- No esta pensado para GPU NVIDIA: la unica opcion documentada de despliegue es MLX junto con el paquete `nemotron-retrieval-mlx` (servidor local con `/v1/embeddings` y `/v1/rerank`).
- Rendimiento de referencia: 6,36 docs/s a 506 tokens y 0,58 docs/s a 4.090 tokens (batch 1).
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponibles para este build MLX; para CUDA habria que usar el modelo base en formato transformers.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Cuantizacion | Licencia | Entorno |
|---|---|---|---|---|---|---|
| Nemotron-3.5-Embed-8B-MLX-4bit (este) | 8B | 32.768 tokens | Si (texto + imagen de pagina) | 4-bit MLX | OpenMDW 1.1 | Apple Silicon |
| NVIDIA Nemotron-3.5-Embed-8B-BF16 | 8B | 32.768 tokens | Si | BF16 | OpenMDW 1.1 | Transformers/CUDA |
| otross modelos de embeddings 8B | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han proporcionado datos de modelos comparables adicionales en la informacion disponible.

## Limitaciones y advertencias

- Solo soporta ingles; no hay evidencia de calidad en castellano.
- Es un modelo de embeddings, no generativo: no debe usarse para generacion de texto, razonamiento ni agentes.
- La cuantizacion a 4 bits introduce pequeñas perdidas: coseno medio de 0,9836 en SciFact y caida del nDCG@10 a 0,6678 al truncar a 512 dimensiones Matryoshka.
- La licencia OpenMDW 1.1 es de NVIDIA y puede imponer restricciones de uso; revisar el archivo LICENSE y NOTICE (el modelo base deriva de Ministral-3-8B-Instruct Apache-2.0). No asumir uso comercial sin verificar los terminos.
- Es un build no oficial de NetProjects, no afiliado a NVIDIA; la calidad de las actualizaciones y el mantenimiento dependen del tercero.
- Rendimiento medido en Apple M5 Max; en maquinas con menos memoria el batch y la longitud de entrada deben reducirse.
- Riesgo de alucinacion no aplicable a un modelo de embeddings; el riesgo principal es la recuperacion de documentos irrelevantes, mitigable con reranking.
- El recuento de parametros de 8B procede de la nomenclatura y no esta verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/netprojects/Nemotron-3.5-Embed-8B-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Repositorio de codigo: https://github.com/internet-projects/nemotron-retrieval-mlx
- Coleccion de builds MLX de NetProjects: https://huggingface.co/collections/netprojects/netprojects-mlx-builds-6ae3b2683a59a1b4fc4c0c3a
- Todos los modelos de NetProjects: https://huggingface.co/netprojects
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Web del autor: https://netprojects.com
- Licencia: archivo LICENSE del repositorio (OpenMDW 1.1)
