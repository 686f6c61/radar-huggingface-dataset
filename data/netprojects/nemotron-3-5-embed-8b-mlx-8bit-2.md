# netprojects/Nemotron-3.5-Embed-8B-MLX-8bit

## Resumen

Nemotron-3.5-Embed-8B-MLX-8bit es una conversion a formato MLX del modelo de embeddings NVIDIA Nemotron-3.5-Embed-8B-BF16, realizada por NetProjects para ejecucion en Apple Silicon. Se trata de un modelo de recuperacion de informacion (retrieval) que proyecta consultas de texto y documentos, ya sean texto o imagenes de pagina, al mismo espacio vectorial, de modo que una pregunta textual puede recuperar tanto fragmentos de texto como paginas escaneadas.

La conversion cuantiza la torre de lenguaje a 8 bits con cuantizacion afin de grupo 64, mientras mantiene en bf16 el codificador de vision y el proyector, y en float32 las normas, el mean pooling y la normalizacion L2. El resultado ocupa 8.7 GB en disco (9.3 GB de repositorio) y admite hasta 32.768 tokens de entrada, lo que permite indexar documentos largos o imagenes de pagina completas.

Su relevancia ahora radica en que reproduce practicamente la salida del modelo original de NVIDIA (coseno minimo de 0.9990 frente al codigo de referencia en float32) con un coste de memoria inferior, en un momento en el que la recuperacion multimodal de paginas y documentos largos es una pieza clave en los pipelines de RAG. El modelo base deriva de Ministral-3-8B-Instruct y se distribuye bajo licencia OpenMDW 1.1.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje mistral3 + codificador de vision + proyector); arquitectura del modelo base: no disponible en detalle |
| Parametros totales | 8B (segun el nombre del modelo y el modelo base nvidia/Nemotron-3.5-Embed-8B-BF16; recuento sin verificar) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | 8-bit affine, group size 64 (solo torre de lenguaje); vision encoder, proyector y normas en bf16; pooling y normalizacion en float32 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW License Agreement, version 1.1 (openmdw-1.1, etiqueta license: other); base Ministral-3-8B-Instruct-2512-BF16 bajo Apache-2.0 |
| Formato de pesos | safetensors (MLX), 8.7 GB |

## Arquitectura y entrenamiento

El modelo es un modelo de embeddings de tipo feature-extraction construido sobre NVIDIA Nemotron-3.5-Embed-8B-BF16, cuyo andamiaje procede de mistralai/Ministral-3-8B-Instruct-2512-BF16. La arquitectura combina una torre de lenguaje con un codificador de vision y un proyector, de forma que tanto texto como imagenes de pagina se mapean al mismo espacio vectorial. Las entradas siguen el formato del modelo original: consultas con prefijo `query: …` y documentos con prefijo `passage: …` a traves de la plantilla de chat de NVIDIA, con una imagen por documento como maximo.

Esta variante de NetProjects no reentrena el modelo: solo convierte los pesos a MLX y aplica cuantizacion afin de 8 bits (grupo 64) a la torre de lenguaje, manteniendo el resto de componentes en sus precisiones originales. Las capacidades Matryoshka permiten truncar los embeddings a dimensiones menores (por ejemplo 1024 o 512) con perdida controlada de calidad. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el proceso de alineacion (RLHF/DPO) empleado por NVIDIA en el modelo original.

La conversion se realizo desde la revision upstream `781e779ee4ca9c2d2a4f38321993556baeab49a1`, y la tokenizacion es identica a la del modelo original en todas las entradas probadas. La propia model card indica que la salida coincide con el codigo de NVIDIA en float32 con un coseno minimo de 0.9997 en SciFact y 0.9990 en imagenes de pagina.

## Capacidades

- Generacion de embeddings de texto y de imagenes de pagina en un espacio vectorial compartido (retrieval multimodal).
- Similitud semantica y sentence-similarity entre consultas y documentos.
- Recuperacion de documentos largos (hasta 32.768 tokens) y de paginas escaneadas.
- Embeddings Matryoshka: truncado a 1024, 512 o dimensiones menores sin reentrenar.
- Prefijos especializados `query:` / `passage:` mediante plantilla de chat de NVIDIA.
- Normalizacion L2 de los vectores, apta para similitud coseno directa.
- Soporte de imagenes por documento (una imagen por documento).
- No es un modelo generativo: no hace tool calling, agentes ni razonamiento multi-paso.
- Multilingue: no; solo ingles.

## Casos de uso

- **RAG sobre documentacion tecnica:** indexar manuales y papers de hasta 32.768 tokens por fragmento y recuperar los pasajes relevantes para consultas de usuario, usando los prefijos `query:` y `passage:` para alinear la distribucion de entrenamiento.
- **Recuperacion de paginas escaneadas (ViDoRe):** buscar informes, articulos cientificos o manuales escaneados como imagenes de pagina; el modelo obtiene nDCG@10 de 0.7730 en ViDoRe v3 Computer Science (ingles), equivalente a la del modelo original.
- **Buscador en dispositivos Apple:** desplegar el servidor local MLX y exponer `/v1/embeddings` y `/v1/rerank` en un Mac con Apple Silicon para busqueda privada sin salida a la nube; el build ocupa 8.7 GB y usa unos 8.82 GB de memoria en inferencia de texto a batch 1.
- **Motor de busqueda interna con vectores reducidos:** usar la funcionalidad Matryoshka con dimensiones 1024 o 512 para reducir el indice vectorial en memoria a cambio de una caida acotada (nDCG@10 de 0.7459 y 0.6688 en ViDoRe v3 CS, respectivamente).
- **Reranking de candidatos:** aprovechar la salida coseno para reordenar resultados de un retriever inicial y mejorar la precision top-10; la model card ofrece un endpoint `/v1/rerank` estilo Cohere/Jina.
- **Deduplicacion y agrupacion semantica:** calcular similitudes entre documentos para detectar duplicados o agrupar contenidos tematicamente en corpus en ingles.
- **Recuperacion multimodal de documentacion con graficos:** indexar paginas que combinan texto e imagenes (por ejemplo, un fragmento con texto y una imagen de grafico) y recuperarlas por consulta textual.

## Benchmarks y rendimiento

Resultados medidos por el autor de la conversion frente al codigo de NVIDIA en float32:

| Test | Entradas | Coseno a NVIDIA (min / medio) | Mismo top-1 | Solapamiento top-10 |
|---|---|---|---|---|
| SciFact (queries y abstracts) | 200 | 0.9997 / 0.9998 | 40/40 | 0.99 |
| Documentos largos (4K+ tokens) e imagenes de pagina | 52 (3 largos, 8 imagenes) | 0.9990 / 0.9998 | 10/10 | 0.95 |

Recuperacion de imagenes de pagina (ViDoRe v3 Computer Science, ingles, 1.360 imagenes, nDCG@10 segun MTEB):

| Configuracion | nDCG@10 | Recall@100 |
|---|---|---|
| Este build (8-bit MLX) | 0.7730 | 0.9776 |
| Puntuacion publicada de NVIDIA (modelo original) | 0.7736 | no disponible |
| Este build, vectores Matryoshka 1024-d | 0.7459 | no disponible |
| Este build, vectores Matryoshka 512-d | 0.6688 | no disponible |

Recuperacion de texto (SciFact / BEIR, primeras 100 consultas de test contra 1.000 abstracts):

| Configuracion | nDCG@10 |
|---|---|
| Este build | 0.9135 |
| Pesos originales mismo codigo | 0.9134 |

Velocidad en texto (medida con otros servidores de modelos detenidos):

| Tokens por entrada | Batch | Docs/s | Tokens/s | Memoria pico |
|---|---|---|---|---|
| 506 | 1 | 5.97 | 3.019 | 8.82 GB |
| 506 | 16 | 5.05 | 2.553 | 9.73 GB |
| 506 | 64 | 5.10 | 2.579 | 12.56 GB |
| 4090 | 1 | 0.56 | 2.288 | 9.44 GB |
| 4090 | 16 | 0.55 | 2.242 | 16.76 GB |
| 4090 | 64 | 0.55 | 2.254 | 41.69 GB |

## Requisitos de hardware

- **VRAM / memoria unificada:** el build pesa 8.7 GB en disco; en inferencia de texto a batch 1 se observan 8.82 GB de pico, lo que exige al menos 10 GB de memoria unificada en Apple Silicon o unos 9.44 GB de VRAM en una GPU de 4096 tokens de entrada.
- **Apple Silicon:** construido y probado en un Apple M5 Max de 128 GB. Cualquier Mac con 16 GB o mas de memoria unificada deberia albergar el modelo a batch 1, aunque el rendimiento no ha sido reportado para esos equipos.
- **GPU consumer:** el modelo MLX esta pensado para Apple Silicon; no se ofrecen cifras de RTX 4090 para MLX, pero la fila "4090" del benchmark sugiere uso de GPU NVIDIA (via el flujo de transformadores original) con 9.44 GB a batch 1, 16.76 GB a batch 16 y 41.69 GB a batch 64.
- **Despliegue:** MLX con el paquete `nemotron-retrieval-mlx` (`git+https://github.com/internet-projects/nemotron-retrieval-mlx`) y servidor local `python -m nemotron_mlx.server --embed ... --port 8095` con endpoints `/v1/embeddings` y `/v1/rerank`. En GPU NVIDIA se puede usar el modelo base original con transformers.
- **Latencia y throughput:** en hardware de prueba, 5.97 documentos/s (3.019 tokens/s) a 506 tokens y batch 1 en Apple Silicon; 0.56 documentos/s (2.288 tokens/s) en una RTX 4090 bajo el mismo escenario. Los documentos de 4.096 tokens bajan a 0.56 documentos/s incluso en Apple Silicon.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Observaciones |
|---|---|---|---|---|---|
| netprojects/Nemotron-3.5-Embed-8B-MLX-8bit (este) | 8B (cuantizado 8-bit) | 32.768 tokens | Si (texto + imagen de pagina) | OpenMDW 1.1 | Conversion MLX de NVIDIA; 0.7730 nDCG@10 en ViDoRe v3 CS |
| nvidia/Nemotron-3.5-Embed-8B-BF16 | 8B | 32.768 tokens | Si | OpenMDW 1.1 | Original en BF16, referencia de calidad (0.7736 nDCG@10) |
| mistralai/Ministral-3-8B-Instruct-2512-BF16 | 8B | no disponible | Si | Apache-2.0 | Es el backbone del modelo; no es un modelo de embeddings |
| Otros modelos de embeddings abiertos | no disponible | no disponible | no disponible | no disponible | No hay datos de comparativa en la informacion proporcionada |

## Limitaciones y advertencias

- **Solo ingles:** los tags y la model card indican idioma `en`; no se garantiza calidad en castellano ni en otros idiomas.
- **Riesgo de alucinacion:** no aplica generacion, pero la recuperacion depende de la similitud coseno; puede devolver pasajes semanticamente cercanos pero factualmente irrelevantes en consultas ambiguas.
- **Una imagen por documento:** el modelo no admite multiples imagenes por documento; los documentos con varias figuras deben dividirse.
- **Cuantizacion de 8-bit:** aunque el coseno medido frente a float32 es alto (0.9990 minimo), puede haber degradacion en dominios no evaluados; los resultados ViDoRe mostrados son solo sobre un conjunto (Computer Science en ingles).
- **Renderizado de puntuaciones:** las cifras de ViDoRe y SciFact corresponden a slices concretos, no son una evaluacion exhaustiva de todos los conjuntos de MTEB.
- **Licencia:** OpenMDW 1.1 (etiqueta `license: other`); revisar el archivo `LICENSE` y `NOTICE` antes de uso comercial, y respetar la licencia Apache-2.0 del backbone Ministral.
- **No afiliado a NVIDIA:** el repositorio es de NetProjects; cualquier soporte o garantia de calidad reside en el autor de la conversion, no en NVIDIA.
- **Solo Apple Silicon:** el formato MLX no es portable a plataformas CUDA/CPU convencionales; para GPU NVIDIA debe usarse el modelo original en BF16.
- **No es un modelo generativo:** no ofrece chat, tool calling ni agentes; su uso es exclusivamente de extraccion de embeddings y reranking.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/netprojects/Nemotron-3.5-Embed-8B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-8B-BF16
- Backbone: mistralai/Ministral-3-8B-Instruct-2512-BF16 (https://huggingface.co/mistralai/Ministral-3-8B-Instruct-2512-BF16)
- Codigo de inferencia: https://github.com/internet-projects/nemotron-retrieval-mlx
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Coleccion de builds MLX de NetProjects: https://huggingface.co/collections/netprojects/netprojects-mlx-builds-6ae3b2683a59a1b4fc4c0c3a
- Perfil de NetProjects: https://huggingface.co/netprojects
- Licencia OpenMDW 1.1: https://huggingface.co/netprojects/Nemotron-3.5-Embed-8B-MLX-8bit/blob/main/LICENSE
