# srpone/zoowork-instinct-reranker-0.8b

## Resumen

ZooWork-Instinct-Reranker-0.8B es un modelo de reranking de propósito general desarrollado por el autor de Hugging Face `srpone` (SerendipityOne Inc.), presentado en el artículo "Instinct-Reranker: From Ranking to Decisions in Retrieval" (arXiv:2612.00868). Con 873 millones de parámetros, se construye mediante un fine-tuning con LoRA sobre el modelo base Qwen/Qwen3.5-0.8B, usando datos públicos de recuperación curados y promediando los pesos sobre cuatro semillas de entrenamiento.

Su particularidad es que funciona simultáneamente como modelo de ranking y como modelo de decisión: la probabilidad `P(yes)` que produce sirve para ordenar candidatos, y un umbral único de 0.5 permite decidir qué documentos conservar sin ajuste por tarea. Esto lo hace especialmente útil en pipelines de recuperación agéntica, donde se necesita una respuesta binaria además de un orden.

En la información disponible, el modelo declara el mejor promedio de su categoría (63.14 sobre nueve familias de benchmarks), superando a Qwen3-Reranker-0.6B (57.49) y quedando a 0.35 de Qwen3-Reranker-4B (63.49), un modelo cinco veces mayor. Se distribuye con licencia Apache 2.0 y pesos completos en safetensors, sin necesidad de adaptadores adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), fine-tuning LoRA fusionado |
| Parametros totales | 873.438.784 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Documentos de hasta 2.048 tokens (longitud de entrenamiento y evaluacion) |
| Tipos de cuantizacion | no disponible en la informacion proporcionada |
| Idiomas soportados | en, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de la familia Qwen3.5, y se especializa mediante un fine-tuning con LoRA sobre datos públicos de recuperación curados. Las etiquetas de entrenamiento provienen de tres fuentes: gold de los conjuntos originales, reglas heurísticas y LLMs ejecutados localmente. Tras el entrenamiento, los adaptadores se fusionan en los pesos completos y se promedian los resultados de cuatro semillas de entrenamiento, lo que reduce la varianza y estabiliza la calibración del score.

La innovación principal es el uso del modelo como clasificador de decisión: el score se obtiene calculando `P(yes | yes or no)` en la última posición del prompt de chat, con una plantilla que incluye instrucción, query y documento. Un único umbral de 0.5 sobre `P(yes)` permite decidir qué documentos conservar en cualquier tarea, sin ajuste por conjunto. Cada par (query, documento) requiere una sola pasada forward, y los scores son cacheables por par, lo que facilita su integración en pipelines de recuperación.

## Capacidades

- Ranking de documentos: ordena candidatos según relevancia respecto a una query mediante el score `P(yes)`.
- Decisión binaria: clasifica documentos como relevantes o no relevantes con el umbral fijo de 0.5.
- Abstención: puede devolver un conjunto vacío cuando ningún candidato supera el umbral, con una tasa de acierto declarada del 73,9 %.
- Instrucciones personalizables: la plantilla permite describir la tarea (por ejemplo, "dado un claim, encuentra documentos que lo refuten") sin reentrenar.
- Soporte multilingüe declarado (en, multilingual), aunque los benchmarks reportados se centran en inglés.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` sugiere despliegue en infraestructura de Hugging Face.
- Entrada image-text-to-text según los tags del repositorio, aunque la model card no detalla el uso multimodal.

## Casos de uso

- Recuperación aumentada (RAG): reordenar los documentos recuperados por un retriever denso o léxico antes de pasarlos al generador, usando el score `P(yes)` para filtrar los irrelevantes con el umbral 0.5.
- Pipelines agénticos de búsqueda: el modelo devuelve una decisión yes/no directamente, lo que permite a un agente decidir si sigue buscando o si ya tiene suficiente contexto, sin lógica de umbral adicional por tarea.
- Búsqueda web con instrucciones específicas: cambiar la instrucción del prompt para adaptar el criterio de relevancia (por ejemplo, "recupera pasajes que respondan a la query") sin reentrenar.
- Filtrado de candidatos en sistemas de recomendación o e-commerce: usar el score calibrado para descartar productos o documentos no pertinentes antes de etapas costosas.
- Verificación de claims y fact-checking: configurar la instrucción para localizar documentos que refuten o apoyen una afirmación, aprovechando la capacidad de abstención cuando no hay evidencia.
- Cacheado de scores en producción: al ser un cálculo por par (query, documento), los resultados pueden almacenarse y reutilizarse, reduciendo el coste en sistemas con consultas repetidas.
- Evaluación de calidad de recuperación: usar el modelo como juez de relevancia para anotar pares query-documento en la construcción de datasets.

## Benchmarks y rendimiento

Resultados de ranking (nDCG@10 ×100; STaRK: hit@1; ShopRank: precisión por pares) según la model card:

| Modelo | Avg | BEIR | MTEB-R | BRIGHT | RTEB | MIRACL | Struct-IR | STaRK | CoREB | ShopRank |
|---|---|---|---|---|---|---|---|---|---|---|
| zoowork-instinct-reranker-0.8b | 63.14 | 63.72 | 64.95 | 24.62 | 73.07 | 72.56 | 57.75 | 62.07 | 70.05 | 79.51 |
| jina-reranker-v3.5 (0.6B) | 53.65 | 63.62 | 63.73 | 15.74 | 67.97 | 69.57 | 31.41 | 46.01 | 48.09 | 76.67 |
| jina-reranker-v3 (0.6B) | 55.50 | 62.99 | 63.77 | 20.69 | 67.02 | 74.14 | 28.40 | 46.28 | 58.33 | 77.90 |
| Qwen3-Reranker-0.6B | 57.49 | 62.95 | 66.01 | 19.13 | 70.44 | 74.14 | 39.83 | 43.30 | 67.03 | 74.61 |
| mxbai-rerank-base-v2 (0.5B) | 49.44 | 60.42 | 61.40 | 17.53 | 58.77 | 63.37 | 28.56 | 44.17 | 40.53 | 70.25 |
| Qwen3-Reranker-4B (mayor) | 63.49 | 66.68 | 69.85 | 23.32 | 79.43 | 75.43 | 57.86 | 48.32 | 71.03 | 79.49 |

Decisiones con umbral fijo (0.5):

| Modelo | Set F1 | Abstención |
|---|---|---|
| zoowork-instinct-reranker-0.8b | 64.4 | 73.9 |
| Qwen3-Reranker-0.6B | 57.9 | 64.7 |

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 3-4 GB en GPU son suficientes para lotes pequeños.
- Cabe en GPUs de consumo: RTX 3060 (12 GB), RTX 4060 Ti, RTX 4070, RTX 4090, entre otras; también en GPUs con 8 GB o menos si se cuantiza.
- GPUs profesionales recomendadas para mayor throughput: A100, H100, L40S.
- Opciones de despliegue: transformers (referencia en la model card), vLLM y TGI si soportan Qwen3.5; llama.cpp y Ollama requerirían conversión a GGUF, no documentada en la información disponible.
- Al ser un modelo de 0,87B parámetros con una sola pasada forward por par, la latencia por par es baja; el throughput depende del tamaño de lote y del hardware. No se publican cifras concretas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Avg (9 benchmarks) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| zoowork-instinct-reranker-0.8b | 0,87B | 2.048 tokens/doc | 63.14 | Apache 2.0 | Hugging Face |
| Qwen3-Reranker-0.6B | 0,6B | no disponible | 57.49 | no disponible en la información | Hugging Face |
| jina-reranker-v3 (0.6B) | 0,6B | no disponible | 55.50 | no disponible en la información | Hugging Face |
| mxbai-rerank-base-v2 | 0,5B | no disponible | 49.44 | no disponible en la información | Hugging Face |
| Qwen3-Reranker-4B | 4B | no disponible | 63.49 | no disponible en la información | Hugging Face |

## Limitaciones y advertencias

- Los benchmarks reportados se centran en inglés; el soporte multilingüe está declarado pero no cuantificado en la información disponible.
- El modelo está entrenado y evaluado con documentos de hasta 2.048 tokens; documentos más largos se truncan, lo que puede degradar la relevancia en pasajes extensos.
- El umbral fijo de 0.5 está calibrado sobre los conjuntos de evaluación del autor; en dominios muy distintos puede requerir validación propia antes de usarlo en producción.
- Riesgo de alucinación bajo en la tarea de ranking (es un clasificador), pero el score puede ser poco fiable en dominios alejados de los datos de entrenamiento.
- Los datos de entrenamiento provienen de fuentes públicas y etiquetas generadas por reglas o LLMs locales, lo que puede introducir sesgos de anotación.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.5-0.8B.
- La model card no documenta cuantizaciones oficiales ni conversión a GGUF; el despliegue en llama.cpp u Ollama requeriría trabajo adicional.
- El repositorio tiene pocas descargas (52) y likes (3) en el momento de la consulta, por lo que la validación comunitaria es aún limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/srpone/zoowork-instinct-reranker-0.8b
- Colección ZooWork-Instinct-Reranker: https://huggingface.co/collections/srpone/zoowork-instinct-reranker-6afa7412c0f1dc548bbf02be
- Artículo (arXiv): https://arxiv.org/abs/2612.00868
- Repositorio de código: https://github.com/SerendipityOneInc/instinct-reranker
- Sitio del proyecto: https://zoowork.ai/
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
