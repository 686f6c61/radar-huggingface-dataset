# Qdrant/polaris-embed-base-en-v1

## Resumen

Polaris (Qdrant/polaris-embed-base-en-v1) es un modelo de embeddings de texto en inglés desarrollado por Qdrant, la empresa detrás del motor de búsqueda vectorial homónimo. Deriva de Alibaba-NLP/gte-modernbert-base y se publica como "research preview": los pesos, las puntuaciones y la configuración recomendada pueden cambiar. Codifica consultas y documentos con el mismo modelo de 149 millones de parámetros y produce vectores de 768 dimensiones para búsqueda por similitud coseno.

Su rasgo diferencial es la ventana de contexto de 8.192 tokens sin prefijos de tarea, muy por encima de los 512 tokens habituales en modelos base de su tamaño, lo que permite indexar documentos largos sin trocear. Qdrant publica una variante cuantizada en INT8 de 248 MB (frente a 597 MB en FP32) que conserva el 98,9 % de la puntuación de recuperación en FP32, además de soporte para cuantización de 4 bits TurboQuant dentro de Qdrant, que reduce los códigos vectoriales a una octava parte del espacio manteniendo el 100 % del nDCG@10 medido a 768 dimensiones.

Es relevante ahora porque está diseñado específicamente para pipelines de RAG y búsqueda sobre Qdrant, con integración directa en FastEmbed (a partir de una revisión posterior a la versión 0.10.0), exportación ONNX y compatibilidad con text-embeddings-inference y los endpoints de Hugging Face.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer; base: Alibaba-NLP/gte-modernbert-base) |
| Parámetros totales | 149.014.272 (~149 M) |
| Parámetros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8.192 tokens, sin prefijos de tarea |
| Tipos de cuantización | FP32; INT8 (variante `-Q`, 248 MB); 4 bits TurboQuant en Qdrant |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX; repositorio de 2,0 GB |
| Dimensión del embedding | 768 (similitud coseno) |
| Librería / pipeline | sentence-transformers; pipeline `sentence-similarity` |
| Modelo base | Alibaba-NLP/gte-modernbert-base |

## Arquitectura y entrenamiento

El modelo es un encoder tipo ModernBERT, la arquitectura de BERT modernizada que sustituye la posición absoluta por RoPE, emplea atención con ventana deslizante combinada con atención global y usa capas de normalización y activaciones más eficientes. De ahí procede la ventana de 8.192 tokens, inusual en encoders de 149 M de parámetros. El modelo es de uso simétrico: consultas y documentos pasan por el mismo encoder y no requieren prefijos de tarea como `query:` o `passage:`.

Qdrant no detalla en la información disponible el volumen de tokens de entrenamiento, la composición del dataset ni si hubo etapas de ajuste con datos sintéticos o destilación. Los benchmarks sí indican que el entrenamiento se orientó a recuperación en dominios especializados: además de BEIR y MTEB English v2, el modelo se evalúa sobre RTEB English (tareas de búsqueda legal, financiera, de código y sanitaria) y sobre LEMB (documentos largos). El modelo base original, gte-modernbert-base, fue publicado por Alibaba-NLP y Polaris se presenta como un ajuste posterior sobre él.

## Capacidades

- Generación de embeddings de texto para similitud semántica, recuperación de pasajes y búsqueda densa en inglés.
- Codificación de consultas y documentos con el mismo modelo y sin prefijos de tarea.
- Entrada de hasta 8.192 tokens, lo que permite indexar documentos largos (informes, contratos, artículos) sin fragmentación agresiva.
- Vectores de 768 dimensiones normalizables, aptos para similitud coseno y para indexación HNSW en Qdrant.
- Evaluado en tareas de recuperación en dominios especializados: legal, financiero, código y salud (RTEB English, 14 tareas públicas).
- Compatibilidad con FastEmbed, sentence-transformers, ONNX Runtime, text-embeddings-inference y los endpoints de Hugging Face.
- Variante INT8 (`Qdrant/polaris-embed-base-en-v1-Q`) para inferencia en CPU y equipos portátiles.
- No ofrece generación de texto, tool calling, agentes ni capacidades multimodales: es exclusivamente un modelo de embeddings.

## Casos de uso

- RAG sobre corpus técnicos: el modelo codifica documentos de hasta 8.192 tokens, de modo que manuales, actas o especificaciones enteras entran en un único vector y se evita el error de fragmentar una idea entre chunks. Las consultas se codifican con el mismo encoder y se recuperan los top-k desde Qdrant.
- Búsqueda legal y financiera: Qdrant evalúa el modelo específicamente en tareas RTEB de estos dominios (59,8 de media en 14 tareas), por lo que es adecuado para localizar cláusulas o referencias normativas en corpus de contratos y filings.
- Búsqueda de código en repositorios: las tareas RTEB incluyen recuperación sobre código; el modelo puede indexar documentación y fragmentos de código para un asistente interno de búsqueda en repositorios.
- Atención al cliente con base de conocimiento: con la variante INT8 de 248 MB se puede desplegar en una CPU pequeña y servir búsqueda semántica sobre artículos de ayuda, con la ventaja de que la cuantización conserva el 98,9 % de la puntuación de recuperación en FP32.
- Deduplicación y agrupación de documentos: la puntuación de clustering en MTEB English v2 es de 46,9 y la de clasificación de 80,8; los embeddings sirven para agrupar tickets, noticias o incidencias duplicadas.
- Detección de similitud entre documentos largos: con contexto de 8.192 tokens, se pueden comparar contratos completos o versiones de un mismo documento sin resumir previamente.
- Filtrado previo en pipelines de reranking: como primera etapa de recuperación en un sistema híbrido (BM25 + denso) antes de un cross-encoder, aprovechando su coste bajo frente a modelos generativos.

## Benchmarks y rendimiento

| Modelo | Parámetros | BEIR (15 datasets) | MTEB English v2 (41 tareas) | RTEB English (14 tareas) | LEMB documentos largos (6 tareas) |
|---|---:|---:|---:|---:|---:|
| **Polaris** | 149M | **55,9** | 66,4 | 59,8 | 59,9 |
| gte-modernbert-base | 149M | 55,2 | no disponible | no disponible | no disponible |
| gte-base-en-v1.5 | 137M | 54,1 | no disponible | 49,0 | no disponible |
| bge-base-en-v1.5 | 110M | 53,3 | 65,1 | 48,7 | 33,9 |
| granite-embedding-english-r2 | 149M | 53,1 | 62,8 | 53,1 | **65,6** |
| nomic-embed-text-v1.5 | 137M | 51,8 | 62,2 | no disponible | 30,6 |
| embeddinggemma-300m | 308M | no disponible | **69,7** | **64,6** | 55,3 |

Notas metodológicas de la model card: BEIR es la media de nDCG@10 en 15 datasets, incluido MS MARCO; el resto de columnas son la media de las tareas. Polaris se evaluó con 512 tokens en BEIR y con 8.192 tokens en las otras tres suites. La columna RTEB excluye SWEbenchCodeRetrieval porque la mayoría de los modelos comparados no tienen puntuación publicada. Las cifras del resto de modelos proceden de sus propias cards y del repositorio de resultados de MTEB.

Desglose de MTEB English v2 por tipo de tarea (Polaris):

| Tipo de tarea (nº) | Polaris | bge-base-en-v1.5 | granite-r2 | nomic-v1.5 | embeddinggemma-300m |
|---|---:|---:|---:|---:|---:|
| Retrieval (10) | 58,6 | 54,8 | 56,4 | 48,0 | 55,7 |
| Classification (8) | 80,8 | 77,7 | 70,7 | 75,7 | 87,5 |
| Clustering (8) | 46,9 | 47,4 | 47,2 | 47,5 | 56,6 |
| STS (9) | 81,1 | 82,1 | 78,1 | 78,7 | 83,6 |
| Pair classification (3) | 86,2 | 86,6 | 79,3 | 85,2 | 87,3 |
| Reranking (2) | 47,7 | 46,7 | 49,1 | 46,0 | 47,4 |
| Summarization (1) | 32,2 | 30,2 | 29,3 | 28,6 | 37,6 |
| Media | 66,4 | 65,1 | 62,8 | 62,2 | **69,7** |

Velocidad de inferencia declarada (lotes de 32 documentos de 256 tokens): en un Apple M2 Max, INT8 procesa 14,4 documentos/s frente a 9,4 en FP32; en una NVIDIA L4, FP32 alcanza 189,5 documentos/s frente a 17,4 en INT8.

## Requisitos de hardware

- Huella en disco: 597 MB en FP32 y 248 MB en la variante INT8 (`-Q`); el repositorio completo ocupa 2,0 GB.
- Inferencia en CPU: viable con la variante INT8; en un Apple M2 Max rinde 14,4 documentos/s (lotes de 32, 256 tokens). En Mac con CoreML, la compilación inicial deja unos 3,3 GB en la caché de FastEmbed.
- GPU: en NVIDIA L4, FP32 alcanza 189,5 documentos/s; la variante INT8 en GPU es sensiblemente más lenta (17,4 documentos/s) según la medición del autor, por lo que en GPU conviene usar FP32.
- Cabe en GPU de consumo: 149 M de parámetros en FP32 ocupan menos de 1 GB de VRAM, de modo que modelos como RTX 3060, RTX 4070 o RTX 4090 pueden ejecutarlo con lotes grandes; no se han publicado cifras de VRAM ni de throughput para esas tarjetas.
- Opciones de despliegue: FastEmbed (revisión posterior a 0.10.0, instalable desde el commit indicado en la card), sentence-transformers >= 6.0.0, ONNX Runtime (con `onnxruntime-gpu` para GPU), text-embeddings-inference y endpoints de Hugging Face.
- Proveedores ONNX mencionados: `CoreMLExecutionProvider` en Mac y la GPU runtime de Hugging Face para el modelo sin sufijo `-Q`.

## Comparativa con modelos similares

| Criterio | Polaris (149M) | gte-modernbert-base (149M) | bge-base-en-v1.5 (110M) | embeddinggemma-300m (308M) |
|---|---|---|---|---|
| BEIR (nDCG@10) | 55,9 | 55,2 | 53,3 | no disponible |
| MTEB English v2 | 66,4 | no disponible | 65,1 | 69,7 |
| RTEB English | 59,8 | no disponible | 48,7 | 64,6 |
| LEMB documentos largos | 59,9 | no disponible | 33,9 | 55,3 |
| Contexto | 8.192 tokens | no disponible en la información | no disponible en la información | no disponible en la información |
| Licencia | Apache 2.0 | no disponible | no disponible | no disponible |
| Estado de publicación | Research preview | Modelo base estable | Modelo estable | Modelo estable |

Frente a gte-modernbert-base, Polaris mejora 0,7 puntos en BEIR con el mismo número de parámetros y añade evaluaciones en RTEB y LEMB. Frente a bge-base-en-v1.5 y nomic-embed-text-v1.5, la diferencia es mayor en documentos largos (59,9 frente a 33,9 y 30,6 en LEMB). embeddinggemma-300m supera a Polaris en MTEB English v2 y RTEB, pero emplea el doble de parámetros y no tiene resultados publicados en BEIR ni en LEMB.

## Limitaciones y advertencias

- Es un "research preview" declarado por el autor: los pesos, las puntuaciones y la configuración recomendada pueden cambiar sin aviso, lo que desaconseja fijar la versión en producción sin anclar una revisión concreta.
- Solo admite inglés; el comportamiento en castellano u otros idiomas no está evaluado.
- No es un modelo generativo: no puede responder preguntas ni razonar; únicamente produce embeddings.
- La evaluación de BEIR se hizo a 512 tokens y la de las otras suites a 8.192, de modo que las puntuaciones no son directamente comparables entre sí ni con modelos evaluados con otra longitud.
- En GPU, la variante INT8 medida por el autor rindió mucho peor que FP32 (17,4 frente a 189,5 documentos/s en L4); la cuantización solo es ventajosa en CPU y equipos portátiles.
- Riesgo de alucinación no aplica en sentido generativo, pero sí el riesgo de recuperación errónea: en datasets como Touché-2020 (20,6) o SCIDOCS (21,2) las puntuaciones son bajas, por lo que conviene validar por dominio.
- BEIR es la media de nDCG@10 en 15 datasets; incluye MS MARCO y está sesgada hacia recuperación de pasajes cortos. En dominios especializados conviene repetir la evaluación con datos propios antes de sustituir un modelo existente.
- Restricciones de licencia: Apache 2.0 en la información disponible, permisiva para uso comercial, pero sujeta al aviso de research preview y a los términos de los modelos y datasets de evaluación de terceros citados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Qdrant/polaris-embed-base-en-v1
- Modelo base: https://huggingface.co/Alibaba-NLP/gte-modernbert-base
- Soporte de Polaris en FastEmbed (PR 1025): https://github.com/qdrant/fastembed/pull/1025
- Qdrant, web oficial: https://qdrant.tech/
- Qdrant, repositorio en GitHub: https://github.com/qdrant/qdrant
- Documentación de instalación de Qdrant: https://qdrant.tech/documentation/installation/
- Qdrant Cloud: https://cloud.qdrant.io/
- Repositorio de resultados de MTEB: https://github.com/embeddings-benchmark/results
