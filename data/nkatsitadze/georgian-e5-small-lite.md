# nkatsitadze/georgian-e5-small-lite

## Resumen

georgian-e5-small-lite es un modelo de embeddings de texto (feature-extraction y sentence-similarity) desarrollado por nkatsitadze, orientado a busqueda semantica y recuperacion de informacion en georgiano (ქართული). Deriva de intfloat/multilingual-e5-small (118M parametros) mediante destilacion de embeddings y un recorte de vocabulario que reduce el modelo a 57.666.048 parametros, manteniendo exactamente los mismos resultados de benchmark que la version completa georgian-e5-small.

El modelo transforma un texto en un vector de 384 dimensiones, de modo que textos con significado similar producen vectores proximos. Es la base de busqueda semantica, RAG para chatbots, emparejamiento de FAQ y deteccion de duplicados. En las tareas de recuperacion en georgiano de MTEB alcanza 77,9 nDCG@10, frente a 61,5 del modelo original y por delante de multilingual-e5-large (560M parametros, 5 veces mayor).

Su relevancia practica reside en la eficiencia: al recortar el vocabulario a georgiano, ingles y ruso, el tamano del repositorio baja de 458 MB a 223 MB sin perdida de rendimiento. Indexa aproximadamente 102 documentos por segundo en CPU de portatil (6 hilos) y unas 6 ms por consulta, lo que permite mantener los documentos en servidor propio. Incluye pesos ONNX (fp32 y cuantizados en 8 bits) para ejecucion en navegador o Node.js con Transformers.js.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), derivado de intfloat/multilingual-e5-small |
| Parametros totales | 57.666.048 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entradas mayores se truncan) |
| Tipos de cuantizacion | ONNX fp32 y ONNX 8 bits (q8); safetensors en el repo |
| Idiomas soportados | ka (georgiano), en (ingles), ru (ruso) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX (model.onnx y model_quantized.onnx) |
| Dimension del embedding | 384 |
| Tamano del repositorio | 0,5 GB |
| Modelo base | intfloat/multilingual-e5-small |
| Libreria | sentence-transformers, Transformers.js |

## Arquitectura y entrenamiento

El modelo es un transformer encoder de tipo BERT con 57,6M de parametros y salida de embeddings de 384 dimensiones, obtenido a partir de intfloat/multilingual-e5-small. La version lite recorta el vocabulario del tokenizador a georgiano, ingles y ruso, lo que reduce el tamano de los ficheros a la mitad (458 MB a 223 MB) sin alterar las puntuaciones de benchmark.

El entrenamiento se realizo mediante destilacion de embeddings en dos etapas. La primera etapa (6 epocas) se ejecuto sobre 441.624 textos procedentes de Wikipedia en georgiano, texto web georgiano de FineWeb-2, WebFAQ en georgiano y algo de Wikipedia en ingles, y el estudiante aprende a reproducir los embeddings de BAAI/bge-m3, comprimidos de 1024 a 384 dimensiones. El modelo espera los prefijos de e5 ("query: " en consultas y "passage: " en documentos), que sentence-transformers aplica con prompt_name="query" y prompt_name="document".

## Capacidades

- Generacion de embeddings de texto para similitud semantica y recuperacion (pipeline sentence-similarity).
- Busqueda semantica y recuperacion de pasajes para pipelines RAG.
- Emparejamiento de preguntas frecuentes (FAQ matching).
- Deteccion de duplicados y agrupamiento de textos por similitud.
- Recuperacion multilingue entre georgiano, ingles y ruso (evaluado en Belebele en->ka, ka->en y ka->ka).
- Ejecucion en navegador y Node.js mediante Transformers.js con pesos ONNX.
- Soporte de text-embeddings-inference y endpoints compatibles segun los tags del Hub.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica en corpus georgianos: indexar articulos de Wikipedia o documentacion interna en georgiano y recuperar los pasajes mas relevantes para una consulta; el modelo procesa unos 102 documentos por segundo en CPU de portatil, por lo que la indexacion es viable sin GPU.
- RAG para chatbots en georgiano: generar los embeddings de los fragmentos documentales con el prefijo "passage: " y los de las preguntas del usuario con "query: ", de modo que un LLM reciba el contexto correcto en cada turno.
- Emparejamiento de FAQ en atencion al cliente: comparar la pregunta entrante con una base de preguntas frecuentes mediante similitud coseno; el benchmark GeorgianFAQ (56,6 nDCG@10) indica el rendimiento esperado en esta tarea.
- Deteccion de duplicados y deduplicacion de datasets: agrupar documentos con vectores proximos para limpiar corpus de entrenamiento o catalogos de contenido.
- Busqueda en navegador sin servidor: con Transformers.js y los pesos ONNX (fp32 o q8 de 58 MB), ejecutar busqueda semantica sobre 30.000 articulos de Wikipedia georgiana en el dispositivo del usuario, como en la demo del autor.
- Recuperacion bilingue georgiano-ingles: responder consultas en ingles con pasajes en georgiano (78,7 nDCG@10 en Belebele en->ka) para sistemas de documentacion con contenido mixto.
- Clasificacion y agrupamiento de textos por similitud: usar los embeddings como caracteristica de entrada en tareas de clustering o clasificacion de documentos en georgiano.

## Benchmarks y rendimiento

nDCG@10 (0-100, mayor es mejor) en los subconjuntos georgianos de las tareas de recuperacion de MTEB, evaluados por el autor con mteb 2.x y el mejor ajuste de prefijos para cada modelo:

| Modelo | Parametros | Media | Belebele en->ka | Belebele ka->en | Belebele ka->ka | GeorgianFAQ | WebFAQ ka |
|---|---|---|---|---|---|---|---|
| Snowflake/snowflake-arctic-embed-l-v2.0 | 568M | 85,5 | 85,9 | 89,2 | 91,0 | 69,5 | 91,8 |
| BAAI/bge-m3 (teacher) | 568M | 85,1 | 87,6 | 89,0 | 91,1 | 67,2 | 90,7 |
| georgian-e5-small | 118M | 77,9 | 78,7 | 82,5 | 87,9 | 56,7 | 84,0 |
| georgian-e5-small-lite (este modelo) | 58M | 77,9 | 78,7 | 82,5 | 87,9 | 56,6 | 84,0 |
| l4sha/georgian-text-embeddings | 118M | 74,4 | 72,0 | 79,4 | 82,6 | 56,6 | 81,5 |
| intfloat/multilingual-e5-large | 560M | 73,4 | 77,5 | 87,5 | 81,8 | 45,1 | 74,9 |
| altaidevorg/bge-m3-distill-8l | no disponible | 70,3 | 64,9 | 76,1 | 76,6 | 53,6 | 80,3 |
| Vibels/georgian-e5-finetuned | no disponible | 69,8 | 67,3 | 78,6 | 79,1 | 47,5 | 76,2 |
| microsoft/harrier-oss-v1-270m | 270M | 68,9 | 64,5 | 81,2 | 73,5 | 49,1 | 76,4 |
| Qwen/Qwen3-Embedding-0.6B | 596M | 66,5 | 56,1 | 76,1 | 73,1 | 49,2 | 77,9 |
| intfloat/multilingual-e5-base | 278M | 64,1 | 61,3 | 78,9 | 75,6 | 38,7 | 66,2 |
| intfloat/multilingual-e5-small (punto de partida) | 118M | 61,5 | 57,2 | 72,8 | 67,0 | 41,4 | 69,1 |

Notas del autor: l4sha/georgian-text-embeddings se entreno sobre una traduccion al georgiano de MS MARCO, cuya licencia no permite uso comercial. intfloat/multilingual-e5-small obtiene su mejor resultado en georgiano sin prefijos; con los prefijos oficiales puntua 57,3.

En velocidad (CPU de portatil, 6 hilos, documentos de Georgian FAQ), este modelo y multilingual-e5-small indexan aproximadamente 102 documentos por segundo, frente a unos 11 documentos por segundo de bge-m3, Snowflake-L y e5-large (9 veces mas lentos).

Rendimiento de la version cuantizada ONNX q8: 76,8 nDCG@10 con consultas y documentos en 8 bits, y 77,4 con consultas en 8 bits frente a vectores de documentos en precision completa.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 1 GB en fp32 (57,6M parametros); unos 58 MB con ONNX q8. No requiere GPU.
- GPU recomendadas: no es necesario GPU; en caso de usarse, cualquier GPU consumer (por ejemplo RTX 4090) o de datacenter (A100, H100) resulta sobrada para este tamano.
- Cabe en cualquier GPU consumer y en CPU; el autor reporta unos 6 ms por consulta y unos 102 documentos por segundo en CPU de portatil con 6 hilos.
- Opciones de despliegue: sentence-transformers, Transformers.js (ONNX fp32 o q8), text-embeddings-inference y endpoints compatibles segun los tags del Hub; tambien ONNX Runtime en Node.js o navegador.
- Latencia y throughput: aproximadamente 102 documentos por segundo en indexacion y 6 ms por consulta en CPU de portatil (6 hilos, documentos de Georgian FAQ).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Media MTEB georgiano (nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| georgian-e5-small-lite | 58M | 512 tokens | 77,9 | MIT | Hugging Face, ONNX, Transformers.js |
| georgian-e5-small | 118M | 512 tokens | 77,9 | no disponible en la informacion | Hugging Face |
| intfloat/multilingual-e5-small | 118M | 512 tokens | 61,5 | MIT (modelo base) | Hugging Face |
| intfloat/multilingual-e5-large | 560M | 512 tokens | 73,4 | MIT (modelo base) | Hugging Face |
| BAAI/bge-m3 | 568M | no disponible | 85,1 | no disponible en la informacion | Hugging Face |
| l4sha/georgian-text-embeddings | 118M | no disponible | 74,4 | no permite uso comercial (dataset MS MARCO) | Hugging Face |

La comparativa muestra que georgian-e5-small-lite iguala a georgian-e5-small con la mitad de parametros, supera a multilingual-e5-large con una decima parte del tamano y se queda 7,2 puntos por debajo de bge-m3, su modelo profesor, que es 10 veces mayor y 9 veces mas lento en indexacion.

## Limitaciones y advertencias

- No es un modelo generativo: solo produce embeddings; no responde preguntas ni genera texto.
- Longitud de contexto de 512 tokens: los documentos largos deben dividirse en pasajes antes de la indexacion.
- Requiere los prefijos "query: " y "passage: " para funcionar segun lo entrenado; omitirlos degrada la recuperacion.
- Cobertura linguistica limitada a georgiano, ingles y ruso tras el recorte de vocabulario; otros idiomas no estan soportados.
- La cuantizacion q8 pierde aproximadamente un punto de nDCG@10 (76,8 frente a 77,9) si consultas y documentos se codifican en 8 bits.
- Riesgo de alucinacion no aplica directamente por ser un modelo de embeddings, pero la recuperacion puede devolver pasajes poco relevantes en dominios alejados de los datos de entrenamiento (Wikipedia, web, FAQ).
- Los datos de benchmark proceden de evaluaciones del propio autor con mteb 2.x; no se han verificado de forma independiente en la informacion disponible.
- La licencia MIT del modelo no cubre necesariamente los derechos sobre los datos de entrenamiento subyacentes; conviene revisar las condiciones de los datasets citados para uso comercial.
- El modelo tiene 300 descargas y 0 likes en el momento de la consulta, por lo que la validacion de la comunidad es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkatsitadze/georgian-e5-small-lite
- Version completa: https://huggingface.co/nkatsitadze/georgian-e5-small
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Modelo profesor: https://huggingface.co/BAAI/bge-m3
- Demo de busqueda semantica en georgiano: https://huggingface.co/spaces/nkatsitadze/georgian-e5-small-demo
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
- Datasets citados: wikimedia/wikipedia, HuggingFaceFW/fineweb-2, PaDaS-Lab/webfaq, tbilisi-ai-lab/wiki-ka-QA (en Hugging Face)
