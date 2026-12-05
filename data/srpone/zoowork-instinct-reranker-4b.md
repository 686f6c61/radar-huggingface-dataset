# srpone/zoowork-instinct-reranker-4b

## Resumen

ZooWork-Instinct-Reranker-4B es un modelo reranker de propósito general desarrollado por srpone (SerendipityOneInc), derivado por fine-tuning del modelo base Qwen/Qwen3.5-4B. Su particularidad es que funciona simultáneamente como modelo de ranking y como modelo de decisión: la probabilidad `P(yes)` ordena los candidatos y un único umbral fijo de 0,5 determina cuáles se conservan, sin necesidad de ajuste por tarea. Esto lo diferencia de los rerankers convencionales, que solo producen una ordenación y requieren calibración posterior para decidir qué documentos descartar.

El modelo se entrenó con LoRA sobre datos públicos de recuperación curados, con etiquetas procedentes de gold estándar, reglas o LLMs ejecutados localmente, y los pesos finales se fusionaron en un model soup de las últimas ejecuciones. El repositorio contiene los pesos completos fusionados, sin adaptadores adicionales.

Con 4.659.865.088 parámetros y documentos de hasta 2.048 tokens, el modelo realiza un forward pass por par (query, documento), lo que permite cachear puntuaciones por par. Según la model card, obtiene una media de 66,98 en nueve familias de benchmarks, frente a 63,49 de Qwen3-Reranker-4B y por encima de Qwen3-Reranker-8B (64,22), lo que lo sitúa como referencia en su rango de tamaño para tareas de reranking agéntico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), fine-tuning con LoRA y fusión en model soup |
| Parametros totales | 4.659.865.088 (aproximadamente 4,66 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | documentos de hasta 2.048 tokens (longitud de entrenamiento y evaluación); contexto total del modelo base no disponible |
| Tipos de cuantizacion | no disponible en la informacion proporcionada (pesos en safetensors, presumiblemente bfloat16) |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer decoder-only de aproximadamente 4,66 mil millones de parámetros. Sobre esa base se aplicó un fine-tuning con LoRA utilizando datos públicos de recuperación curados, con etiquetas derivadas de gold estándar de los conjuntos de origen, reglas heurísticas o LLMs ejecutados localmente. Los pesos resultantes de las últimas ejecuciones se fusionaron en un model soup promedio, y el repositorio publica directamente los pesos completos fusionados, sin adaptador separado.

La innovación principal es el uso del modelo como decisor además de como ranker. La puntuación se obtiene calculando `P(yes | yes or no)` en la última posición de un prompt de chat con formato `<Instruct>`, `<Query>` y `<Document>`, con la instrucción de sistema indicando que la respuesta solo puede ser "yes" o "no". La diferencia de log-probabilidades entre los tokens yes y no, pasada por una sigmoide, produce la probabilidad de relevancia. El umbral fijo de 0,5 se aplica de forma uniforme en todas las tareas evaluadas, sin ajuste por conjunto de datos. El prompt se construye con `enable_thinking=False`, es decir, sin modo de razonamiento explícito.

## Capacidades

- Ranking de documentos: ordena candidatos según su relevancia para una consulta dada mediante `P(yes)`.
- Decisión binaria calibrada: con un umbral único de 0,5, decide qué documentos conservar y cuáles descartar, sin tuning por tarea.
- Abstención: capacidad de devolver un conjunto vacío cuando ningún candidato cumple los requisitos, con un 75,3 de acierto en abstención según la model card.
- Instrucciones personalizables: la instrucción del prompt puede adaptarse a la tarea (por ejemplo, "Given a claim, find documents that refute the claim"), lo que permite reutilizar el modelo en dominios distintos.
- Soporte multilingüe: etiquetado como `multilingual`, con evaluación específica en MIRACL (74,82).
- Recuperación agéntica: diseñado para pipelines de agentes que necesitan una respuesta sí/no además de una ordenación.
- Procesamiento por pares con caché: un forward pass por par (query, documento) y puntuaciones cacheables por par, lo que facilita reutilización en producción.
- Compatibilidad con endpoints: etiqueta `endpoints_compatible` en Hugging Face.

## Casos de uso

- Reranking en pipelines RAG: el modelo recibe los documentos recuperados por un retriever inicial y los reordena por relevancia; además, con el umbral 0,5 puede filtrar directamente los irrelevantes antes de pasarlos al generador, reduciendo el ruido en el contexto.
- Recuperación agéntica con decisión: en un agente que necesita decidir si la evidencia recuperada es suficiente para responder, el modelo devuelve una decisión binaria calibrada sin necesidad de un clasificador adicional ni de ajuste de umbral por tarea.
- Búsqueda web con instrucciones específicas: usando instrucciones como "Given a web search query, retrieve relevant passages that answer the query", el modelo puntúa pasajes web; su rendimiento en BEIR (66,81) y MTEB-R (68,65) lo respalda para este escenario.
- Filtrado de candidatos en motores de búsqueda internos: para corpus con documentos de hasta 2.048 tokens, el modelo puede puntuar y filtrar resultados en una etapa de reranking, con caché de puntuaciones por par para consultas repetidas.
- Verificación de afirmaciones y recuperación de refutaciones: cambiando la instrucción a una tarea de refutación, el modelo puede seleccionar documentos que contradicen una afirmación, útil en pipelines de fact-checking.
- Atención al cliente con base de conocimiento: el modelo decide qué artículos de ayuda son relevantes para una consulta y descarta el resto, con abstención cuando no hay artículo adecuado, evitando respuestas fundamentadas en documentación irrelevante.
- Recuperación multilingüe: con soporte `multilingual` y resultados en MIRACL, puede usarse para reranking en sistemas de búsqueda con consultas y documentos en varios idiomas.

## Benchmarks y rendimiento

Resultados de ranking según la model card: nDCG@10 x100 (STaRK: hit@1; ShopRank: precisión por pares), promediados sobre los conjuntos de cada benchmark. Todos los modelos rerankean los mismos candidatos con su interfaz documentada. MTEB-R es la media oficial de diez tareas. Avg es la media de los nueve benchmarks.

| Modelo | Avg | BEIR | MTEB-R | BRIGHT | RTEB | MIRACL | Struct-IR | STaRK | CoREB | ShopRank |
|---|---|---|---|---|---|---|---|---|---|---|
| zoowork-instinct-reranker-4b | 66,98 | 66,81 | 68,65 | 27,57 | 79,23 | 74,82 | 62,96 | 65,18 | 71,18 | 86,44 |
| Qwen3-Reranker-4B | 63,49 | 66,68 | 69,85 | 23,32 | 79,43 | 75,43 | 57,86 | 48,32 | 71,03 | 79,49 |
| Qwen3-Reranker-8B (mayor) | 64,22 | 67,97 | 69,37 | 23,16 | 80,15 | 75,18 | 60,39 | 48,09 | 72,10 | 81,55 |

Decisiones con umbral fijo (conjuntos de test; el competidor con su propio umbral 0,5):

| Modelo | Set F1 | Abstención (devuelve correctamente nada) |
|---|---|---|
| zoowork-instinct-reranker-4b | 67,2 | 75,3 |
| Qwen3-Reranker-4B | 55,0 | 65,1 |

El modelo es el mejor de su tamaño en 6 de 9 benchmarks, con las mayores ventajas en STaRK (+16,86), ShopRank (+6,95) y Struct-IR (+5,10). Queda por debajo de Qwen3-Reranker-4B en MTEB-R (68,65 frente a 69,85), RTEB (79,23 frente a 79,43) y MIRACL (74,82 frente a 75,43).

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bfloat16 (aproximadamente 9,3 GB para 4,66 mil millones de parámetros), se necesitan en torno a 10-12 GB de VRAM incluyendo activaciones y caché KV para lotes pequeños; las cifras exactas no están publicadas.
- GPU recomendadas: A100, H100 o L40S para despliegues de producción con lotes grandes; RTX 4090 (24 GB) o RTX 3090 (24 GB) para inferencia en una sola GPU consumer.
- Cabe en GPU consumer: sí, en tarjetas con 16 GB o más en bfloat16; con cuantización a 8 bits o 4 bits cabría en GPUs de 8-12 GB, aunque no se han publicado cuantizaciones oficiales.
- Opciones de despliegue: transformers (requiere una versión con soporte de Qwen3.5), con posibilidad de servir mediante TGI o vLLM si soportan la arquitectura; llama.cpp y Ollama no están confirmados para esta arquitectura en la información disponible.
- Latencia y throughput: no disponibles. El modelo realiza un forward pass por par (query, documento) y las puntuaciones son cacheables por par, lo que reduce el coste en consultas repetidas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto por documento | Avg (9 benchmarks) | Set F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| zoowork-instinct-reranker-4b | 4,66B | 2.048 tokens | 66,98 | 67,2 | Apache 2.0 | Hugging Face (transformers) |
| Qwen3-Reranker-4B | aproximadamente 4B | no disponible | 63,49 | 55,0 | no disponible en la información | Hugging Face |
| Qwen3-Reranker-8B | aproximadamente 8B | no disponible | 64,22 | no disponible | no disponible en la información | Hugging Face |

Frente a Qwen3-Reranker-4B, el modelo de ZooWork gana en media global y en capacidad de decisión con umbral fijo, aunque pierde ligeramente en MTEB-R, RTEB y MIRACL. Frente a Qwen3-Reranker-8B, supera en media global con la mitad de parámetros, lo que reduce los requisitos de VRAM y el coste de inferencia.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada; al entrenarse con datos públicos de recuperación, puede heredar sesgos de esas fuentes.
- Riesgo de alucinación: bajo en el sentido de que la salida es una probabilidad yes/no, pero la calibración del umbral 0,5 puede degradarse en dominios muy alejados de los datos de entrenamiento.
- Limitación de longitud: los documentos se truncan a 2.048 tokens, que es la longitud de entrenamiento y evaluación; documentos más largos pierden información.
- Limitación de idioma: aunque se etiqueta como multilingüe, la evaluación multilingüe se limita a MIRACL; el rendimiento en idiomas distintos del inglés fuera de ese conjunto no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-4B y de los datos de entrenamiento.
- Dependencia de la instrucción: la calidad depende de que la instrucción describa bien la tarea; instrucciones mal formuladas pueden alterar la calibración.
- Madurez: el modelo tiene 34 descargas y 4 likes en Hugging Face, por lo que la validación por parte de la comunidad es aún limitada.
- Compatibilidad: requiere una versión de transformers con soporte de Qwen3.5; no se confirma soporte en llama.cpp, Ollama u otros runners.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/srpone/zoowork-instinct-reranker-4b
- Paper (arXiv): https://arxiv.org/abs/2612.00868
- Colección ZooWork-Instinct-Reranker: https://huggingface.co/collections/srpone/zoowork-instinct-reranker-6afa7412c0f1dc548bbf02be
- Repositorio de código: https://github.com/SerendipityOneInc/instinct-reranker
- Sitio de ZooWork: https://zoowork.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
