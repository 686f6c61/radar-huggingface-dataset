# netprojects/Nemotron-3.5-Embed-1B-MLX-8bit

## Resumen

Nemotron-3.5-Embed-1B-MLX-8bit es una conversion a formato MLX del modelo de embeddings NVIDIA Nemotron-3.5-Embed-1B-BF16, realizada por NetProjects para ejecucion en Apple Silicon. Se trata de un modelo de recuperacion (retrieval) que proyecta consultas de texto y documentos (texto o imagenes de pagina) en un mismo espacio vectorial, con soporte de Matryoshka para generar embeddings de dimension reducida. La torre de lenguaje se cuantiza a 8 bits con cuantizacion afina de grupo 64, mientras que el codificador de vision, el proyector, las normalizaciones y el pooling se mantienen en bf16 o float32.

El modelo resuelve el problema de busqueda y ranking multimodal en entornos locales, permitiendo indexar documentos textuales y paginas escaneadas sin depender de APIs externas. Su relevancia radica en que reproduce practicamente la salida numerica del modelo original de NVIDIA (coseno minimo de 0,9996 frente a la implementacion de referencia en float32) con un peso de 2,0 GB, lo que lo hace viable en portatiles y equipos de sobremesa con chip Apple. No obstante, es una conversion no oficial: no esta afiliada a NVIDIA y su licencia (OpenMDW 1.1) impone condiciones que deben revisarse antes de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje Mistral3 + codificador de vision + proyector), con pooling por media y normalizacion L2 |
| Parametros totales | No disponible (el recuento del Hub no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens |
| Tipos de cuantizacion | 8 bits afina (grupo 64) en la torre de lenguaje; bf16 en vision y proyector; float32 en pooling y normalizacion |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW License Agreement 1.1 (licencia "other") |
| Formato de pesos | safetensors (formato MLX) |
| Tamano del repositorio | 2,1 GB |
| Libreria | mlx |
| Pipeline | feature-extraction |
| Modelo base | nvidia/Nemotron-3.5-Embed-1B-BF16 (revision e24ca1e346bcc53572bd7bdc02b3e8ebf66c197c) |

## Arquitectura y entrenamiento

La arquitectura corresponde a un modelo de embeddings multimodal construido sobre mistralai/Ministral-3-3B-Instruct-2512-BF16 (Apache-2.0), segun la model card. Incluye una torre de lenguaje de tipo transformer, un codificador de vision y un proyector que alinea ambos dominios en un espacio vectorial comun. La representacion final se obtiene mediante mean pooling y normalizacion L2 calculados en float32 para preservar la precision numerica. El modelo soporta Matryoshka embeddings, de modo que puede truncarse la dimension del vector (por ejemplo a 1024 o 512) con una perdida controlada de calidad.

En esta build de NetProjects solo se ha modificado el formato (conversion a MLX) y la precision (cuantizacion 8 bits de la torre de lenguaje). No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La tokenizacion es identica a la del modelo original en todas las entradas probadas, y la salida mantiene una similitud coseno minima de 0,9996 respecto a la implementacion de referencia de NVIDIA en float32.

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion de informacion.
- Embeddings multimodales: procesa consultas de texto y documentos que pueden ser texto, imagenes de pagina o combinaciones de texto e imagen.
- Recuperacion de paginas escaneadas (page-image retrieval) con un unico imagen por documento.
- Matryoshka representations: permite reducir la dimension del vector (1024, 512, etc.) manteniendo calidad util.
- Normalizacion L2 automatica de los vectores, apta para similitud coseno directa.
- Soporte de plantilla de chat de NVIDIA con prefijos `query:` y `passage:` para consultas y documentos.
- Servidor local con endpoints estilo OpenAI (`/v1/embeddings`) y estilo Cohere/Jina (`/v1/rerank`), con imagenes en data URL o base64.
- Contexto de hasta 32.768 tokens, adecuado para documentos largos.
- No es un modelo generativo: no produce texto, razonamiento ni codigo; su unica salida son vectores de embedding.

## Casos de uso

- Busqueda semantica local en portatiles Apple Silicon: indexar una base documental en ingles y servir consultas mediante el servidor local de `nemotron_mlx`, sin enviar datos a la nube y con un peso de 2,0 GB.
- Recuperacion de paginas escaneadas (RAG documental): indexar paginas de PDF o informes como imagenes y recuperar las mas relevantes para una consulta textual, con nDCG@10 de 0,7643 en ViDoRe v3 Computer Science.
- Reranking de resultados de busqueda: usar el endpoint `/v1/rerank` para reordenar candidatos recuperados por un buscador lexico o por otro modelo, mejorando la precision en el top-k.
- Sistemas de preguntas y respuestas sobre literatura cientifica: con un nDCG@10 de 0,7518 en SciFact (BEIR) y contexto de 32.768 tokens, es adecuado para indexar abstracts y articulos largos.
- Clasificacion y deduplicacion de documentos: generar embeddings normalizados y aplicar similitud coseno para agrupar documentos similares o detectar duplicados.
- Busqueda multimodal en repositorios tecnicos: combinar consultas de texto con figuras, graficos o tablas embebidos en documentos, gracias al codificador de vision integrado.
- Reduccion de costes de almacenamiento vectorial: generar embeddings Matryoshka de 512 dimensiones (nDCG@10 de 0,7277 en ViDoRe v3) para bases vectoriales con restricciones de memoria.

## Benchmarks y rendimiento

Resultados medidos en esta build y comparados con la implementacion de referencia de NVIDIA en float32:

| Test | Metrica | Esta build | Referencia NVIDIA | Matryoshka 1024-d | Matryoshka 512-d |
|---|---|---|---|---|---|
| ViDoRe v3 Computer Science (EN, 1.360 imagenes) | nDCG@10 | 0,7643 | 0,7642 (publicado) | 0,7552 | 0,7277 |
| ViDoRe v3 Computer Science (EN) | Recall@100 | 0,9719 | No disponible | No disponible | No disponible |
| SciFact (BEIR, 300 consultas, 5.183 abstracts) | nDCG@10 | 0,7518 | No disponible | No disponible | No disponible |
| SciFact (BEIR) | Recall@100 | 0,96 | No disponible | No disponible | No disponible |

Fidelidad respecto al codigo de NVIDIA (float32):

| Conjunto | Entradas | Coseno min / media | Mismo top-1 | Solapamiento top-10 |
|---|---|---|---|---|
| SciFact consultas y abstracts | 200 | 0,9997 / 0,9999 | 40/40 | 0,99 |
| Documentos largos (4K+ tokens) e imagenes de pagina | 52 (3 largos, 8 imagenes) | 0,9996 / 0,9999 | 10/10 | 0,99 |

Rendimiento en texto (documentos por segundo):

| Tokens por entrada | Batch | Docs/s | Tokens/s | Memoria pico |
|---|---|---|---|---|
| 506 | 1 | 40,32 | 20.404 | 1,75 GB |
| 506 | 16 | 53,32 | 26.978 | 2,09 GB |
| 506 | 64 | 42,38 | 21.445 | 3,4 GB |
| 4090 | 1 | 3,65 | 14.944 | 2,03 GB |
| 4090 | 16 | 3,79 | 15.490 | 5,64 GB |
| 4090 | 64 | 3,73 | 15.275 | 18,9 GB |

Las mediciones de velocidad se realizaron en Apple M5 Max (128 GB) con el resto de servidores de modelos detenidos.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 1,75 GB de memoria pico con batch 1 y entradas de 506 tokens; 2,09 GB con batch 16; 3,4 GB con batch 64.
- Para documentos de 4.096 tokens: 2,03 GB (batch 1), 5,64 GB (batch 16) y 18,9 GB (batch 64).
- GPU recomendadas: Apple Silicon (M5 Max probado; el formato MLX esta pensado para chips Apple). No es compatible directamente con CUDA sin reconvertir a otro formato.
- Cabe en GPU de consumo: si, en equipos Apple con al menos 8 GB de memoria unificada para uso basico; para lotes grandes o documentos muy largos se recomienda 16 GB o mas.
- Opciones de despliegue: libreria `nemotron_mlx` (instalable desde el repositorio de GitHub), servidor local `python -m nemotron_mlx.server` con endpoints `/v1/embeddings` y `/v1/rerank`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: 40,32 docs/s (20.404 tokens/s) con batch 1 y 506 tokens; 53,32 docs/s (26.978 tokens/s) con batch 16; 42,38 docs/s con batch 64, medidos en Apple M5 Max.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Formato |
|---|---|---|---|---|---|
| Nemotron-3.5-Embed-1B-MLX-8bit (esta build) | No disponible (repo 2,1 GB) | 32.768 tokens | Si (texto + imagen) | OpenMDW 1.1 | MLX safetensors |
| nvidia/Nemotron-3.5-Embed-1B-BF16 | No disponible | 32.768 tokens | Si | OpenMDW 1.1 | safetensors (bf16) |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 | 3B (segun nombre) | No disponible | No disponible | Apache-2.0 | safetensors |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, salvo el nDCG@10 publicado de NVIDIA (0,7642 en ViDoRe v3), practicamente identico al de esta build (0,7643).

## Limitaciones y advertencias

- Solo soporta ingles; el rendimiento en otros idiomas no esta documentado y probablemente sea deficiente.
- Es una conversion no oficial de NetProjects; no hay garantia de soporte ni de mantenimiento por parte de NVIDIA.
- La licencia OpenMDW 1.1 no es una licencia permisiva estandar: deben revisarse sus terminos antes de cualquier uso comercial o redistribucion.
- El modelo esta construido sobre Ministral-3-3B-Instruct (Apache-2.0), por lo que pueden aplicar obligaciones adicionales de atribucion.
- Al ser un modelo de embeddings y no generativo, no puede realizar tareas de razonamiento, generacion de codigo ni dialogo; su uso esta limitado a representacion vectorial y recuperacion.
- El recuento de parametros del Hub no esta verificado; no deben inferirse tamano de pesos ni requisitos de VRAM a partir de ese dato.
- La cuantizacion a 8 bits introduce una degradacion minima pero medible: el nDCG@10 en ViDoRe v3 con vectores Matryoshka de 512 dimensiones baja a 0,7277 frente a 0,7643 con la dimension completa.
- El servidor local y la libreria `nemotron_mlx` estan orientados a Apple Silicon; en otros entornos habria que reconvertir el modelo.
- Un unico imagen por documento: los documentos con multiples figuras deben tratarse como entradas separadas.
- Riesgo de alucinacion no aplica en sentido generativo, pero la recuperacion puede devolver documentos irrelevantes en dominios fuera de los evaluados (ViDoRe v3 y SciFact).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Nemotron-3.5-Embed-1B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16
- Codigo de conversion y servidor: https://github.com/internet-projects/nemotron-retrieval-mlx
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Coleccion de builds MLX de NetProjects: https://huggingface.co/collections/netprojects/netprojects-mlx-builds-6ae3b2683a59a1b4fc4c0c3a
- Todos los modelos de NetProjects: https://huggingface.co/netprojects
- Web de NetProjects: https://netprojects.com
