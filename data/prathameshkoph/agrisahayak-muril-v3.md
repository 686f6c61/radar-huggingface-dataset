# prathameshkoph/agrisahayak-muril-v3

## Resumen

agrisahayak-muril-v3 es un modelo de embeddings de frases (sentence transformer) afinado por el usuario prathameshkoph a partir de google/muril-base-cased, un transformer BERT multilingue entrenado originalmente para 17 idiomas indios. El modelo se ha especializado en similitud semantica y recuperacion de informacion sobre textos agricolas en hindi, probablemente orientado a un asistente de consultas agronomicas (AgriSahayak).

Con 237.556.224 parametros y una licencia Apache 2.0, el modelo transforma pares de frases en vectores densos comparables por similitud coseno. Su entrenamiento se ha realizado con MultipleNegativesRankingLoss sobre un conjunto de 30.585 ejemplos, lo que lo hace util para busqueda semantica, recuperacion aumentada (RAG) y clasificacion por similitud en el dominio agricola hindi.

Es relevante porque los modelos de embeddings genericos rinden peor en vocabulario tecnico especializado (nombres de plagas, fertilizantes, practicas de cultivo) y en hindi. Este modelo ofrece una alternativa ligera (1 GB de repositorio) y desplegable en CPU para construir sistemas de recuperacion de conocimiento agricola sin depender de APIs externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder tipo BERT (base_model: google/muril-base-cased) |
| Parametros totales | 237.556.224 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (el modelo base MuRIL admite 512 tokens; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi (hi), segun la model card; el modelo base MuRIL cubre 17 idiomas indios |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria sentence-transformers) |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de google/muril-base-cased, un encoder BERT de 12 capas y 237 millones de parametros entrenado por Google Research sobre texto en 17 idiomas indios mas ingles, con un esquema de preentrenamiento que combina masked language modeling y traduccion de pares. Sobre esa base, el autor ha aplicado un ajuste con la libreria sentence-transformers para producir embeddings de frase normalizados.

El entrenamiento usa la funcion de perdida MultipleNegativesRankingLoss, habitual en recuperacion densa: cada par (consulta, pasaje positivo) se contrasta contra los negativos del resto del lote. El conjunto de datos declarado tiene 30.585 ejemplos; la model card no detalla su composicion, procedencia ni si hubo filtrado o aumento de datos. No se menciona RLHF, DPO ni ninguna innovacion arquitectonica adicional; el modelo conserva la arquitectura y el tokenizador originales de MuRIL.

## Capacidades

- Generacion de embeddings de frases para similitud semantica (pipeline sentence-similarity).
- Extraccion de caracteristicas (feature-extraction) para tareas posteriores de clasificacion o clustering.
- Recuperacion de informacion densa en hindi sobre dominio agricola: el model-index reporta resultados de information retrieval.
- Busqueda semantica de preguntas y respuestas tecnicas (plagas, fertilizantes, practicas de cultivo, ganaderia).
- Soporte de similitud coseno como metrica principal, con embeddings adecuados para indices vectoriales.
- Capacidades multilingues limitadas al hindi segun la model card; el modelo base soporta mas idiomas indios, pero el fine-tuning no declara evaluacion en ellos.
- No dispone de tool calling, function calling, razonamiento multi-paso ni modo thinking: es un encoder, no un modelo generativo.
- No soporta vision ni audio.

## Casos de uso

- Busqueda semantica en un chatbot agricola: indexar un corpus de recomendaciones agronomicas en hindi y recuperar los pasajes mas relevantes para la consulta del agricultor mediante similitud coseno, con un Recall@10 declarado del 97,0 % en el conjunto de validacion.
- RAG sobre documentacion tecnica: usar el modelo como retriever en un pipeline de recuperacion aumentada donde un LLM generativo redacte la respuesta final a partir de los fragmentos recuperados.
- Deduplicacion y clustering de preguntas frecuentes: agrupar consultas de agricultores semanticamente equivalentes para construir una FAQ unica y reducir carga de atencion.
- Enrutamiento de consultas: clasificar una pregunta entrante por tematica (fitosanitarios, fertilizacion, ganaderia) comparando su embedding con centroides de cada categoria.
- Motor de recomendacion de contenido: sugerir articulos o fichas tecnicas relacionadas con la consulta del usuario a partir de la similitud entre embeddings.
- Deteccion de duplicados en bases de conocimiento agricolas: identificar entradas redundantes en un corpus de 30.000 documentos antes de consolidarlo.
- Filtrado de calidad en anotacion: detectar pares pregunta-respuesta mal emparejados en conjuntos de datos de dominio agricola.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados, `verified: false`), sobre un conjunto denominado "validation" en tarea de information retrieval:

| Metrica | Valor |
|---|---|
| Cosine Accuracy@1 | 0,7480 |
| Cosine Accuracy@3 | 0,8951 |
| Cosine Accuracy@5 | 0,9379 |
| Cosine Accuracy@10 | 0,9700 |
| Cosine Precision@1 | 0,7480 |
| Cosine Precision@3 | 0,2984 |
| Cosine Precision@5 | 0,1876 |
| Cosine Precision@10 | 0,0970 |
| Cosine Recall@1 | 0,7480 |
| Cosine Recall@3 | 0,8951 |
| Cosine Recall@5 | 0,9379 |
| Cosine Recall@10 | 0,9700 |

No se han publicado comparaciones con modelos alternativos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1 GB de pesos (237 M de parametros), mas overhead de activaciones; en la practica cabe en cualquier GPU consumer con 2 GB o mas.
- En fp16: alrededor de 0,5 GB de pesos.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU con latencia aceptable para lotes pequenos. Para alto throughput, una T4, L4 o RTX 3060 en adelante es suficiente.
- Cabe en cualquier GPU consumer moderna (GTX 1650, RTX 2060, RTX 4090) e incluso en entornos sin GPU.
- Opciones de despliegue: sentence-transformers (Python), Text Embeddings Inference (tag `text-embeddings-inference`), compatible con endpoints de Hugging Face (tag `endpoints_compatible`), ONNX Runtime y exportacion a GGUF mediante herramientas de conversion de sentence-transformers (no documentado por el autor).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| agrisahayak-muril-v3 | 237,6 M | no disponible | hindi | Apache 2.0 | Fine-tuning agricola sobre MuRIL; Accuracy@1 0,748 |
| google/muril-base-cased | 237,6 M | 512 tokens | 17 idiomas indios + ingles | Apache 2.0 | Modelo base sin ajuste de similitud; no especializado en agricultura |
| paraphrase-multilingual-MiniLM-L12-v2 | 118 M | 128 tokens | 50+ idiomas | Apache 2.0 | Embeddings multilingues genericos; menor cobertura de hindi tecnico |
| intfloat/multilingual-e5-base | 278 M | 512 tokens | 100 idiomas | MIT | Retrieval multilingue fuerte; no especializado en dominio agricola |

La comparativa se basa en caracteristicas publicas de los modelos; no se dispone de evaluaciones cruzadas en el mismo conjunto de validacion.

## Limitaciones y advertencias

- Modelo de embeddings, no generativo: no produce texto, solo vectores; no debe usarse para generacion, razonamiento ni tool calling.
- Resultados de benchmark no verificados (`verified: false`) y sobre un conjunto de validacion no descrito; pueden no generalizar a otros corpus agricolas.
- Cobertura idiomatica declarada solo en hindi; el rendimiento en otras lenguas indias del modelo base no esta evaluado tras el fine-tuning.
- Riesgo de sesgo por dominio: el corpus de 30.585 ejemplos puede sobrerrepresentar ciertos cultivos o regiones y degradar la recuperacion en tematicas poco cubiertas.
- Riesgo de falsos positivos en similitud: la Precision@10 declarada (0,097) es baja, lo que indica que entre los 10 resultados recuperados hay muchos irrelevantes; conviene combinar con re-ranking.
- Longitud de contexto no confirmada; si se hereda el limite de 512 tokens de MuRIL, los documentos largos deben trocearse.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Sin mantenimiento evidente: 42 descargas, 0 likes y actualizacion en septiembre de 2026; no hay evidencia de versiones posteriores ni de comunidad activa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/prathameshkoph/agrisahayak-muril-v3
- Modelo base: https://huggingface.co/google/muril-base-cased
- Paper de MuRIL: https://arxiv.org/abs/2103.10730 (no citado en la model card; referencia del modelo base)
- Paper de Sentence-BERT: https://arxiv.org/abs/1908.10084 (citado en los tags)
- Paper de MultipleNegativesRankingLoss: https://arxiv.org/abs/1705.00652 (no citado en la model card; referencia de la funcion de perdida)
- Paper de Sentence Transformers (1807.03748): https://arxiv.org/abs/1807.03748 (citado en los tags)
