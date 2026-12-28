# Qdrant/polaris-embed-base-en-v1

## Resumen

Polaris es un modelo de embeddings de texto en inglés desarrollado por Qdrant, publicado como vista previa de investigación. Está pensado para búsqueda semántica y RAG: codifica consultas y documentos con el mismo modelo de 149 millones de parámetros y genera vectores de 768 dimensiones para búsqueda por similitud coseno. Admite hasta 8.192 tokens sin prefijos de tarea, lo que le permite indexar documentos largos directamente.

El modelo parte de Alibaba-NLP/gte-modernbert-base y viene acompañado de variantes cuantizadas para despliegue en producción: una versión INT8 de 248 MB (frente a 597 MB en FP32) que conserva el 98,9 % de la puntuación de recuperación FP32, y soporte de TurboQuant de 4 bits en Qdrant, que redujo el espacio de los códigos de vector a un octavo manteniendo el 100 % del nDCG@10 medido a 768 dimensiones.

Su relevancia actual radica en el equilibrio entre tamaño, contexto y rendimiento: con 149 M de parámetros iguala o supera en BEIR a modelos similares y ofrece una integración directa con FastEmbed y Qdrant. No obstante, es una vista previa de investigación: los pesos, las puntuaciones y la configuración recomendada pueden cambiar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo encoder basado en Alibaba-NLP/gte-modernbert-base (ModernBERT) |
| Parametros totales | 149.014.272 (149 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | FP32 y INT8 (variante `-Q`); TurboQuant de 4 bits en Qdrant para los códigos de vector |
| Idiomas soportados | Ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors y ONNX |
| Dimension de los embeddings | 768 |
| Metrica de similitud | Similitud coseno |
| Librerias compatibles | sentence-transformers, FastEmbed, text-embeddings-inference |

## Arquitectura y entrenamiento

Polaris se construye sobre Alibaba-NLP/gte-modernbert-base, un encoder transformer de tipo ModernBERT con 149 M de parámetros. Codifica consultas y documentos con el mismo modelo, sin prefijos de tarea, y produce vectores de 768 dimensiones normalizados para búsqueda por similitud coseno. La ventana de 8.192 tokens permite indexar pasajes y documentos largos sin troceado agresivo, y el modelo se evaluó a esa longitud máxima en los benchmarks publicados.

La model card no detalla la composición del corpus de entrenamiento, el número de tokens utilizados ni si se aplicaron técnicas de ajuste como RLHF o DPO; esos datos figuran como no disponibles. La información sí describe la cuantización acontecida tras el entrenamiento: la versión INT8 ocupa 248 MB frente a 597 MB del modelo FP32 y retiene el 98,9 % de la puntuación de recuperación; en Qdrant, TurboQuant de 4 bits comprime los códigos de vector a un octavo sin pérdida de nDCG@10 medido.

## Capacidades

- Generacion de embeddings de texto para consultas y documentos con el mismo modelo.
- Recuperacion semantica y busqueda densa (retrieval) con vectores de 768 dimensiones y similitud coseno.
- Procesamiento de documentos largos de hasta 8.192 tokens sin prefijos de tarea.
- Clasificacion de texto, clustering, similitud semantica (STS), reranking y resumen, segun las tareas evaluadas en MTEB English v2.
- Recuperacion de codigo (evaluado en CoIR, 10 tareas) y dominios especificos como legal, finanzas y salud (RTEB English).
- Integracion con FastEmbed y sentence-transformers, con multiples variantes de cuantizacion (FP32, INT8 y TurboQuant 4 bits en Qdrant).
- No dispone de capacidades de generacion de texto, vision, audio ni tool calling: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica en RAG: indexar documentos largos de hasta 8.192 tokens en Qdrant y recuperar pasajes relevantes con vectores de 768 dimensiones para alimentar un LLM.
- Atencion al cliente con base de conocimiento: indexar articulos de ayuda y preguntas frecuentes; las consultas en lenguaje natural se recuperan por similitud coseno con un encodificador compartido para consultas y documentos.
- Busqueda de codigo en repositorios: usar la puntuacion de 71,7 en CoIR para localizar fragmentos de codigo a partir de descripciones en lenguaje natural.
- Deduplicacion y clasificacion de documentos: aplicar las 8 tareas de clasificacion de MTEB English v2 (80,8 en Polaris) para etiquetar contenido interno.
- Busqueda en dominios regulados (legal, finanzas, salud): aprovechar los 14 tasks publicos de RTEB English, con 59,8 de puntuacion, para recuperacion en corpus de estos dominios.
- Reranking de candidatos recuperados: usar el modelo como segundo filtro para reordenar resultados preliminares de un indice invertido, apoyandose en sus 2 tareas de reranking en MTEB.
- Despliegue en CPU de bajo coste: emplear la variante INT8 de 248 MB en portatiles o instancias CPU pequenas con FastEmbed (-Q), o la version TurboQuant de 4 bits en Qdrant para reducir el almacenamiento de codigos a un octavo.
- Integracion con pipelines de text-embeddings-inference: el modelo declara compatibilidad con TEI y endpoints compatibles, lo que facilita servir embeddings en produccion.

## Benchmarks y rendimiento

| Model | Parameters | BEIR (15 datasets) | MTEB English v2 (41 tasks) | RTEB English (14 public tasks) | LEMB long documents (6 tasks) | CoIR code (10 tasks) |
|---|---:|---:|---:|---:|---:|---:|
| Polaris | 149M | 56.0 | 66.4 | 59.8 | 59.9 | 71.7 |
| gte-modernbert-base | 149M | 55.2 | n/a | n/a | n/a | 71.1 |
| gte-base-en-v1.5 | 137M | 54.1 | n/a | 49.0 | n/a | n/a |
| bge-base-en-v1.5 | 110M | 53.3 | 65.1 | 48.7 | 33.9 | n/a |
| granite-embedding-english-r2 | 149M | 53.1 | 62.8 | 53.1 | 65.6 | 54.7 |
| nomic-embed-text-v1.5 | 137M | 51.8 | 62.2 | n/a | 30.6 | n/a |
| embeddinggemma-300m | 308M | 54.3 | 69.7 | 64.6 | 55.3 | 67.3 |

Desglose de MTEB English v2 por tipo de tarea (41 tareas):

| Task type (tasks) | Polaris | bge-base-en-v1.5 | granite-embedding-english-r2 | nomic-embed-text-v1.5 | embeddinggemma-300m |
|---|---:|---:|---:|---:|---:|
| Retrieval (10) | 58.6 | 54.8 | 56.4 | 48.0 | 55.7 |
| Classification (8) | 80.8 | 77.7 | 70.7 | 75.7 | 87.5 |
| Clustering (8) | 46.9 | 47.4 | 47.2 | 47.5 | 56.6 |
| STS (9) | 81.1 | 82.1 | 78.1 | 78.7 | 83.6 |
| Pair classification (3) | 86.2 | 86.6 | 79.3 | 85.2 | 87.3 |
| Reranking (2) | 47.7 | 46.7 | 49.1 | 46.0 | 47.4 |
| Summarization (1) | 32.2 | 30.2 | 29.3 | 28.6 | 37.6 |
| Mean over tasks | 66.4 | 65.1 | 62.8 | 62.2 | 69.7 |

Datos parciales adicionales de la model card: MTEB English v1 (56 tareas) con 64,5 para Polaris; la tabla de MTEB Code v1 (12 tareas) queda truncada en el material disponible.

Comportamiento de la cuantizacion: la variante INT8 ocupa 248 MB frente a 597 MB en FP32 y conserva el 98,9 % de la puntuacion de recuperacion FP32; TurboQuant de 4 bits en Qdrant usa un octavo del espacio para los codigos de vector y mantiene el 100 % del nDCG@10 medido a 768 dimensiones.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo FP32 ocupa 597 MB de pesos; la variante INT8, 248 MB. No se publican estimaciones de VRAM para activaciones ni batches concretos.
- GPU recomendadas: no se especifican modelos concretos; la model card menciona ejecucion en GPU con el runtime de FastEmbed y despliegue mediante text-embeddings-inference.
- Cabe en GPU de consumo: si, es un modelo de 149 M de parametros y 597 MB en FP32; la variante INT8 de 248 MB esta pensada para portatiles y instancias CPU pequenas.
- Opciones de despliegue: FastEmbed (con `onnxruntime-gpu` para GPU o `CoreMLExecutionProvider` en Mac; en Mac el modelo compila en CoreML al primer uso y ocupa unos 3,3 GB en la cache de FastEmbed), sentence-transformers >= 6.0.0 con el modelo FP32, text-embeddings-inference y Qdrant con TurboQuant de 4 bits.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BEIR | MTEB English v2 | CoIR | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---:|---|---|
| Polaris | 149M | 8.192 tokens | 56.0 | 66.4 | 71.7 | Apache-2.0 (vista previa de investigacion) | Hugging Face, FastEmbed (revision posterior a 0.10.0), Qdrant |
| gte-modernbert-base | 149M | no disponible en la informacion | 55.2 | n/a | 71.1 | no disponible | Hugging Face |
| bge-base-en-v1.5 | 110M | no disponible en la informacion | 53.3 | 65.1 | n/a | no disponible | Hugging Face |
| granite-embedding-english-r2 | 149M | no disponible en la informacion | 53.1 | 62.8 | 54.7 | no disponible | Hugging Face |
| embeddinggemma-300m | 308M | no disponible en la informacion | 54.3 | 69.7 | 67.3 | no disponible | Hugging Face |

Polaris lidera BEIR y CoIR frente a los modelos de ~150 M comparados, mientras que embeddinggemma-300m obtiene mejores medias en MTEB English v2 y RTEB con aproximadamente el doble de parametros. granite-embedding-english-r2 destaca en documentos largos (LEMB, 65,6 frente a 59,9 de Polaris).

## Limitaciones y advertencias

- Es una vista previa de investigacion: la model card advierte explicitamente de que los pesos, las puntuaciones y la configuracion recomendada pueden cambiar sin aviso.
- Solo soporta ingles; el rendimiento en otros idiomas no esta evaluado.
- Sesgos: no se publican analisis de sesgos ni evaluaciones de robustez.
- Riesgo de alucinacion: irrelevante en sentido generativo, pero la recuperacion puede fallar en consultas fuera de dominio; los resultados dependen de la calidad del indice y del chunking.
- Contexto de 8.192 tokens: aunque soporta documentos largos, el desglose LEMB (59,9) es inferior al de granite-embedding-english-r2 (65,6) en 6 tareas de documentos largos.
- Licencia Apache-2.0: permite uso comercial, pero al ser una vista previa de investigacion conviene fijar versiones concretas de pesos en produccion.
- La integracion en FastEmbed requiere instalar una revision posterior a la version 0.10.0 desde el repositorio de GitHub; los usuarios de paquetes estables deben comprobar la compatibilidad.
- Algunas cifras (MTEB English v1 y MTEB Code v1) aparecen truncadas en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Qdrant/polaris-embed-base-en-v1
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- Repositorio de resultados MTEB: https://github.com/embeddings-benchmark/results
- Pull request de soporte en FastEmbed: https://github.com/qdrant/fastembed/pull/1025
- Revision de FastEmbed con soporte para Polaris: https://github.com/qdrant/fastembed/archive/48532a8aaa68ce21b9a5cbb4e20451d50bb5d277.zip
- Qdrant: https://qdrant.tech/
- Repositorio de Qdrant: https://github.com/qdrant/qdrant
- Documentacion de Qdrant: https://qdrant.tech/documentation/
- Qdrant Cloud: https://cloud.qdrant.io/
