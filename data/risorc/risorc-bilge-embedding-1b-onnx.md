# risorc/risorc-Bilge-embedding-1B-ONNX

## Resumen

risorc-Bilge-embedding-1B-ONNX es una exportacion no oficial a ONNX del modelo de embeddings de texto Bilge-embedding-1B, desarrollado originalmente por TÜBİTAK BİLGEM. Este repositorio, publicado por el usuario risorc, convierte el modelo original a formato ONNX Runtime y ofrece cuatro variantes de precision (fp32, fp16, int8 y q4) listas para ejecucion en CPU y CUDA. No incluye entrenamiento ni ajuste fino adicional: solo conversion de formato y cuantizacion de los pesos originales.

El modelo resuelve el problema de generar representaciones vectoriales densas de textos en turco e ingles para tareas de similitud semantica, recuperacion de informacion (RAG), clasificacion y agrupamiento. Emite vectores de 2048 dimensiones ya normalizados mediante L2, con similitud coseno como metrica natural. La ventana maxima de entrada es de 8192 tokens, aunque todas las mediciones publicadas usan como maximo 512.

Su relevancia radica en que empaqueta todo el pipeline (transformer con atencion bidireccional, mean pooling y normalizacion L2) en un unico grafo ONNX, lo que simplifica el despliegue en entornos de produccion sin dependencia de PyTorch. Al ser una cuantizacion comunitaria no oficial, no cuenta con el respaldo de TÜBİTAK y su licencia impone condiciones especificas de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo Llama con atencion bidireccional, mean pooling y normalizacion L2 |
| Parametros totales | 1,27 B |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (mediciones publicadas con maximo de 512) |
| Tipos de cuantizacion | fp32, fp16, int8 dinamica (MatMul), q4 weight-only (MatMulNBits, bloque 32, simetrica) |
| Idiomas soportados | tr (turco), en (ingles) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | ONNX (model.onnx + model.onnx_data por variante) |
| Dimension del embedding | 2048 |
| Capas | 16 |
| Entradas del grafo | input_ids [batch, seq] int64, attention_mask [batch, seq] int64 |
| Salida del grafo | sentence_embedding [batch, 2048] float32, ya normalizada |
| Tamano del repo | 11,6 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de 16 capas y 1,27 mil millones de parametros con estructura estilo Llama, pero ejecutado con atencion bidireccional: cada token atiende a la totalidad del texto en lugar de usar mascara causal. Sobre las representaciones resultantes se aplica mean pooling sobre todos los tokens, incluido el token inicial `<|begin_of_text|>`, y despues una normalizacion L2 que deja los vectores con norma unitaria. El resultado es un embedding de 2048 dimensiones optimizado para similitud coseno.

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. La model card de esta exportacion indica explicitamente que no se realizo entrenamiento ni ajuste fino: los pesos fueron convertidos y cuantizados. La innovacion tecnica de este repositorio es el empaquetado del pipeline completo en un unico grafo ONNX, lo que elimina pasos intermedios en inferencia y permite usar directamente el resultado como embedding normalizado.

## Capacidades

- Generacion de embeddings de texto de 2048 dimensiones para similitud semantica y recuperacion.
- Soporte de similitud coseno directa gracias a la normalizacion L2 incluida en el grafo.
- Procesamiento bilingue turco-ingles, con enfasis en tareas en turco (TurHistQuad, XQuAD-tr, Belebele-tr, STS22-tr, XNLI-tr).
- Recuperacion de informacion y RAG: el ejemplo de uso incluido aplica una plantilla de instruccion para consultas de recuperacion de pasajes.
- Clasificacion de pares de frases (PairClf) y clasificacion de sentimiento (MovieSent, ProductSent).
- Agrupamiento de textos (SIB200 clustering).
- No genera texto: es exclusivamente un modelo de feature-extraction.
- No dispone de tool calling, function calling ni capacidades de agente.
- No dispone de modo thinking, vision ni audio.

## Casos de uso

- Busqueda semantica en turco: indexar documentos y consultas con la variante int8 en CPU para obtener vectores normalizados y recuperar pasajes por similitud coseno, con una perdida media de solo 0,53 puntos respecto al modelo de referencia en 11 tareas.
- RAG sobre corpus turcos: usar la plantilla de instruccion de recuperacion incluida en la model card (prefijo "Yönerge: ... Sorgu: ") para embeber consultas y pasajes, desplegando el grafo q4 en CPU o CUDA segun la carga.
- Clasificacion de sentimiento en resenas: aprovechar los resultados de MovieSent (85,53 para q4) y ProductSent (70,78 para q4) para clasificar resenas de productos y peliculas en turco mediante un clasificador ligero sobre los embeddings.
- Deduplicacion y agrupamiento de documentos: usar la variante fp16 en CUDA para agrupar noticias o registros por similitud, con un rendimiento en clustering SIB200 de 54,36 para q4, cercano al de referencia.
- Deteccion de duplicados y similitud de pares: emplear la salida normalizada para calcular similitud coseno entre pares de frases en tareas de parafrasis o control de calidad de traducciones en el par ingles-turco.
- Despliegue en entornos sin PyTorch: integrar el grafo ONNX en servicios de inferencia basados en ONNX Runtime, con la variante int8 (2,15 GB) para servidores CPU y fp16 (2,54 GB) para GPU CUDA.
- Filtrado previo en pipelines de datos: usar la variante q4 (1,79 GB) para embeber grandes volumenes de texto en CPU antes de un reordenamiento mas costoso, aceptando una perdida de 0,17 puntos en la media de tareas.

## Benchmarks y rendimiento

Resultados de calidad frente al modelo original (media de 11 tareas y tareas principales):

| Variante | Tamano (GB) | cos mean | cos p1 | cos min | top-1 | top-10 | Retrieval | STS | PairClf | Clf | Clust | Media (11 tareas) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| float32 referencia (transformers) | 2,54 | 1 | 1 | 1 | 100 | 100 | 79,47 | 74,54 | 81,93 | 75,42 | 54,57 | 75,06 |
| BF16 original (transformers) | 2,54 | 0,99997 | 0,99995 | 0,9997 | 99,0 | 99,0 | 79,49 | 74,52 | 81,91 | 75,43 | 55,73 | 75,17 |
| fp32 | 5,07 | 1,00000 | 1,00000 | 1,0000 | 100,0 | 100,0 | n/a | n/a | n/a | n/a | n/a | n/a |
| fp16 | 2,54 | 1,00000 | 1,00000 | 1,0000 | 99,8 | 100,0 | 79,45 | 74,54 | 81,93 | 75,41 | 54,56 | 75,05 |
| int8 | 2,15 | 0,97342 | 0,95077 | 0,9173 | 73,3 | 80,3 | 79,15 | 74,21 | 81,10 | 74,46 | 54,98 | 74,53 |
| q4 | 1,79 | 0,98462 | 0,97359 | 0,9690 | 83,4 | 85,8 | 79,02 | 74,25 | 82,27 | 75,40 | 54,36 | 74,89 |

Resultados por tarea:

| Variante | TurHistQuad | XQuAD-tr | Belebele-tr | STS22-tr | STS17 en-tr | XNLI-tr | MassiveIntent | MassiveScenario | MovieSent | ProductSent | SIB200 clust |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| float32 referencia | 50,18 | 94,80 | 93,43 | 67,78 | 81,30 | 81,93 | 70,78 | 74,68 | 85,64 | 70,56 | 54,57 |
| BF16 original | 50,23 | 94,84 | 93,40 | 67,78 | 81,25 | 81,91 | 70,81 | 74,65 | 85,64 | 70,62 | 55,73 |
| fp32 | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a | n/a |
| fp16 | 50,13 | 94,80 | 93,43 | 67,79 | 81,29 | 81,93 | 70,77 | 74,68 | 85,62 | 70,56 | 54,56 |
| int8 | 50,07 | 94,45 | 92,92 | 68,12 | 80,30 | 81,10 | 70,02 | 73,86 | 83,99 | 69,97 | 54,98 |
| q4 | 49,16 | 94,35 | 93,55 | 67,37 | 81,13 | 82,27 | 70,77 | 74,51 | 85,53 | 70,78 | 54,36 |

Rendimiento en CPU (AMD EPYC 7C13, 32 hilos, 64 pasajes de Wikipedia turca con media de 93 tokens, lotes ordenados por longitud):

| Variante | Textos/s | Tokens/s |
|---|---:|---:|
| fp32 | 1,5 | 138 |
| int8 | 2,5 | 233 |
| q4 | 0,9 | 88 |

La model card advierte que la maquina estaba muy cargada durante la medicion, por lo que estos valores son cotas inferiores. El rendimiento en GPU (CUDA EP) no fue medido.

## Requisitos de hardware

- VRAM estimada: aproximadamente el tamano del archivo mas 1-2 GB (no medido). fp32: unos 5,07 GB; fp16: unos 2,54 GB; int8: unos 2,15 GB; q4: unos 1,79 GB.
- GPU recomendadas: CUDA para fp16 y q4, evaluados en una RTX 5090. Para fp32 en GPU, se requiere al menos 7-8 GB de VRAM.
- Cabe en GPU de consumo: si, las variantes fp16, int8 y q4 caben en GPUs de consumo con 8 GB o mas de VRAM; fp32 requiere al menos 8 GB.
- Opciones de despliegue: ONNX Runtime con CPUExecutionProvider o CUDAExecutionProvider. No se mencionan otros motores (vLLM, llama.cpp, TGI, Ollama).
- Latencia y throughput: en CPU EPYC 7C13 con 32 hilos, entre 0,9 y 2,5 textos/s y entre 88 y 233 tokens/s segun variante (cotas inferiores por carga de la maquina). En GPU no hay datos medidos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimension | Idiomas | Licencia | Formato |
|---|---:|---:|---:|---|---|---|
| risorc-Bilge-embedding-1B-ONNX | 1,27 B | 8192 | 2048 | tr, en | bilge-community-1.0 | ONNX |
| BILGEM-AI/Bilge-embedding-1B | 1,27 B | 8192 | 2048 | tr, en | bilge-community-1.0 | safetensors |
| Otros modelos de embeddings bilingues de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas de la misma categoria no esta disponible en la informacion proporcionada. El unico modelo comparable documentado es el original BILGEM-AI/Bilge-embedding-1B, del que esta exportacion deriva y cuyos resultados de referencia (float32 y BF16) se incluyen en las tablas de benchmarks.

## Limitaciones y advertencias

- Cuantizacion no oficial: no fue creada, probada ni respaldada por TÜBİTAK ni TÜBİTAK BİLGEM; los pesos fueron modificados (conversion de formato y cuantizacion).
- Perdida de calidad en int8: la similitud coseno media baja a 0,97342 y el top-1 a 73,3, con un descenso de 0,53 puntos en la media de 11 tareas. La variante q4 conserva mejor la calidad (cos mean 0,98462, media 74,89) pero con menor rendimiento en CPU (0,9 textos/s).
- Solo turco e ingles: no hay soporte documentado para otros idiomas.
- Ventana de contexto: aunque el maximo es de 8192 tokens, todas las mediciones publicadas usan como maximo 512; el comportamiento mas alla de esa longitud no esta verificado.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes erroneas en dominios alejados de los datos de entrenamiento del modelo original.
- Licencia bilge-community-1.0: es una licencia "other" con condiciones especificas; debe revisarse el archivo LICENSE antes de cualquier uso comercial.
- Sin datos de rendimiento en GPU: no se midio la velocidad con CUDA EP, solo se verifico que fp16 y q4 funcionan en una RTX 5090.
- Mediciones en CPU con maquina cargada: los valores de throughput son cotas inferiores y no representan un entorno en reposo.
- Sin soporte de tool calling, agentes ni generacion de texto: es exclusivamente un modelo de embeddings.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/risorc/risorc-Bilge-embedding-1B-ONNX
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-embedding-1B
- Licencia Bilge: https://bilge.gov.tr/license
