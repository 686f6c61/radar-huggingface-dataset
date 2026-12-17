# Quantoqi/AITF-retrieve-model

## Resumen

AITF-retrieve-model es un repositorio de codigo publicado por el usuario Quantoqi que implementa un pipeline de recuperacion de informacion (retrieval) orientado a RAG, no un modelo de pesos entrenado. El sistema esta disenado para el proyecto tor-rab-ai-reviewer del programa AITF Komdigi x UGM Batch 2 2026, y su funcion es emparejar fragmentos de Terminos de Referencia (TOR) con documentos de referencia normativos mediante busqueda vectorial en Qdrant.

El pipeline utiliza como motor de embeddings el modelo Qwen/Qwen3-Embedding-0.6B (1024 dimensiones, vectores normalizados), consumido a traves de un endpoint compatible con OpenAI desplegado con vLLM, o bien ejecutado localmente con sentence-transformers. El flujo cubre chunking de TOR por secciones, seleccion de secciones por palabras clave, busqueda densa/BM25/hibrida en Qdrant, y agregacion de resultados para construir peticiones destinadas a un modelo evaluador externo (aitf-qwen3-8b-merged-exp06).

La relevancia actual reside en que documenta un caso real de ingenieria de retrieval para revision normativa automatizada, con decisiones tecnicas concretas (busqueda densa exacta en lugar de HNSW, prefijos de instruccion para queries, limites por documento) y metricas de ablacion sobre 11 y 12 TOR.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de retrieval sobre sentence-transformers; modelo de embeddings base Qwen/Qwen3-Embedding-0.6B (transformer) |
| Parametros totales | No disponible para el pipeline; el modelo base Qwen3-Embedding-0.6B tiene aproximadamente 0,6 mil millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1024 tokens maximos para embeddings (truncado por la derecha con el tokenizer del modelo, prefijo intacto) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | id (indonesio) |
| Licencia | No disponible |
| Formato de pesos | No aplica: el repositorio contiene codigo, no pesos. El modelo base se consume via endpoint o sentence-transformers |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo propio: es un sistema de recuperacion que orquesta el modelo de embeddings Qwen/Qwen3-Embedding-0.6B. La arquitectura del pipeline comprende cinco etapas: chunking de TOR por secciones (maximo 900 tokens con solapamiento de 100, preservando tablas y anadiendo el titulo de seccion al inicio de cada fragmento), seleccion de secciones mediante palabras clave de titulo definidas en config.py, busqueda en Qdrant con filtrado por categoria de documento de referencia, una ruta especifica de referencias normativas para el checklist II.A.1, y un adaptador LLM que agrega los top-k y construye la peticion al modelo evaluador.

Decisiones tecnicas destacables: se emplea busqueda densa exacta (fuerza bruta) porque HNSW demostro omitir vecinos mas cercanos; existe modo hibrido (denso 0,75 + BM25 0,25 con normalizacion min-max) y modo BM25 puro; las queries llevan el prefijo de instruccion "Instruct: Given a web search query, retrieve relevant passages that answer the query\nQuery:" mientras que los pasajes no llevan prefijo. Los vectores del endpoint son practicamente identicos a los del modelo local (coseno 0,9999, prueba de noviembre de 2026), lo que permite reutilizar la coleccion Qdrant existente sin reingesta.

## Capacidades

- Recuperacion de documentos de referencia normativos mediante similitud semantica (pipeline sentence-similarity).
- Chunking estructurado de TOR por secciones con preservacion de tablas y alias de titulos duplicados.
- Busqueda vectorial densa, BM25 e hibrida sobre Qdrant con filtrado por categoria de documento y estado activo/inactivo.
- Seleccion de secciones por palabras clave y mapeo de checklists (Screening 1: II.A.1, II.B.1, II.B.2; Screening 2: categorias RO K1 a K4).
- Ruta especifica para referencias normativas numeradas (PN/Asta Cita, Perpres, Inpres, Keppres, Kepmen) con coincidencia exacta y busqueda hibrida para referencias sin numero.
- Agregacion de top-k entre fragmentos con limite por documento y construccion de peticiones estructuradas para un LLM evaluador.
- Interfaz CLI (run_retrieval.py) y API de Python (request_dari_tor, embed_query, embed_passages).
- Soporte de configuracion por variables de entorno y archivo config.json.
- Capacidades multilingues: el modelo base Qwen3-Embedding-0.6B es multilingue, pero el pipeline esta etiquetado y disenado para indonesio.

## Casos de uso

- Revision automatizada de Terminos de Referencia: el pipeline fragmenta el TOR, localiza las secciones relevantes para cada checklist y recupera los documentos normativos aplicables, generando una peticion estructurada que un LLM evaluador utiliza para dictaminar. Es adecuado porque separa la recuperacion de evidencia de la generacion, reduciendo alucinaciones.
- Screening de cumplimiento normativo en contratacion publica: para cada punto de control (II.A.1, II.B.1, II.B.2, K1-K4) se filtran documentos por categoria (pkpn, pn, renstra, direktif_presiden) y se descartan documentos inactivos mediante el campo doc_acuan_status.
- Construccion de bases vectoriales reutilizables: la coleccion Qdrant doc_acuan_qwen3 puede reutilizarse sin reingesta gracias a la equivalencia entre endpoint y modelo local, lo que facilita migraciones y despliegues.
- Busqueda hibrida para consultas normativas sin numero: el modo hibrido (denso + BM25) permite recuperar referencias como PKPN o programas prioritarios que no tienen identificador explicito.
- Integracion en pipelines RAG de dominio legal o administrativo: el adaptador LLM produce peticiones con evidencia TOR y documentos de referencia, util para sistemas de revision documental a escala.
- Evaluacion y ablacion de estrategias de retrieval: el repositorio incluye metricas de ablacion (P@5 0,80 y R@5 0,71 en Screening 1 sobre 11 TOR) que sirven como referencia para comparar configuraciones de chunking y top-k.
- Despliegue local sin dependencia de API: con EMBEDDING_API_URL vacio, el pipeline ejecuta Qwen3-Embedding-0.6B localmente con sentence-transformers y torch, adecuado para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

| Perfil | Modo | top_k / final_k | Batas | Resultado de ablacion |
|---|---|---|---|---|
| Screening 1 | dense | 5 / 5 | max 3 por titulo de documento | P@5 0,80, R@5 0,71 (11 TOR) |
| Screening 2 | dense | 5 / 5 | min_score 0,45, un candidato por seccion | dense ≈ hybrid (12 TOR) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El modelo base Qwen3-Embedding-0.6B (aproximadamente 0,6 mil millones de parametros) es ligero y cabe en GPU consumer; el pipeline en si no requiere GPU si se usa el endpoint remoto.
- GPU recomendadas: no especificadas en la informacion disponible. Para ejecucion local del modelo base, cualquier GPU consumer con VRAM suficiente para 0,6B en precision completa o cuantizada es viable.
- Cabe en GPU consumer: si, al tratarse de un modelo de 0,6B; el repositorio no detalla requisitos concretos.
- Opciones de despliegue: endpoint compatible con OpenAI servido con vLLM (https://emp4tblznugs.aitalent.web.id/v1/embeddings), o ejecucion local con sentence-transformers y torch. El almacenamiento vectorial requiere Qdrant.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. El repositorio no incluye comparativas con otros pipelines de retrieval, y no se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio contiene codigo, no pesos de modelo; no debe tratarse como un modelo entrenado ni evaluarse con benchmarks de LLM.
- La licencia no esta disponible, lo que impide determinar si el uso comercial esta permitido; conviene verificar con el autor antes de adoptarlo en produccion.
- El pipeline esta etiquetado y disenado para indonesio; su rendimiento en otros idiomas no esta documentado.
- La longitud maxima de 1024 tokens para embeddings trunca fragmentos mas largos por la derecha, lo que puede perder informacion en secciones extensas.
- La busqueda densa exacta (fuerza bruta) es mas precisa pero menos escalable que HNSW; el propio autor documenta que HNSW omitia vecinos cercanos, lo que supone un compromiso entre recall y coste computacional.
- El sistema depende de un endpoint externo (vLLM Komdigi) y de una coleccion Qdrant preexistente (doc_acuan_qwen3) con un esquema de payload especifico; su reutilizacion fuera de ese contexto requiere adaptacion.
- El adaptador genera peticiones para un modelo evaluador concreto (aitf-qwen3-8b-merged-exp06); cambiar de evaluador puede requerir ajustar el formato de la peticion.
- Riesgo de alucinacion: el pipeline en si no genera texto, pero la calidad del dictamen final depende del LLM evaluador y de la calidad del retrieval; fragmentos mal recuperados pueden propagar errores.
- Las metricas de ablacion (P@5 0,80, R@5 0,71) provienen de conjuntos pequenos (11 y 12 TOR) y no garantizan el mismo rendimiento en otros dominios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Quantoqi/AITF-retrieve-model
- Modelo base Qwen/Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Modelo evaluador aitf-qwen3-8b-merged-exp06: https://huggingface.co/barudakwell/aitf-qwen3-8b-merged-exp06
- Repositorio tor-rab-ai-reviewer: https://github.com/AITF-Komdigi-x-UGM-Batch-2-2026/tor-rab-ai-reviewer
- Endpoint de embeddings: https://emp4tblznugs.aitalent.web.id/v1/embeddings
- Documentacion Swagger del endpoint: https://emp4tblznugs.aitalent.web.id/docs
