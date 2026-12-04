# ThakiCloud/ThakiEdu-Reranker-KO-v0.2

## Resumen

ThakiEdu-Reranker-KO-v0.2 es un cross-encoder de reordenación (reranking) especializado en candidatos a artículos de leyes coreanas. Lo desarrolla ThakiCloud y se publica como research preview bajo licencia Apache-2.0. El modelo parte de ThakiEdu-Reranker-KO-v0.1, que a su vez deriva de BAAI/bge-reranker-v2-m3, y se ha afinado para corregir el problema principal de su predecesor: v0.1 mejoraba el recall@8 pero degradaba el top-1 sobre un buen retriever denso.

La única modificación de la receta respecto a v0.1 es la re-minería de negativos duros a partir de la distribución real de candidatos en servicio (respuestas incorrectas del retriever denso ThakiEdu-Embedding-KO y artículos que confundían a v0.1). El resultado, sobre un holdout sellado, es una mejora de recall@1 de +0,143 frente al retriever denso solo y de +0,228 frente a v0.1, con intervalos de confianza del 95% que excluyen el cero.

Se trata de un modelo de 567,7 millones de parámetros con arquitectura XLM-RoBERTa de 24 capas que emite un único logit de relevancia. No genera texto: puntúa pares consulta-documento. Es relevante para pipelines de recuperación aumentada (RAG) sobre normativa coreana, donde la precisión del primer resultado condiciona la calidad de la respuesta final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (24 capas, salida de un único logit) |
| Parametros totales | 567.755.777 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado longest_first) |
| Tipos de cuantizacion | No disponible en esta versión; solo pesos FP32 en safetensors. No hay exportación ONNX ni INT8 (un INT8 de v0.1 invertía el orden de rangos) |
| Idiomas soportados | Coreano (ko) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (model.safetensors) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder transformer de tipo XLM-RoBERTa con 24 capas y una cabeza de clasificación que produce un único logit por par (consulta, documento). La puntuación más alta indica mayor relevancia. El formato de entrada usado en entrenamiento y evaluación es: consulta = `question + "\n" + passage[:1000]`; documento = `"<nombre de ley> 제<N>조 (<título>) <texto del artículo[:600]>"`, con un máximo de 512 tokens.

El entrenamiento continúa desde v0.1 (que a su vez deriva de BAAI/bge-reranker-v2-m3). La fuente de datos es el conjunto AI Hub de comprensión lectora de documentos legales y financieros (71610), usando solo el split de entrenamiento y eliminando todos los pasajes de evaluación. Los negativos duros se minaron con ThakiEdu-Embedding-KO-v0.1 y ThakiEdu-Reranker-KO-v0.1 a partir de la distribución real de candidatos en servicio. El conjunto de entrenamiento es pequeño: 351 grupos de entrenamiento y 33 de validación. Se publica una única semilla (20261129), fijada de antemano.

La generación de candidatos recomendada combina BM25 y el retriever denso ThakiEdu-Embedding-KO-v0.1 mediante RRF hasta el top-50. El orden final recomendado es F_r7: fusión RRF (k=60) del orden del top-20 denso y del orden de este modelo sobre el top-50. Esta regla se fijó antes de la ejecución sobre el holdout.

## Capacidades

- Reordenación de candidatos: puntúa pares consulta-documento y devuelve un logit de relevancia; mayor valor implica mayor pertinencia.
- Recuperación legal coreana: especializado en artículos de estatutos coreanos (corpus Legalize-KR v2, 207.591 artículos).
- Integración en pipelines híbridos: diseñado para combinarse con BM25 y recuperación densa mediante fusión RRF.
- Entrada con pasaje de contexto: rinde según lo medido cuando la consulta incluye un pasaje que menciona el estatuto.
- Clasificación de texto (pipeline text-classification): compatible con la librería transformers y con text-embeddings-inference.
- No soporta generación de texto, tool calling, agentes, visión ni audio.
- Capacidad multilingüe limitada al coreano en la práctica (idioma declarado: ko).

## Casos de uso

- RAG sobre normativa coreana: el modelo reordena el top-50 de candidatos generados por BM25 y retriever denso, elevando el recall@1 del pipeline completo a 0,7290 con la fusión F_r7 frente a 0,5169 del denso solo, lo que mejora la base legal citada en las respuestas.
- Asistentes legales internos: para consultas que llegan con un pasaje que menciona un artículo, el reranker identifica el artículo correcto en primera posición con mayor fiabilidad, reduciendo citas erróneas.
- Búsqueda documental en despachos y departamentos jurídicos: integrado tras un índice híbrido, prioriza el artículo exacto aplicable entre decenas de candidatos plausibles.
- Verificación de citas normativas: dado un fragmento de texto y una lista de artículos candidatos, puntúa cuáles corresponden, útil para validar referencias en borradores.
- Enriquecimiento de bases de conocimiento: asignación de artículos de ley a fragmentos de documentos financieros o legales durante la indexación, usando el reranker como filtro de precisión.
- Evaluación de retrievers: sirve como componente de referencia para medir si un nuevo retriever denso mejora el top-1 tras la reordenación, con métricas de recall@1, @3, @8 y @50 reproducibles.
- Moderación de relevancia en pipelines de TI: desplegable con text-embeddings-inference para servir puntuaciones de relevancia en línea sobre candidatos precalculados.

## Benchmarks y rendimiento

Holdout sellado de 800 preguntas (denominador de 679 con artículo gold en el corpus), evaluado una sola vez:

| Orden final | recall@1 | recall@3 | recall@8 | recall@50 |
|---|---|---|---|---|
| Solo denso (ThakiEdu-Embedding-KO-v0.1) | 0,5169 | 0,7982 | 0,8498 | 0,8940 |
| RRF top-50 → v0.1 | 0,4315 | 0,6951 | 0,8321 | 0,8969 |
| RRF top-50 → v0.2 (este modelo) | 0,6598 | 0,8218 | 0,8689 | 0,8969 |
| F_r5 (denso top-20 + v0.1, RRF) | 0,6289 | 0,8027 | 0,8689 | 0,8969 |
| F_r7 (denso top-20 + v0.2, RRF) — recomendado | 0,7290 | 0,8351 | 0,8733 | 0,8969 |

Bootstrap pareado (2000 remuestreos, 95%) sobre recall@1: v0.2 − denso +0,1429 [0,1031, 0,1826]; v0.2 − v0.1 +0,2283 [0,1929, 0,2651]; F_r7 − v0.2 +0,0692 [0,0442, 0,0943]; F_r7 − denso +0,2121 [0,1782, 0,2445]. Sobre recall@8: v0.2 − denso +0,0191 [0,0044, 0,0339]; v0.2 − v0.1 +0,0368 [0,0206, 0,0560].

Slices de desarrollo (secundarios, no sellados), tres semillas de entrenamiento:

| Orden final | B recall@1 | C recall@1 | B recall@8 | C recall@8 |
|---|---|---|---|---|
| Solo denso | 0,461 | 0,514 | 0,868 | 0,851 |
| RRF top-50 → v0.1 | 0,371 | 0,383 | 0,862 | 0,823 |
| RRF top-50 → v0.2 | 0,647 | 0,606 | 0,898 | 0,851 |

Rango de semillas de v0.2 en recall@1: B 0,623–0,653; C 0,589–0,663. En el slice C, una semilla (20261130) dio v0.2 − denso +0,074 con un IC del 95% que incluye el cero.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,3 GB en FP32 para los pesos (567,7 M de parámetros), más memoria de activaciones y lote; con lotes pequeños cabe holgadamente en 4–6 GB.
- GPU recomendadas: cualquier GPU con al menos 6–8 GB de VRAM; A100, H100 o L4 para servicio de alto rendimiento; RTX 4090, RTX 3090, RTX 4060 Ti para desarrollo.
- Cabe en GPU de consumo: sí, en modelos con 6 GB o más (RTX 3060 y superiores).
- Opciones de despliegue: transformers (AutoModelForSequenceClassification), text-embeddings-inference (etiqueta endpoints_compatible), integración vía API de Hugging Face Endpoints. No hay exportación ONNX ni INT8 en esta versión.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThakiEdu-Reranker-KO-v0.2 | 567,7 M | 512 tokens | Cross-encoder coreano legal | Apache-2.0 | Hugging Face |
| ThakiEdu-Reranker-KO-v0.1 | No disponible (deriva de bge-reranker-v2-m3) | 512 tokens | Cross-encoder coreano legal | Apache-2.0 | Hugging Face (sin cambios) |
| BAAI/bge-reranker-v2-m3 | No disponible en la información | No disponible en la información | Cross-encoder multilingüe | Apache-2.0 | Hugging Face |

## Limitaciones y advertencias

- Las afirmaciones de rendimiento se limitan a consultas que incluyen un pasaje que menciona un estatuto y al corpus Legalize-KR v2 en su versión actual. 121 de las 800 preguntas del holdout apuntan a artículos ausentes del corpus (modificados o derogados) y quedan excluidas del denominador.
- No se han medido preguntas cortas sin pasaje ni consultas fuera del conjunto de estatutos.
- recall@50 es idéntico en todos los brazos de reranking (0,8969): la generación de candidatos es el techo y este modelo solo reordena.
- Conjunto de entrenamiento pequeño (351 grupos de entrenamiento, 33 de validación), una sola evaluación en holdout y una única semilla publicada; el tamaño del efecto depende de la semilla.
- Solo texto legal; no evaluado en otros dominios. No constituye asesoramiento jurídico.
- La fuente de entrenamiento (AI Hub 71610) no permite redistribución y es de uso interno del solicitante; el repositorio solo contiene pesos y métricas agregadas, no datos.
- Riesgo de alucinación no aplica directamente (no genera texto), pero puede ordenar incorrectamente candidatos ambiguos o fuera de distribución.
- No hay exportación INT8 planificada porque la de v0.1 invertía el orden de rangos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/ThakiEdu-Reranker-KO-v0.2
- Modelo base v0.1: https://huggingface.co/ThakiCloud/ThakiEdu-Reranker-KO-v0.1
- Modelo original: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Retriever denso asociado: ThakiEdu-Embedding-KO-v0.1 (referenciado en la model card; URL no disponible en la información proporcionada)
- Script de fusión: examples/rerank_fusion.py (en el repositorio del modelo)
- Manifiesto de release: release_manifest.json (en el repositorio del modelo)
- Corpus de estatutos: Legalize-KR v2 (referenciado; URL no disponible en la información proporcionada)
- Fuente de datos: AI Hub 71610, 금융 법률 문서 기계독해 (referenciado; URL no disponible en la información proporcionada)
