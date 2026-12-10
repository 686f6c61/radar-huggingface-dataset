# wiiiktor/chopper_mmbert

## Resumen

Chopper mmBERT es un modelo de compresión de contexto para pipelines de recuperación aumentada (RAG), desarrollado por el usuario wiiiktor. Su función no es generar respuestas, sino leer los fragmentos que devuelve un recuperador y extraer únicamente las citas literales (denominadas "chops") que responden a la pregunta, típicamente entre el 3 % y el 5 % del texto original. La salida es texto plano sin reescritura, de modo que cualquier modelo generador puede consumirla sin adaptaciones.

El modelo se construye sobre la familia mmBERT de jhu-clsp (variantes base de 0,31B y small de 0,14B) y sobre pl-ModernBERT-base de OPI PIB para el caso polaco. Se distribuye en cinco carpetas dentro del repositorio: mmbert-base (recomendada), mmbert-small, las dos versiones afinadas para polaco y plmodernbert-base. El repositorio ocupa 4,8 GB e incluye pesos en safetensors y ONNX.

La relevancia actual reside en que ataca el coste de tokens en RAG multi-salto: en el estudio con 400 preguntas de MuSiQue, el modelo reduce de 2.620 a 228 tokens manteniendo o mejorando la precisión de un generador Qwen3-14B, y además funciona como reranker competitivo (nDCG@10 de 0,973 en un holdout multilingüe de 8 idiomas) sin haber sido entrenado específicamente para ranking.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (mmBERT / ModernBERT) con cabeza de etiquetado token a token para KEEP/SEARCH |
| Parametros totales | 0,31B (mmbert-base), 0,14B (mmbert-small), 0,15B (plmodernbert-base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (se menciona cuantizacion del modelo base en los tags, sin detallar) |
| Idiomas soportados | Entrenado con pools multilingues de 8 idiomas; afinado especificamente para polaco en las variantes -pl |
| Licencia | MIT (plmodernbert-base: Apache 2.0) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de encoders mmBERT (jhu-clsp/mmBERT-base y mmBERT-small) y de pl-ModernBERT-base para la variante polaca. Sobre ellos se aplica una cabeza que clasifica cada token como parte de una cita a conservar o como descartable; la decodificacion aplica un umbral p > 0,5, fusiona huecos de hasta 5 tokens y descarta runs de menos de 4 tokens. La misma pasada produce una puntuacion por pasaje (media de p(KEEP) de sus 16 tokens mas probables) que sirve para reranking.

El entrenamiento se realizo en una unica ejecucion mixta de 102.654 filas que combina datos multi-salto (MuSiQue, HotpotQA, 2WikiMultiHopQA, MuSiQue sin respuesta), pools de reranking en 8 idiomas, articulos cientificos (QASPER) y conversaciones (WildChat, Multi-Session Chat). Las variantes polacas anaden 15.652 filas polacas (PoQuAD, PolQA) mezcladas con 15.935 filas del mix original; la variante plmodernbert-base usa todo el mix adaptado a su tokenizador mas 12.753 filas de MuSiQue traducido. No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Extraccion de citas literales ("chops") que responden a una pregunta a partir de un conjunto de fragmentos recuperados, sin reescritura.
- Compresion agresiva de contexto: reduce el texto a un 3-5 % manteniendo las respuestas, lo que abarata la fase de generacion.
- Reranking de pasajes en una sola pasada, con rendimiento cercano a rerankers dedicados (nDCG@10 0,973 en holdout de 8 idiomas).
- Deteccion de ausencia de respuesta: emite la senal SEARCH cuando las oraciones con la respuesta han sido eliminadas (67 % de acierto en pools multilingues).
- Razonamiento multi-salto: conserva las citas de cada salto en preguntas de 1 a 4 saltos.
- Capacidades multilingues en 8 idiomas para reranking; soporte especifico de polaco en las variantes -pl.
- Integracion con pipelines: paquete chopper-rag con metodos rerank() y componentes para LangChain, LlamaIndex y Haystack.
- Salida en texto plano, compatible con cualquier modelo generador (Qwen, Claude, etc.).

## Casos de uso

- RAG multi-salto en produccion: el modelo lee los 20 parrafos recuperados por un buscador y entrega solo las citas relevantes, reduciendo el prompt del generador de unos 2.600 a unos 230 tokens sin perder precision en preguntas de 2 a 4 saltos.
- Atencion al cliente sobre base documental: se usa como etapa intermedia entre el retriever y el LLM para recortar manuales y FAQs, bajando el coste por consulta y el riesgo de distraccion del generador.
- Reranking en buscadores internos: sustituye a un reranker dedicado en pipelines con latencia ajustada (0,20 s por consulta en RTX 3090 para 16 pasajes), con calidad a menos de un punto de bge-reranker-v2-m3.
- Procesamiento de conversaciones largas: extrae de historiales de WildChat o Multi-Session Chat los turnos relevantes para la pregunta actual, util en asistentes con memoria.
- Analisis de articulos cientificos: sobre QASPER selecciona los pasajes que responden a preguntas de investigacion, facilitando resumenes y revisiones documentales.
- Pipelines en polaco: las variantes -pl permiten responder con Qwen3-14B a preguntas PoQuAD y PolQA con la misma precision que usando todos los fragmentos y 15 veces menos tokens.
- Deteccion de informacion ausente: la senal SEARCH permite abortar la generacion cuando la respuesta no esta en el contexto recuperado, evitando alucinaciones en sistemas de preguntas y respuestas.

## Benchmarks y rendimiento

Estudio multi-salto con 400 preguntas de MuSiQue dev (100 por nivel de salto), respondidas por Qwen3-14B en 4 bits y evaluadas por gpt-5.6-luna; porcentaje de respuestas correctas (entre parentesis, preguntas cuyos chops conservaron todos los saltos y la respuesta):

| Fuente de contexto para Qwen3-14B | Tokens | 1 salto | 2 saltos | 3 saltos | 4 saltos |
|---|---|---|---|---|---|
| Los 20 fragmentos completos | 2.620 | 84 | 28 | 22 | 12 |
| Chops de mmBERT-base | 228 | 83 (82) | 48 (44) | 45 (35) | 29 (21) |
| Chops de mmBERT-small | 217 | 72 (67) | 49 (41) | 32 (22) | 23 (11) |
| Chops de Claude Opus 5.5 | 144 | 90 (90) | 64 (60) | 55 (40) | 43 (30) |

Validacion (F1 de caracteres del texto conservado / proporcion de preguntas cuya respuesta queda en el texto):

| Chopper | MuSiQue | HotpotQA | TriviaQA | QASPER | Multi-Session Chat | Rerank holdout 8 idiomas |
|---|---|---|---|---|---|---|
| base | .56 / .55 | .63 / .85 | .42 / .69 | .30 / .32 | .68 / .59 | .52 |
| small | .54 / .49 | .60 / .80 | .32 / .64 | .26 / .28 | .63 / .59 | .47 |

Reranking de 16 pasajes por consulta en holdout de 8 idiomas (400 consultas):

| Modelo | nDCG@10 | Hit@1 | Tiempo GPU por consulta (RTX 3090) |
|---|---|---|---|
| mmBERT-base chopper, una pasada | 0,973 | 0,972 | 0,20 s (incluye chops) |
| bge-reranker-v2-m3 | 0,984 | 0,985 | 0,20 s |
| Qwen3-Reranker-0.6B | 0,977 | 0,972 | 0,77 s |
| Qwen3-Reranker-4B | 0,986 | 0,990 | 3,3 s |

Resultados MTEB (posicion entre todos los modelos con resultado en cada tarea, a 9 de diciembre de 2026):

| Tarea | Puntuacion | Posicion |
|---|---|---|
| WikipediaRerankingMultilingual | 0,964 | 1 de 249 |
| RuBQReranking (ruso) | 0,816 | 1 de 212 |
| StackOverflowDupQuestions | 0,687 | 1 de 200 |
| VoyageMMarcoReranking (japones) | 0,766 | 4 de 201 |
| SyntecReranking (frances) | 0,840 | 49 de 151 |
| AskUbuntuDupQuestions | 0,652 | 54 de 260 |
| AlloprofReranking (frances) | 0,738 | 67 de 201 |
| T2Reranking (chino) | 0,668 | 72 de 235 |

Como segunda etapa: HotpotQAHardNegatives nDCG@10 de 0,876 al rerankear el top 100 de uibk-embedding-v1 (mejor modelo unico del leaderboard: gemini-embedding-001 con 0,870); HotpotQA-PLHardNegatives 0,757.

Polaco: Qwen3-14B respondiendo 856 preguntas no vistas (356 PoQuAD dev, 500 PolQA test), porcentaje de acierto:

| Contexto | Tokens | PoQuAD | PolQA | Global |
|---|---|---|---|---|
| Los 16 fragmentos completos | 3.856 | 72,5 | 94,2 | 85,2 |
| Chops de mmBERT-base | 231 | 63,2 | 82,6 | 74,5 |
| Chops de mmBERT-small | 220 | 68,5 | 71,6 | 70,3 |
| Chops de mmBERT-base-pl | 255 | 77,2 | 91,6 | 85,6 |
| Chops de mmBERT-small-pl | 266 | 75,6 | 90,2 | 84,1 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; por tamano (0,14B-0,31B de parametros), la inferencia en fp16 requiere del orden de 0,3-0,6 GB de pesos, mas activaciones y cache.
- GPU recomendadas: el autor reporta tiempos en RTX 3090 (0,20 s por consulta para reranking de 16 pasajes); cualquier GPU consumer moderna es suficiente por el reducido tamano del modelo.
- Cabe en GPU consumer: si, incluidas gamas de entrada, dado el tamano de 0,14B-0,31B.
- Opciones de despliegue: pesos en safetensors y ONNX; el paquete chopper-rag (pip install chopper-rag >= 0.1.4) expone Chopper.rerank() y componentes para LangChain, LlamaIndex y Haystack. No se documentan integraciones con vLLM, llama.cpp o TGI en la informacion disponible.
- Latencia y throughput: 0,20 s por consulta en RTX 3090 para reranking de 16 pasajes con chops incluidos; para listas de mas de 50 candidatos el ranking se hace por rondas (bloques de 50, mejores 25 de cada bloque leidos juntos, mejores 10 leidos una vez mas, disponible desde chopper-rag >= 0.1.11).

## Comparativa con modelos similares

| Modelo | Parametros | Funcion | nDCG@10 (holdout 8 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chopper mmBERT-base | 0,31B | Compresion de contexto + reranking | 0,973 | MIT | Hugging Face, chopper-rag |
| bge-reranker-v2-m3 | no disponible | Reranking | 0,984 | no disponible | Hugging Face |
| Qwen3-Reranker-0.6B | 0,6B | Reranking | 0,977 | no disponible | Hugging Face |
| Qwen3-Reranker-4B | 4B | Reranking | 0,986 | no disponible | Hugging Face |

Frente a los rerankers dedicados, el chopper iguala la latencia del mas rapido (0,20 s), queda a menos de un punto de nDCG@10 y anade la extraccion de citas en la misma pasada. Frente a usar un LLM grande como compresor (Claude Opus 5.5 en el estudio de MuSiQue), el chopper es menos preciso en 2-4 saltos pero mucho mas barato y con salida determinista en formato texto plano.

## Limitaciones y advertencias

- En preguntas de 3 y 4 saltos la precision cae de forma notable (45 y 29 respuestas correctas frente a 55 y 43 de Claude Opus 5.5 en el mismo estudio), por lo que en escenarios de alta complejidad conviene valorar un compresor generativo.
- La tasa de acierto al detectar ausencia de respuesta es del 67 % en pools multilingues; en el 33 % restante puede conservar texto irrelevante o fallar la senal SEARCH.
- El rendimiento en tareas MTEB fuera de reranking es desigual: posiciones 49-72 en tareas de frances, chino y AskUbuntu, lejos de los primeros puestos.
- El modelo no genera respuestas: requiere un generador externo y su calidad final depende de la del LLM que consuma los chops.
- El soporte de idiomas se limita a los 8 idiomas de los pools de entrenamiento y al polaco afinado; no se documenta cobertura de castellano en la informacion disponible.
- La licencia MIT permite uso comercial, pero la variante plmodernbert-base hereda Apache 2.0 de su modelo base; conviene verificar la licencia de los checkpoints mmBERT subyacentes.
- Los resultados de benchmarks proceden del propio autor y de una evaluacion con juez automatico (gpt-5.6-luna), lo que introduce dependencia del juez.
- No se detallan limitaciones de longitud de contexto ni el comportamiento con entradas muy largas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiiiktor/chopper_mmbert
- Repositorio de codigo: https://github.com/wiiiktor/chopper_demo
- Detalles tecnicos: https://github.com/wiiiktor/chopper_demo/blob/main/docs/DETAILS.md
- Detalles sobre el uso como reranker: https://github.com/wiiiktor/chopper_demo/blob/main/docs/DETAILS.md#the-chopper-as-a-reranker
- Detalles sobre ranking por rondas: https://github.com/wiiiktor/chopper_demo/blob/main/docs/DETAILS.md#mteb-submission-ranking-long-candidate-lists-in-rounds
- Dataset de demostracion: https://huggingface.co/datasets/wiiiktor/chopper_demo
- Modelo base mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo base mmBERT-small: https://huggingface.co/jhu-clsp/mmBERT-small
- Modelo base pl-ModernBERT-base: https://huggingface.co/OPI-PIB/pl-ModernBERT-base
- Resultados MTEB (PR 870): https://github.com/embeddings-benchmark/results/pull/870
- Codigo MTEB (PR 5926): https://github.com/embeddings-benchmark/mteb/pull/5926
- Codigo MTEB (PR 5974): https://github.com/embeddings-benchmark/mteb/pull/5974
- Paper PolQA: https://aclanthology.org/2024.lrec-main.1125
