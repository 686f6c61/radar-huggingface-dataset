# Xylolabs/OmniEVIE-4B-GGUF

## Resumen

OmniEVIE-4B-GGUF es la distribucion en formato GGUF del modelo multimodal de recuperacion (retrieval) OmniEVIE-4B desarrollado por Tencent, publicada por Xylolabs. No es un modelo generativo conversacional al uso: es un modelo de extraccion de caracteristicas (feature-extraction) disenado para producir embeddings multi-vector con interaccion tardia (late interaction) sobre texto, imagenes y documentos, con el objetivo de alimentar sistemas de busqueda y recuperacion multimodal de alta precision.

El modelo base cuenta con 4.210.996.224 parametros y emplea una arquitectura de embeddings densos que combina una torre de vision (empaquetada como mmproj BF16 de 0,68 GB) con un encoder de texto, generando 2048 dimensiones por token que se puntuan mediante MaxSim. Esta orientado a tareas de retrieval como ViDoRe V3 y MMEB, donde el modelo original de Tencent figura en lo alto de las clasificaciones no-audio.

La relevancia de esta version GGUF radica en que permite ejecutar el modelo en hardware de consumo: todos los ficheros caben en una GPU de 24 GB con contexto de 8K tokens, y la cuantizacion Q4_K_M reduce el peso a 2,74 GB manteniendo un rendimiento practicamente identico al BF16 en las metricas publicadas (nDCG@10 de 79,55 frente a 80,11 en ViDoRe V3 CS). Requiere una rama especifica de llama.cpp mantenida por Xylolabs para el embedding conjunto de texto e imagen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal de embeddings multi-vector con late interaction (MaxSim); torre de vision separada como mmproj |
| Parametros totales | 4.210.996.224 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; la model card menciona contexto de 8K tokens para encajar en GPU de 24 GB |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (con NOTICE de Tencent) |
| Formato de pesos | GGUF (llama.cpp); torre de vision en mmproj BF16 |

## Arquitectura y entrenamiento

OmniEVIE-4B es un modelo de recuperacion multimodal que genera embeddings por token de 2048 dimensiones, normalizados en float32, y que se puntuan mediante MaxSim (producto escalar maximo por fila sumado). La arquitectura combina un encoder de texto con una torre de vision que en esta distribucion GGUF se mantiene en BF16 como fichero mmproj independiente, mientras que los pesos del modelo principal se cuantizan. La model card indica que se conserva sin cambios el "query gate" de Tencent, un componente que modula la representacion de la consulta, y que la entrada de video queda excluida de esta conversion.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; el modelo base se distribuye bajo el identificador tencent/OmniEVIE-4B y su articulo asociado es arXiv:2611.32203. La innovacion tecnica destacable es el uso de late interaction multi-vector para retrieval multimodal, que permite comparar consultas y documentos a nivel de token en lugar de con un unico vector agregado, mejorando la precision en documentos densos (paginas, imagenes con texto). Xylolabs aporta la conversion a GGUF y la integracion en una rama propia de llama.cpp (`omnievie`) que permite el embedding de texto e imagenes en una sola pasada mediante `llama-mtmd-embedding`.

## Capacidades

- Extraccion de embeddings multimodales para texto, imagenes y documentos (paginas escaneadas, capturas, PDF renderizados).
- Recuperacion texto-a-imagen, imagen-a-texto y documento-a-consulta mediante puntuacion MaxSim sobre vectores de 2048 dimensiones.
- Generacion de embeddings por token (multi-vector), no un unico vector por documento, lo que permite matching fino a nivel de fragmento.
- Soporte de imagenes mediante torre de vision BF16 (fichero mmproj separado).
- Integracion con llama.cpp a traves de la rama `omnievie` y el binario `llama-mtmd-embedding`.
- Entrada de video no soportada en esta distribucion (excluida explicitamente).
- Capacidades conversacionales/generativas: no disponibles; el pipeline es feature-extraction.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Busqueda visual en catalogos de producto: indexar imagenes de articulos como vectores multi-vector y recuperar los mas relevantes ante una consulta textual, usando la torre de vision y el scoring MaxSim para ordenar resultados por similitud fina.
- Recuperacion de documentos tecnicos y cientificos: convertir paginas de PDF renderizadas a embeddings y permitir consultas en lenguaje natural sobre ellas, aprovechando el rendimiento medido en ViDoRe V3 CS (nDCG@10 cercano a 80).
- Motor de busqueda interna sobre capturas y presentaciones: indexar diapositivas o capturas de pantalla y recuperar fragmentos relevantes para una pregunta, con despliegue en una unica GPU de 24 GB.
- Sistemas RAG multimodales: usar el modelo como retriever en pipelines de generacion aumentada, alimentando a un LLM generativo con los documentos o imagenes mas relevantes recuperados por MaxSim.
- Moderacion y deduplicacion de contenido visual: comparar imagenes entre si mediante embeddings para detectar duplicados o contenido similar en grandes repositorios.
- Clasificacion y clustering de imagenes por similitud: agrupar documentos visuales o capturas por tematica usando los vectores generados, sin necesidad de reentrenar un clasificador.
- Busqueda en archivos historicos digitalizados: recuperar paginas escaneadas relevantes ante consultas textuales, con cuantizacion Q4_K_M para reducir coste de almacenamiento e inferencia.

## Benchmarks y rendimiento

Datos publicados en la model card de Xylolabs (ViDoRe V3 CS con 1.360 paginas y 1.290 consultas; MMEB MSCOCO_t2i y Wiki-SS-NQ con 1.000 consultas cada uno; MaxSim completo de 2048 dimensiones):

| Fichero | Tamano | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 | Wiki-SS-NQ hit@1 | Cosine consulta vs fp32 Tencent | Cosine pagina vs fp32 Tencent |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs BF16 | 8,43 GB | 80,11 | 79,7 | 85,8 | 0,9994 | 0,9727 |
| Xylolabs Q8_0 | 4,49 GB | 80,01 | 80,2 | 85,2 | 0,9960 | 0,9706 |
| Xylolabs Q6_K | 3,47 GB | 79,84 | 79,9 | 85,5 | 0,9840 | 0,9655 |
| Xylolabs Q5_K_M | 3,10 GB | 79,91 | 80,3 | 85,5 | 0,9822 | 0,9551 |
| Xylolabs Q4_K_M | 2,74 GB | 79,55 | 80,8 | 85,5 | 0,9657 | 0,9258 |
| Xylolabs Q4_K_S | 2,57 GB | 79,56 | 80,2 | 85,8 | 0,9715 | 0,9202 |

La model card remite a BENCHMARKS.md para la comparacion completa con modelos rivales; no se incluyen en la informacion disponible los resultados detallados de esos rivales.

## Requisitos de hardware

- VRAM estimada: BF16 con mmproj ocupa 9,11 GB; Q8_0 4,49 GB; Q4_K_M 2,74 GB; Q4_K_S 2,57 GB. La torre de vision anade 0,68 GB en todos los casos.
- Todos los ficheros caben en una GPU de 24 GB con contexto de 8K tokens, segun la model card.
- GPU de consumo: cabe en RTX 4090 (24 GB) y, en cuantizaciones Q4, en GPUs de 8-12 GB para inferencia con contexto reducido (no confirmado explicitamente por el autor).
- GPU profesionales: A100, H100 y similares no son necesarias; el modelo esta pensado para hardware modesto.
- Despliegue: exclusivamente mediante la rama `omnievie` de llama.cpp de Xylolabs (commit 1f190c83), binario `llama-mtmd-embedding`. No se mencionan vLLM, TGI ni Ollama.
- Compilacion con `-DGGML_CUDA=ON` para GPUs NVIDIA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Formato |
|---|---|---|---|---|---|
| OmniEVIE-4B (este, GGUF) | 4,21 B | 8K (mencionado) | Retrieval multimodal multi-vector | Apache-2.0 | GGUF |
| tencent/OmniEVIE-4B (original) | 4,21 B | no disponible | Retrieval multimodal multi-vector | Apache-2.0 | safetensors (fp32/BF16) |
| Modelos rivales de MMEB/ViDoRe | no disponible | no disponible | Retrieval multimodal | no disponible | no disponible |

La model card remite a BENCHMARKS.md para la comparacion con rivales, pero los datos concretos de esos modelos no estan incluidos en la informacion disponible. La comparacion mas directa y verificable es frente al modelo original de Tencent en fp32, con cosenos de 0,9994 (consulta) y 0,9727 (pagina) para el BF16 de Xylolabs, lo que indica una fidelidad numerica muy alta respecto al original.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto ni responde preguntas; solo genera embeddings. No debe usarse como chatbot.
- La entrada de video no esta soportada en esta conversion GGUF.
- Requiere una rama no oficial de llama.cpp (`omnievie`) y un binario especifico (`llama-mtmd-embedding`); no funciona con llama.cpp upstream sin esa rama.
- El prompt debe seguir el `chat_template.jinja` del modelo, con el marcador `<__media__>` para imagenes; un formato incorrecto degrada la calidad de los embeddings.
- La puntuacion debe hacerse con MaxSim sobre vectores de 2048 dimensiones; usar similitud coseno simple sobre un vector agregado no reproduce el comportamiento evaluado.
- Los idiomas soportados no estan documentados; no hay garantia de rendimiento multilingue.
- Riesgo de sesgo y alucinacion: al ser un modelo de retrieval, el riesgo principal es recuperar documentos irrelevantes o sesgados presentes en el corpus indexado; no se documentan sesgos especificos.
- Licencia Apache-2.0 permite uso comercial, pero debe conservarse el NOTICE de Tencent incluido en el repositorio.
- La cuantizacion Q4_K_S muestra una caida de cosine de pagina hasta 0,9202 frente al fp32 original; para maxima fidelidad conviene Q8_0 o superior.
- No se dispone de datos de latencia ni throughput para planificar dimensionamiento en produccion.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/OmniEVIE-4B-GGUF
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Repositorio de codigo del modelo base: https://github.com/Tencent/OmniEVIE
- Rama llama.cpp de Xylolabs: https://github.com/XylolabsInc/llama.cpp/tree/omnievie
- Articulo: https://arxiv.org/abs/2611.32203
- Leaderboard MMEB: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
- Benchmarks completos: https://huggingface.co/Xylolabs/OmniEVIE-4B-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/OmniEVIE-4B-GGUF/blob/main/LICENSE.txt
