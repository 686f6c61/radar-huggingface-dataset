# tensorninja2/qwen3.8-27b-embedding-2

## Resumen

qwen3.8-27b-embedding-2 es un adaptador LoRA que convierte el modelo generativo Qwen3.8-27B en un codificador de texto (embedder) para recuperación de información. Lo publica el usuario tensorninja2 bajo licencia Apache 2.0 y se distribuye en un formato propietario `.ninfer` que solo carga el runtime NInfer-4090, disenado para ejecutarse en una única GPU RTX 4090. El adaptador no es un modelo independiente: requiere los pesos base de Qwen3.8-27B en formato NInfer y una cabeza lineal que proyecta el estado oculto final a un vector por elemento.

La innovación principal es el uso de embeddings Matryoshka entrenados en siete anchos (64, 128, 256, 512, 1.024, 2.048 y 4.096 dimensiones), de modo que un mismo vector puede truncarse y renormalizarse sin reentrenar. El adaptador emplea LoRA de rango 16 y alpha 32 sobre las proyecciones de atención y MLP, más una cabeza lineal de 4.096 × 5.120 con sesgo. El límite por elemento es de 8.192 tokens y los elementos más largos se rechazan en lugar de truncarse.

Es relevante porque demuestra que un modelo de 27.000 millones de parámetros puede reutilizarse como embedder de alta calidad en hardware de consumo, compartiendo los pesos residentes con el modelo de chat. En la media de siete tareas MTEB alcanza 0,678 a ancho completo, frente a 0,661 de su predecesor y 0,738 del modelo profesor Qwen3-Embedding-8B, del que es destilación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre transformer generativo Qwen3.8-27B (con capas Gated DeltaNet) más cabeza lineal de proyección |
| Parametros totales | No disponible para el adaptador (126.423.551 bytes de fichero); el modelo base Qwen3.8-27B tiene 27.000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens por elemento (por defecto); el servidor admite `--max-context` configurable, con ejemplo de 32.768 |
| Tipos de cuantizacion | Pesos base en formato NInfer; KV cache `rk4v4`; activaciones INT8 en servicio (BF16 en evaluación) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (propietario de NInfer-4090); no compatible con PEFT, Transformers, Sentence Transformers ni GGUF |
| LoRA | Rango 16, alpha 32 sobre query, output gate, key, value, salida de atención, salida de Gated DeltaNet y down projection del MLP |
| Cabeza | Lineal 4.096 × 5.120 con sesgo sobre el estado oculto tras la normalización final, en el token `<|endoftext|>` |
| Anchos Matryoshka | 64, 128, 256, 512, 1.024, 2.048 y 4.096; `dimensions` acepta cualquier ancho entre 64 y 4.096 |
| Instrucción por defecto | `Represent this document for retrieval.` |
| SHA-256 | `d13f5d88323add4ac0691779106b443b503579051303f270dc55ec7f7787bcfd` |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen3.8-27B, un transformer generativo que incorpora capas Gated DeltaNet junto con atención estándar; el LoRA modifica tanto las proyecciones de atención (query, key, value, output gate y salida) como la salida de Gated DeltaNet y la down projection del MLP. La representación se obtiene leyendo el estado oculto final en el token `<|endoftext|>` y proyectándolo mediante una cabeza lineal con sesgo de 4.096 a 5.120 dimensiones, que se reduce después a los anchos Matryoshka entrenados.

El entrenamiento es una destilación desde Qwen3-Embedding-8B, que actúa como profesor y obtiene 0,738 de media en las siete tareas MTEB evaluadas. La model card menciona un conjunto de desarrollo con 2.808 consultas y 14.561 documentos, con positivos y negativos duros minados, pero no detalla el número total de tokens de entrenamiento ni la composición completa del dataset. La evaluación se realizó con activaciones BF16 y el servicio usa INT8, lo que según el autor mueve el MRR@10 de desarrollo como máximo 0,002.

## Capacidades

- Generación de embeddings de texto para recuperación (retrieval), similitud semántica (STS), clasificación y clustering.
- Embeddings Matryoshka truncables a siete anchos predefinidos y a cualquier ancho entre 64 y 4.096 dimensiones, con renormalización para similitud coseno.
- Instrucciones personalizables por petición mediante el campo `instruction`, extensión de NInfer sobre el endpoint `/v1/embeddings`.
- Vectores unitarios devueltos por el servidor, de modo que el producto escalar equivale a la similitud coseno.
- Compatibilidad con el SDK de OpenAI para Python apuntando a un servidor local.
- Compartición de pesos residentes con el modelo de chat Qwen3.8-27B en el mismo servidor NInfer.
- No soporta tool calling, agentes, visión, audio ni modo de razonamiento: es un adaptador exclusivamente de embeddings.

## Casos de uso

- Búsqueda semántica en documentación técnica: el adaptador puede indexar pasajes de hasta 8.192 tokens y servir consultas con instrucción específica, usando anchos de 256 o 1.024 dimensiones para reducir el coste de almacenamiento del índice vectorial.
- Recuperación aumentada (RAG) en producción sobre una sola RTX 4090: al compartir pesos con el modelo de chat, un único servidor NInfer puede alternar entre generación y embeddings sin cargar dos modelos, lo que simplifica el despliegue en entornos con VRAM limitada.
- Clasificación de tickets y mensajes de soporte: la tarea Banking77 muestra que el adaptador distingue intenciones bancarias con 0,819 de exactitud a 8 disparos y ancho 1.024, suficiente para enrutamiento automático.
- Análisis de sentimiento y emoción en reseñas: la tarea Emotion sube de 0,431 (predecesor) a 0,599 a ancho 1.024, lo que lo hace útil para monitorización de opiniones con etiquetado por similitud a prototipos.
- Deduplicación y agrupamiento de documentos: la tarea TwentyNewsgroups obtiene 0,517 de V-measure a ancho 1.024, adecuado para agrupar corpus periodísticos o incidencias repetidas.
- Búsqueda de similitud en bases de conocimiento internas con vectores de 64 dimensiones: a ese ancho la media MTEB es 0,626, lo que permite índices muy compactos en memoria para filtrado inicial antes de un reranking más costoso.
- Detección de duplicados en facturación o reclamaciones: el ejemplo de la model card (una solicitud de reembolso por cargo duplicado) ilustra el uso con instrucción personalizada para comparar mensajes de cliente.

## Benchmarks y rendimiento

Media de siete tareas MTEB (cada celda: embedding-2 / embedding-1 / Qwen3-Embedding-8B). Retrieval con nDCG@10, STS con correlación de Spearman, clasificación con exactitud a 8 disparos y clustering con V-measure.

| Tarea | Ancho 256 | Ancho 1024 | Ancho 4096 |
|---|---:|---:|---:|
| SciFact | 0,738 / 0,741 / 0,753 | 0,768 / 0,759 / 0,781 | 0,784 / 0,771 / 0,785 |
| NFCorpus | 0,350 / 0,348 / 0,369 | 0,387 / 0,390 / 0,415 | 0,395 / 0,398 / 0,414 |
| STSBenchmark | 0,864 / 0,851 / 0,935 | 0,870 / 0,860 / 0,936 | 0,867 / 0,859 / 0,935 |
| STS12 | 0,758 / 0,764 / 0,860 | 0,762 / 0,765 / 0,863 | 0,772 / 0,772 / 0,862 |
| Banking77 | 0,816 / 0,832 / 0,872 | 0,819 / 0,851 / 0,875 | 0,812 / 0,844 / 0,878 |
| Emotion | 0,597 / 0,403 / 0,654 | 0,599 / 0,432 / 0,660 | 0,598 / 0,431 / 0,664 |
| TwentyNewsgroups | 0,511 / 0,523 / 0,631 | 0,517 / 0,552 / 0,637 | 0,517 / 0,555 / 0,630 |
| Media | 0,662 / 0,637 / 0,725 | 0,674 / 0,658 / 0,738 | 0,678 / 0,661 / 0,738 |

A ancho 64 la media es 0,626 frente a 0,585 del predecesor. En recuperación de desarrollo (2.808 consultas contra 14.561 documentos) el MRR@10 es 0,900 a ancho 64, 0,935 a 256, 0,942 a 1.024 y 0,941 a 4.096. En el panel de consultas técnicas retenidas (1.000 consultas sintéticas, unos 316 pasajes por consulta) el nDCG@10 va de 0,991 a 0,997 según el ancho. Con tres clientes enviando 64 elementos por petición, el servidor procesó 52,6 elementos por segundo.

## Requisitos de hardware

- GPU: el adaptador está diseñado para una única RTX 4090 (arquitectura SM89); el ejemplo de la model card usa `./build-sm89/apps/ninfer-serve`.
- VRAM: no disponible de forma explícita; debe sumarse el peso del modelo base Qwen3.8-27B en formato NInfer (27.000 millones de parámetros) más el adaptador de 126 MB y la KV cache `rk4v4`.
- El estado más el elemento más largo deben caber en `--max-context`, que por defecto son 8.192 tokens; el ejemplo de arranque usa 32.768 con `--max-concurrency 3` y `--lora-slots 2`.
- Despliegue: exclusivamente mediante NInfer-4090 (`ninfer-serve`); no es compatible con vLLM, llama.cpp, Ollama, TGI, PEFT, Transformers, Sentence Transformers ni cargadores GGUF.
- Throughput medido: 52,6 elementos por segundo con tres clientes y lotes de 64.
- Latencia: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto por elemento | Media MTEB (7 tareas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qwen3.8-27b-embedding-2 | Adaptador sobre 27.000 M | 8.192 tokens | 0,678 (ancho 4.096) | Apache 2.0 | Solo formato `.ninfer` con NInfer-4090 |
| qwen3.8-27b-embedding-1 | Adaptador sobre 27.000 M | No disponible | 0,661 (ancho 4.096) | No disponible | Solo formato `.ninfer` |
| Qwen3-Embedding-8B | 8.000 M | No disponible | 0,738 (ancho 4.096) | No disponible | No disponible en la información |
| Qwen3.8-27B (base) | 27.000 M | No disponible | No aplica como embedder | Apache 2.0 (según base) | Formato NInfer y otros |

El adaptador supera a su predecesor en la media MTEB y en Emotion (+0,17 a +0,19), pero queda por debajo del profesor Qwen3-Embedding-8B en todas las tareas y pierde frente a embedding-1 en Banking77 (hasta 0,032) y TwentyNewsgroups (hasta 0,038).

## Limitaciones y advertencias

- Formato propietario: el fichero `.ninfer` no se puede cargar con PEFT, Transformers, Sentence Transformers ni GGUF; requiere el runtime NInfer-4090 y el artefacto base Qwen3.8-27B-NInfer.
- Los elementos de más de 8.192 tokens se rechazan, no se truncan, lo que obliga a trocear documentos largos antes de la petición.
- Los vectores de distintos adaptadores o anchos no son comparables entre sí; consultas y documentos deben embeberse con el mismo adaptador y ancho.
- El conjunto de desarrollo procede de las fuentes de entrenamiento, por lo que no constituye un benchmark independiente; el panel técnico de liberación puntúa cerca del techo (0,991-0,998) y tiene poder discriminativo limitado.
- El modelo profesor supera al adaptador en todas las tareas MTEB evaluadas (0,738 frente a 0,678 de media), por lo que no es la mejor opción si la calidad de recuperación es el criterio principal.
- El rendimiento en idiomas distintos del inglés no está documentado; la model card no declara idiomas soportados.
- No se han publicado datos sobre sesgos, tasas de alucinación en el modelo base ni comportamiento en dominios fuera de los evaluados.
- La licencia Apache 2.0 cubre el adaptador, pero el uso comercial depende también de la licencia de los pesos base Qwen3.8-27B.
- El adaptador no ofrece generación, tool calling ni razonamiento: es exclusivamente un codificador de embeddings.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorninja2/qwen3.8-27b-embedding-2
- Artefacto base Qwen3.8-27B NInfer: https://huggingface.co/tensorninja2/Qwen3.8-27B-NInfer
- Repositorio NInfer-4090: https://github.com/tensorninja/ninfer-4090
- Contrato de embeddings (documentación de servicio): https://github.com/tensorninja/ninfer-4090/blob/tensorninja/docs/serving.md#openai-embeddings
