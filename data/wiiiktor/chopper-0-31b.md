# wiiiktor/chopper-0.31B

## Resumen

Chopper 0.31B es un modelo de ranking de texto (cross-encoder) desarrollado por el usuario wiiiktor, afinado a partir de jhu-clsp/mmBERT-base. Su particularidad es que combina en una sola pasada hacia delante dos funciones que habitualmente requieren modelos separados: puntuar la relevancia de cada pasaje recuperado (reranking) y extraer literalmente las frases que responden a la pregunta (context compression, que el autor denomina "chops"). El resultado es un subconjunto del texto original, sin reescritura, típicamente del 2 al 5% del contenido de entrada.

El modelo está pensado para pipelines RAG: recibe la pregunta y la lista de pasajes devueltos por el retriever, y devuelve tanto las puntuaciones de relevancia como los fragmentos exactos que contienen la respuesta. Con 0,31B parámetros y un peso en disco de aproximadamente 0,6 GB, el autor reporta unos 50 ms por consulta en una RTX 3090 procesando 20 fragmentos (~2.400 tokens), lo que lo sitúa en un rango de latencia apto para producción.

Es relevante porque ataca dos cuellos de botella clásicos del RAG (el reranking y la compresión del contexto que se envía al generador) con un único modelo y bajo licencia MIT. El autor declara soporte multilingüe (etiqueta multilingual y evaluación en 8 idiomas), aunque la ficha de Hugging Face no enumera los idiomas concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en transformer (fine-tune de jhu-clsp/mmBERT-base) |
| Parametros totales | 0,31B (aproximado, segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la model card menciona lotes de 20 fragmentos, ~2.400 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue (etiqueta multilingual; 8 idiomas en el holdout de evaluacion, lista concreta no disponible) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Se trata de un cross-encoder: la pregunta y cada pasaje se procesan conjuntamente para producir una puntuación de relevancia, a diferencia de los bi-encoders que codifican por separado. El modelo parte de jhu-clsp/mmBERT-base, un encoder BERT multilingüe, y se afina para una tarea de clasificación a nivel de token: cada token del pasaje recibe una probabilidad de pertenecer a un fragmento relevante (p(KEEP)). La puntuación de relevancia de cada pasaje se calcula como la media de p(KEEP) de sus 16 tokens más probables, y los "chops" se obtienen seleccionando las secuencias de tokens con alta probabilidad, que se devuelven como citas literales del texto original.

El autor no detalla en la model card el volumen de tokens de entrenamiento ni la composición exacta del dataset, aunque referencia el dataset wiiiktor/chopper_demo y publica la receta de entrenamiento en el repositorio de GitHub. Tampoco se documenta el uso de RLHF o DPO, algo esperable en un modelo de ranking. La innovación principal es la unificación de reranking y extracción extractiva en una sola pasada, junto con una estrategia de ranking por rondas para listas largas de candidatos (bloques de 50, los mejores 25 de cada bloque se releen juntos y los 10 mejores se releen una vez más).

## Capacidades

- Reranking de pasajes: asigna una puntuación de relevancia a cada fragmento recuperado y los ordena de mejor a peor.
- Compresión extractiva de contexto: devuelve las frases exactas que responden a la pregunta, sin reescribirlas, reduciendo el contexto al 2-5% del texto original.
- Ranking de listas largas de candidatos mediante rondas sucesivas (implementado en chopper-rag >= 0.1.11).
- Procesamiento multilingüe, con evaluación en un holdout de 8 idiomas.
- Razonamiento multi-hop: evaluado en HotpotQA y variantes con negativos difíciles.
- Integración como librería Python mediante el paquete chopper-rag (clase Chopper, métodos run() y rerank()).
- No es un modelo generativo: no produce texto nuevo ni soporta tool calling ni modo thinking.

## Casos de uso

- RAG de precisión sobre documentación técnica: el retriever devuelve 20-50 fragmentos y Chopper los reordena y extrae solo las frases que responden, reduciendo el contexto enviado al LLM generador y el coste por consulta.
- Preguntas multi-hop sobre bases de conocimiento: gracias a sus resultados en HotpotQA con negativos difíciles, puede seleccionar evidencias dispersas en varios pasajes para preguntas que requieren combinar información.
- Atención al cliente sobre base de conocimiento multilingüe: el modelo puntúa y recorta respuestas exactas de manuales o FAQs en varios idiomas antes de pasarlas al generador.
- Verificación de citas y trazabilidad: al devolver citas literales en lugar de resúmenes, facilita auditar de qué fragmento procede cada respuesta en entornos regulados.
- Búsqueda empresarial interna: reranking de resultados de un buscador sobre correos, wikis o PDFs, con extracción del pasaje exacto que responde a la consulta del empleado.
- Preprocesado en pipelines de CI/CD de evaluación RAG: uso como componente de reranking y compresión en tests automáticos de calidad de recuperación antes de desplegar cambios en el índice.
- Filtrado de contexto para modelos con ventana limitada: al reducir el texto al 2-5%, permite alimentar generadores con contextos más pequeños o abaratar el coste de tokens de entrada.

## Benchmarks y rendimiento

| Benchmark | Chopper 0.31B | Referencia |
|---|---|---|
| nDCG@10, rerank holdout 8 idiomas (400 consultas) | 0,973 | bge-reranker-v2-m3: 0,984; Qwen3-Reranker-0.6B: 0,977 |
| MTEB HotpotQAHardNegatives NDCG@10 (top 100 de uibk-embedding-v1) | 0,876 | gemini-embedding-001: 0,870 (mejor de la tabla hasta la fecha) |
| MTEB WikipediaRerankingMultilingual | 0,972 | no disponible |
| MTEB RuBQReranking | 0,816 | no disponible |
| MTEB HotpotQA-PLHardNegatives | 0,757 | no disponible |

Los resultados de MTEB están enviados pero pendientes de revisión (PR results#850). El autor reporta unos 50 ms por consulta en una RTX 3090 con 20 fragmentos (~2.400 tokens).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 0,31B parámetros en fp16 el peso ronda los 0,6 GB, por lo que la VRAM necesaria es baja (del orden de 1-2 GB incluyendo activaciones para lotes pequeños).
- GPU recomendadas: el autor cita una RTX 3090 como referencia de latencia; cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 en adelante) y en GPUs de datacenter (A100, H100) para alto throughput.
- Cabe en GPU consumer: sí, con margen amplio.
- Opciones de despliegue: paquete oficial chopper-rag (pip install chopper-rag); al ser un modelo safetensors de tipo encoder, es desplegable con frameworks estándar de Hugging Face (transformers, TGI, vLLM para embeddings/reranking), aunque el autor solo documenta la librería propia.
- Latencia y throughput: ~50 ms por consulta en RTX 3090 con 20 fragmentos (~2.400 tokens); no se publican cifras de throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 (holdout 8 idiomas) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Chopper 0.31B | 0,31B | no disponible | 0,973 | MIT | Hugging Face |
| bge-reranker-v2-m3 | no disponible | no disponible | 0,984 | no disponible | Hugging Face |
| Qwen3-Reranker-0.6B | 0,6B | no disponible | 0,977 | no disponible | Hugging Face |
| gemini-embedding-001 (MTEB HotpotQA) | propietario | no disponible | 0,870 | propietario | API |

Chopper se sitúa ligeramente por debajo de bge-reranker-v2-m3 y Qwen3-Reranker-0.6B en el holdout propio, pero con la mitad de parámetros que Qwen3-Reranker y con la capacidad adicional de extracción extractiva de fragmentos en la misma pasada. En MTEB HotpotQAHardNegatives supera por un margen mínimo al mejor resultado publicado hasta la fecha según el autor.

## Limitaciones y advertencias

- Modelo extractivo, no generativo: no puede responder preguntas cuya respuesta no esté literalmente en los pasajes; si el retriever no recupera la evidencia, no la inventará pero tampoco la aportará.
- Resultados de MTEB pendientes de revisión: las cifras de la tabla MTEB proceden de un PR no fusionado y deben tomarse como preliminares.
- Sesgos: no se documentan análisis de sesgo; al heredar de mmBERT-base puede arrastrar sesgos del corpus de preentrenamiento.
- Idiomas: aunque se etiqueta como multilingüe, la lista concreta de idiomas y su cobertura no está publicada; conviene validar en el idioma objetivo antes de producción.
- Longitud de contexto: no documentada; el rendimiento con fragmentos muy largos o listas de más de 50 candidatos requiere la lógica de rondas de chopper-rag, no una pasada única.
- Licencia MIT: permite uso comercial sin restricciones conocidas, pero conviene verificar las condiciones del modelo base jhu-clsp/mmBERT-base.
- Adopción muy baja: 70 descargas y 0 likes en el momento de la consulta, lo que implica poca validación comunitaria y riesgo de mantenimiento si el autor abandona el proyecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiiiktor/chopper-0.31B
- Repositorio principal con todas las variantes: https://huggingface.co/wiiiktor/chopper_mmbert
- Dataset de demostración: https://huggingface.co/datasets/wiiiktor/chopper_demo
- Código, receta de entrenamiento y benchmarks: https://github.com/wiiiktor/chopper_demo
- Detalles técnicos (ranking por rondas, MTEB): https://github.com/wiiiktor/chopper_demo/blob/main/docs/DETAILS.md
- PR de resultados MTEB: https://github.com/embeddings-benchmark/results/pull/850
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
