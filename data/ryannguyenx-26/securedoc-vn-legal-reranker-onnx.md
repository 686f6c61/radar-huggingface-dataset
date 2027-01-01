# ryannguyenx-26/securedoc-vn-legal-reranker-onnx

## Resumen

SecureDoc AI — Vietnamese Legal Cross-Encoder Reranker FINAL BOSS V4 es un modelo de reordenamiento (reranker) de tipo cross-encoder especializado en recuperación de información jurídica en vietnamita. Lo publica el usuario `ryannguyenx-26` en Hugging Face y parte del modelo base `AITeamVN/Vietnamese_Reranker`, sobre el que se aplica un ajuste fino en dos rondas para puntuar pares consulta-documento dentro de pipelines de búsqueda legal.

El modelo está orientado a sistemas RAG (Retrieval-Augmented Generation) donde, tras una primera fase de recuperación, es necesario reordenar los candidatos por relevancia jurídica. Se distribuye en ONNX con cuantización INT8 selectiva (unos 1373 MB) y está pensado para ejecutarse exclusivamente en CPU, con 0 MB de VRAM, lo que lo hace interesante para despliegues de bajo coste.

El entrenamiento combina minado iterativo de negativos duros (hard-negative mining) en dos rondas y destilación de etiquetas blandas desde un teacher, con el objetivo de mejorar la discriminación entre pasajes legales semánticamente próximos, un escenario habitual en dominios jurídicos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (heredada del modelo base) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | ONNX INT8 selectivo (18 nodos sensibles en FP32: Layer-0, Layer-23 y cabeza de clasificación) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | no disponible |
| Formato de pesos | ONNX (~1373 MB) |

## Arquitectura y entrenamiento

El modelo deriva de `AITeamVN/Vietnamese_Reranker`, un reranker cross-encoder basado en XLM-RoBERTa adaptado al vietnamita. La arquitectura cross-encoder procesa de forma conjunta consulta y documento, devolviendo una puntuación de relevancia; es la opción habitual cuando prima la precisión sobre la latencia frente a enfoques bi-encoder.

El ajuste fino se realizó con una función de pérdida listwise LambdaLoss en dos rondas: la ronda 1 sobre el corpus MOJ 589 junto con 2000 grupos de `hoailebads/VLSP-Legal-Reranker-Train`, y una ronda 2 de minado iterativo de negativos duros combinada con destilación de márgenes a partir de etiquetas blandas del teacher (`teacher=True`). Posteriormente se exportó a ONNX con cuantización INT8 selectiva, preservando en FP32 18 nodos sensibles (capas 0 y 23 y la cabeza de clasificación) para mitigar la pérdida de precisión habitual en las capas extremas de los transformers.

## Capacidades

- Reordenamiento de pares consulta-documento en vietnamita mediante puntuación de relevancia (consulta y pasaje se procesan de forma conjunta).
- Recuperación de información jurídica vietnamita: el modelo está especializado en pasajes legales del dominio MOJ/VLSP.
- Integración en pipelines RAG de dos etapas: recuperación inicial (p. ej. con un bi-encoder) y reranking posterior.
- Ejecución en CPU: el artefacto ONNX INT8 permite inferencia sin GPU (0 MB de VRAM).
- No se documenta soporte de tool calling, predicción de enlaces entre documentos ni generación de texto: es exclusivamente un scorer de relevancia.
- No se documenta modo de razonamiento ni etiquetas think.
- No se documenta truncado/máscara con ventana de contexto explícita; la longitud máxima de secuencia no está indicada en la model card.

## Casos de uso

- Búsqueda jurídica en RAG sobre normativa vietnamita: tras la fase de recuperación, el reranker puntúa los top-k candidatos con LambdaLoss afinado para el dominio legal, mejorando el orden de los fragmentos más relevantes.
- Asistencia a abogados y paralegales: reordenar documentos recuperados de un corpus normativo para priorizar las disposiciones aplicables antes de que un LLM redacte la respuesta.
- Sistemas de preguntas y respuestas legales (QA): mejorar la precisión de la evidencia citada en bases de consultas frecuentes del derecho vietnamita.
- Búsqueda interna en despachos y asesorías jurídicas: reordenamiento de resultados sobre bases documentales internas con terminología legal vietnamita.
- Evaluación de recuperadores: usar el cross-encoder como referencia de calidad para medir Recall@k, MRR@k y NDCG@k de un sistema bi-encoder.
- Despliegue en infraestructura sin GPU: el ONNX INT8 en CPU (0 MB de VRAM) permite servir la etapa de reranking en entornos con recursos limitados o en edge/on-premise.
- Complemento de filtrado en pipelines de cumplimiento normativo: priorizar pasajes de normativa aplicable cuando la consulta es larga y la recuperación inicial trae muchos candidatos.

## Benchmarks y rendimiento

La model card publica una evaluación held-out de 4 vías con 50 consultas parafraseadas de QA legal vietnamita (0 % de fuga de datos):

| Modelo | Recall@1 | Recall@3 | Recall@5 | MRR@5 | NDCG@5 |
|---|---|---|---|---|---|
| Base `AITeamVN/Vietnamese_Reranker` | 54,00 % | 76,00 % | 80,00 % | 0,6467 | 0,6856 |
| V4 Round-1 Foundation (PyTorch) | 68,00 % | 90,00 % | 94,00 % | 0,7957 | 0,8325 |
| V4 Round-2 Hard-Neg + Distill (PyTorch) | 70,00 % | 90,00 % | 94,00 % | 0,8067 | 0,8408 |
| V4 Selective ONNX INT8 (CPU, 0 MB VRAM) | 70,00 % | 90,00 % | 92,00 % | 0,8050 | 0,8348 |

La conversión a ONNX INT8 selectivo mantiene el Recall@1 y el Recall@3 respecto a la versión PyTorch de la ronda 2, con una pérdida de 2 puntos en Recall@5 (92 % frente a 94 %), 0,0017 en MRR@5 y 0,006 en NDCG@5.

## Requisitos de hardware

- VRAM: 0 MB. La model card indica que el artefacto ONNX INT8 selectivo (aproximadamente 1373 MB) está diseñado para ejecución en CPU.
- GPU recomendadas: no aplica; no se documenta una ruta GPU. Cualquier GPU con memoria suficiente para cargar los pesos (más de 1,5 GB) podría usarse si se encontrase un runtime ONNX con soporte de CUDA, pero no está validado en la model card.
- ¿Cabe en GPU consumer? Sí por tamaño, aunque el despliegue documentado es en CPU.
- Opciones de despliegue: ONNX Runtime (ruta documentada); llama.cpp, vLLM o TGI no están documentados para este artefacto.
- Latencia y throughput: no disponibles.
- Tamaño del repo: 1,5 GB; tamaño del artefacto ONNX INT8 indicado en la card: ~1373 MB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SecureDoc AI V4 Selective ONNX INT8 (este modelo) | no disponible | no disponible | Recall@1 70 %, Recall@3 90 %, Recall@5 92 % (50 consultas) | no disponible | Hugging Face, ONNX única |
| `AITeamVN/Vietnamese_Reranker` (base) | no disponible | no disponible | Recall@1 54 %, Recall@3 76 %, Recall@5 80 % | no disponible | Hugging Face |
| `hoailebads/VLSP-Legal-Reranker-Train` | no disponible | no disponible | no disponible | no disponible | Hugging Face (dataset de entrenamiento citado) |

La comparativa con otros rerankers jurídicos vietnamitas o multilingües (por ejemplo, bge-reranker o similares) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede verificar si se permite uso comercial; hay que contactar con el autor antes de desplegarlo en producción.
- El idioma de entrenamiento y evaluación es únicamente vietnamita; no hay evidencia de rendimiento en castellano u otros idiomas.
- Evaluación reducida: los resultados se basan en 50 consultas parafraseadas; la varianza puede ser alta y no hay benchmark multilingüe ni sobre corpus genéricos (BEIR u similares).
- Dependencia de la colección de evaluación: el propio autor indica 0 % de fuga, pero el formato (50 consultas) es pequeño y no cuenta con validación externa independiente.
- Cuantización selectiva INT8: se observa una pérdida leve en Recall@5 (2 puntos) frente a los pesos PyTorch de ronda 2; si la aplicación exige máxima precisión, hay que considerar los pesos FP32 originales (no publicados en el repo).
- Modelo de 0 descargas y 0 likes en el momento de la consulta: no hay validación por parte de la comunidad.
- No se documenta manejo de entradas largas (max_length) ni el comportamiento con documentos que excedan la ventana.
- Riesgo de alucinación no aplica directamente (es un scorer de relevancia), pero un threshold de puntuación no calibrado puede degradar el rendimiento del pipeline RAG.
- Al ser un cross-encoder, la latencia crece de forma lineal con el número de pares consulta-documento evaluados; no está indicado en la card el coste de throughput en CPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryannguyenx-26/securedoc-vn-legal-reranker-onnx
- Modelo base: https://huggingface.co/AITeamVN/Vietnamese_Reranker
- Dataset citado en entrenamiento: https://huggingface.co/datasets/hoailebads/VLSP-Legal-Reranker-Train
- Modelo original completo (PyTorch, referencia del autor): no disponible
- Repositorio o demo de SecureDoc AI: no disponible
- Artículo o paper asociado: no disponible
