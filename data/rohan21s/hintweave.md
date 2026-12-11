# rohan21s/hintweave

## Resumen

HintWeave es un modelo de recuperación conversacional (conversational retrieval) desarrollado por el usuario rohan21s. Su función es codificar una conversación completa junto con la pregunta final del usuario para recuperar pasajes relevantes de un índice de pasajes ya existente construido con all-MiniLM-L6-v2. Resuelve un problema específico: las consultas en diálogos multi-turno dependen del contexto previo, por lo que una pregunta aislada (por ejemplo, "¿y cuándo se fundó?") no es recuperable sin conocer el tema de los turnos anteriores.

El modelo se construye sobre sentence-transformers/all-MiniLM-L6-v2 como torre de consulta, con el codificador de pasajes congelado durante el entrenamiento. Con 22.713.216 parámetros, es un modelo compacto orientado a eficiencia en CPU y despliegue ligero. La versión v0.1.0 corresponde al experimento V20, semilla 13, y se distribuye con pesos en safetensors y exportaciones ONNX que devuelven estados de token.

La relevancia actual reside en que ofrece una alternativa ligera para pipelines de RAG conversacional, con métricas publicadas sobre TopiOCQA (Recall@10 del 55,65% en fp32 y 55,49% en int8 sobre 2.514 turnos de desarrollo) y evaluación en el benchmark MTRAG. La ventana de entrenamiento y evaluación es de 256 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (BERT) derivado de all-MiniLM-L6-v2, torre de consulta para recuperación |
| Parametros totales | 22.713.216 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens (ventana de entrenamiento y evaluación) |
| Tipos de cuantizacion | fp32 e int8 (evaluados); exportaciones ONNX |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

HintWeave emplea una arquitectura transformer tipo BERT de 6 capas (MiniLM-L6) como torre de consulta. El codificador de pasajes se mantiene congelado y corresponde a all-MiniLM-L6-v2, de modo que el modelo solo aprende a transformar la consulta conversacional en un vector compatible con un índice de pasajes preexistente. Las exportaciones ONNX devuelven estados de token, y el pooling sobre los tokens de la pregunta y la normalización deben implementarse en el código de inferencia; el autor proporciona un ejemplo en CPU en su repositorio.

El entrenamiento parte de MiniLM-L6 y utiliza vectores de pasajes congelados junto con un profesor reranker. Se realizan tres épocas sobre datos de MultiDoc2Dial (incluyendo ejemplos de seguimiento construidos) y TopiOCQA. El profesor parte de un checkpoint entrenado con MS MARCO. La ventana de trabajo es de 256 tokens. No se especifica el número total de tokens de entrenamiento ni si hubo etapas de RLHF o DPO.

## Capacidades

- Codificación de consultas conversacionales: combina el historial de la conversación y la pregunta final en un único vector de consulta.
- Recuperación de pasajes sobre índices existentes de all-MiniLM-L6-v2, sin necesidad de reindexar el corpus.
- Salida de estados de token vía ONNX, con pooling sobre los tokens de la pregunta implementado en el runtime.
- Evaluación en fp32 e int8, lo que permite despliegue con cuantización sin pérdida apreciable de recall (55,65% frente a 55,49% en TopiOCQA Recall@10).
- Soporte de conversaciones multi-turno con ventana de 256 tokens.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; el modelo es exclusivamente un encoder de recuperación.

## Casos de uso

- RAG conversacional: el modelo codifica el historial y la pregunta final para recuperar pasajes de un índice MiniLM existente, resolviendo preguntas elípticas como "¿y el año siguiente?" que fallarían con un retriever de consulta aislada.
- Asistentes de atención al cliente multi-turno: permite mantener un índice de documentación ya construido con all-MiniLM-L6-v2 y añadir recuperación contextual sin reindexar el corpus.
- Búsqueda documental en bases de conocimiento internas: al reutilizar el codificador de pasajes congelado, se integra en infraestructuras existentes de sentence-transformers.
- Despliegue en CPU: con 22,7 millones de parámetros y exportaciones ONNX, es adecuado para entornos sin GPU, como servicios edge o contenedores de bajo coste.
- Evaluación de pipelines de recuperación conversacional: sirve como componente de referencia para comparar estrategias de query rewriting frente a query encoding contextual.
- Sistemas de preguntas y respuestas sobre transcripciones o diálogos: la ventana de 256 tokens cubre interacciones breves con historial reciente.
- Prototipado de investigación en recuperación: el modelo es pequeño y entrenable en recursos limitados, útil para experimentos de destilación desde rerankers.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| TopiOCQA (2.514 turnos de desarrollo) | Recall@10, fp32 | 55,65% |
| TopiOCQA (2.514 turnos de desarrollo) | Recall@10, int8 | 55,49% |
| MTRAG (held-out, media de 3 semillas) | Variación frente a V17 | -0,35 puntos porcentuales |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en fp32 (22,7 millones de parámetros, aproximadamente 91 MB de pesos) y en torno a 23 MB en int8.
- GPU recomendadas: cualquier GPU con al menos 1 GB de memoria; el modelo no requiere A100 ni H100. Funciona en RTX 4090, RTX 3060 y GPUs integradas.
- Cabe en cualquier GPU de consumo e incluso en CPU; el autor proporciona un ejemplo de inferencia en CPU.
- Opciones de despliegue: ONNX Runtime (exportaciones oficiales), sentence-transformers para los pesos safetensors, y cualquier runtime compatible con ONNX. No se documenta soporte específico para vLLM, llama.cpp, Ollama o TGI, que están orientados a modelos generativos.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HintWeave | 22,7 M | 256 tokens | Recuperación conversacional | apache-2.0 | Hugging Face |
| sentence-transformers/all-MiniLM-L6-v2 | 22,7 M | 256 tokens | Embeddings de frases y pasajes | apache-2.0 | Hugging Face |
| Modelos de query rewriting generativos (por ejemplo, variantes de T5) | variable | variable | Reescritura de consultas | variable | Hugging Face |

La comparación directa con all-MiniLM-L6-v2 es la más pertinente: HintWeave reutiliza su codificador de pasajes y añade codificación contextual de la consulta. Frente a enfoques de query rewriting con modelos generativos, HintWeave evita una etapa de generación y produce directamente el vector de consulta, a costa de limitarse a índices construidos con MiniLM. No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés; la transferencia a otros idiomas requiere evaluación según el propio autor.
- La transferencia a otros codificadores de pasajes distintos de all-MiniLM-L6-v2 requiere evaluación; el modelo está acoplado a ese índice.
- Ventana de 256 tokens, insuficiente para conversaciones largas o documentos extensos en la consulta.
- El pooling sobre tokens de la pregunta y la normalización deben implementarse correctamente en el runtime; un error en este paso degrada la recuperación.
- Riesgo de alucinación no aplica directamente (no genera texto), pero sí de recuperación irrelevante en consultas fuera de dominio.
- Los datos de entrenamiento incluyen TopiOCQA, cuyas distribuciones tienen licencias dispares (CC0, CC BY 4.0 y CC BY-NC-SA 4.0 según la fuente); MS MARCO porta un aviso de uso exclusivamente investigador. Conviene revisar estos términos antes de un uso comercial, aunque los pesos se publican bajo apache-2.0.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.
- No se documentan sesgos específicos; al derivar de MiniLM, hereda los sesgos de su corpus de entrenamiento original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rohan21s/hintweave
- Ejemplo de inferencia en CPU: https://github.com/ron2111/hintweave/blob/v0.1.0/examples/query.py
- Modelo base all-MiniLM-L6-v2: https://huggingface.co/sentence-transformers/all-MiniLM-L6-v2
- MultiDoc2Dial: https://multidoc2dial.github.io/
- TopiOCQA en Zenodo: https://zenodo.org/records/6193037
- Repositorio de TopiOCQA: https://github.com/McGill-NLP/topiocqa
- Split de entrenamiento del retriever de TopiOCQA: https://zenodo.org/records/6151011
- Resultados del retriever DPR para TopiOCQA: https://zenodo.org/records/6153434
- Aviso de uso de MS MARCO: https://microsoft.github.io/msmarco/Notice.html
- IBM MTRAG: https://github.com/IBM/mt-rag-benchmark
