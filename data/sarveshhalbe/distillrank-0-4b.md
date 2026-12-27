# SarveshHalbe/DistillRank-0.4B

## Resumen

DistillRank-0.4B es un modelo reranker de 0,4B de parámetros desarrollado por Sarvesh Halbe, derivado mediante fine-tuning de `mixedbread-ai/mxbai-rerank-large-v1` (arquitectura DeBERTa-v2). Su tarea es puntuar pasajes frente a una consulta para ordenarlos por relevancia, un componente habitual en pipelines de RAG y búsqueda.

El modelo se obtuvo por destilación offline: aprende a copiar las puntuaciones de un reranker profesor de 4B, ZeRank-2, sobre 30.000 preguntas procedentes del conjunto de datos publicado con el paper "On-Policy Distillation Meets Off-Policy GRPO" (arXiv:2609.01947). La motivación es obtener un reranker con coste de inferencia y VRAM mucho menores (3,3 GB y 0,84 s para 100 pasajes en una RTX 4070 Ti, frente a 9,4 GB y 4,44 s en el profesor).

Es relevante por mostrar que una destilación de una sola pasada con pesos en precisión completa sobre un backbone DeBERTa-v2 de ~435M de parámetros puede recuperar parte de la calidad de un profesor 10 veces mayor en la tarea principal, aunque con una licencia restrictiva derivada de los términos de MS MARCO.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | DeBERTa-v2 (encoder, clasificación de secuencias) |
| Parámetros totales | 435.062.785 (~0,4B) |
| Parámetros activos | No aplica (modelo denso) |
| Longitud de contexto | 512 tokens (truncado) |
| Tipos de cuantización | No disponible (pesos publicados en precisión completa; inferencia recomendada en bfloat16) |
| Idiomas soportados | Inglés |
| Licencia | Apache 2.0 base con datos no comerciales (apache-2.0-base-non-commercial-data); uso para investigación y aprendizaje no comercial |
| Formato de pesos | safetensors (tamaño de repo: 0,9 GB) |

## Arquitectura y entrenamiento

DistillRank-0.4B es un transformer encoder de tipo DeBERTa-v2, inicializado desde `mixedbread-ai/mxbai-rerank-large-v1` y ajustado como modelo de clasificación de secuencias (`text-ranking`). Dado un par (pregunta, pasaje), produce una puntuación escalar que indica la relevancia del pasaje; las puntuaciones se usan para ordenar, no son probabilidades. La entrada se trunca a 512 tokens.

El entrenamiento es una destilación offline de una sola pasada sobre 30.000 preguntas del split de entrenamiento del dataset asociado al paper de Prabhakar, Pan y Ankisettipalli, usando la misma mezcla de fuentes. El estudiante aprende a igualar las puntuaciones del profesor ZeRank-2 (4B) para cada lista de pasajes. Los pesos se almacenan en precisión completa y el modelo publicado corresponde a la semilla 0. No se menciona RLHF, DPO ni datos adicionales en la información disponible.

## Capacidades

- Reordenación (reranking) de pasajes frente a una consulta en inglés.
- Puntuación por pares pregunta-pasaje con salida escalar para ordenación.
- Integración en pipelines de búsqueda y RAG con ventana de 512 tokens por par.
- Compatible con `transformers` y con Text Embeddings Inference (tags `text-embeddings-inference` y `endpoints_compatible`).
- No dispone de tool calling, generación libre de texto, capacidad multimodal ni modo de razonamiento explícito.

## Casos de uso

- RAG de documentación técnica: reordenar los 100 pasajes recuperados por BM25 o búsqueda vectorial antes de pasarlos al LLM generador, reduciendo el contexto inyectado y aumentando la precisión de la evidencia.
- Búsqueda empresarial sobre conocimiento interno: puntuar fragmentos de políticas, wikis o manuales frente a la consulta del empleado y devolver los k resultados mejor ordenados.
- Atención al cliente basada en FAQ: dado el ticket del usuario, ordenar las entradas de la base de conocimiento y seleccionar solo las más relevantes para la respuesta.
- Sistemas de preguntas y respuestas sobre corpus legales o médicos en inglés: filtrar pasajes candidatos y priorizar los que contienen la respuesta directa, aprovechando que la entrada es un par pregunta-pasaje.
- Evaluación offline de recuperadores: usar las puntuaciones como métrica auxiliar para comparar recuperadores (BM25, densos) midiendo nDCG sobre conjuntos de prueba tipo TREC DL.
- Despliegue en infraestructura de bajo coste: sustituir un reranker de 4B por este modelo de 0,4B en entornos con GPUs consumer (3,3 GB de VRAM y 0,84 s por 100 pasajes en una RTX 4070 Ti).
- Reordenación de candidatos en buscadores de documentos jurídicos o académicos en inglés donde la latencia y la memoria son críticas.

## Benchmarks y rendimiento

| Test | Medida | Base model | DistillRank-0.4B | ZeRank-2 4B (profesor) |
|---|---|---|---|---|
| MAIR-11 harder (test principal) | nDCG@6 | 0,335 | 0,492 | 0,551 |
| TREC DL 2019 | nDCG@10 | 0,718 | 0,712 | 0,751 |
| TREC DL 2020 | nDCG@10 | 0,697 | 0,702 | 0,716 |
| Natural Questions | nDCG@10 | 0,543 | 0,554 | 0,560 |
| HotpotQA | nDCG@10 | 0,723 | 0,741 | 0,715 |

Notas del autor: la media de la receta en tres semillas es 0,490 en el test principal. En los tests de búsqueda (top 100 SEMILLA BM25) la mejora es pequeña, salvo ~0,02 en HotpotQA. TREC 2019 y 2020 son conjuntos pequeños (43 y 54 preguntas).

## Requisitos de hardware

- VRAM en inferencia: ~3,3 GB para ranking de 100 pasajes en una RTX 4070 Ti (bfloat16), frente a 9,4 GB del profesor de 4B.
- GPU recomendadas: GPUs con ≥4 GB de VRAM (RTX 4070 Ti, RTX 4090, A10, L4); también funciona en A100/H100 sin problema.
- Cabe en GPU consumer: sí, en modelos con al menos 4 GB (RTX 3060, RTX 4060, RTX 4070 Ti).
- Opciones de despliegue: `transformers` (`AutoModelForSequenceClassification`), Text Embeddings Inference (TEI) y endpoints compatibles del Hub.
- Latencia y throughput: ~0,84 s para rankear 100 pasajes en RTX 4070 Ti (profesor: 4,44 s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | nDCG@6 MAIR-11 harder |
|---|---|---|---|---|
| DistillRank-0.4B | 435M | 512 | Apache 2.0 base + datos no comerciales | 0,492 |
| mixedbread-ai/mxbai-rerank-large-v1 (base) | ~435M | 512 | Apache 2.0 | 0,335 |
| ZeRank-2 (profesor) | 4B | no disponible | no disponible en la información disponible | 0,551 |

Respecto a TREC DL 2019 (nDCG@10), DistillRank-0.4B obtiene 0,712, frente a 0,718 del base y 0,751 del profesor. En HotpotQA obtiene 0,741, superando tanto al base (0,723) como al profesor (0,715).

## Limitaciones y advertencias

- Modelo solo en inglés; las entradas se truncan a 512 tokens.
- Las puntuaciones son escalares de ranking, no probabilidades calibradas.
- No se ha evaluado para sesgos ni seguridad.
- Los conjuntos TREC 2019 y 2020 son pequeños (43 y 54 preguntas), lo que limita la significatividad estadística.
- La mejora en ranking no se tradujo en una mejora clara de las respuestas RAG frente al modelo base en las pruebas del autor con un modelo de lenguaje pequeño.
- Licencia restrictiva: aunque el modelo base es Apache 2.0, el 49% de las preguntas de entrenamiento provienen de fuentes construidas sobre MS MARCO (términos de uso solo para investigación no comercial) y el dataset no declara licencia. El modelo se comparte para investigación y aprendizaje no comercial; el uso comercial no está garantizado.
- Es la semilla 0 y el autor indica que se eligió por su metodo y no por ser el mejor en la prueba; la media de tres semillas es 0,490 en el test principal.

## Enlaces

- Hugging Face: https://huggingface.co/SarveshHalbe/DistillRank-0.4B
- Repositorio de código y resultados: https://github.com/sarvesh-halbe/distill-rank
- Paper de referencia (destilación y datos): https://arxiv.org/abs/2609.01947
- Código del paper: https://github.com/vigneshprabhakar1998/emnlp-2026-artifact-release
- Modelo base: https://huggingface.co/mixedbread-ai/mxbai-rerank-large-v1
- Profesor ZeRank-2: https://huggingface.co/zeroentropy/zerank-2
- Dataset de entrenamiento: dataset:anonymousauthor01/emnlp-2026-ifr-train-val-set
- Términos de MS MARCO: https://microsoft.github.io/msmarco/Notice
