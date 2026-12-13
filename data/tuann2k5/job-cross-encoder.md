# tuann2k5/job-cross-encoder

## Resumen

`tuann2k5/job-cross-encoder` es un modelo cross-encoder para reordenamiento (reranking) de textos, desarrollado por el usuario tuann2k5 y publicado en Hugging Face. Se obtiene por ajuste fino del modelo base `Alibaba-NLP/gte-multilingual-reranker-base` mediante la librería `sentence-transformers`, y su propósito es puntuar pares de textos (consulta, documento) para reordenar resultados de búsqueda semántica. El modelo cuenta con 305.959.681 parámetros y una longitud máxima de secuencia de 5000 tokens, lo que permite manejar documentos largos como currículos o descripciones de puestos de trabajo.

El modelo está especializado en el dominio de emparejamiento entre currículos y ofertas de empleo, a juzgar por los ejemplos de la model card. No obstante, al derivar de un reranker multilingüe de Alibaba, conserva la arquitectura y el tokenizador del modelo base. Se distribuye en formato safetensors con un tamaño de repositorio de 0,6 GB y se integra en el ecosistema `sentence-transformers` mediante la clase `CrossEncoder`.

La relevancia de este modelo radica en su aplicación práctica para sistemas de reclutamiento y búsqueda de candidatos: permite reordenar listas de candidatos frente a una oferta concreta, mejorando la precisión frente a una búsqueda puramente vectorial. Al ser un ajuste fino reciente y con pocas descargas, debe considerarse un modelo experimental más que un componente listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CrossEncoder basado en transformer GteForSequenceClassification (sequence-classification, 1 etiqueta de salida) |
| Parametros totales | 305.959.681 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 5000 tokens (longitud máxima de secuencia) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (el modelo base es multilingüe, pero el ajuste fino no declara idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Modelo base | Alibaba-NLP/gte-multilingual-reranker-base |
| Tarea (pipeline) | text-ranking |
| Tamaño del repositorio | 0,6 GB |
| Dataset de entrenamiento | tamaño 9245 (según tag `dataset_size:9245`) |
| Función de pérdida | BinaryCrossEntropyLoss |

## Arquitectura y entrenamiento

El modelo es un cross-encoder: recibe un par de textos concatenados y produce una única puntuación de relevancia mediante una cabeza de clasificación de secuencia (`GteForSequenceClassification`). A diferencia de los bi-encoders, que codifican consulta y documento por separado, el cross-encoder procesa ambos simultáneamente, lo que permite capturar interacciones token a token y suele ofrecer mayor precisión en el reordenamiento, a costa de un mayor coste computacional en inferencia.

El entrenamiento se realizó mediante ajuste fino supervisado del modelo base `Alibaba-NLP/gte-multilingual-reranker-base` con la librería `sentence-transformers`, utilizando un conjunto de datos de 9245 ejemplos y la función de pérdida `BinaryCrossEntropyLoss`, típica en tareas de ranking binario (par relevante frente a no relevante). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El ajuste parece orientado al dominio de reclutamiento, dado el contenido de los ejemplos de uso incluidos en la model card.

## Capacidades

- Puntuación de pares de textos (consulta, documento) para reordenamiento en búsqueda semántica.
- Reordenamiento de resultados de recuperación (reranking) en pipelines de búsqueda en dos fases.
- Manejo de documentos largos gracias a su ventana de 5000 tokens, adecuada para currículos y descripciones de puestos extensas.
- Especialización aparente en el dominio de emparejamiento currículo-oferta de empleo.
- Capacidad multilingüe heredada del modelo base (no confirmada explícitamente para este ajuste fino).
- Integración nativa con la clase `CrossEncoder` de `sentence-transformers`.
- No se declara soporte de tool calling, function calling, agentes, visión ni audio.

## Casos de uso

- Reordenamiento de candidatos en un ATS: dado un currículo y una oferta de empleo, el modelo puntúa la relevancia del par y permite ordenar la lista de candidatos recuperados previamente por un bi-encoder, mejorando la precisión del ranking final.
- Búsqueda semántica de ofertas de empleo: tras una recuperación inicial con embeddings, el cross-encoder reordena las ofertas más afines a la consulta del candidato, aprovechando su ventana de 5000 tokens para procesar descripciones largas.
- Filtrado de currículos largos: la longitud de contexto de 5000 tokens permite procesar currículos extensos sin truncamiento agresivo, algo habitual en modelos con ventanas de 512 tokens.
- Sistemas de recomendación de personal: puntuación de pares (perfil, requisición) para priorizar candidatos en procesos de selección masivos.
- Evaluación de calidad de emparejamiento en datasets de RR. HH.: uso del modelo como juez de relevancia para construir o validar conjuntos de datos de entrenamiento de otros modelos.
- Prototipado de pipelines de búsqueda en dos fases: combinación de un recuperador vectorial con este reranker para demostrar mejoras de precisión antes de invertir en modelos más grandes.
- Búsqueda documental interna en el dominio de empleo: reordenamiento de políticas, descripciones de puestos o documentación de RR. HH. frente a consultas de empleados.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card sobre el conjunto `val rerank` (no verificados):

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Cross Encoder Reranking | val rerank | MAP | 0,6329 |
| Cross Encoder Reranking | val rerank | MRR@10 | 0,8807 |
| Cross Encoder Reranking | val rerank | NDCG@10 | 0,7416 |

No se han publicado resultados de benchmarks en la información disponible para comparar con otros modelos (MMLU, HumanEval, etc. no aplican a esta tarea).

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): aproximadamente 1,2 GB de pesos, más memoria para activaciones y el par de textos de hasta 5000 tokens; en la práctica se recomienda al menos 4-6 GB de VRAM para lotes pequeños.
- En fp16/bf16: alrededor de 0,6 GB de pesos, con margen adicional para activaciones.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090) para lotes pequeños; A100 o H100 para procesamiento por lotes a gran escala.
- Cabe en GPU de consumo: sí, en modelos como RTX 3060, RTX 4060, RTX 4070, RTX 4090, siempre ajustando el tamaño de lote a la longitud de secuencia.
- Opciones de despliegue: `sentence-transformers` (CrossEncoder), `transformers` con `AutoModelForSequenceClassification`, y servidores de inferencia compatibles con modelos de clasificación de secuencia (por ejemplo, Text Embeddings Inference o vLLM con soporte de clasificación, sujeto a verificación).
- Latencia y throughput: no disponibles; dependerán de la longitud de los pares y del hardware. La longitud de 5000 tokens implica un coste de atención cuadrático que puede aumentar la latencia en pares largos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tuann2k5/job-cross-encoder | 305,9 M | 5000 tokens | Reranking cross-encoder | no disponible | Hugging Face |
| Alibaba-NLP/gte-multilingual-reranker-base | no disponible en la información | no disponible en la información | Reranking multilingüe | no disponible en la información | Hugging Face |
| BAAI/bge-reranker-base | no disponible en la información | no disponible en la información | Reranking | no disponible en la información | Hugging Face |

No se dispone de datos de rendimiento comparables entre estos modelos en la información proporcionada; la comparación se limita a la relación de dependencia (el primero es un ajuste fino del segundo).

## Limitaciones y advertencias

- Modelo experimental con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni validación independiente.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`); el conjunto `val rerank` no está descrito y podría solaparse con el dominio de entrenamiento.
- No se declara licencia, lo que impide determinar si el uso comercial está permitido; es un riesgo legal relevante para producción.
- No se declaran idiomas soportados; aunque el modelo base es multilingüe, el ajuste fino podría haber degradado el rendimiento en idiomas distintos del inglés.
- Riesgo de alucinación no aplica en sentido generativo (el modelo solo produce una puntuación), pero sí de sesgos de dominio: el ajuste parece centrado en reclutamiento y podría generalizar mal a otros dominios.
- La ventana de 5000 tokens incrementa el coste computacional; pares muy largos pueden elevar la latencia de forma significativa.
- No se dispone de información sobre sesgos demográficos, que en el dominio de reclutamiento son especialmente sensibles y requieren auditoría antes de cualquier uso real.
- El dataset de entrenamiento (9245 ejemplos) es pequeño, lo que puede limitar la robustez del ajuste.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tuann2k5/job-cross-encoder
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-multilingual-reranker-base
- Documentación de Sentence Transformers: https://sbert.net
- Documentación de Cross Encoder: https://www.sbert.net/docs/cross_encoder/usage/usage.html
- Repositorio de Sentence Transformers en GitHub: https://github.com/huggingface/sentence-transformers
- Cross Encoders en Hugging Face: https://huggingface.co/models?library=sentence-transformers&other=cross-encoder
- Paper de referencia (Sentence-BERT): https://arxiv.org/abs/1908.10084
