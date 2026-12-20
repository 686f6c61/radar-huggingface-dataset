# nkatsitadze/georgian-e5-small

## Resumen

georgian-e5-small es un modelo de embeddings de texto (sentence-transformers) desarrollado por nkatsitadze, especializado en recuperacion y busqueda semantica en georgiano. Se construye a partir de intfloat/multilingual-e5-small (118M parametros, arquitectura BERT) mediante destilacion de conocimiento desde modelos "profesor" mucho mas grandes, y produce vectores de 384 dimensiones que permiten comparar la similitud semantica entre textos.

El modelo resuelve un problema concreto: la mayoria de los modelos de embeddings multilingues genericos rinden de forma mediocre en georgiano, un idioma de bajos recursos. Esta variante sube de 61,5 a 77,9 nDCG@10 en las tareas de retrieval en georgiano de MTEB, superando a modelos 5 veces mas grandes como multilingual-e5-large o bge-m3 en eficiencia por parametro, y funciona en CPU a ~100 documentos por segundo.

Es relevante ahora porque permite montar busqueda semantica y RAG sobre corpus en georgiano en hardware modesto (incluso en navegador via ONNX/Transformers.js), con licencia MIT y pesos en safetensors y ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (transformer encoder), derivado de intfloat/multilingual-e5-small |
| Parametros totales | 117.653.760 (~118M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (entradas mayores se truncan) |
| Tipos de cuantizacion | FP32, ONNX FP32, ONNX 8-bit (q8) |
| Idiomas soportados | Georgiano (ka), ingles (en), ruso (ru) |
| Licencia | MIT |
| Formato de pesos | safetensors, ONNX |
| Dimension del embedding | 384 |
| Pipeline | sentence-similarity / feature-extraction |

## Arquitectura y entrenamiento

El modelo es un encoder BERT de 118M de parametros que parte de intfloat/multilingual-e5-small y se entrena en dos fases de destilacion. Primero, destilacion de embeddings durante 6 epocas sobre 441.624 textos (Wikipedia en georgiano, texto web georgiano de FineWeb-2, WebFAQ en georgiano y algo de Wikipedia en ingles), donde el estudiante aprende a reproducir los embeddings de BAAI/bge-m3 comprimidos de 1024 a 384 dimensiones mediante PCA. Segundo, destilacion de ranking durante 1 epoca sobre aproximadamente 175.000 pares pregunta-pasaje en georgiano, principalmente de tbilisi-ai-lab/wiki-ka-QA.

El modelo espera los prefijos de e5: `"query: "` antes de las consultas y `"passage: "` antes de los documentos. La libreria sentence-transformers los anade automaticamente con `prompt_name="query"` o `"document"`. Incluye pesos ONNX en precision completa y cuantizados a 8 bits para ejecucion en navegador o Node.js con Transformers.js; la version q8 ocupa 118 MB (4 veces menos) y pierde aproximadamente un punto de nDCG@10.

## Capacidades

- Generacion de embeddings de 384 dimensiones para similitud semantica y recuperacion.
- Busqueda semantica y RAG (recuperacion de pasajes para chatbots con LLM).
- Matching de preguntas frecuentes (FAQ) y deteccion de duplicados.
- Recuperacion cross-lingual entre ingles y georgiano (tareas Belebele en→ka y ka→en).
- Ejecucion en CPU con buen throughput (~100 documentos/s, ~6 ms por consulta en portatil).
- Ejecucion en navegador y Node.js mediante ONNX y Transformers.js.
- Compatibilidad con text-embeddings-inference y endpoints.
- No es un modelo generativo: no soporta tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica en corpus georgianos: indexar articulos de Wikipedia o documentacion interna y recuperar pasajes relevantes para consultas en georgiano, aprovechando el salto de 61,5 a 77,9 nDCG@10 frente al modelo base.
- RAG para chatbots en georgiano: recuperar los pasajes mas relevantes de una base documental antes de pasarlos a un LLM generador, con latencia de ~6 ms por consulta en CPU.
- Atencion al cliente automatizada: emparejar preguntas de usuarios con respuestas de una FAQ en georgiano; el modelo esta entrenado parcialmente con datos de WebFAQ y GeorgianFAQ.
- Deteccion de duplicados y deduplicacion de documentos: comparar vectores de 384 dimensiones para identificar textos casi identicos en grandes colecciones.
- Busqueda cross-lingual ingles-georgiano: permitir consultas en ingles sobre documentos en georgiano (o viceversa) gracias a los resultados en Belebele en→ka (78,7) y ka→en (82,5).
- Despliegue en navegador: busqueda semantica cliente-side con Transformers.js y el modelo q8 (118 MB), como en la demo que indexa 30.000 articulos de Wikipedia georgiana.
- Clasificacion y clustering de textos: usar los embeddings como caracteristicas para agrupar o etiquetar documentos en georgiano sin GPU.

## Benchmarks y rendimiento

nDCG@10 (0-100) en los subconjuntos georgianos de tareas de retrieval de MTEB:

| Modelo | Parametros | Media | Belebele en→ka | Belebele ka→en | Belebele ka→ka | GeorgianFAQ | WebFAQ ka |
|---|---|---|---|---|---|---|---|
| Snowflake/snowflake-arctic-embed-l-v2.0 | 568M | 85,5 | 85,9 | 89,2 | 91,0 | 69,5 | 91,8 |
| BAAI/bge-m3 (profesor) | 568M | 85,1 | 87,6 | 89,0 | 91,1 | 67,2 | 90,7 |
| georgian-e5-small (este modelo) | 118M | 77,9 | 78,7 | 82,5 | 87,9 | 56,7 | 84,0 |
| georgian-e5-small-lite | 58M | 77,9 | 78,7 | 82,5 | 87,9 | 56,6 | 84,0 |
| l4sha/georgian-text-embeddings | 118M | 74,4 | 72,0 | 79,4 | 82,6 | 56,6 | 81,5 |
| intfloat/multilingual-e5-large | 560M | 73,4 | 77,5 | 87,5 | 81,8 | 45,1 | 74,9 |
| altaidevorg/bge-m3-distill-8l | no disponible | 70,3 | 64,9 | 76,1 | 76,6 | 53,6 | 80,3 |
| Vibels/georgian-e5-finetuned | no disponible | 69,8 | 67,3 | 78,6 | 79,1 | 47,5 | 76,2 |
| microsoft/harrier-oss-v1-270m | 270M | 68,9 | 64,5 | 81,2 | 73,5 | 49,1 | 76,4 |
| Qwen/Qwen3-Embedding-0.6B | 596M | 66,5 | 56,1 | 76,1 | 73,1 | 49,2 | 77,9 |
| intfloat/multilingual-e5-base | 278M | 64,1 | 61,3 | 78,9 | 75,6 | 38,7 | 66,2 |
| intfloat/multilingual-e5-small (punto de partida) | 118M | 61,5 | 57,2 | 72,8 | 67,0 | 41,4 | 69,1 |

Velocidad en CPU de portatil (6 hilos, documentos Georgian FAQ): este modelo y multilingual-e5-small indexan ~102 documentos/s; bge-m3, Snowflake-L y e5-large ~11 documentos/s (9 veces mas lentos). Con cuantizacion q8 en ambos lados se obtiene 76,8 nDCG@10; con consultas q8 y documentos FP32, 77,4.

## Requisitos de hardware

- VRAM para inferencia: el modelo FP32 ocupa ~470 MB; la version ONNX q8 ocupa 118 MB. Cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no requiere GPU; funciona en CPU de portatil. En GPU, cualquier tarjeta con >=1 GB de VRAM es suficiente (RTX 4090, A100, H100 sobran).
- Cabe en GPU consumer: si, en todas (incluso integradas).
- Opciones de despliegue: sentence-transformers, Transformers.js (ONNX), text-embeddings-inference, endpoints de Hugging Face.
- Latencia y throughput: ~6 ms por consulta y ~100 documentos/s en CPU de portatil con 6 hilos; aproximadamente 9 veces mas rapido que modelos de 560M como bge-m3 o e5-large.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 georgiano (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| georgian-e5-small | 118M | 512 | 77,9 | MIT | Hugging Face (safetensors, ONNX) |
| BAAI/bge-m3 | 568M | 8192 | 85,1 | MIT | Hugging Face |
| intfloat/multilingual-e5-large | 560M | 512 | 73,4 | MIT | Hugging Face |
| l4sha/georgian-text-embeddings | 118M | no disponible | 74,4 | no disponible (entrenado con MS MARCO, uso comercial restringido) | Hugging Face |
| intfloat/multilingual-e5-small | 118M | 512 | 61,5 | MIT | Hugging Face |

georgian-e5-small ofrece el mejor equilibrio tamano-rendimiento en georgiano: supera a e5-large y a georgian-text-embeddings con la mitad de parametros, y solo queda por detras de bge-m3 y Snowflake-L, que son 5 veces mas grandes y 9 veces mas lentos en CPU.

## Limitaciones y advertencias

- Entradas de mas de 512 tokens se truncan; hay que dividir documentos largos en pasajes.
- Requiere los prefijos `"query: "` y `"passage: "` para obtener el rendimiento publicado; sin ellos el rendimiento baja.
- Rendimiento inferior a bge-m3 y Snowflake-L en tareas de retrieval en georgiano (77,9 frente a 85,1-85,5), aunque con mucho menor coste computacional.
- El soporte multilingue se centra en georgiano, ingles y ruso; otros idiomas no estan evaluados.
- Riesgo de alucinacion no aplica directamente (no es generativo), pero la recuperacion puede fallar en consultas ambiguas o corpus muy especializados.
- La cuantizacion q8 reduce ~1 punto de nDCG@10; usar FP32 si se necesita maxima precision.
- Licencia MIT permite uso comercial, pero conviene revisar las licencias de los datasets de entrenamiento (Wikipedia, FineWeb-2, WebFAQ, wiki-ka-QA) si se redistribuye el modelo.
- Modelo con pocas descargas (96) y sin likes: ecosistema y validacion externa limitados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nkatsitadze/georgian-e5-small
- Version lite: https://huggingface.co/nkatsitadze/georgian-e5-small-lite
- Demo en navegador: https://huggingface.co/spaces/nkatsitadze/georgian-e5-small-demo
- Modelo base: https://huggingface.co/intfloat/multilingual-e5-small
- Profesor de destilacion: https://huggingface.co/BAAI/bge-m3
- Documentacion de Transformers.js: https://huggingface.co/docs/transformers.js
