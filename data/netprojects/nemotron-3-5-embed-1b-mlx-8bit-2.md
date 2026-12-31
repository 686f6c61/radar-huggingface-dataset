# netprojects/Nemotron-3.5-Embed-1B-MLX-8bit

## Resumen

Nemotron-3.5-Embed-1B-MLX-8bit es una conversion a MLX, realizada por NetProjects, del modelo de embeddings NVIDIA Nemotron-3.5-Embed-1B-BF16 para ejecucion en Apple Silicon. Se trata de un modelo de recuperacion multimodal: consultas de texto y documentos de texto o de imagen de pagina (escaneos, figuras, tablas) se proyectan en un mismo espacio vectorial, lo que permite recuperar paginas de un PDF o articulos cientificos a partir de una pregunta en lenguaje natural. La torre de lenguaje se cuantiza a 8 bits con cuantizacion afin de grupo 64, mientras que el codificador de vision, el proyector, las normalizaciones, el mean pooling y la normalizacion L2 se mantienen en su precision original.

El repositorio solo cambia el formato y la precision; la autoria del modelo es de NVIDIA y la conversion no esta afiliada a la compania. La relevancia practica de esta build es que reduce el peso a 2,0 GB y permite ejecutar un modelo de embeddings de 1B parametros con soporte multimodal y ventana de 32.768 tokens en un Mac, con una fidelidad numerica muy alta respecto a la implementacion de referencia en float32 (coseno minimo de 0,9996). Incluye vectores Matryoshka (dimensiones reducidas como 1024, 512 o 256) y un servidor local con endpoints compatibles con OpenAI y Cohere/Jina.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (torre de lenguaje basada en mistral3 con codificador de vision y proyector), tarea feature-extraction con mean pooling y normalizacion L2 |
| Parametros totales | No disponible de forma verificada (el recuento de parametros del repo no esta verificado; el modelo base se denomina 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 32.768 tokens |
| Tipos de cuantizacion | 8 bits, cuantizacion afin, group size 64 (solo torre de lenguaje); vision encoder, proyector, normas, pooling y L2 en bf16/float32 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | OpenMDW License Agreement 1.1 (propiedad de NVIDIA; el modelo se basa en mistralai/Ministral-3-3B-Instruct-2512-BF16, Apache-2.0) |
| Formato de pesos | safetensors (MLX), repo de 2,1 GB |

## Arquitectura y entrenamiento

La build emplea un modelo multimodal de embeddings con dos torres: una torre de lenguaje de tipo mistral3 y un codificador de vision con proyector. Las consultas se codifican de forma asimetrica con el prefijo `query: ` y los documentos con `passage: `, usando la plantilla de chat de NVIDIA; cada documento admite una imagen como maximo. El pooling es mean pooling sobre las representaciones del ultimo estado oculto, seguido de normalizacion L2, de modo que la similitud coseno se obtiene con un simple producto matricial. La conversion aplica cuantizacion afin de 8 bits con tamano de grupo 64 unicamente a la torre de lenguaje, lo que reduce el peso a 2,0 GB sin degradar apreciablemente la salida.

No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del corpus, ni sobre el uso de RLHF/DPO en esta informacion; esos detalles corresponden a la model card de NVIDIA, no reproducida aqui. La build se convirtio a partir de la revision upstream `e24ca1e346bcc53572bd7bdc02b3e8ebf66c197c` y se ha validado en Apple M5 Max (128 GB) comprobando que la tokenizacion coincide exactamente con la original en todas las entradas probadas y que las representaciones mantienen un coseno minimo de 0,9996 respecto a la ejecucion de referencia en float32.

## Capacidades

- Generacion de embeddings de texto para frases, parrafos y documentos largos de hasta 32.768 tokens.
- Embeddings multimodales: documentos compuestos por imagen de pagina (registro visual de PDF), con soporte opcional de texto junto a la imagen (`text` + `image`).
- Recuperacion y similitud de frases: salida con normalizacion L2, lista para similitud coseno.
- Vectores Matryoshka: truncado a dimensiones menores (512, 1024, etc.) con perdida de calidad medida.
- Codificacion asimetrica consulta/documento mediante prefijos y plantilla de chat de NVIDIA.
- Servidor local: `python -m nemotron_mlx.server` expone `/v1/embeddings` compatible con OpenAI y `/v1/rerank` estilo Cohere/Jina, con imagenes en data URL o base64.
- No es un modelo generativo: no produce texto, no soporta tool calling ni agentes, y no tiene modo de razonamiento.

## Casos de uso

- Recuperacion de paginas de PDF escaneados: el modelo indexa cada pagina como imagen y devuelve las paginas mas relevantes para una consulta de texto; util en archivos cientificos y documentacion tecnica donde no hay capa de texto.
- Busqueda semantica corporativa multilingue limitada al ingles: con 32.768 tokens de contexto y 40-53 documentos por segundo en texto, se puede indexar documentacion interna y responder consultas con coseno directo.
- RAG sobre articulos cientificos: sobre SciFact alcanza nDCG@10 de 0,7518, suficiente para construir un pipeline de recuperacion de evidencia en investigacion bibliografica.
- Representacion visual de graficos y tablas: combinando `text` e `image` en un mismo documento se recuperan figuras o tablas a partir de su leyenda o de una pregunta.
- Compresion de indice vectorial: con vectores Matryoshka de 512 dimensiones se reduce el almacenamiento del indice manteniendo nDCG@10 de 0,7277 frente a 0,7643 en dimension completa.
- Reranking local en Mac: el endpoint `/v1/rerank` permite reordenar candidatos de un buscador sin salir del equipo, con un consumo de memoria de 1,75 GB en texto.
- Prototipado y evaluacion en portatil: al pesar 2,0 GB, permite ejecutar recuperacion multimodal en un Apple Silicon sin GPU dedicada ni servicios externos.

## Benchmarks y rendimiento

| Prueba | Metrica | Resultado | Referencia |
|---|---|---|---|
| Fidelidad frente a NVIDIA en float32 (SciFact, 200 entradas) | Coseno min / medio | 0,9997 / 0,9999 | Top-1 coincidente 40/40; solapamiento top-10 0,99 |
| Fidelidad en documentos largos (4K+ tokens) e imagenes de pagina (52 entradas) | Coseno min / medio | 0,9996 / 0,9999 | Top-1 coincidente 10/10; solapamiento top-10 0,99 |
| ViDoRe v3 Computer Science (ingles), 1.360 imagenes de pagina | nDCG@10 / Recall@100 | 0,7643 / 0,9719 | 0,7642 publicado por NVIDIA (MTEB) |
| ViDoRe v3 con Matryoshka 1024-d | nDCG@10 | 0,7552 | — |
| ViDoRe v3 con Matryoshka 512-d | nDCG@10 | 0,7277 | — |
| SciFact (BEIR), 300 consultas, 5.183 resumenes | nDCG@10 / Recall@100 | 0,7518 / 0,96 | — |

Rendimiento en texto (en M5 Max, tokens de entrada de 506 o de 4090; latencia real medida en el repo):

| Tokens por entrada | Batch | Docs/s | Tokens/s | Memoria pico |
|---|---|---|---|---|
| 506 | 1 | 40,32 | 20.404 | 1,75 GB |
| 506 | 16 | 53,32 | 26.978 | 2,09 GB |
| 506 | 64 | 42,38 | 21.445 | 3,4 GB |
| 4090 | 1 | 3,65 | 14.944 | 2,03 GB |
| 4090 | 16 | 3,79 | 15.490 | 5,64 GB |
| 4090 | 64 | 3,73 | 15.275 | 18,9 GB |

## Requisitos de hardware

- Memoria: el repo ocupa 2,1 GB y las pruebas en Mac reportan un pico de 1,75 GB para documentos de 506 tokens; con lotes de 64 y documentos de 4090 tokens el pico sube a 18,9 GB.
- Plataforma objetivo: Apple Silicon (MLX); probado en Apple M5 Max de 128 GB. No hay soporte de GPU NVIDIA directo al estar en formato MLX.
- GPU dedicadas: el repo no indica requisitos para CUDA; para una ejecucion equivalente habria que usar la version BF16 original de NVIDIA en transformers.
- Opciones de despliegue: libreria `nemotron_mlx` (embed_documents / embed_queries) y servidor incluido `nemotron_mlx.server` con endpoints `/v1/embeddings` y `/v1/rerank`. No se ofrece GGUF, llama.cpp, vLLM ni TGI en esta build.
- Latencia y throughput: 40-53 documentos por segundo en el Mac de pruebas, segun el lote; mayor throughput en batch 16 que en batch 1, con el coste de memoria indicado en la tabla anterior.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Multimodal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Nemotron-3.5-Embed-1B-MLX-8bit | 1B (no verificado) | 32.768 | Si (imagen de pagina) | OpenMDW 1.1 | MLX, Apple Silicon |
| nvidia/Nemotron-3.5-Embed-1B-BF16 | 1B (no verificado) | 32.768 | Si | OpenMDW 1.1 | safetensors, transformers |
| mistralai/Ministral-3-3B-Instruct-2512-BF16 | 3B | no disponible | no disponible | Apache-2.0 | safetensors |
| Otros modelos de embeddings de 1B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo idioma ingles: el pipeline no garantiza calidad en consultas o documentos en castellano.
- Es un modelo de recuperacion, no un generador: no responde preguntas ni redacta texto; debe combinarse con otro modelo.
- Un maximo de una imagen por documento; no se soportan documentos con varias imagenes en la misma entrada.
- La licencia OpenMDW 1.1 pertenece a NVIDIA y condiciona el uso comercial y la redistribucion; el archivo `LICENSE` del repositorio es el agente legal. La base incluida (Ministral-3-3B-Instruct-2512-BF16) esta bajo Apache-2.0 y su aviso figura en `NOTICE`.
- NetProjects no esta afiliado a NVIDIA; la estabilidad de la build depende de una conversion externa y de una revision concreta del modelo base.
- La build esta restringida a MLX y Apple Silicon; en entornos Linux/CUDA hay que recurrir al modelo original en BF16.
- La cuantizacion a 8 bits introduce ligeras diferencias numericas (coseno minimo 0,9996 en las pruebas reportadas) y el truncado Matryoshka a 512 dimensiones reduce el nDCG@10 de 0,7643 a 0,7277.
- El recuento de parametros no esta verificado; el tamano nominal "1B" proviene del nombre del modelo base y no debe usarse para estimar VRAM.
- Riesgo de alucinacion no aplica de forma directa al ser un modelo de embeddings, pero la calidad de la recuperacion depende del corpus indexado y del prefijo `query:`/`passage:` correctamente aplicado.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Nemotron-3.5-Embed-1B-MLX-8bit
- Modelo base: https://huggingface.co/nvidia/Nemotron-3.5-Embed-1B-BF16
- Codigo de conversion y servidor: https://github.com/internet-projects/nemotron-retrieval-mlx
- MLX: https://github.com/ml-explore/mlx
- mlx-lm: https://github.com/ml-explore/mlx-lm
- mlx-vlm: https://github.com/Blaizzy/mlx-vlm
- Coleccion de builds MLX de NetProjects: https://huggingface.co/collections/netprojects/netprojects-mlx-builds-6ae3b2683a59a1b4fc4c0c3a
- Todos los modelos de NetProjects: https://huggingface.co/netprojects
- Web de NetProjects: https://netprojects.com
- Licencia OpenMDW 1.1: archivo `LICENSE` en el repositorio del modelo
