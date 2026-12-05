# wiiiktor/chopper_mmbert

## Resumen

Chopper mmBERT es un modelo especializado en compresión de contexto para pipelines de generación aumentada por recuperación (RAG). Desarrollado por el usuario wiiiktor, no genera respuestas: recibe los fragmentos que ha devuelto un recuperador (o el historial de una conversación larga) y extrae "chops", citas literales que responden a la pregunta, típicamente entre el 3 % y el 5 % del texto original. La salida es texto plano sin reescritura, de modo que cualquier modelo generador puede consumirla sin adaptaciones.

El modelo se construye sobre encoders de la familia mmBERT (multilingüe) y ModernBERT (polaco), con variantes de 0,31B y 0,14B de parámetros. Se entrenó en una mezcla de 102.654 filas que cubre razonamiento multi-hop (MuSiQue, HotpotQA, 2WikiMultiHopQA), pools de reranking en ocho idiomas, artículos científicos (QASPER) y conversaciones (WildChat, Multi-Session Chat), con etapas adicionales específicas para polaco.

Su relevancia actual radica en que reduce drásticamente el coste de tokens de entrada en sistemas RAG: en el estudio multi-hop con MuSiQue, responde con 228 tokens frente a los 2.620 del contexto completo, mejorando además la precisión en preguntas de 2 a 4 saltos. Adicionalmente, el mismo pase de inferencia sirve como reranker competitivo, lo que permite simplificar la arquitectura del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer (mmBERT-base, mmBERT-small, pl-ModernBERT-base) con cabeza de etiquetado de tokens para extracción de spans |
| Parametros totales | 0,31B (mmbert-base), 0,14B (mmbert-small), 0,15B (plmodernbert-base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens de entrada |
| Tipos de cuantizacion | ONNX y safetensors disponibles; cuantizaciones adicionales no disponibles |
| Idiomas soportados | Multilingüe (8 idiomas en el conjunto de evaluación de reranking); variantes específicas para polaco |
| Licencia | MIT (las variantes plmodernbert-base heredan Apache 2.0 del modelo base) |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un encoder transformer basado en mmBERT (jhu-clsp/mmBERT-base y mmBERT-small) y, para la variante polaca, en pl-ModernBERT-base de OPI PIB. La tarea se formula como etiquetado de tokens: cada token recibe una probabilidad de pertenecer a un "chop". La decodificación aplica un umbral p > 0,5, fusiona huecos de hasta 5 tokens y descarta runs de menos de 4 tokens. La entrada es una única cadena de hasta 8.192 tokens y la salida es texto plano con las citas literales seleccionadas.

El entrenamiento principal usó 102.654 filas en una única ejecución mixta: razonamiento multi-hop (MuSiQue incluyendo preguntas sin respuesta, HotpotQA, 2WikiMultiHopQA), pools de reranking en ocho idiomas, QASPER para artículos científicos y WildChat junto con Multi-Session Chat para conversaciones. Las variantes polacas añaden 15.652 filas polacas (PoQuAD, PolQA) mezcladas con 15.935 filas del conjunto base; la variante pl-ModernBERT incorpora además 12.753 filas de multi-hop polaco traducidas de MuSiQue. El modelo también aprende a emitir una señal SEARCH cuando la respuesta no está presente en el contexto: en pools con las oraciones de respuesta eliminadas, elige SEARCH el 67 % de las veces (33 % en la variante small).

Una innovación destacable es el doble uso del mismo pase: la media de p(KEEP) sobre los 16 tokens más probables de cada pasaje produce una puntuación de ranking, lo que convierte al chopper en un reranker sin entrenamiento específico para esa tarea. Para listas de más de 50 candidatos, el paquete chopper-rag ≥ 0.1.11 aplica ranking por rondas (bloques de 50, mejores 25 de cada bloque leídos juntos, mejores 10 una vez más).

## Capacidades

- Extracción de citas literales ("chops") que responden a una pregunta a partir de un contexto dado, sin reescritura.
- Compresión de contexto para RAG: reduce el texto de entrada al 3-5 % conservando la información relevante.
- Razonamiento multi-hop: mantiene las cadenas de evidencia necesarias en preguntas de 2 a 4 saltos.
- Detección de ausencia de respuesta mediante la señal SEARCH.
- Reranking de pasajes: puntuación por pasaje derivada del mismo pase de inferencia.
- Procesamiento de conversaciones multi-turno (entrenado con WildChat y Multi-Session Chat).
- Cobertura multilingüe en ocho idiomas para reranking; variantes específicas para polaco.
- Integración con frameworks: componentes para LangChain, LlamaIndex y Haystack en el paquete chopper-rag.
- Salida en texto plano, compatible con cualquier modelo generador posterior.

## Casos de uso

- Compresión de contexto en RAG multi-hop: en un pipeline que recupera 20 pasajes para una pregunta compleja, el chopper reduce la entrada del generador de 2.620 a 228 tokens y mejora la precisión en preguntas de 2 a 4 saltos (del 28 % al 48 % en 2-hop con Qwen3-14B). Es adecuado porque conserva todas las evidencias de cada salto en lugar de truncar.
- Sustitución del reranker dedicado: el mismo pase de inferencia puntúa los pasajes y alcanza nDCG@10 de 0,973 en el holdout de ocho idiomas, con 0,20 s por consulta en RTX 3090, frente a 0,77 s de Qwen3-Reranker-0.6B. Permite eliminar un componente del pipeline sin perder calidad apreciable.
- Atención al cliente con historial largo: sobre conversaciones de Multi-Session Chat mantiene el 68 % de F1 de carácter y la respuesta presente en el 59 % de los casos, por lo que puede condensar historiales extensos antes de pasarlos al modelo de respuesta.
- Procesamiento de documentación científica: entrenado con QASPER, extrae los pasajes relevantes de artículos para preguntas de investigación, aunque con menor cobertura (respuesta presente en el 32 % de los casos) que en dominios multi-hop.
- Pipelines en polaco: la variante mmbert-base-pl iguala la precisión de responder con todos los fragmentos (85,6 % frente a 85,2 %) usando 15 veces menos tokens (255 frente a 3.856) en PoQuAD y PolQA; la variante plmodernbert-base alcanza el 86,2 % con 240 tokens y es la opción por defecto para documentos en polaco.
- Despliegue con presupuesto de contexto ajustado: al reducir la entrada del generador, permite usar ventanas de contexto menores o modelos más pequeños sin perder exactitud, con el consiguiente ahorro de coste por token.
- Filtrado previo en sistemas de búsqueda documental: la señal SEARCH (67 % de acierto en pools sin respuesta) permite descartar consultas sin evidencia antes de invocar al generador, evitando respuestas alucinadas.

## Benchmarks y rendimiento

Estudio multi-hop con 400 preguntas de MuSiQue dev (100 por nivel de 1 a 4 saltos), con los 20 párrafos propios de MuSiQue como contexto; Qwen3-14B en 4 bits responde solo desde el texto dado y gpt-5.6-luna actúa como juez. Porcentaje de respuestas correctas; entre paréntesis, solo preguntas cuyos chops conservaron todos los saltos y la respuesta:

| Fuente de contexto para Qwen3-14B | Tokens | 1-hop | 2-hop | 3-hop | 4-hop |
|---|---|---|---|---|---|
| Los 20 fragmentos completos | 2.620 | 84 | 28 | 22 | 12 |
| Chops de mmBERT-base | 228 | 83 (82) | 48 (44) | 45 (35) | 29 (21) |
| Chops de mmBERT-small | 217 | 72 (67) | 49 (41) | 32 (22) | 23 (11) |
| Chops de Claude Opus 5.5 | 144 | 90 (90) | 64 (60) | 55 (40) | 43 (30) |

Validación (F1 de carácter del texto conservado / proporción de preguntas cuya respuesta está en el texto conservado):

| Chopper | MuSiQue | HotpotQA | TriviaQA | QASPER | Multi-Session Chat | Holdout rerank, 8 idiomas |
|---|---|---|---|---|---|---|
| base | .56 / .55 | .63 / .85 | .42 / .69 | .30 / .32 | .68 / .59 | .52 |
| small | .54 / .49 | .60 / .80 | .32 / .64 | .26 / .28 | .63 / .59 | .47 |

Reranking en el holdout de ocho idiomas (400 consultas, 16 pasajes por consulta, RTX 3090):

| Modelo | nDCG@10 | Hit@1 | Tiempo GPU por consulta |
|---|---|---|---|
| mmBERT-base chopper, un pase | 0,973 | 0,972 | 0,20 s (chops incluidos) |
| bge-reranker-v2-m3 | 0,984 | 0,985 | 0,20 s |
| Qwen3-Reranker-0.6B | 0,977 | 0,972 | 0,77 s |
| Qwen3-Reranker-4B | 0,986 | 0,990 | 3,3 s |

Resultados MTEB (enviados, pendientes de revisión, PR results#850): HotpotQAHardNegatives NDCG@10 0,876 rerankeando el top 100 de uibk-embedding-v1 (mejor de la tabla hasta la fecha: gemini-embedding-001 con 0,870), WikipediaRerankingMultilingual 0,972, RuBQReranking 0,816, HotpotQA-PLHardNegatives 0,757.

Polaco, 856 preguntas no vistas (356 de PoQuAD dev, 500 de PolQA test), juez gpt-5.6-luna:

| Contexto para Qwen3-14B | Tokens | PoQuAD | PolQA | Total |
|---|---|---|---|---|
| Los 16 fragmentos completos | 3.856 | 72,5 | 94,2 | 85,2 |
| Chops de mmBERT-base | 231 | 63,2 | 82,6 | 74,5 |
| Chops de mmBERT-small | 220 | 68,5 | 71,6 | 70,3 |
| Chops de mmBERT-base-pl | 255 | 77,2 | 91,6 | 85,6 |
| Chops de mmBERT-small-pl | 266 | 75,6 | 90,2 | 84,1 |

La variante pl-ModernBERT-base alcanza el 86,2 % con 240 tokens en las mismas 856 preguntas y, en 100 preguntas polacas de dos saltos, Qwen3-14B responde correctamente el 56 % desde sus chops frente al 43 % con mmBERT-base-pl y el 33 % con los 20 párrafos completos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,31B parámetros en precisión completa el modelo ocupa aproximadamente 1,2 GB, y en cuantizaciones de 8 o 4 bits se reduce por debajo de 1 GB.
- GPU recomendadas: el estudio de latencia usa una RTX 3090 (0,20 s por consulta de reranking con 16 pasajes). Por tamaño, cualquier GPU consumer con 4 GB o más de VRAM debería ser suficiente.
- Cabe en GPU consumer: sí, incluidas RTX 3060, RTX 4060, RTX 4090 y similares.
- Opciones de despliegue: pesos en safetensors y ONNX; el paquete chopper-rag (pip install chopper-rag ≥ 0.1.11) expone Chopper.rerank() y modo "rerank", con componentes para LangChain, LlamaIndex y Haystack.
- Latencia y throughput: 0,20 s por consulta en RTX 3090 en la tarea de reranking de 16 pasajes, con los chops incluidos. Throughput agregado no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Función | nDCG@10 (holdout 8 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chopper mmBERT-base | 0,31B | Compresión de contexto y reranking | 0,973 | MIT | Hugging Face |
| bge-reranker-v2-m3 | No disponible | Reranking | 0,984 | No disponible | Hugging Face |
| Qwen3-Reranker-0.6B | 0,6B | Reranking | 0,977 | No disponible | Hugging Face |
| Qwen3-Reranker-4B | 4B | Reranking | 0,986 | No disponible | Hugging Face |
| Claude Opus 5.5 (como compresor) | No disponible | Compresión de contexto | No medido en reranking | Propietaria | API |

Frente a los rerankers dedicados, el chopper queda a alrededor de un punto de nDCG@10 con la latencia del más rápido y añade la extracción de citas en el mismo pase. Frente a un compresor generativo propietario como Claude Opus 5.5, ofrece menor calidad en multi-hop (48 % frente a 64 % en 2-hop) pero mayor compresión (228 frente a 144 tokens) y ejecución local con licencia MIT.

## Limitaciones y advertencias

- No genera respuestas: solo selecciona citas literales; requiere un modelo generador posterior.
- En preguntas de 3 y 4 saltos la cobertura completa de la cadena de evidencia cae al 35 % y al 21 % respectivamente, lo que limita la precisión final en razonamientos profundos.
- En dominios científicos (QASPER) la respuesta queda en el texto conservado solo en el 32 % de los casos, muy por debajo de los resultados en multi-hop.
- La señal SEARCH acierta el 67 % en la variante base y solo el 33 % en la small, por lo que la detección de ausencia de respuesta no es fiable al 100 %.
- La variante pl-ModernBERT-base usa un tokenizador exclusivamente polaco; para texto mixto debe usarse mmbert-base-pl.
- Los resultados MTEB están pendientes de revisión, por lo que las cifras de la tabla pública podrían cambiar.
- No se han publicado datos sobre sesgos demográficos o culturales del modelo.
- El modelo se evaluó con un juez automático (gpt-5.6-luna), lo que introduce la variabilidad propia de la evaluación por LLM.
- La licencia MIT permite uso comercial, pero las variantes basadas en pl-ModernBERT-base heredan las condiciones Apache 2.0 del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiiiktor/chopper_mmbert
- Repositorio de código: https://github.com/wiiiktor/chopper_demo
- Documentación detallada: https://github.com/wiiiktor/chopper_demo/blob/main/docs/DETAILS.md
- Dataset de demostración: https://huggingface.co/datasets/wiiiktor/chopper_demo
- Modelo base mmBERT-base: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo base pl-ModernBERT-base: https://huggingface.co/OPI-PIB/pl-ModernBERT-base
- Paper de PolQA: https://aclanthology.org/2024.lrec-main.1125
- Envío a MTEB (pendiente): https://github.com/embeddings-benchmark/results/pull/850
- Modelo polish-roberta-base-8k (chopper en cola): https://huggingface.co/sdadas/polish-roberta-base-8k
