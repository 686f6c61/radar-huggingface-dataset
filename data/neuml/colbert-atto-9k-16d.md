# NeuML/colbert-atto-9k-16d

## Resumen

ColBERT Atto 9k-16d es un modelo de recuperación de información basado en late interaction (estilo ColBERT) desarrollado por NeuML, construido sobre el modelo contextual compacto Atto 9k-16d. Con tan solo 9.184 parámetros totales y una dimensión de embedding de 16, representa un punto intermedio dentro de la familia Atto, una serie de modelos diseñados para aprendizaje de representaciones con un presupuesto de parámetros extremadamente reducido. El modelo se ha ajustado con PyLate, la librería de entrenamiento de recuperación de LightOn.

El modelo resuelve el problema de la búsqueda semántica y el reranking en entornos donde los recursos son críticos: despliegue en el borde, dispositivos con memoria limitada o pipelines que necesitan latencia mínima. A diferencia de los modelos de embedding densos convencionales, emplea una arquitectura de interacción tardía multi-vector que calcula la similitud mediante MaxSim entre las representaciones de tokens de consulta y documento, lo que mejora la precisión en tareas de recuperación frente a la similitud coseno de un único vector.

Es relevante ahora porque demuestra que es posible obtener resultados razonables en BEIR con modelos de menos de 10.000 parámetros, lo que abre la puerta a la recuperación semántica en contextos de cómputo extremo. El modelo está pensado para inglés y se distribuye con licencia Apache 2.0, lo que facilita su uso comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (AttoModel) con late interaction ColBERT |
| Parametros totales | 9.184 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 399 tokens (max_seq_length) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Dimension de embedding | 16 |
| Vocabulario | 1.000 tokens |
| Libreria | sentence-transformers, PyLate, txtai |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura ColBERT de interacción tardía: un codificador Transformer (AttoModel) genera una representación por token para consulta y documento, y la puntuación de relevancia se calcula mediante MaxSim, sumando para cada token de consulta la similitud máxima con los tokens del documento. El modelo base es NeuML/atto-9k-16d, un modelo contextual compacto de la familia Atto, cuyo nombre indica el presupuesto de parámetros (9K) y la dimensión de representación (16). La longitud máxima de secuencia es de 399 tokens y el vocabulario se limita a 1.000 tokens.

El ajuste se realizó con PyLate sobre una única época, con batch size de 32 por dispositivo, learning rate de 0.01, warmup del 5%, precisión fp16 y evaluación por pasos. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos de recuperación). La innovación principal es el propio presupuesto de parámetros: el modelo demuestra que la interacción tardía puede funcionar con vocabularios y dimensiones extremadamente reducidos.

## Capacidades

- Extracción de features y generación de embeddings multi-vector para búsqueda semántica.
- Recuperación de información mediante late interaction (MaxSim) en lugar de similitud coseno de vector único.
- Reranking de resultados en pipelines de búsqueda de dos etapas.
- Indexación en bases de datos de embeddings con txtai 9.0 o superior.
- Carga directa con Sentence Transformers v6.0.0 o superior mediante `MultiVectorEncoder`.
- Soporte de búsqueda semántica para RAG (retrieval augmented generation) como fuente de conocimiento.
- Capacidad monolingüe: solo inglés.
- No soporta tool calling, agentes, visión, audio ni generación de texto; es exclusivamente un modelo de representación.

## Casos de uso

- Búsqueda semántica en dispositivos con recursos limitados: el modelo cabe en cualquier entorno, incluso microcontroladores o navegadores, gracias a sus 9.184 parámetros; se usaría para indexar y consultar pequeños corpus documentales en local.
- Reranking de bajo coste en pipelines de dos etapas: tras una recuperación inicial con BM25 o un modelo denso, ColBERT Atto 9k-16d reordena los candidatos con interacción tardía, aportando precisión adicional con un coste computacional despreciable.
- RAG en sistemas embebidos: como fuente de recuperación en asistentes que corren en el borde, donde no hay GPU disponible y el presupuesto de memoria es de kilobytes.
- Filtrado rápido de candidatos en motores de búsqueda: para descartar documentos irrelevantes antes de aplicar un modelo más grande, reduciendo el coste total del pipeline.
- Prototipado y experimentación educativa: sirve para estudiar el comportamiento de la interacción tardía y el efecto del tamaño del vocabulario y la dimensión en la calidad de recuperación, con un coste de entrenamiento mínimo.
- Indexación de documentación técnica o FAQs en inglés: con corpus pequeños y consultas cortas, el modelo puede construir un índice de embeddings con txtai y ofrecer búsqueda semántica básica.
- Benchmarking de referencia: como línea base inferior en experimentos que escalan la familia Atto (840, 9K, 90K, 950K, 4M, 14M, 25M) para medir la relación entre parámetros y calidad de recuperación.

## Benchmarks y rendimiento

Resultados de nDCG@10 en un subconjunto de BEIR, según la model card:

| Modelo | Parametros | Dimensiones | Vocab | ArguAna | NFCorpus | SciFact | Media |
|---|---:|---:|---:|---:|---:|---:|---:|
| colbert-atto-840-8d | 840 | 8 | 250 | 0.2143 | 0.2585 | 0.4688 | 0.3139 |
| colbert-atto-9k-16d | 9K | 16 | 1K | 0.2459 | 0.2902 | 0.5604 | 0.3655 |
| colbert-atto-90k-32d | 90K | 32 | 4K | 0.3435 | 0.3263 | 0.6663 | 0.4454 |
| colbert-atto-950k-128d | 950K | 128 | 4K | 0.4149 | 0.3352 | 0.6946 | 0.4816 |
| colbert-atto-4m-384d | 4M | 384 | 30K | 0.4157 | 0.3349 | 0.6949 | 0.4818 |
| colbert-atto-14m-384d | 14M | 384 | 30K | 0.4248 | 0.3483 | 0.7057 | 0.4929 |
| colbert-atto-25m-384d | 25M | 384 | 30K | 0.4395 | 0.3461 | 0.7130 | 0.4995 |
| LateOn | 110M | 768 | 50K | 0.4979 | 0.3802 | 0.7609 | 0.5463 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 MB en fp32; el modelo completo ocupa unos pocos kilobytes, por lo que no requiere GPU dedicada.
- GPU recomendadas: ninguna en particular; funciona en CPU sin problema. Cualquier GPU consumer (incluso integradas) es más que suficiente.
- Cabe en cualquier GPU consumer y en la mayoría de dispositivos embebidos (Raspberry Pi, móviles, navegadores).
- Opciones de despliegue: txtai 9.0+, Sentence Transformers v6.0.0+ con `MultiVectorEncoder`, PyLate. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no se publican cifras concretas; dado el tamaño, la latencia sería del orden de microsegundos a milisegundos por consulta en CPU, aunque la naturaleza multi-vector incrementa el coste de almacenamiento y scoring frente a un modelo denso de un solo vector.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Contexto | Media BEIR (nDCG@10) | Licencia |
|---|---:|---:|---:|---:|---|
| colbert-atto-9k-16d | 9K | 16 | 399 | 0.3655 | Apache 2.0 |
| colbert-atto-840-8d | 840 | 8 | no disponible | 0.3139 | Apache 2.0 |
| colbert-atto-90k-32d | 90K | 32 | no disponible | 0.4454 | Apache 2.0 |
| LateOn | 110M | 768 | no disponible | 0.5463 | no disponible |

Dentro de la propia familia Atto, el salto de 840 a 9K parámetros mejora la media de 0.3139 a 0.3655, y el salto a 90K la eleva a 0.4454. Frente a LateOn (110M parámetros), la diferencia de calidad es sustancial (0.3655 frente a 0.5463), pero el coste computacional es varios órdenes de magnitud menor.

## Limitaciones y advertencias

- Calidad de recuperación limitada: con 9K parámetros y 16 dimensiones, los resultados en BEIR son notablemente inferiores a modelos de mayor tamaño; no es adecuado para producción de alta exigencia.
- Solo inglés: no soporta consultas ni documentos en otros idiomas.
- Contexto corto: la longitud máxima de secuencia es de 399 tokens, lo que limita el tamaño de los documentos indexables.
- Vocabulario reducido (1.000 tokens): puede perder matices léxicos y sufrir problemas con términos fuera de vocabulario o dominios especializados.
- Riesgo de alucinación no aplicable en sentido estricto (no genera texto), pero sí puede producir recuperaciones irrelevantes o falsos positivos en consultas ambiguas.
- Sesgos: no se documentan análisis de sesgo; al entrenarse presumiblemente con datos en inglés, puede heredar sesgos de dominio y cultura.
- Licencia Apache 2.0: permite uso comercial sin restricciones, pero se recomienda validar el rendimiento en el dominio concreto antes de desplegar.
- Requiere txtai 9.0+ o Sentence Transformers 6.0.0+ para la carga como modelo multi-vector; versiones anteriores no lo soportan.
- El almacenamiento de embeddings multi-vector es más costoso que el de un vector único, aunque en este caso el tamaño es mínimo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuML/colbert-atto-9k-16d
- Modelo base: https://huggingface.co/NeuML/atto-9k-16d
- Articulo "Introducing Atto": https://hf.co/blog/neuml/introducing-atto
- Repositorio PyLate: https://github.com/lightonai/pylate
- Repositorio txtai: https://github.com/neuml/txtai
- Script de benchmarks de txtai: https://github.com/neuml/txtai/blob/master/examples/benchmarks.py
- Modelo LateOn (comparativa): https://hf.co/lightonai/lateon
- Familia Atto: https://hf.co/neuml/colbert-atto-840-8d, https://hf.co/neuml/colbert-atto-90k-32d, https://hf.co/neuml/colbert-atto-950k-128d, https://hf.co/neuml/colbert-atto-4m-384d, https://hf.co/neuml/colbert-atto-14m-384d, https://hf.co/neuml/colbert-atto-25m-384d
