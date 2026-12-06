# nkatsitadze/georgian-e5-small

## Resumen

georgian-e5-small es un modelo de embeddings de frases (sentence transformer) especializado en georgiano, desarrollado por nkatsitadze. Parte de intfloat/multilingual-e5-small y se entrena mediante destilación de conocimiento para imitar a modelos mucho mayores (BAAI/bge-m3 como profesor) en tareas de recuperación semántica en georgiano. Convierte texto en vectores de 384 dimensiones, lo que lo hace util para busqueda semantica, RAG, coincidencia de FAQ y deteccion de duplicados.

El modelo resuelve el problema de que los embeddings multilingues genericos rinden de forma mediocre en georgiano, un idioma de bajos recursos. Segun la model card, alcanza 77.9 nDCG@10 en las tareas de retrieval de MTEB para georgiano, frente a 61.5 del modelo de partida, y supera a multilingual-e5-large (560M parametros, 5 veces mayor) en esa misma metrica. Su tamano reducido (117.6M parametros) permite inferencia en CPU a aproximadamente 100 documentos por segundo.

Es relevante porque ofrece una alternativa ligera y de licencia MIT para pipelines de recuperacion en georgiano, con pesos ONNX para ejecucion en navegador mediante Transformers.js y compatibilidad con text-embeddings-inference y endpoints. Existe tambien una version lite con vocabulario reducido (58M parametros).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (sentence-transformers, encoder) |
| Parametros totales | 117.653.760 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entradas mayores se truncan) |
| Tipos de cuantizacion | FP32, INT8 (ONNX quantized); pesos safetensors completos |
| Idiomas soportados | georgiano (ka), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (fp32 y q8) |
| Dimension del embedding | 384 |
| Prefijos requeridos | "query: " para consultas, "passage: " para documentos |
| Modelo base | intfloat/multilingual-e5-small |

## Arquitectura y entrenamiento

El modelo es un encoder transformer tipo BERT derivado de multilingual-e5-small, con 117.6M parametros y salida de embeddings de 384 dimensiones. El entrenamiento consta de dos etapas de destilacion. Primero, destilacion de embeddings durante 6 epocas sobre 441.624 textos (Wikipedia georgiana, texto web georgiano de FineWeb-2, WebFAQ georgiano y algo de Wikipedia inglesa), donde el estudiante aprende a reproducir los embeddings de BAAI/bge-m3 comprimidos de 1024 a 384 dimensiones mediante PCA. Segundo, destilacion de ranking durante 1 epoca sobre aproximadamente 175.000 pares pregunta-respuesta georgianos, principalmente del dataset tbilisi-ai-lab/wiki-ka-QA.

La innovacion principal es conseguir que un modelo de 118M parametros iguale o supere en georgiano a modelos 5 veces mayores mediante destilacion desde un profesor de 568M. La compresion PCA de 1024 a 384 dimensiones permite mantener la calidad del profesor en un espacio latente mas pequeno.

## Capacidades

- Generacion de embeddings de texto de 384 dimensiones para similitud semantica.
- Busqueda semantica y recuperacion de documentos (retrieval) en georgiano e ingles.
- Soporte de RAG (recuperacion para chatbots con LLM).
- Coincidencia de FAQ y deteccion de duplicados.
- Capacidades multilingues limitadas a georgiano e ingles (la model card menciona tambien buenos resultados en ruso para la version lite).
- Ejecucion en navegador o Node.js mediante Transformers.js con pesos ONNX.
- No soporta tool calling, agentes ni generacion de texto: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica en georgiano: indexar articulos de Wikipedia georgiana o documentacion y recuperar pasajes relevantes ante consultas en lenguaje natural, aprovechando los 512 tokens de contexto por pasaje.
- RAG para chatbots en georgiano: usar el modelo como recuperador en un pipeline que alimente a un LLM generativo, con los prefijos "query: " y "passage: " para maximizar la precision.
- Coincidencia de FAQ en atencion al cliente: comparar la pregunta del usuario con una base de preguntas frecuentes georgianas y devolver la respuesta mas cercana semanticamente.
- Deteccion de duplicados y near-duplicates: comparar embeddings de articulos o tickets para agrupar contenido redundante en corpus georgianos.
- Busqueda en el navegador sin servidor: desplegar la version ONNX q8 (118 MB) con Transformers.js para busqueda semantica local sobre corpus pequenos, como demuestra la demo con 30.000 articulos de Wikipedia.
- Filtrado y deduplicacion de datasets de entrenamiento: procesar grandes volumenes de texto georgiano a ~100 documentos por segundo en CPU para eliminar contenido repetido antes del entrenamiento de otros modelos.
- Recuperacion bilingue georgiano-ingles: usar las capacidades cross-linguales (Belebele en→ka y ka→en) para buscar pasajes en un idioma con consultas en el otro.

## Benchmarks y rendimiento

nDCG@10 (0-100, mayor es mejor) en los subconjuntos georgianos de las tareas de retrieval de MTEB, segun la model card:

| Modelo | Parametros | Media | Belebele en→ka | Belebele ka→en | Belebele ka→ka | GeorgianFAQ | WebFAQ ka |
|---|---|---|---|---|---|---|---|
| Snowflake/snowflake-arctic-embed-l-v2.0 | 568M | 85.5 | 85.9 | 89.2 | 91.0 | 69.5 | 91.8 |
| BAAI/bge-m3 (profesor) | 568M | 85.1 | 87.6 | 89.0 | 91.1 | 67.2 | 90.7 |
| georgian-e5-small (este modelo) | 118M | 77.9 | 78.7 | 82.5 | 87.9 | 56.7 | 84.0 |
| georgian-e5-small-lite | 58M | 77.9 | 78.7 | 82.5 | 87.9 | 56.6 | 84.0 |
| l4sha/georgian-text-embeddings | 118M | 74.4 | 72.0 | 79.4 | 82.6 | 56.6 | 81.5 |
| intfloat/multilingual-e5-large | 560M | 73.4 | 77.5 | 87.5 | 81.8 | 45.1 | 74.9 |
| altaidevorg/bge-m3-distill-8l | no disponible | 70.3 | 64.9 | 76.1 | 76.6 | 53.6 | 80.3 |
| Vibels/georgian-e5-finetuned | no disponible | 69.8 | 67.3 | 78.6 | 79.1 | 47.5 | 76.2 |
| microsoft/harrier-oss-v1-270m | 270M | 68.9 | 64.5 | 81.2 | 73.5 | 49.1 | 76.4 |
| Qwen/Qwen3-Embedding-0.6B | 596M | 66.5 | 56.1 | 76.1 | 73.1 | 49.2 | 77.9 |
| intfloat/multilingual-e5-base | 278M | 64.1 | 61.3 | 78.9 | 75.6 | 38.7 | 66.2 |
| intfloat/multilingual-e5-small (punto de partida) | 118M | 61.5 | 57.2 | 72.8 | 67.0 | 41.4 | 69.1 |

En velocidad, en CPU de portatil (6 hilos, documentos de Georgian FAQ), este modelo y multilingual-e5-small indexan ~102 documentos/s, frente a ~11 documentos/s de bge-m3, Snowflake-L y e5-large (9 veces mas lentos). En cuantizacion q8 se obtiene 76.8 nDCG@10 (ambos lados en 8 bits) o 77.4 (consultas en 8 bits contra documentos en precision completa).

## Requisitos de hardware

- VRAM estimada: inferior a 1 GB en FP32 (117.6M parametros); ~118 MB en ONNX q8. Cabe en cualquier GPU consumer.
- GPU recomendadas: no requiere GPU; funciona en CPU. En GPU, cualquier modelo desde una GTX 1650 en adelante es suficiente.
- Cabe en consumer GPU: si, en todas; tambien en CPU y en navegador.
- Opciones de despliegue: sentence-transformers, Transformers.js (ONNX fp32 o q8), text-embeddings-inference, endpoints compatibles, ONNX Runtime.
- Latencia y throughput: ~6 ms por consulta y ~102 documentos/s en CPU de portatil con 6 hilos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 georgiano (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| georgian-e5-small | 118M | 512 tokens | 77.9 | MIT | Hugging Face, ONNX |
| intfloat/multilingual-e5-large | 560M | 512 tokens | 73.4 | MIT | Hugging Face |
| l4sha/georgian-text-embeddings | 118M | no disponible | 74.4 | no disponible (entrenado con MS MARCO traducido, sin uso comercial) | Hugging Face |
| BAAI/bge-m3 | 568M | 8192 tokens (segun modelo base) | 85.1 | MIT | Hugging Face |

El modelo destaca por ofrecer la mejor relacion calidad/tamano entre los modelos pequenos para georgiano, superando a multilingual-e5-large pese a ser 5 veces menor, aunque queda por debajo de los modelos grandes (bge-m3 y Snowflake-L) en calidad absoluta.

## Limitaciones y advertencias

- Sesgos: al entrenarse con Wikipedia, texto web y FAQ georgianos, puede heredar sesgos de esas fuentes; no se documentan evaluaciones de sesgo.
- Riesgo de alucinacion: no aplica directamente (no genera texto), pero la recuperacion puede devolver pasajes irrelevantes si la consulta esta fuera de dominio.
- Limitacion de contexto: entradas mayores de 512 tokens se truncan; es necesario dividir documentos largos en pasajes.
- Limitacion de idioma: optimizado para georgiano e ingles; el rendimiento en otros idiomas no esta evaluado en la model card (la version lite menciona ruso).
- Requiere los prefijos "query: " y "passage: " para un rendimiento optimo; omitirlos degrada la calidad.
- Licencia MIT: permite uso comercial, pero el dataset l4sha/georgian-text-embeddings usado como comparacion no es comercial, lo que no afecta a este modelo.
- Modelo de nicho con pocas descargas (72) y sin likes, por lo que la validacion por la comunidad es limitada.
- La cuantizacion q8 reduce aproximadamente un punto el nDCG@10.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkatsitadze/georgian-e5-small
- Version lite: https://huggingface.co/nkatsitadze/georgian-e5-small-lite
- Demo de busqueda semantica: https://huggingface.co/spaces/nkatsitadze/georgian-e5-small-demo
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Profesor (bge-m3): https://huggingface.co/BAAI/bge-m3
- Dataset wiki-ka-QA: https://huggingface.co/datasets/tbilisi-ai-lab/wiki-ka-QA
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
