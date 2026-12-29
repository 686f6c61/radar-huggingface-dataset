# tensorwire/Qwen3-Reranker-0.6B-int5k32

## Resumen

`tensorwire/Qwen3-Reranker-0.6B-int5k32` es una cuantizacion a 5 bits del modelo de reranking Qwen3-Reranker-0.6B de Qwen, realizada por Tensorwire. El modelo original es un cross-encoder especializado en rankear documentos frente a una consulta: recibe un par query-documento y responde con una puntuacion que permite reordenar los resultados de un sistema de recuperacion. No es un modelo generativo de chat, sino un juez de relevancia.

La cuantizacion emplea un formato propio denominado int5k32, que replica la estructura de bloques del Q5_K de llama.cpp (grupos de 256 pesos subdivididos en bloques de 32, con enteros de 5 bits, escalas y minimos de 6 bits y factores FP16 por grupo), lo que da una media de 5,5 bits por peso. El resultado son 197 tensores cuantizados (0,41 GB) y 114 tensores en FP16 (0,31 GB) repartidos en 28 ficheros de capa y un fichero `skeleton.safetensors`, con un total de 0,98 GB en disco.

Es relevante porque facilita el despliegue de un reranker compacto en etapas de reordenacion de pipelines RAG o de busqueda. La contrapartida es que el formato solo lo carga el motor Tensorwire: transformers y vLLM no pueden abrir este layout como modelo, por lo que para esos entornos hay que usar el repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de Qwen3, adaptado como cross-encoder de reranking (28 capas segun los ficheros del repo) |
| Parametros totales | 0.6B (denominacion del modelo base); recuento de parametros sin verificar en este repo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | int5k32 (5,5 bits por peso) en capas lineales y cabeza de salida; FP16 en embeddings y normalizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors por capa (`L00000.safetensors` a `L00027.safetensors`) + `skeleton.safetensors`, con `chain-freeze.json`, `model.safetensors.index.json` y `MANIFEST.md5` |

Ficheros y pesos del repositorio:

| Tipo almacenado | Tensores | Tamano |
|---|---|---|
| int5k32 | 197 | 0,41 GB |
| F16 | 114 | 0,31 GB |
| Total | 311 | 0,98 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen/Qwen3-Reranker-0.6B, un transformer decoder-only de Qwen3 de 0,6B parametros, afinado especificamente para ranking de documentos mediante cross-encoding. El repo de Tensorwire conserva las 28 capas del original y los ficheros de configuracion y tokenizador sin modificar (`config.json`, `generation_config.json`, `tokenizer.json`, `tokenizer_config.json`). No se proporcionan datos sobre tokens de entrenamiento, composicion del dataset ni etapas de RLHF o DPO del modelo base.

La innovacion del repo es el formato int5k32. Cada fila de una matriz de pesos se divide en grupos de 256 pesos, y cada grupo en 8 bloques de 32. Cada peso se almacena como entero de 5 bits; cada bloque lleva una escala y un minimo de 6 bits, y cada grupo lleva dos factores FP16 para ambos. La estructura de bloques coincide con la del Q5_K de llama.cpp, aunque el orden de bytes es propio de Tensorwire. Las capas lineales y la cabeza de salida usan int5k32, mientras que el embedding y las normas se mantienen en FP16. Ademas, el original comparte una matriz entre embedding y cabeza de salida; en esta version son dos tensores separados: el embedding en FP16 y la cabeza de salida cuantizada. Los valores BF16 de los tensores convertidos a FP16 pierden bits en valores muy pequenos. La fuente es `Qwen/Qwen3-Reranker-0.6B` en la revision `e61197ed45024b0ed8a2d74b80b4d909f1255473`.

## Capacidades

- Reranking de documentos: puntua la relevancia de un documento frente a una consulta (pipeline `text-ranking`).
- Salida binaria tipo juez (si/no) sobre la adecuacion del documento a la consulta, requiriendo el formato de prompt descrito en la model card del original.
- Integracion en etapas de reordenacion de sistemas RAG y de busqueda hibrida.
- No es un modelo de chat ni de generacion abierta; no soporta tool calling ni razonamiento multi-paso como tales.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales: ninguna adicional documentada; el prompt lo debe construir el usuario porque `chat_template.jinja` del autor original no se incluye.

## Casos de uso

- Reordenacion en pipelines RAG: tras una primera recuperacion vectorial o BM25 de, por ejemplo, 50 candidatos, se usa el modelo para puntuar cada par query-documento y quedarse con los 5-10 mas relevantes antes de la generacion.
- Busqueda en documentacion tecnica interna: el reranker prioriza fragmentos de manuales o wikis frente a consultas de empleados, reduciendo ruido en el contexto que se pasa al LLM.
- Atencion al cliente con base de conocimiento: se puntuan articulos y FAQ ante la pregunta del usuario y se seleccionan los datos de mayor relevancia para la respuesta.
- Filtrado de resultados en buscadores verticales: por ejemplo, portales de empleo o catalogo de productos, donde una busqueda inicial amplia se refina con un score de relevancia mas fiable.
- Deduplicacion y seleccion de evidencias en verificacion de afirmaciones: se puntuan pasajes candidatos para decidir cual respalda una afirmacion antes de la fase de razonamiento.
- Evaluacion offline de sistemas de recuperacion: uso como evaluador de relevancia para comparar configuraciones de embedding o de chunking con un juez barato y local.
- Reordenacion en entornos con GPU de poca memoria o CPU: la version cuantizada reduce el peso en disco a menos de 1 GB, util en despliegues perimetrales con el motor Tensorwire.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del repo indica expresamente que las puntuaciones del modelo original pertenecen a los pesos originales ejecutados con el software del autor, no a esta cuantizacion.

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 0,98 GB en disco (0,41 GB int5k32 + 0,31 GB F16). El peso en memoria es del orden de 1 GB, mas la memoria de activaciones y el contexto del motor Tensorwire, sin cifra oficial en la informacion disponible.
- GPU recomendadas: no hay requisitos oficiales del motor Tensorwire; por tamano cabe en GPU consumer (por ejemplo RTX 3060/4060 de 8 GB o superiores) y en entornos de GPU de datacenter sobredimensionados para esta carga.
- Compatibilidad con motores: solo el motor Tensorwire. Los ficheros `.safetensors` se abren en cualquier lector safetensors, pero transformers y vLLM no pueden cargar este layout como modelo; para esos programas hay que usar `Qwen/Qwen3-Reranker-0.6B`.
- Opciones de despliegue: Tensorwire (unico soportado). llama.cpp no es compatible (no es GGUF).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Formato / compatibilidad |
|---|---|---|---|---|---|
| tensorwire/Qwen3-Reranker-0.6B-int5k32 | 0,6B, cuantizado a 5,5 bits | No disponible | Sin benchmarks propios; divergente del original por cuantizacion | Apache-2.0 | Safetensors por capa, solo motor Tensorwire |
| Qwen/Qwen3-Reranker-0.6B | 0,6B | No disponible en la informacion | Benchmarks publicados en la card original | Apache-2.0 | Pesos originales, compatible con transformers/vLLM |
| Alternativas de reranking open source de tamano similar | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los pesos de 5 bits son cercanos a los originales pero no identicos; las respuestas pueden diferir de las del modelo base.
- Es un juez, no un modelo de chat: solo responde si/no a la pregunta de si un documento encaja con una consulta y necesita el formato de prompt que describe la card original.
- El `chat_template.jinja` del autor original no se incluye; el template de `tokenizer_config.json` es el template generico de chat de Qwen3 y produce un prompt incorrecto para este modelo. Hay que construir el prompt manualmente.
- La conversion de tensores BF16 a FP16 hace que valores muy pequenos pierdan precision.
- Los benchmarks publicados por Qwen corresponden al original, no a esta cuantizacion, y no se han reproducido aqui.
- Compatibilidad limitada: no carga en transformers, vLLM ni llama.cpp; requiere el motor Tensorwire.
- Licencia Apache-2.0 igual que el original; el repo cita Apache-2.0 y no incluye fichero de licencia propio, aunque el `LICENSE` del base Qwen3-0.6B-Base es Apache-2.0 con copyright de Alibaba Cloud.
- Este trabajo no ha sido revisado por Qwen.
- Riesgo de alucinacion y sesgos: aplican los del modelo original, no documentados en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tensorwire/Qwen3-Reranker-0.6B-int5k32
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Licencia del base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B/blob/e61197ed45024b0ed8a2d74b80b4d909f1255473/README.md
