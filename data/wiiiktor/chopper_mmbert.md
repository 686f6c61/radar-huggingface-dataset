# wiiiktor/chopper_mmbert

## Resumen

Chopper mmBERT es un modelo encoder de 0,31B parámetros derivado de jhu-clsp/mmBERT-base, desarrollado por wiiiktor, que funciona como compresor de contexto para pipelines RAG. Su tarea no es responder preguntas, sino leer los fragmentos recuperados (de una base de datos o de una conversación larga) y extraer únicamente las citas literales relevantes para la pregunta, denominadas "chops". Según la model card, los chops suelen suponer entre el 3% y el 5% del texto original y nunca se reescriben, de modo que funcionan con cualquier modelo generativo posterior.

El problema que aborda es el "context rot": cuanto más texto lee un LLM, peor responde, incluso si el texto adicional es irrelevante. En la evaluación publicada con preguntas en polaco y 48 pasajes por pregunta, los chops de 346 tokens obtienen un 87,0% de respuestas correctas frente al 83,3% con el texto completo de 11.382 tokens. Además, el mismo pase de inferencia puntúa cada pasaje y puede usarse como reranker, alcanzando nDCG@10 de 0,973 en un holdout multilingüe de 8 idiomas.

El repositorio incluye varias variantes: mmbert-base (recomendada), mmbert-small, las versiones afinadas para polaco y plmodernbert-base para documentos en polaco. El modelo se distribuye con licencia MIT y en formatos ONNX y safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer basado en ModernBERT (mmBERT) |
| Parametros totales | 0,31B (variante mmbert-base); 0,14B (mmbert-small); 0,15B (plmodernbert-base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el repo incluye ONNX y safetensors) |
| Idiomas soportados | Multilingue; la model card menciona evaluaciones en 8 idiomas y afinado especifico para polaco |
| Licencia | MIT (plmodernbert-base: Apache 2.0) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo parte de jhu-clsp/mmBERT-base y jhu-clsp/mmBERT-small, encoders multilingües basados en ModernBERT, y de OPI-PIB/pl-ModernBERT-base para la variante polaca. La tarea de entrenamiento consiste en seleccionar, dentro de un conjunto de pasajes, los fragmentos exactos que responden a la pregunta, emitiendo además una decisión SEARCH cuando la respuesta no está presente.

La variante mmbert-base se entrenó en un único pase mixto de 102.654 filas que combina datos multi-hop (MuSiQue, HotpotQA, 2WikiMultiHopQA y MuSiQue sin respuesta), pools de reranking en 8 idiomas, artículos científicos (QASPER) y conversaciones (WildChat, Multi-Session Chat). Las variantes para polaco añaden 15.652 filas en polaco (PoQuAD, PolQA) mezcladas con 15.935 filas del mix original; plmodernbert-base añade además 12.753 filas multi-hop en polaco traducidas de MuSiQue. La decodificación descarta huecos de más de 5 tokens y fusiona huecos de hasta 5 tokens, eliminando secuencias de menos de 4 tokens.

## Capacidades

- Extracción de citas literales ("chops") que responden a una pregunta a partir de un conjunto de pasajes, sin reescritura.
- Compresión de contexto en pipelines RAG, reduciendo el texto entregado al modelo generativo a entre el 3% y el 5% del original.
- Decisión SEARCH cuando la respuesta no aparece en los pasajes proporcionados (67% de acierto en pools con las frases de respuesta eliminadas, en 8 idiomas).
- Reranking de pasajes en un solo pase, puntuando cada pasaje mediante la media de p(KEEP) de sus 16 tokens más probables.
- Procesamiento multi-hop: mantiene las citas necesarias para preguntas de 1 a 4 saltos.
- Soporte multilingüe (evaluado en 8 idiomas) y afinado específico para polaco.
- Integración con frameworks RAG: LangChain, LlamaIndex y Haystack mediante el paquete `chopper-rag`.
- No es un modelo generativo: no produce respuestas libres ni código; su salida es texto extraído.

## Casos de uso

- Compresión de contexto en RAG de producción: colocar Chopper entre el retriever y el LLM generativo para reducir de miles de tokens a unos cientos, mitigando el context rot y reduciendo coste de inferencia. La model card reporta 87,0% de respuestas correctas con 346 tokens frente a 83,3% con 11.382 tokens.
- Reranking de candidatos recuperados: usar el mismo pase para ordenar los 16 pasajes recuperados por el retriever (nDCG@10 de 0,973 en holdout de 8 idiomas), eliminando la necesidad de un reranker dedicado como bge-reranker-v2-m3 o Qwen3-Reranker.
- Segunda etapa de reranking sobre listas largas: ordenar el top 100 de un retriever de primera etapa en bloques de 50 candidatos (HotpotQAHardNegatives NDCG@10 de 0,876), útil cuando el primer recall es alto pero la precisión baja.
- Preguntas multi-hop sobre documentación técnica: en 400 preguntas de MuSiQue dev con 20 párrafos cada una, los chops de mmBERT-base mantienen las citas necesarias para 1 a 4 saltos usando 228 tokens frente a 2.620 del texto completo.
- Gestión de conversaciones largas: comprimir el historial de una sesión (entrenado con WildChat y Multi-Session Chat) para conservar solo los turnos relevantes a la consulta actual antes de pasarlos al LLM.
- Detección de preguntas sin respuesta: cuando los pasajes recuperados no contienen la respuesta, el modelo emite SEARCH (67% de acierto en 8 idiomas), permitiendo activar una segunda búsqueda o responder que no se dispone de información.
- Procesamiento de documentos en polaco: la variante plmodernbert-base (0,15B, Apache 2.0) está afinada específicamente para preguntas multi-hop en polaco, adecuada para pipelines RAG en ese idioma.

## Benchmarks y rendimiento

Multi-hop en MuSiQue dev (400 preguntas, 100 por nivel de saltos, 20 párrafos por pregunta, Qwen3-14B en 4 bits como respondedor, gpt-5.6-luna como juez). Número de respuestas correctas; entre paréntesis, preguntas cuyos chops conservaron todos los saltos y la respuesta:

| Fuente de contexto para Qwen3-14B | Tokens | 1-hop | 2-hop | 3-hop | 4-hop |
|---|---|---|---|---|---|
| Todos los 20 fragmentos | 2.620 | 84 | 28 | 22 | 12 |
| Chops de mmBERT-base | 228 | 83 (82) | 48 (44) | 45 (35) | 29 (21) |
| Chops de mmBERT-small | 217 | 72 (67) | 49 (41) | 32 (22) | 23 (11) |
| Chops de Claude Opus 5.5 | 144 | 90 (90) | 64 (60) | 55 (40) | 43 (30) |

Validación (F1 de caracteres del texto conservado / proporción de preguntas cuya respuesta está en el texto conservado):

| Chopper | MuSiQue | HotpotQA | TriviaQA | QASPER | Multi-Session Chat | Holdout rerank 8 idiomas |
|---|---|---|---|---|---|---|
| base | .56 / .55 | .63 / .85 | .42 / .69 | .30 / .32 | .68 / .59 | .52 |
| small | .54 / .49 | .60 / .80 | .32 / .64 | .26 / .28 | .63 / .59 | .47 |

Reranking en holdout de 8 idiomas (400 consultas, 16 pasajes por consulta):

| Modelo | nDCG@10 | Hit@1 | Tiempo GPU por consulta (RTX 3090) |
|---|---|---|---|
| mmBERT-base chopper, un pase | 0,973 | 0,972 | 0,20 s (chops incluidos) |
| bge-reranker-v2-m3 | 0,984 | 0,985 | 0,20 s |
| Qwen3-Reranker-0.6B | 0,977 | 0,972 | 0,77 s |
| Qwen3-Reranker-4B | 0,986 | 0,990 | 3,3 s |

Resultados en MTEB (PR #870, fusionado el 10 de diciembre de 2026):

| Tarea | Puntuación | Posición |
|---|---|---|
| WikipediaRerankingMultilingual | 0,964 | #1 de 249 |
| RuBQReranking (ruso) | 0,816 | #1 de 212 |
| StackOverflowDupQuestions | 0,687 | #1 de 200 |
| VoyageMMarcoReranking (japonés) | 0,766 | #4 de 201 |
| SyntecReranking (francés) | 0,840 | #49 de 151 |
| AskUbuntuDupQuestions | 0,652 | #54 de 260 |
| AlloprofReranking (francés) | 0,738 | #67 de 201 |
| T2Reranking (chino) | 0,668 | #72 de 235 |

Como segunda etapa: HotpotQAHardNegatives NDCG@10 de 0,876 reordenando el top 100 de uibk-embedding-v1 (mejor modelo único del leaderboard: gemini-embedding-001 con 0,870); HotpotQA-PLHardNegatives 0,757.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; con 0,31B parámetros en fp16 el peso ocupa aproximadamente 0,6 GB, y en cuantizaciones de 8 o 4 bits sería menor.
- GPU recomendadas: la model card reporta mediciones en una RTX 3090 (0,20 s por consulta con 16 pasajes, chops incluidos).
- Cabe en GPU de consumo: sí, por tamaño; la RTX 3090 es el único modelo de GPU citado en la información disponible.
- Opciones de despliegue: el repositorio incluye pesos en ONNX y safetensors; el paquete `chopper-rag` (≥ 0.1.4) ofrece integración con LangChain, LlamaIndex y Haystack. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 0,20 s por consulta en RTX 3090 para reranking de 16 pasajes con chops incluidos; no se proporcionan más datos.

## Comparativa con modelos similares

| Modelo | Parámetros | Función | nDCG@10 (holdout 8 idiomas) | Licencia |
|---|---|---|---|---|
| mmBERT-base chopper | 0,31B | Compresión + reranking | 0,973 | MIT |
| bge-reranker-v2-m3 | No disponible | Reranking | 0,984 | No disponible en la información |
| Qwen3-Reranker-0.6B | 0,6B | Reranking | 0,977 | No disponible en la información |
| Qwen3-Reranker-4B | 4B | Reranking | 0,986 | No disponible en la información |
| Claude Opus 5.5 (como chopper) | No disponible | Compresión de contexto | No evaluado como reranker | Propietaria |

La diferencia clave es que Chopper combina compresión de contexto y reranking en un único pase, mientras que bge-reranker-v2-m3 y los Qwen3-Reranker solo ordenan pasajes sin extraer citas.

## Limitaciones y advertencias

- No es un modelo generativo: no produce respuestas, solo extrae texto literal; requiere un LLM posterior para responder.
- Los resultados de la figura principal de la model card (87,0% con 346 tokens) se midieron con el chopper polaco plmodernbert-base, no con mmbert-base.
- En MuSiQue multi-hop, el modelo mantiene todos los saltos y la respuesta entre el 21% (4-hop) y el 82% (1-hop) de las preguntas con mmbert-base, por debajo de Claude Opus 5.5 como chopper.
- En QASPER (artículos científicos) la F1 de caracteres es de 0,30 y la cobertura de respuesta de 0,32, notablemente inferior a otras tareas.
- En la detección de preguntas sin respuesta, mmBERT-small acierta SEARCH solo el 33% de las veces frente al 67% de mmBERT-base.
- El reranking está por debajo de bge-reranker-v2-m3 y Qwen3-Reranker-4B en nDCG@10 (0,973 frente a 0,984 y 0,986).
- Listas de más de 50 candidatos se ordenan en rondas (bloques de 50, mejores 25 leídos juntos, mejores 10 una vez más), lo que añade complejidad al pipeline.
- El modelo se entrenó con datos en inglés y polaco principalmente; el soporte real en otros idiomas no está cuantificado en la información disponible.
- La variante plmodernbert-base tiene licencia Apache 2.0, distinta de la MIT del resto de variantes.
- No se especifica la longitud máxima de contexto del encoder, lo que limita saber cuántos pasajes se pueden procesar en un solo pase.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiiiktor/chopper_mmbert
- Repositorio de código: https://github.com/wiiiktor/chopper_demo
- Detalles técnicos: https://github.com/wiiiktor/chopper_demo/blob/main/docs/DETAILS.md
- Variante polaca: https://huggingface.co/wiiiktor/chopper-pl
- Modelo base mmBERT: https://huggingface.co/jhu-clsp/mmBERT-base
- Modelo base polaco: https://huggingface.co/OPI-PIB/pl-ModernBERT-base
- Dataset de demostración: https://huggingface.co/datasets/wiiiktor/chopper_demo
- Resultados MTEB (PR #870): https://github.com/embeddings-benchmark/results/pull/870
- Código MTEB (PR #5926): https://github.com/embeddings-benchmark/mteb/pull/5926
- Código MTEB (PR #5974): https://github.com/embeddings-benchmark/mteb/pull/5974
- Paper PolQA: https://aclanthology.org/2024.lrec-main.1125
