# wiiiktor/chopper-0.31B

## Resumen

Chopper 0.31B es un modelo cross-encoder de tipo reranker y compresor de contexto desarrollado por el usuario wiiiktor, construido mediante fine-tuning de jhu-clsp/mmBERT-base. Su tarea principal es leer los pasajes recuperados por un sistema de RAG y, en una sola pasada de inferencia, puntuar cada pasaje (como un reranker) y extraer las frases exactas que responden a la pregunta, que denomina "chops", típicamente entre el 2% y el 5% del texto original.

El modelo aborda el problema conocido como "context rot", por el cual un LLM responde peor cuanto más texto irrelevante recibe en su ventana de contexto. Según la model card, con 48 pasajes por pregunta, los chops permiten obtener un 87,0% de respuestas correctas con solo 346 tokens, frente al 86,9% con los 8 mejores pasajes de un reranker (1.934 tokens) o el 83,3% con el texto completo (11.382 tokens). El modelo tiene 0,31B de parámetros, licencia MIT y un coste aproximado de 50 ms por pregunta en una RTX 3090 con 20 fragmentos (~2.400 tokens).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en jhu-clsp/mmBERT-base (transformer encoder) |
| Parametros totales | 0,31B (310 millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Multilingue (etiqueta "multilingual"; lista explicita no disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un cross-encoder derivado de jhu-clsp/mmBERT-base, un encoder multilingüe de la familia ModernBERT. La tarea de salida combina dos objetivos en una única pasada: una puntuación de relevancia por pasaje (calculada como la media de p(KEEP) de los 16 tokens más probables del pasaje) y la identificación de los tokens o frases exactas que deben conservarse como "chops", sin reescribirlas.

La model card no detalla el número de tokens de entrenamiento ni la composición del dataset, aunque referencia el dataset wiiiktor/chopper_demo. Tampoco se documenta si hubo RLHF o DPO. La innovación técnica principal es el doble uso en una sola pasada: reranking y compresión extractiva simultáneos, lo que reduce el coste computacional frente a ejecutar dos modelos separados.

## Capacidades

- Reranking de pasajes: asigna una puntuación de relevancia a cada pasaje recuperado, con nDCG@10 de 0,973 en un holdout multilingüe de 8 idiomas (400 consultas).
- Compresión de contexto extractiva: extrae las frases exactas ("chops") que responden a la pregunta, típicamente el 2-5% del texto, sin reescribir.
- Procesamiento en una sola pasada: reranking y extracción de chops en la misma inferencia.
- Multilingüe: resultados publicados en inglés, ruso, japonés, francés y chino, entre otros.
- Soporte para listas largas de candidatos: la librería chopper-rag (≥ 0.1.11) implementa reranking por rondas para más de 50 candidatos (bloques de 50, mejores 25 de cada uno, mejores 10 en una ronda final).
- Integración con pipelines RAG de dos etapas: reranking de los top 100 candidatos de un embedding (HotpotQAHardNegatives NDCG@10 de 0,876).
- No se documentan capacidades de generación de texto, tool calling, agentes ni visión: es un modelo de ranking/compresión, no un LLM generativo.

## Casos de uso

- Compresión de contexto en RAG: tras la recuperación inicial, el modelo reduce 48 pasajes (~11.382 tokens) a ~346 tokens de chops, mitigando el "context rot" y permitiendo que el LLM generador responda con más precisión y menor coste de contexto.
- Reranking de segunda etapa: puntúa los top 100 candidatos de un retriever de embeddings y reordena antes de pasar al generador; en HotpotQAHardNegatives obtiene NDCG@10 de 0,876, superior al mejor modelo único del leaderboard (gemini-embedding-001, 0,870).
- Sistemas de preguntas y respuestas multi-hop: los chops extraen las frases exactas de varios pasajes necesarias para responder preguntas que requieren combinar información de múltiples documentos.
- Reducción de costes de inferencia en producción: al recortar el contexto a un 2-5% del original, se reduce el número de tokens de entrada al LLM generador, con un coste de ~50 ms por pregunta en una RTX 3090.
- Búsqueda empresarial multilingüe: reranking en 8 idiomas con nDCG@10 de 0,973 en holdout; útil en bases documentales con contenido en varios idiomas.
- Deduplicación y ranking de preguntas: resultados destacados en StackOverflowDupQuestions (0,687, #1 de 200) y AskUbuntuDupQuestions (0,652), aplicable a foros y bases de conocimiento.
- Pipelines de recuperación con listas largas: con chopper-rag ≥ 0.1.11, el reranking por rondas permite manejar más de 50 candidatos sin degradar el ranking.

## Benchmarks y rendimiento

Resultados MTEB publicados en results#870 (fusionado el 10 de diciembre de 2026, reproducidos por los mantenedores de MTEB), con ranking entre todos los modelos con resultado en cada tarea a fecha de 9 de diciembre de 2026:

| Tarea | Puntuacion | Ranking |
|---|---|---|
| WikipediaRerankingMultilingual | 0,964 | #1 de 249 |
| RuBQReranking (ruso) | 0,816 | #1 de 212 |
| StackOverflowDupQuestions | 0,687 | #1 de 200 |
| VoyageMMarcoReranking (japones) | 0,766 | #4 de 201 |
| SyntecReranking (frances) | 0,840 | #49 de 151 |
| AskUbuntuDupQuestions | 0,652 | #54 de 260 |
| AlloprofReranking (frances) | 0,738 | #67 de 201 |
| T2Reranking (chino) | 0,668 | #72 de 235 |

Comparativa de reranking en holdout multilingüe de 8 idiomas (400 consultas, nDCG@10):

| Modelo | nDCG@10 |
|---|---|
| Chopper 0.31B | 0,973 |
| bge-reranker-v2-m3 | 0,984 |
| Qwen3-Reranker-0.6B | 0,977 |

Resultados como segunda etapa (no en el leaderboard):

| Tarea | NDCG@10 |
|---|---|
| HotpotQAHardNegatives (reranking top 100 de uibk-embedding-v1) | 0,876 |
| HotpotQA-PLHardNegatives | 0,757 |

Resultados de compresión de contexto (preguntas en polaco con el chopper polaco plmodernbert-base, no con este modelo):

| Configuracion | Respuestas correctas | Tokens |
|---|---|---|
| Chops de 16 pasajes | 87,3% | ~240 |
| Chops de 32 pasajes | 86,4% | ~240-346 |
| Chops de 48 pasajes | 87,0% | 346 |
| Mejor 1 de 48 pasajes (bge-reranker-v2-m3) | 82,8% | — |
| Mejor 8 de 48 pasajes (bge-reranker-v2-m3) | 86,9% | 1.934 |
| Texto completo (48 pasajes) | 83,3% | 11.382 |

Las respuestas fueron generadas por Qwen3-14B y evaluadas por gpt-5.6-luna.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,31B parámetros en safetensors (0,6 GB de repo), la inferencia en fp16 requiere aproximadamente 0,6-1 GB de VRAM más overhead de activaciones.
- GPU recomendadas: la model card cita ~50 ms por pregunta en una RTX 3090 con 20 fragmentos (~2.400 tokens). Cualquier GPU consumer moderna con ≥ 4 GB de VRAM debería poder ejecutarlo.
- Cabe en GPU consumer: sí, en RTX 3090 y previsiblemente en gamas inferiores (RTX 3060, 4060, etc.) dado el tamaño reducido.
- Opciones de despliegue: la librería oficial es chopper-rag (`pip install chopper-rag`), con API `Chopper.from_pretrained(repo="wiiiktor/chopper-0.31B", variant="base")`, `ch.run(question, passages)` y `ch.rerank(question, passages)`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: ~50 ms por pregunta en RTX 3090 con 20 fragmentos (~2.400 tokens).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 (holdout 8 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chopper 0.31B | 0,31B | No disponible | 0,973 | MIT | Hugging Face |
| bge-reranker-v2-m3 | No disponible | No disponible | 0,984 | No disponible | Hugging Face |
| Qwen3-Reranker-0.6B | 0,6B | No disponible | 0,977 | No disponible | Hugging Face |

Chopper 0.31B es el más pequeño de los tres (0,31B frente a 0,6B de Qwen3-Reranker) y su nDCG@10 de 0,973 queda ligeramente por debajo de bge-reranker-v2-m3 (0,984) y Qwen3-Reranker-0.6B (0,977). Su ventaja diferencial es la compresión extractiva de contexto en la misma pasada, capacidad que los otros dos no ofrecen según la información disponible. En MTEB, Chopper 0.31B ocupa el primer puesto en WikipediaRerankingMultilingual, RuBQReranking y StackOverflowDupQuestions.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la model card; al ser un modelo multilingüe entrenado sobre datos no detallados, el rendimiento puede variar entre idiomas (los resultados en francés y chino son notablemente inferiores a los de inglés y ruso).
- Riesgo de alucinación: bajo en el sentido de generación, ya que los chops son citas exactas sin reescritura; el riesgo se limita a seleccionar frases irrelevantes o incompletas.
- Limitaciones de contexto o idioma: la longitud máxima de contexto no está documentada; el modelo está pensado para pasajes recuperados, no para documentos completos. Los resultados de compresión publicados se midieron con el chopper polaco (plmodernbert-base), no con este modelo.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial sin restricciones significativas.
- Caveats para producción: el reranking de listas de más de 50 candidatos requiere chopper-rag ≥ 0.1.11 y funciona por rondas; este repositorio contiene los mismos pesos que la carpeta mmbert-base/ de wiiiktor/chopper_mmbert, empaquetados por separado para que aparezcan en leaderboards por tamaño.
- El modelo es un cross-encoder de ranking/compresión, no un LLM generativo: no debe usarse para generar respuestas ni para tareas de razonamiento autónomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiiiktor/chopper-0.31B
- Repositorio principal (todas las variantes y resultados completos): https://huggingface.co/wiiiktor/chopper_mmbert
- Variante polaca: https://huggingface.co/wiiiktor/chopper-pl
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Código, receta de entrenamiento y benchmarks: https://github.com/wiiiktor/chopper_demo
- Detalles técnicos: https://github.com/wiiiktor/chopper_demo/blob/main/docs/DETAILS.md
- Resultados MTEB (PR): https://github.com/embeddings-benchmark/results/pull/870
- Código MTEB (PRs): https://github.com/embeddings-benchmark/mteb/pull/5926 y https://github.com/embeddings-benchmark/mteb/pull/5974
- Dataset de demostración: https://huggingface.co/datasets/wiiiktor/chopper_demo
