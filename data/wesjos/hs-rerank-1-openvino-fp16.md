# wesjos/hs-rerank-1-openvino-fp16

## Resumen

hs-rerank-1-openvino-fp16 es una conversion no oficial a formato OpenVINO en precision fp16 del modelo de reranking hindsight-ai/hs-rerank-1, un cross-encoder basado en ModernBERT de 113,8 millones de parametros y 8 capas que se emplea como segunda etapa de reordenacion en pipelines de recuperacion (RAG, busqueda semantica, memoria de agentes). Lo publica el usuario wesjos y lo acompanha de un servicio FastAPI compatible con el protocolo /rerank de HuggingFace Text Embeddings Inference (TEI), ejecutable integramente en CPU y conectable sin cambios de codigo a Hindsight mediante la variable HINDSIGHT_API_RERANKER_PROVIDER=tei.

El modelo base, jhu-clsp/mmBERT-small afinado como hindsight-ai/hs-rerank-1, puntua pares query-documento y devuelve logits en crudo (sin sigmoid) que el cliente ordena. La relevancia de esta conversion es operativa: el grafo OpenVINO fp16 ocupa 227,6 MB y, segun el autor, mantiene una correlacion de Spearman de 1,000000 respecto al modelo original en fp32 con una diferencia maxima de logit de 0,0027, todo ello con un proceso de inferencia que cabe en un servidor Xeon sin acelerador AMX.

La ficha recoge las especificaciones, las cifras de rendimiento publicadas en la model card y las limitaciones observadas, sin inventar datos ausentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT cross-encoder (transformer encoder bidireccional), 8 capas, 6 cabezas de atencion, hidden 384 |
| Parametros totales | 113,8 M |
| Parametros activos | no es MoE; no aplica |
| Longitud de contexto | 1024 tokens en el tokenizer de la conversion (el modelo base declara soporte de hasta 8192) |
| Tipos de cuantizacion | fp16 (IR OpenVINO); se descarto int8 por perdida de precision (Spearman NaN) |
| Idiomas soportados | ingles, chino |
| Licencia | MIT |
| Formato de pesos | OpenVINO IR (rerank_fp16.xml + rerank_fp16.bin), tokenizer fast (tokenizer.json) |
| Tamano del repositorio | 0,3 GB |
| Entrada del modelo | input_ids y attention_mask (sin token_type_ids) |
| Salida del modelo | logits sin sigmoid, a convertir por el cliente |
| Servicio incluido | FastAPI compatible con TEI /rerank, ejecucion en CPU |

## Arquitectura y entrenamiento

El modelo base jhu-clsp/mmBERT-small pertenece a la familia ModernBERT, un encoder transformer optimizado para longitud de contexto mediante atencion rotatoria y capas normalizadas con mayor eficiencia computacional. Sobre esa base, hindsight-ai/hs-rerank-1 se entrena como cross-encoder binary classifier: la entrada es un par (query, documento) tokenizado de forma conjunta y la salida es un logit que ordena la relevancia del documento. La conversion de este repositorio no re-entrena el modelo, sino que exporta el grafo mediante torch.onnx.export con opset 17, lo convierte con ov.convert_model y lo guarda en OpenVINO IR comprimido a fp16.

La model card no detalla el dataset de entrenamiento, el numero de tokens, ni si hubo DPO, RLHF o destilacion. La informacion publicada en este repositorio se centra en la exportacion, los scripts de validacion y las metricas de rendimiento del despliegue, no en la historia de entrenamiento. Las innovaciones documentadas son de inferencia: batching con relleno ajustado al maximo del lote, agrupacion por presupuesto de tokens y ejecucion paralela sobre varios streams de OpenVINO.

## Capacidades

- Puntuacion de relevancia query-documento: devuelve un logit por par, util como etapa de reranking sobre candidatos recuperados por una primera fase.
- Soporte de idiomas en y zh, con handling de pares multilingues segun el tokenizer fast de mmBERT-small.
- Compatibilidad de protocolo con TEI /rerank (POST con query, texts y return_text, respuesta con index y score ordenados).
- Integracion directa con Hindsight para memoria de agentes mediante HINDSIGHT_API_RERANKER_PROVIDER=tei y HINDSIGHT_API_RERANKER_TEI_URL.
- Inferencia solo en CPU con OpenVINO Runtime; no requiere GPU ni NVIDIA.
- Replica de resultados del modelo fp32: el autor reporta Spearman 1,000000 y coincidencia total en top-1 sobre 56 pares reales.
- No soporta generacion de texto, razonamiento, codigo, vision, audio ni tool calling: es un modelo de reranking discriminativo.

## Casos de uso

- Reranking en pipelines RAG: se recupera un conjunto amplio de fragmentos con un retriever vectorial y se reordena con este modelo antes de construir el prompt. La ventana de 1024 tokens cubre fragmentos tipicos de documentacion y su coste en CPU (entorno a 1-2 s para 56 pares) es adecuado para entornos sin GPU.
- Memoria de agentes en Hindsight: el modelo encaja en el proveedor TEI de Hindsight para reordenar recuerdos recuperados antes de inyectarlos en el contexto del agente; el autor documenta un recorte de latencia de 4,33 s a 1,69 s en modo mid.
- Busqueda semantica interna: como segunda fase tras BM25 o embeddings en corpus pequenos y medianos en ingles o chino, en despliegues on-premise con CPU.
- Ranking de articulos, tickets o documentacion tecnica: ordenar resultados de busqueda en portales corporativos con restricciones de datos que impidan servicios externos de inferencia.
- Validacion de relevancia en experimentos de recuperacion: la precision equivalente al modelo fp32 permite usar el despliegue para evaluar recalls sin depender de GPU.
- Filtrado de respuestas largas en plataformas de soporte: agrupar preguntas y articulos de ayuda y presentar los mas relevantes por delante en la interfaz, con presupuestos de tokens ajustados por lote.

## Benchmarks y rendimiento

La model card no reporta benchmarks academicos tipo MMLU, HumanEval o BEIR; en su lugar mide acuerdo con el modelo original en fp32 y latencias sobre una carga real de recall.

| Metrica | Resultado |
|---|---|
| Correlacion de Spearman vs torch fp32 (56 pares reales) | 1,000000 |
| Coincidencia en top-1 vs torch fp32 | 100 % |
| Diferencia maxima de logit vs fp32 | 0,0027 (menor de 0,001 tras sigmoid) |
| torch fp32 (8 hilos, 56 pares) | 3,83 s |
| OpenVINO fp16 con relleno al ancho global (8 hilos) | 5,4 s |
| OpenVINO fp16 con lote cortado al maximo del lote | 1,77-1,95 s |
| OpenVINO THROUGHPUT con 6 streams y agrupacion por lotes | 1,08-1,26 s |
| 4 peticiones concurrentes (56 pares cada una) | mediana 2,74 s, maximo 3,96-4,41 s |
| 6 peticiones concurrentes | mediana 3,23 s, maximo 5,39-5,53 s |
| NNCF int8 | descartado: Spearman NaN y top-1 distinto |
| Extremo a extremo Hindsight recall (budget mid) | 4,33 s -> 1,69 s (2,6x) |
| Extremo a extremo 4 concurrentes | 25,8 s -> 5,52 s (4,7x) |

Hardware de las mediciones: Xeon Platinum 8275CL con 16 nucleos logicos, sin AMX. Corpus de prueba: query+doc con tokenizacion mediana de 123 tokens y maximo de 603; documentos con mediana de 254 palabras y maximo de 919.

## Requisitos de hardware

- El autor solo documenta ejecucion en CPU; no hay cifras publicadas para GPU.
- Memoria de proceso: el grafo fp16 ocupa 227,6 MB, mas overhead de OpenVINO y del servicio; el repositorio completo son 0,3 GB.
- No requiere VRAM; el autor reporta inferencia en un Xeon Platinum 8275CL de 16 hilos, sin AMX.
- No se ha publicado soporte para consumer GPU como RTX 4090 ni integracion con vLLM, llama.cpp u Ollama.
- Despliegue recomendado: OpenVINO Runtime + uvicorn con service.py del propio repositorio; variables RERANK_THREADS, RERANK_POOL_SIZE, RERANK_HINT, RERANK_TOKEN_BUDGET, RERANK_BATCH_MAX y RERANK_PARALLEL_MAX.
- La inferencia se acelera con PERFORMANCE_HINT=THROUGHPUT y NUM_STREAMS=8; el autor advierte que multi-worker por proceso rinde peor (4 workers x 4 hilos llega a 8-10 s).
- Latencia y throughput estimados: envio individual de 56 pares entre 1,08 y 1,95 s; 4 peticiones concurrentes entorno a 2,74 s de mediana y hasta 4,4 s como maximo.
- Alternativa de integracion: Hindsight con HINDSIGHT_API_RERANKER_PROVIDER=tei y HINDSIGHT_API_RERANKER_TEI_URL apuntando al servicio en el puerto 8892.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Rendimiento documentado |
|---|---|---|---|---|---|---|
| wesjos/hs-rerank-1-openvino-fp16 | 113,8 M | 1024 en tokenizer (base 8192) | en, zh | MIT | OpenVINO IR fp16 | Spearman 1,0 vs base; 1,08-1,95 s por 56 pares en CPU |
| hindsight-ai/hs-rerank-1 | 113,8 M | hasta 8192 | en, zh | MIT | safetensors / PyTorch | Sin cifras de benchmarks publicadas en la informacion disponible |
| jhu-clsp/mmBERT-small | 113,8 M | hasta 8192 | en (multi en familia mmBERT) | MIT | safetensors | No disponible; es el encoder base sin cabeza de reranking |

No se han publicado comparativas contra otros cross-encoders (BGE reranker, Cohere rerank o jina-reranker) en la informacion proporcionada. La comparacion con el modelo base y con mmBERT-small es la unica directamente soportada por los datos.

## Limitaciones y advertencias

- Es una conversion no oficial: la model card aclara que la calidad se fundamenta en los datos de validacion del autor y no cuenta con aval de Hindsight.
- El modelo devuelve logits sin sigmoid. Interpretar la salida como probabilidad sin aplicar la funcion logistica produce errores en umbrales y rankings.
- No pasar tres entradas tipo BERT con token_type_ids: el grafo OpenVINO acepta solo input_ids y attention_mask.
- La distancia entre la puntuacion del despliegue y la de fp32 no es nula (maximo 0,0027 en logit); en casos con empates muy ajustados puede alterar el orden relativo.
- La cuantizacion int8 no es viable segun las pruebas del autor: Spearman NaN y top-1 discrepante; no usar NNCF int8 para produccion.
- El rendimiento estaba calibrado para un Xeon 8275CL sin AMX. Los numeros pueden variar en otros procesadores, especialmente en aquellos con distinta cache y vectorizacion.
- La configuracion multi-worker por proceso degrada el rendimiento (8-10 s en la prueba del autor); hay que usar streams concurrentes dentro de un solo proceso.
- El tokenizer de esta conversion trae max_length=1024. Para textos mas largos que el modelo base admite se requiere ampliar la configuracion manualmente y validar el impacto en memoria y tiempo.
- La atencion del encoder es cuadratica en la secuencia: 1024 tokens multiplica el coste frente a lotes cortos; el relleno al ancho global en un lote es el principal cuello de botella.
- El modelo es solo de reranking: no genera texto ni acepta instrucciones en lenguaje natural.
- Sesgos: la model card no documenta evaluación de sesgos; al entrenarse con datos presumiblemente en ingles y chino, el rendimiento y la robustez fuera de esos idiomas no estan garantizados.
- Riesgo de falso positivo en dominios fuera de distribucion; los rankings deben combinarse con umbrales o con supervisión humana cuando las decisiones tengan impacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wesjos/hs-rerank-1-openvino-fp16
- Modelo base: https://huggingface.co/hindsight-ai/hs-rerank-1
- Encoder de partida: https://huggingface.co/jhu-clsp/mmBERT-small
- Documentacion TEI (protocolo /rerank): https://huggingface.co/docs/text-embeddings-inference
- OpenVINO Runtime: https://github.com/openvinotoolkit/openvino
- Hindsight: no se proporciona URL en la informacion disponible.
