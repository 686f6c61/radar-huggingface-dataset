# srpone/zoowork-instinct-reranker-2b

## Resumen

ZooWork-Instinct-Reranker-2B es un modelo de reranking de propósito general desarrollado por srpone (SerendipityOne) y presentado en el artículo "Instinct-Reranker: From Ranking to Decisions in Retrieval". Se trata de un fine-tuning con LoRA del modelo base Qwen/Qwen3.5-2B, con 2.274.069.824 parámetros totales, que no solo ordena candidatos sino que actúa como modelo de decisión: su score P(yes) permite rankear documentos y un único umbral de 0,5 decide cuáles conservar, sin ajuste por tarea.

El modelo resuelve el problema del reranking en pipelines de recuperación de información (RAG, búsqueda web, recuperación agéntica) ofreciendo una interfaz unificada de una sola pasada por par (query, documento), con documentos de hasta 2.048 tokens y scores cacheables por par. Su relevancia actual radica en que, con solo 2B parámetros, supera en media a rerankers de 4B y 8B según los datos reportados por el autor, lo que lo hace atractivo para despliegues con restricciones de cómputo.

La arquitectura subyacente es la de Qwen3.5-2B (transformer denso, aunque la model card no detalla la arquitectura interna), adaptada mediante fine-tuning supervisado sobre datos públicos de recuperación. La licencia Apache 2.0 facilita su uso comercial, y su compatibilidad con transformers y endpoints lo sitúa como una pieza práctica para integrar en sistemas de búsqueda y agentes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3.5-2B, fine-tuning con LoRA fusionado) |
| Parametros totales | 2.274.069.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Documentos de hasta 2.048 tokens (longitud de entrenamiento y evaluación); contexto total del modelo base no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, probablemente bf16/fp16; no se documentan GGUF ni otras) |
| Idiomas soportados | en, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer denso de 2B parámetros, y se fine-tunea con LoRA sobre datos públicos de recuperación curados, con etiquetas provenientes de gold del conjunto fuente, reglas o LLMs ejecutados localmente. Posteriormente los adaptadores se fusionan en los pesos completos y se promedian los resultados de 4 semillas de entrenamiento, lo que aporta estabilidad. El repositorio contiene los pesos fusionados completos, sin necesidad de descargar adaptadores adicionales.

La innovación principal es el uso del score P(yes | yes or no) en la última posición del prompt de chat como señal de ranking, y la explotación de un umbral único de 0,5 para decidir qué candidatos conservar de forma transversal entre tareas. El prompt sigue una plantilla con sistema, instrucción, query y documento, y se desactiva el modo thinking (etiquetas think deshabilitadas). Cada par (query, documento) requiere una única pasada forward, y los scores son cacheables. No se detalla en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Ranking de documentos y pasajes dada una query, con score calibrado P(yes) interpretable como probabilidad de relevancia.
- Decisión binaria de relevancia mediante umbral fijo de 0,5, sin ajuste por tarea.
- Soporte de instrucciones por tarea (por ejemplo, "Given a claim, find documents that refute the claim"), lo que permite adaptar el criterio de relevancia.
- Manejo de documentos de hasta 2.048 tokens por par.
- Capacidades multilingües (etiqueta multilingual), aunque el idioma principal documentado es inglés.
- Uso en recuperación agéntica (agentic-retrieval) y pipelines multi-paso de búsqueda.
- Scores cacheables por par (query, documento), útil para reutilización en producción.
- No se documentan capacidades de visión, audio ni generación de texto libre; el modelo está especializado en ranking.

## Casos de uso

- Reranking en pipelines RAG: tras una recuperación inicial con un retriever denso o BM25, el modelo reordena los pasajes candidatos usando P(yes) y aplica el umbral 0,5 para filtrar los irrelevantes antes de pasarlos al LLM generador, reduciendo ruido y coste de contexto.
- Búsqueda web empresarial: con instrucciones específicas por dominio (por ejemplo, "retrieve passages that answer the query"), se integra como segunda etapa de ranking sobre resultados de motores de búsqueda, aprovechando su buen rendimiento en BEIR y MTEB-R.
- Recuperación agéntica multi-paso: en agentes que iteran búsquedas, el modelo decide qué documentos conservar en cada paso con un criterio calibrado y consistente, sin necesidad de reajustar umbrales por subtarea.
- Verificación de afirmaciones (fact-checking): usando una instrucción como "find documents that refute the claim", el score P(yes) sirve para seleccionar evidencias a favor o en contra, con decisión binaria directa.
- Filtrado de candidatos en motores de recomendación o e-commerce: su rendimiento en ShopRank (83,43) lo hace adecuado para rankear productos o ítems frente a una consulta de usuario con criterio de relevancia ajustable por instrucción.
- Deduplicación y curación de datasets: dado un documento de referencia, el modelo puntúa pares y el umbral 0,5 permite descartar duplicados o pasajes no pertinentes en procesos de limpieza de corpus.
- Búsqueda en bases de conocimiento estructuradas: su resultado en Struct-IR (59,66) sugiere uso en recuperación sobre grafos o tablas convertidas a texto, con documentos de hasta 2.048 tokens.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card. nDCG@10 ×100 (STaRK: hit@1; ShopRank: accuracy por pares). La columna Avg es la media de los nueve benchmarks.

| Modelo | Avg | BEIR | MTEB-R | BRIGHT | RTEB | MIRACL | Struct-IR | STaRK | CoREB | ShopRank |
|---|---|---|---|---|---|---|---|---|---|---|
| zoowork-instinct-reranker-2b | 64,84 | 64,93 | 65,75 | 25,27 | 76,13 | 73,99 | 59,66 | 63,58 | 70,83 | 83,43 |
| jina-reranker-v3.5 (0,6B) | 53,65 | 63,62 | 63,73 | 15,74 | 67,97 | 69,57 | 31,41 | 46,01 | 48,09 | 76,67 |
| Qwen3-Reranker-0.6B | 57,49 | 62,95 | 66,01 | 19,13 | 70,44 | 74,14 | 39,83 | 43,30 | 67,03 | 74,61 |
| mxbai-rerank-large-v2 (1,5B) | 55,54 | 62,62 | 63,19 | 16,14 | 64,08 | 65,70 | 40,08 | 45,71 | 65,36 | 77,02 |
| Qwen3-Reranker-4B (mayor) | 63,49 | 66,68 | 69,85 | 23,32 | 79,43 | 75,43 | 57,86 | 48,32 | 71,03 | 79,49 |
| Qwen3-Reranker-8B (mayor) | 64,22 | 67,97 | 69,37 | 23,16 | 80,15 | 75,18 | 60,39 | 48,09 | 72,10 | 81,55 |

Según el autor, el modelo es primero en 7 de 9 benchmarks entre modelos de su tamaño o menor, con mayores ventajas en Struct-IR (+19,58), STaRK (+17,57) y ShopRank (+6,41). Queda por debajo de Qwen3-Reranker-0.6B en MTEB-R (65,75 frente a 66,01) y en MIRACL (73,99 frente a 74,14).

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16/fp16, unos 4,5-5 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, 8-10 GB para lotes pequeños con documentos de 2.048 tokens.
- GPU recomendadas: A100, H100, L40S o similares para producción con alto throughput; RTX 4090 o RTX 3090 para despliegues de un solo nodo.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB), RTX 3090 (24 GB), RTX 4080 (16 GB) e incluso tarjetas de 12 GB con cuantización, aunque no se documentan formatos GGUF oficiales.
- Opciones de despliegue: transformers (requiere soporte de Qwen3.5), endpoints compatibles según los tags; vLLM, TGI o llama.cpp no están documentados explícitamente en la información disponible.
- Latencia y throughput: no disponibles; una sola pasada forward por par y scores cacheables reducen el coste en producción.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto doc. | Avg (9 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zoowork-instinct-reranker-2b | 2,27B | 2.048 tokens | 64,84 | Apache 2.0 | Hugging Face |
| Qwen3-Reranker-0.6B | 0,6B | no disponible | 57,49 | no disponible | Hugging Face |
| mxbai-rerank-large-v2 | 1,5B | no disponible | 55,54 | no disponible | Hugging Face |
| Qwen3-Reranker-4B | 4B | no disponible | 63,49 | no disponible | Hugging Face |
| Qwen3-Reranker-8B | 8B | no disponible | 64,22 | no disponible | Hugging Face |

El modelo ofrece la mejor media entre los rerankers de 2B o menos evaluados, y supera ligeramente a Qwen3-Reranker-4B y Qwen3-Reranker-8B en la media de los nueve benchmarks, aunque pierde frente a estos en BEIR, MTEB-R, RTEB y MIRACL.

## Limitaciones y advertencias

- Los benchmarks son los reportados por el autor en la model card; no se dispone de verificación independiente en la información proporcionada.
- El rendimiento en BRIGHT es bajo en términos absolutos (25,27), lo que sugiere dificultades en tareas de razonamiento intensivo sobre documentos.
- El idioma principal documentado es inglés; el soporte multilingüe está etiquetado pero no se detallan evaluaciones por idioma.
- Longitud de documento limitada a 2.048 tokens; documentos más largos deben truncarse, con posible pérdida de información relevante.
- Riesgo de alucinación no aplica en el sentido generativo, pero la calibración del score P(yes) puede degradarse fuera de las distribuciones de entrenamiento, por lo que el umbral 0,5 debe validarse en el dominio objetivo.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a consultas adversarias.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B.
- No se documentan formatos GGUF ni cuantizaciones oficiales, lo que limita el despliegue en entornos con llama.cpp u Ollama sin conversión propia.
- El modelo requiere una versión de transformers con soporte para Qwen3.5, lo que puede complicar la integración en stacks desactualizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/srpone/zoowork-instinct-reranker-2b
- Artículo: https://arxiv.org/abs/2612.00868
- Colección ZooWork-Instinct-Reranker: https://huggingface.co/collections/srpone/zoowork-instinct-reranker-6afa7412c0f1dc548bbf02be
- Repositorio de código: https://github.com/SerendipityOneInc/instinct-reranker
- Sitio del autor: https://zoowork.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
