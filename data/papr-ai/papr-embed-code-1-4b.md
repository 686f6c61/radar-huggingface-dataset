# papr-ai/papr-embed-code-1-4b

## Resumen

papr-embed-code-1-4b es un modelo de embeddings de texto de codigo abierto especializado en recuperacion de codigo (code retrieval), desarrollado por papr-ai. Se trata de un ajuste fino de Qwen/Qwen3-Embedding-4B sobre datos de recuperacion de codigo, y devuelve un unico vector denso de 2560 dimensiones para cada entrada. No acepta esquemas estructurados (para eso el autor ofrece papr-embed-schema-1).

El modelo esta pensado para tareas de busqueda semantica sobre codigo: consultas en lenguaje natural hacia codigo, codigo hacia codigo y consultas SQL. Con 4.021 millones de parametros y una longitud maxima de secuencia de 8192 tokens, se posiciona como una alternativa especializada frente al modelo base, que es mas equilibrado para texto general.

Su relevancia actual radica en que ofrece pesos abiertos con licencia Apache 2.0, integracion directa con sentence-transformers y compatibilidad con text-embeddings-inference, lo que facilita su despliegue en pipelines RAG orientados a bases de codigo. El autor advierte explicitamente de que no es una mejora generalista: en recuperacion de prosa rinde igual o peor que el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen/Qwen3-Embedding-4B) |
| Parametros totales | 4.021.774.336 (4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | no disponible (el autor reporta fp32 como referencia y que fp16 cuesta ~0,8 puntos; no se publican recetas de cuantizacion) |
| Idiomas soportados | ingles y codigo unicamente (no evaluado en otros idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

Datos adicionales: dimension del embedding 2560, pooling de ultimo token con normalizacion L2, tamano del repositorio 16,1 GB.

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Embedding-4B, un transformer de 4B parametros con pooling de ultimo token y normalizacion L2, y se ajusta posteriormente sobre datos de recuperacion de codigo. La salida es un vector denso de 2560 dimensiones. Las consultas se codifican con una instruccion en el formato `Instruct: {instruction}\nQuery:{query}`, mientras que los documentos se codifican sin instruccion; las instrucciones concretas usadas en la evaluacion estan en `task_prompts.json`.

El entrenamiento utilizo exclusivamente splits de entrenamiento, sin usar ningun split de test. El modelo vio los splits de entrenamiento de 8 de las 10 tareas de CoIR (CodeFeedback-ST y CodeTransOcean-Contest nunca se entrenaron), ademas del split de entrenamiento de SciFact. El autor declara estos datos en los metadatos de MTEB. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de embeddings densos de texto y codigo (feature-extraction, sentence-similarity).
- Recuperacion de codigo: lenguaje natural a codigo, codigo a codigo y consultas SQL.
- Soporte de instrucciones por consulta mediante el prefijo `Instruct: ... Query: ...`.
- Normalizacion L2 opcional para similitud coseno.
- Compatibilidad con text-embeddings-inference y endpoints compatibles.
- Capacidad multilingue: no disponible; el autor indica que es solo ingles y codigo.
- Tool calling, agentes, vision, audio o modo de razonamiento: no disponible (es un modelo de embeddings, no generativo).

## Casos de uso

- Busqueda semantica sobre repositorios de codigo: indexar funciones y ficheros como documentos y recuperar fragmentos relevantes a partir de consultas en lenguaje natural, aprovechando la ventana de 8192 tokens para incluir funciones completas con su contexto.
- Asistentes de programacion con RAG: integrar el modelo en un pipeline que recupere ejemplos de codigo de la base interna antes de que un LLM genere la respuesta, mejorando la precision en preguntas tipo StackOverflow (96,72 nDCG@10 en StackOverflowQA).
- Generacion de SQL asistida: recuperar consultas SQL similares a partir de una pregunta en lenguaje natural (72,27 nDCG@10 en SyntheticText2SQL), util en herramientas de BI o analitica.
- Deduplicacion y busqueda de codigo interno: detectar fragmentos duplicados o casi identicos entre repositorios mediante similitud coseno sobre los embeddings normalizados.
- Traduccion y equivalencia entre lenguajes: recuperar implementaciones equivalentes entre lenguajes de programacion (93,02 nDCG@10 en CodeTransOcean-Contest), util en migraciones de codigo.
- Sistemas de recomendacion de fragmentos en editores: sugerir codigo relacionado con el contexto actual del desarrollador, con latencia baja al ejecutarse en GPU consumer o servidores con text-embeddings-inference.
- Clasificacion y clustering de issues o preguntas tecnicas: agrupar tickets y preguntas por similitud semantica en dominios de codigo.

## Benchmarks y rendimiento

Evaluacion con mteb 2.10.0, fp32, longitud maxima 8192, en 8x H100 80GB. CoIR (nDCG@10), media sobre 10 tareas: 80,13.

| Tarea CoIR | nDCG@10 | Batch size |
|---|---|---|
| Apps | 92,55 | 16 |
| CodeSearchNet | 89,84 | 16 |
| CodeFeedback-MT | 95,65 | 16 |
| CodeFeedback-ST | 90,10 | 16 |
| CodeSearchNet-CC | 95,72 | 16 |
| CodeTransOcean-Contest | 93,02 | 32 |
| CodeTransOcean-DL | 35,14 | 32 |
| CosQA | 40,29 | 32 |
| StackOverflowQA | 96,72 | 16 |
| SyntheticText2SQL | 72,27 | 32 |

Tareas fuera de entrenamiento (nDCG@10, fp32):

| Tarea | papr-embed-code-1-4b | Qwen3-Embedding-4B | Delta |
|---|---|---|---|
| ArguAna | 72,54 | 75,05 | -2,51 |
| NFCorpus | 42,09 | 41,02 | +1,07 |
| SciDocs | 28,74 | 31,61 | -2,87 |
| FiQA2018 | 60,01 | 62,14 | -2,13 |
| TRECCOVID | 87,04 | 93,00 | -5,96 |
| CodeEditSearch | 80,15 | 76,21 | +3,94 |
| CodeSearchNet | 92,34 | 92,26 | +0,08 |

SciFact: 86,79 frente a 78,33 del modelo base, pero es un resultado in-domain (se entreno con el split de entrenamiento de SciFact). En SyntheticText2SQL, el modelo base obtiene 68,44 en el mismo entorno (78,21 en una entrada antigua del leaderboard de mteb). El autor advierte de que las diferencias de unos pocos puntos en SyntheticText2SQL son ruido por empates de coma flotante.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp32 el modelo ocupa aproximadamente 16 GB de pesos; en fp16 aproximadamente 8 GB. El autor reporta que fp16 cuesta unos 0,8 puntos de rendimiento.
- GPU recomendadas: H100 80GB (entorno de evaluacion del autor); en fp32 con batch 32, las tareas Apps, StackOverflowQA, CodeFeedback y ambas de CodeSearchNet requirieron batch 16 por falta de memoria en 80 GB.
- GPU consumer: en fp16 el modelo cabe en GPUs con 16 GB o mas (por ejemplo RTX 4090 de 24 GB); en fp32 no cabe en la mayoria de GPUs consumer.
- Opciones de despliegue: sentence-transformers, text-embeddings-inference, endpoints compatibles; el autor ofrece un endpoint alojado en `POST https://memory.papr.ai/v1/embeddings` con `"model": "papr-embed-code-1-4b"`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | CoIR / codigo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| papr-embed-code-1-4b | 4B | 8192 | CoIR medio 80,13 | Apache 2.0 | Hugging Face y endpoint alojado |
| Qwen/Qwen3-Embedding-4B (base) | 4B | no disponible en la informacion | SyntheticText2SQL 68,44 en el mismo entorno; mejor en prosa (TRECCOVID 93,00 frente a 87,04) | Apache 2.0 | Hugging Face |
| papr-embed-schema-1 | no disponible | no disponible | embeddings condicionados por esquema | no disponible | mencionado por el autor |

El modelo base es el comparable directo: rinde mejor en recuperacion de texto general (ArguAna, SciDocs, FiQA2018, TRECCOVID) y peor en tareas de codigo como CodeEditSearch (+3,94 para papr-embed-code) y SciFact in-domain. No se dispone de datos de otros modelos de embeddings de codigo en la informacion proporcionada.

## Limitaciones y advertencias

- Regresion en recuperacion de texto no codigo: el autor recomienda usar el modelo base si la carga de trabajo es mayoritariamente prosa.
- Solo ingles y codigo; no evaluado en otros idiomas.
- fp16 cuesta aproximadamente 0,8 puntos de rendimiento frente a fp32.
- Contaminacion: el modelo se entreno con los splits de entrenamiento de 8 de las 10 tareas de CoIR y de SciFact, por lo que los resultados de CoIR son mayoritariamente in-domain, no zero-shot. CodeSearchNet en la tabla held-out comparte fuente con CoIR y debe leerse como near-domain; CodeEditSearch no se confirmo ausente del mix de entrenamiento.
- SyntheticText2SQL es sensible al batching y al hardware (entre 65 y 72 segun el caso) por empates de coma flotante en respuestas SQL casi identicas.
- No acepta esquemas estructurados; para eso existe papr-embed-schema-1.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios.
- Riesgo de alucinacion: no aplica directamente por ser un modelo de embeddings, pero la calidad de la recuperacion depende de la instruccion usada en la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/papr-ai/papr-embed-code-1-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-4B
- Endpoint alojado: https://memory.papr.ai/v1/embeddings
- Hilo de Reddit sobre embeddings para codigo y texto en RAG: https://www.reddit.com/r/Rag/comments/1jdmszc/best_embedding_model_for_code_text_documents_in/
- Repositorio del autor en Hugging Face: https://huggingface.co/papr-ai
