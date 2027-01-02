# PaingLinHtike/myanmar-proverbs-riddles-models

## Resumen
El repositorio `PaingLinHtike/myanmar-proverbs-riddles-models`, publicado por PaingLinHtike, es un paquete de cuatro modelos de embeddings de frases (sentence-transformers) para recuperación semántica sobre un catálogo de refranes y adivinanzas en birmano (myanmar). Cada modelo recibe una descripción en birmano de una situación y devuelve el refrán más cercano por similitud coseno, en lugar de exigir una coincidencia exacta por palabra clave. El repositorio ocupa 2,9 GB y contiene cuatro "bundles" entrenados con el mismo esquema de entrenamiento (checkpoints de época 4) para poder compararse en condiciones idénticas; el bundle `e5_large/` es el recomendado por el autor y `myx/` se conserva solo como archivo.

Los modelos base son `intfloat/multilingual-e5-large` (1024 dimensiones, bundle por defecto), `intfloat/multilingual-e5-base` (768), `sentence-transformers/paraphrase-multilingual-mpnet-base-v2` (768) y `DatarrX/myX-Semantic` (768). El catálogo contiene 851 refranes y se entrenó con 10 062 consultas reescritas o parafraseadas emparejadas con su refrán objetivo. La longitud máxima de secuencia es de 256 tokens y la licencia es mixta MIT y Apache 2.0 según la model card.

Es relevante porque el birmano está poco cubierto en modelos de recuperación semántica y este paquete proporciona embeddings ajustados con umbrales de confianza por bundle, catálogo, índice de consultas y embeddings precalculados, lo que permite montar una búsqueda semántica sin reentrenar ni reindexar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sentence-transformer (encoder transformer con pooling) sobre cuatro modelos base: e5-large, e5-base, paraphrase-multilingual-mpnet-base-v2 y myX-Semantic |
| Parametros totales | No disponible de forma explícita; segun modelo base: e5-large ~560 M, e5-base ~278 M, mpnet-base ~278 M, myX-Semantic ~278 M (arquitectura base, no confirmado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens (longitud máxima de secuencia de entrenamiento) |
| Tipos de cuantizacion | No disponible (los pesos se distribuyen en safetensors en precisión estándar) |
| Idiomas soportados | Birmano (my) como idioma objetivo; los modelos base e5 y mpnet son multilingües |
| Licencia | Mixta MIT y Apache 2.0 (`mixed-mit-and-apache-2.0`, etiqueta `other`) |
| Formato de pesos | safetensors (`model.safetensors`), más `tokenizer.json`, `modules.json`, `config.json`, `sentence_bert_config.json`, `1_Pooling/config.json` (y `2_Dense/` en `myx/`) |

## Arquitectura y entrenamiento
Cada bundle es un modelo de embeddings de frases de la librería sentence-transformers construido sobre un encoder transformer con capa de pooling (y capa densa en el caso de `myx/`). Los cuatro se ajustaron con el mismo esquema de entrenamiento de reescritura de consultas, tomando el checkpoint de la época 4. El bundle `e5_large/` produce vectores de 1024 dimensiones y requiere el prefijo `query: `; `e5/` produce 768 dimensiones y también requiere `query: `; `MPNet/` y `myx/` producen 768 dimensiones sin prefijo.

Los datos de entrenamiento son un catálogo de 851 refranes (`proverb_catalog.csv`) y 10 062 consultas reescritas o parafraseadas (`query_index.csv`) emparejadas con su refrán objetivo. No se indica el número de tokens de entrenamiento ni si hubo RLHF o DPO. El preprocesado normaliza en NFC, elimina controles de formato Unicode y colapsa espacios; los embeddings se normalizan en L2, de modo que la similitud coseno equivale al producto escalar. Cada bundle incluye `metadata.json` con la revisión exacta del modelo base, prefijo, umbral y sumas SHA-256, además de `query_embeddings.npy` con los embeddings precalculados de las 10 062 consultas.

## Capacidades
- Generación de embeddings de frases en birmano para búsqueda semántica y recuperación de información.
- Recuperación de refranes y contenido de adivinanzas a partir de una descripción libre de una situación, con similitud coseno.
- Umbral de confianza por bundle (0,5904 en `e5_large/`, 0,5 en `e5/`, 0,6 en `MPNet/`, 0,7 en `myx/`) para decidir si hay coincidencia fiable.
- Búsqueda de vecinos más cercanos sobre el índice de 10 062 consultas de entrenamiento sin recodificar.
- Normalización de texto en NFC y embeddings normalizados en L2 listos para producto escalar.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling, agentes ni modo de razonamiento: es exclusivamente un modelo de embeddings.

## Casos de uso
- Aplicación de consulta de refranes birmanos: el usuario describe una situación en birmano y el modelo codifica el texto con el prefijo `query: `, compara contra los 851 embeddings del catálogo y devuelve el refrán más cercano si supera el umbral de 0,5904; adecuado porque evita la coincidencia exacta de palabras clave en un idioma con fragmentación ortográfica.
- Asistente educativo o de idiomas: integrar el bundle `e5/` (608 MB, 768 dimensiones) en una aplicación ligera que sugiera refranes para una lección; su menor tamaño reduce el coste en entornos de baja VRAM a cambio de un umbral más permisivo (0,5).
- Motor de búsqueda sobre corpus cultural en birmano: indexar el catálogo y las 10 062 consultas con `query_embeddings.npy` para búsqueda por vecino más cercano sin recodificar, útil en un servicio web que prioriza latencia baja.
- Investigación en recuperación multilingüe: usar el bundle `MPNet/`, entrenado sin prefijo y sobre un modelo base paraphrase multilingüe, como línea base para comparar estrategias de ajuste de embeddings en birmano.
- Sistema de recomendación de adivinanzas: el mismo pipeline de similitud coseno sobre el catálogo puede apuntar a una colección de adivinanzas y sugerir una adivinanza relevante a una descripción dada.
- Evaluación comparativa reproducible: los cuatro bundles, con checkpoints de época 4 y umbrales documentados, permiten medir el efecto del modelo base (e5-large, e5-base, mpnet, myX) en la misma tarea de recuperación.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks estandarizados en la información disponible. La model card aporta una evaluación piloto de 22 casos con dos recuentos de aciertos por bundle:

| Bundle | Resultado piloto (recuento 1) | Resultado piloto (recuento 2) |
|---|---:|---:|
| `e5_large/` | 13/22 | 17/22 |
| `e5/` | 9/22 | 12/22 |
| `MPNet/` | 11/22 | 15/22 |
| `myx/` | 8/22 | 11/22 |

El propio autor advierte de que 22 casos son un piloto y no un benchmark; las cifras bastan para elegir `e5_large/` como bundle por defecto, pero no deben citarse como precisión general y las diferencias no están establecidas estadísticamente a ese tamaño de muestra.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita. Por tamaño de bundle, `e5_large/` (~1,18 GB de pesos) requeriría aproximadamente 2-3 GB en FP16/FP32 con overhead; `e5/` y `MPNet/` (~608 MB) en torno a 1-2 GB; `myx/` (~524 MB) menos de 2 GB. Estimaciones orientativas, no publicadas por el autor.
- GPU recomendadas: no disponibles en la información; con el tamaño de los pesos, una GPU consumer de gama media-alta (por ejemplo RTX 3060/4070 con 8-12 GB) debería bastar para el bundle por defecto, aunque no hay datos confirmados.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más para el bundle `e5_large/` y con 2-4 GB para los bundles de 768 dimensiones; no confirmado por el autor.
- Opciones de despliegue: sentence-transformers con `huggingface_hub.snapshot_download` (patrón `e5_large/**`); no se documentan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este formato de modelo de embeddings.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Dimension de embedding | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `myanmar-proverbs-riddles-models` (`e5_large/`) | No disponible (~560 M según base) | 1024 | 256 tokens | Mixta MIT/Apache 2.0 | Hugging Face, 0 descargas, 0 likes |
| `intfloat/multilingual-e5-large` | ~560 M | 1024 | 512 tokens (modelo base) | MIT | Hugging Face |
| `intfloat/multilingual-e5-base` | ~278 M | 768 | 512 tokens (modelo base) | MIT | Hugging Face |
| `sentence-transformers/paraphrase-multilingual-mpnet-base-v2` | ~278 M | 768 | 384 tokens (modelo base) | Apache 2.0 | Hugging Face |

No hay datos de rendimiento comparativo publicado frente a estos modelos base en tarea birmana; solo la evaluación piloto de 22 casos entre los propios bundles.

## Limitaciones y advertencias
- Los datos de evaluación son un piloto de 22 casos; no hay benchmark representativo y no se debe citar como precisión general.
- La evaluación piloto solo compara los cuatro bundles entre sí; no hay comparación con el modelo base sin ajustar.
- El repositorio tiene 0 descargas y 0 likes, y se creó el mismo día de la consulta; es una publicación muy reciente y sin validación externa.
- La licencia es mixta MIT y Apache 2.0 con etiqueta `other`, lo que exige revisar el archivo `LICENSE` antes de un uso comercial; las condiciones exactas no están detalladas en la model card.
- El modelo solo trata birmano (`my`); no se documenta soporte en otros idiomas.
- La longitud máxima de 256 tokens limita las descripciones largas de una situación.
- La ventana de contexto del modelo base e5-large o e5-base (512 tokens) es superior a la usada en entrenamiento (256); usar longitudes mayores no está validado para esta tarea.
- Riesgo de falsos positivos: el umbral debe respetarse por bundle (`0,5904` en `e5_large/`); sin él, el modelo devuelve siempre el vecino más cercano aunque no haya coincidencia real.
- El prefijo `query: ` es obligatorio en los bundles `e5_large/` y `e5/`; omitirlo degrada los resultados, y añadirlo en `MPNet/` o `myx/` también.
- Riesgo de alucinación no aplica en sentido generativo (el modelo no genera texto); el riesgo es devolver un refrán poco relevante en texto ambiguo.
- Sesgos: no se documenta el origen ni la representatividad del catálogo de 851 refranes ni de las 10 062 consultas.

## Enlaces
- Hugging Face: https://huggingface.co/PaingLinHtike/myanmar-proverbs-riddles-models
- Modelo base `intfloat/multilingual-e5-large`: https://huggingface.co/intfloat/multilingual-e5-large
- Modelo base `intfloat/multilingual-e5-base`: https://huggingface.co/intfloat/multilingual-e5-base
- Modelo base `sentence-transformers/paraphrase-multilingual-mpnet-base-v2`: https://huggingface.co/sentence-transformers/paraphrase-multilingual-mpnet-base-v2
- Modelo base `DatarrX/myX-Semantic`: https://huggingface.co/DatarrX/myX-Semantic
