# StatsGary/ms-marco-MiniLM-L6-v2-allnli-reranker

## Resumen

StatsGary/ms-marco-MiniLM-L6-v2-allnli-reranker es un cross-encoder de reordenación (reranking) afinado por StatsGary a partir de `cross-encoder/ms-marco-MiniLM-L-6-v2`. Recibe un par (consulta, documento) y devuelve una puntuación de relevancia en forma de logit crudo: cuanto mayor es el valor, más relevante resulta el documento para la consulta. Su función es la segunda etapa de una arquitectura *retrieve-then-rerank*, donde reordena una lista corta de candidatos devuelta por un recuperador bi-encoder rápido.

El modelo se ha afinado sobre pares premisa-hipótesis del dataset `sentence-transformers/all-nli`, de modo que aprende a puntuar como relevante solo aquello que la premisa implica (entailment), penalizando las afirmaciones neutras y las contradictorias. Es un prototipo educativo y reproducible del portfolio de StatsGary, con todas las métricas generadas por el mismo run que produjo el checkpoint.

Con 22,7 millones de parámetros, arquitectura MiniLM de 6 capas y una longitud máxima de 128 tokens para el par consulta-documento, es un modelo muy ligero pensado exclusivamente para inglés. Su relevancia actual radica en que demuestra cómo un reranker pequeño puede mejorar de forma medible la calidad de un pipeline de búsqueda sin coste computacional significativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MiniLM (6 capas) con cabeza de clasificación de salida única (cross-encoder) |
| Parametros totales | 22.713.601 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 128 tokens (consulta + documento juntos) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 (pesos del modelo) |
| Formato de pesos | safetensors |
| Libreria | sentence-transformers |
| Pipeline | text-ranking |
| Modelo base | cross-encoder/ms-marco-MiniLM-L-6-v2 |
| Salida | un logit crudo por par (aplicar `torch.sigmoid` para probabilidad 0-1) |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en MiniLM de 6 capas con una cabeza de clasificación de salida única. A diferencia de un bi-encoder, que codifica consulta y documento por separado, el cross-encoder procesa ambos textos de forma conjunta, de modo que la atención se calcula sobre el par completo y puede detectar negaciones y contradicciones que un bi-encoder pasaría por alto. La salida es un logit crudo sin activación; el orden de los rankings es idéntico se aplique o no sigmoid, ya que esta preserva el orden.

El entrenamiento parte del reranker de pasajes MS MARCO y se afina sobre pares premisa-hipótesis de `sentence-transformers/all-nli`. Se utilizaron 30.000 pares etiquetados muestreados del split `train` de AllNLI (semilla 42) más 25.857 negativos minados con el recuperador, sumando 55.855 pares en total. El objetivo es entropía cruzada binaria, donde entailment se etiqueta como 1 y neutral, contradicción y negativos minados como 0. El run se ejecutó con sentence-transformers 6.3.0, transformers 5.24.1, torch 2.14.1+cu130, datasets 5.0.1 y Python 3.13.18.

## Capacidades

- Reordenación de pares (consulta, documento) devolviendo una puntuación de relevancia por par.
- Detección de implicación textual: puntúa alto solo lo que la premisa implica y bajo lo neutro o contradictorio.
- Integración en pipelines de recuperación en dos etapas (bi-encoder + cross-encoder).
- Función `rank` para ordenar listas de candidatos con puntuaciones y documentos devueltos.
- Manejo de negaciones y contradicciones gracias a la atención conjunta sobre ambos textos.
- Capacidad monolingüe: solo inglés.
- No soporta tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Búsqueda documental en dos etapas: un bi-encoder recupera los 20 candidatos más rápidos y este cross-encoder los reordena con precisión, mejorando el NDCG@10 sin reindexar el corpus.
- Verificación de afirmaciones (fact-checking): dado un texto fuente y una afirmación candidata, el modelo puntúa si la fuente implica la afirmación, útil para filtrar aserciones no respaldadas.
- Filtrado de respuestas en sistemas de preguntas y respuestas: reordena las respuestas candidatas de un recuperador y descarta las que contradicen el contexto.
- Deduplicación semántica y detección de contradicciones: pares con puntuación baja indican que una afirmación no se sigue de la otra, aprovechable para control de consistencia en bases de conocimiento.
- Enriquecimiento de motores de búsqueda internos: al ser un modelo de 22,7 M de parámetros (0,1 GB), puede desplegarse junto al recuperador en la misma máquina sin infraestructura GPU dedicada.
- Prototipado y docencia: ejemplo reproducible de afinado de un reranker con auditoría de fuga de datos y pruebas de significación, adecuado para formación en recuperación de información.
- Reordenación de resultados en asistentes de documentación técnica en inglés, donde la relevancia se define como "respaldado por la fuente".

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) sobre el split `test` de AllNLI, reordenando los 20 mejores candidatos de `all-MiniLM-L6-v2`:

| Metrica | Valor |
|---|---|
| NDCG@10 | 0,735 |
| MRR@10 | 0,7069 |
| Accuracy@1 | 0,624 |

Comparación con el modelo base según la model card:

| Metrica | Base | Afinado | Variacion |
|---|---|---|---|
| NDCG@10 (AllNLI test, tras reranking) | 0,6771 | 0,7350 | +0,0579 |
| Precision en negativos duros (entailment por encima de contradiccion) | 0,8147 | 0,9286 | +0,1138 |
| Regresion STS-B test (Spearman) | 0,7880 | 0,7299 | -0,0582 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (22,7 M de parámetros); en la práctica cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia baja. Cualquier GPU (RTX 3060, RTX 4090, A100, H100) acelera el procesado por lotes.
- Cabe en GPU consumer: sí, en todas las gamas actuales.
- Opciones de despliegue: sentence-transformers (CrossEncoder), Text Embeddings Inference (tag `text-embeddings-inference`), endpoints compatibles; también exportable a otros runtimes, aunque no se documentan formatos GGUF ni Ollama.
- Latencia y throughput: no disponible en la información proporcionada; al ser un cross-encoder, requiere un forward pass por cada par (consulta, documento), por lo que el coste escala con el tamaño de la lista de candidatos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| StatsGary/ms-marco-MiniLM-L6-v2-allnli-reranker | 22,7 M | 128 tokens | Reranking (NLI) | Apache-2.0 | Afinado sobre AllNLI; NDCG@10 0,735 en AllNLI test |
| cross-encoder/ms-marco-MiniLM-L-6-v2 (base) | ~22,7 M | 512 tokens | Reranking (MS MARCO) | Apache-2.0 | Base del anterior; NDCG@10 0,6771 en AllNLI test |
| cross-encoder/ms-marco-MiniLM-L-12-v2 | ~33 M | 512 tokens | Reranking (MS MARCO) | Apache-2.0 | Más capas; mayor coste por par, rendimiento superior en MS MARCO |

## Limitaciones y advertencias

- Entrenado y evaluado solo en inglés; no se garantiza comportamiento en otros idiomas.
- Ventana máxima de 128 tokens para el par completo: documentos largos se truncan y pueden perder información relevante.
- Regresión en STS-B (Spearman 0,7880 → 0,7299, -0,0582): el afinado NLI degrada la similitud semántica general, por lo que no es adecuado como modelo de similitud.
- No usar con datos clínicos, de pacientes ni personales/sensibles: no fue entrenado ni evaluado con ellos.
- Riesgo de alucinación de relevancia: al ser un clasificador de pares, puede puntuar alto documentos que solo implican parcialmente la consulta.
- Las métricas están declaradas por el autor y marcadas como no verificadas; deben interpretarse con cautela.
- Es un prototipo educativo del portfolio de StatsGary, no un modelo de producción validado.
- La licencia Apache-2.0 cubre los pesos, pero las licencias de los datos de entrenamiento se rigen por las condiciones del dataset AllNLI.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StatsGary/ms-marco-MiniLM-L6-v2-allnli-reranker
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L-6-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/sentence-transformers/all-nli
- Paper de Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper de MS MARCO / pasajes (arXiv:1901.04085): https://arxiv.org/abs/1901.04085
