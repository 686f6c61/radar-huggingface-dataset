# strangelab/gte-reranker-modernbert-base-fp16-storage

## Resumen

`gte-reranker-modernbert-base-fp16-storage` es una version cuantizada en FP16 del reranker cross-encoder `Alibaba-NLP/gte-reranker-modernbert-base`, publicada por el usuario `strangelab`. Su proposito es reordenar (rerank) resultados de busqueda puntuando cada pasaje candidato frente a una consulta, una tarea clave en pipelines RAG y motores de busqueda local. La particularidad de esta variante es que reduce el peso de descarga de 598,44 MB a 300,48 MB almacenando la mayoria de matrices en FP16, manteniendo la cabeza de clasificacion y los tensores unidimensionales en su dtype original.

El modelo se apoya en la arquitectura ModernBERT, un transformer encoder optimizado para contextos largos y ejecucion eficiente, con 149.605.633 parametros. Esta pensado para ejecutarse en CPU mediante `sentence-transformers` (CrossEncoder) y tambien es compatible con backends como Open WebUI o text-embeddings-inference. Su relevancia actual radica en que permite reranking de calidad con ventanas de hasta 2.048 tokens en hardware sin GPU, algo habitual en despliegues de busqueda local y asistentes sobre documentacion propia.

La ficha se basa en la informacion publicada en Hugging Face y en las mediciones declaradas por el autor; no se dispone de datos adicionales de entrenamiento ni de benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, cross-encoder para reranking) |
| Parametros totales | 149.605.633 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (limite usado en las pruebas del autor) |
| Tipos de cuantizacion | FP16 en almacenamiento para la mayoria de matrices; cabeza de clasificacion y tensores 1D en dtype original; carga en float32 en CPU |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,3 GB) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en ModernBERT: recibe pares (consulta, pasaje) y produce una puntuacion de relevancia mediante una cabeza de clasificacion. ModernBERT introduce mejoras sobre BERT clasico como atencion con rotatory embeddings, alternancia de capas locales y globales, y soporte nativo de contextos largos, lo que encaja con el uso de ventanas de 2.048 tokens. Al ser un modelo de ranking, no genera texto: su salida es un score por par.

Esta variante concreta no ha sido reentrenada; es una conversion de almacenamiento del checkpoint original de Alibaba-NLP. La model card indica que la mayoria de matrices de pesos se guardan en FP16, mientras que la cabeza de clasificacion y los tensores unidimensionales conservan el dtype de origen. El cargador estandar de Torch en CPU puede ejecutar el checkpoint en float32. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni tecnicas de ajuste (RLHF/DPO) en la informacion proporcionada.

## Capacidades

- Reranking de pasajes y documentos: puntua pares consulta-pasaje para reordenar candidatos de un sistema de recuperacion.
- Procesamiento de contextos largos de hasta 2.048 tokens, adecuado para tablas extensas y pasajes largos.
- Ejecucion en CPU mediante `sentence-transformers` CrossEncoder, sin necesidad de GPU.
- Compatibilidad con Open WebUI como backend de reranking local (backend Torch).
- Compatibilidad con text-embeddings-inference y con exportaciones ONNX del repositorio upstream.
- Funcion de activacion configurable (el ejemplo usa sigmoide para obtener scores entre 0 y 1).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- Capacidades multilingues: no disponible.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperacion inicial (por ejemplo, busqueda lexica o vectorial), el modelo reordena los candidatos puntuando cada pasaje frente a la consulta, mejorando la precision del contexto que se envia al LLM generador.
- Busqueda local sobre documentacion propia en CPU: al ejecutarse en CPU con 300 MB de pesos, es viable en portatiles y servidores sin GPU para indexar y reordenar documentacion tecnica o wikis internas.
- Reranking de tablas largas: las pruebas del autor muestran coincidencia 24/24 en la primera tabla tanto con tablas completas como con ventanas de filas que conservan cabeceras, lo que lo hace util en busqueda sobre informes y hojas de calculo.
- Integracion en Open WebUI: se puede configurar el model ID como reranker local en el backend Torch de Open WebUI para mejorar las respuestas del asistente sobre documentos cargados.
- Preguntas sobre pasajes de prosa (estilo SQuAD): coincidencia 16/16 en la primera respuesta en las pruebas del autor, util para sistemas de QA extractiva donde se necesita seleccionar el pasaje correcto.
- Despliegue en entornos con restricciones de memoria: la reduccion de 598,44 MB a 300,48 MB facilita contenedores pequenos y despliegues edge.
- Servicio de ranking via text-embeddings-inference: compatible con endpoints de TEI para exponer el reranker como API HTTP en un cluster.

## Benchmarks y rendimiento

Los datos disponibles provienen de las mediciones declaradas por el autor (no verificadas) en un test propio con CrossEncoder en CPU y limite de 2.048 tokens:

| Metrica | Valor |
|---|---|
| Descarga de pesos (MB) | 300,48 |
| Descarga de pesos de referencia (MB) | 598,44 |
| Coincidencia en primera tabla, tablas completas | 24/24 |
| Coincidencia en primera tabla, ventanas con cabeceras | 24/24 |
| Coincidencia en primer pasaje, SQuAD | 16/16 |

No se han publicado resultados de benchmarks estandar (MMLU, MTEB, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; en CPU el checkpoint se carga en float32 (aproximadamente 600 MB de RAM para los pesos en float32, segun el tamano de 149,6 M de parametros).
- GPU recomendadas: no disponible; el modelo esta orientado a CPU, aunque puede ejecutarse en cualquier GPU con soporte de PyTorch.
- Cabe en consumer GPU: si, en cualquier GPU consumer, aunque su diseno apunta a ejecucion en CPU.
- Opciones de despliegue: `sentence-transformers` (CrossEncoder), Open WebUI (backend Torch), text-embeddings-inference, exportaciones ONNX del repositorio upstream.
- Latencia y throughput estimados: no disponible; las pruebas del autor se hicieron en CPU con entradas de 2.048 tokens sin reportar tiempos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `strangelab/gte-reranker-modernbert-base-fp16-storage` | 149,6 M | 2.048 tokens (pruebas) | Apache 2.0 | Version FP16, 300,48 MB de pesos, orientada a CPU |
| `Alibaba-NLP/gte-reranker-modernbert-base` | 149,6 M | no disponible | Apache 2.0 | Modelo base original, 598,44 MB de pesos |
| Otros rerankers de la familia GTE | no disponible | no disponible | no disponible | No se dispone de datos en la informacion proporcionada |

La comparativa se limita al modelo base del que deriva, ya que no hay datos de alternativas en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo de ranking, no generativo: no produce texto ni respuestas, solo puntuaciones de relevancia.
- Los resultados de benchmarks son mediciones propias del autor, marcadas como no verificadas, sobre un conjunto de prueba reducido (24 consultas de tablas y 16 de SQuAD); no equivalen a evaluaciones estandar como MTEB.
- El limite de contexto de 2.048 tokens implica truncar pasajes mas largos; en documentos extensos habra que trocear en ventanas.
- Idiomas soportados no disponibles: no se puede garantizar el rendimiento en castellano sin evaluacion propia.
- Riesgo de sesgo y alucinacion: al no generar texto, el riesgo de alucinacion se traslada a la seleccion de pasajes irrelevantes; no hay informacion sobre sesgos del modelo base.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar las condiciones del modelo base upstream.
- La cuantizacion FP16 en almacenamiento puede introducir diferencias numericas menores frente al modelo original; el autor reporta coincidencia total en sus pruebas, pero no se ha medido en otros dominios.
- Para produccion, verificar el comportamiento con el backend elegido (Torch, ONNX, TEI) y con la longitud real de los pasajes del caso de uso.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strangelab/gte-reranker-modernbert-base-fp16-storage
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-reranker-modernbert-base/tree/f7481e6055501a30fb19d090657df9ec1f79ab2c
- Dataset de benchmark citado: https://huggingface.co/datasets/ibm-research/NQTablesRetrieval
- Mediciones y limitaciones del autor: https://huggingface.co/strangelab/gte-reranker-modernbert-base-fp16-storage/blob/24922e34a17cf8324f19300e049435ff5ef662f8/README.md
