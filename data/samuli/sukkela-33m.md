# samuli/sukkela-33M

## Resumen

sukkela-33M es un modelo de embeddings estáticos para búsqueda en finés (con soporte de inglés y emparejamiento bidireccional finés-inglés), desarrollado por el usuario samuli y publicado bajo licencia MIT. No es un transformer generativo: es una tabla de tokens de 64k × 512 dimensiones (33M parámetros) en formato model2vec, donde codificar un texto consiste en una búsqueda en tabla y un promedio de vectores.

Su relevancia radica en la relación velocidad/calidad: al no ejecutar capas de atención, procesa documentos a miles por segundo en CPU (6.824 documentos/s en un Intel i9-9920X con 16 hilos), frente a 26 documentos/s de un transformer de 127M de la misma familia. Es parte de la familia Sukkela, junto a sukkela-16M y sukkela-8M, y se posiciona como alternativa ligera al transformer naapuri-hplt-127M cuando la latencia o el tamaño importan más que la precisión máxima.

Está pensado para despliegue en entornos con recursos limitados: CPU, móvil o navegador, con variantes en float32 (131 MB) e int8 (33 MB) con precisión de búsqueda prácticamente idéntica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Static embeddings (model2vec): tabla de tokens 64k × 512 + promedio |
| Parametros totales | 32.768.000 (33M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo estático sin ventana de atención; codifica el texto completo por promedio de tokens) |
| Tipos de cuantizacion | float32 (131 MB) e int8 (33 MB, subcarpeta `int8`) |
| Idiomas soportados | finés (fi), inglés (en), con emparejamiento cruzado en→fi y fi→en |
| Licencia | MIT |
| Formato de pesos | safetensors (librería model2vec; compatible con Sentence Transformers) |

## Arquitectura y entrenamiento

sukkela-33M es un modelo de embeddings estáticos en formato model2vec: una tabla de 64.000 tokens por 512 dimensiones que se consulta por token y se promedia para producir un vector de documento o consulta. No hay capas de transformer, atención ni contexto posicional, lo que explica su velocidad de inferencia (búsqueda en tabla más promedio).

La model card no detalla el proceso de entrenamiento (datos, número de tokens, destilación desde un transformer profesor, ni si hubo ajuste fino). Tampoco se documentan innovaciones adicionales más allá del propio formato model2vec y la disponibilidad de una versión int8 con pérdida máxima de 0,007 nDCG@10 respecto a float32. Consultas y documentos se codifican del mismo modo, sin prefijos.

## Capacidades

- Generación de embeddings de frases y documentos para búsqueda densa y similitud semántica.
- Recuperación de pasajes en finés y en inglés, incluyendo consultas en inglés contra pasajes en finés y viceversa.
- Búsqueda por palabras clave y por preguntas en lenguaje natural (evaluado en los conjuntos `sukkela-questions` y `finna-keywords`).
- Codificación rápida en CPU, móvil o navegador, sin necesidad de GPU.
- Compatible con la API de model2vec (`StaticModel.from_pretrained`) y con Sentence Transformers (`SentenceTransformer`).
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multimodales: es exclusivamente un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica en catálogos y archivos finlandeses: indexar títulos y descripciones de registros (por ejemplo, colecciones tipo Finna) y recuperar por consulta en lenguaje natural o por palabras clave; el modelo está evaluado específicamente en `finna-titles` y `finna-keywords`.
- Motor de búsqueda en aplicaciones web con presupuesto de CPU: al procesar más de 6.000 documentos por segundo en CPU, permite reindexar corpus completos en minutos sin GPU ni servicios externos.
- Búsqueda bilingüe finés-inglés: una consulta en inglés recupera pasajes en finés (nDCG@10 de 0,799 en Belebele en→fi) y viceversa (0,810 en fi→en), útil en documentación técnica o bases de conocimiento mixtas.
- Búsqueda en el dispositivo (móvil o navegador): la variante int8 ocupa 33 MB y se ejecuta sin acelerador, adecuada para asistentes offline o aplicaciones de privacidad donde los datos no salen del dispositivo.
- Filtrado y deduplicación de corpus a gran escala: calcular similitud entre millones de documentos cortos en finés para eliminar duplicados o agrupar temas antes de alimentar un pipeline de entrenamiento o análisis.
- Recuperación previa (first-stage retrieval) en un pipeline RAG: usar sukkela-33M para recuperar candidatos rápidamente y reordenar con un transformer más preciso como naapuri-hplt-127M o bge-m3, compensando su menor nDCG medio (0,657 frente a 0,718 y 0,744).
- Enrutamiento de consultas y clasificación por similitud: asignar tickets o preguntas a categorías predefinidas comparando el embedding de la consulta con embeddings de prototipos por categoría.

## Benchmarks y rendimiento

Resultados declarados por el autor (nDCG@10, búsqueda densa con un vector por documento; mayor es mejor). Los conjuntos marcados con * son reducidos o con distractores limitados según la model card.

| Conjunto | nDCG@10 |
|---|---|
| Belebele fi (pregunta → pasaje) | 0,884 |
| Belebele en→fi (pregunta en inglés → pasaje en finés) | 0,799 |
| Belebele fi→en (pregunta en finés → pasaje en inglés) | 0,810 |
| WebFAQ fi | 0,632 |
| MIRACL fi (corpus reducido) | 0,499 |
| FSLDR fi (consultas dev, 10k distractores) | 0,407 |
| sukkela-questions (lenguaje natural) | 0,798 |
| sukkela-questions (palabras clave) | 0,689 |
| finna-keywords | 0,207 |

Comparativa de la model card (media sobre 13 conjuntos retenidos; velocidad en 16 hilos de un Intel i9-9920X, textos finlandeses cortos de 33 palabras de media, batch 32):

| Modelo | Tipo | Parámetros | Media nDCG@10 | Documentos/s en CPU |
|---|---|---:|---:|---:|
| naapuri-bge-m3-568M | transformer | 568M | 0,825 | 16 |
| naapuri-hplt-127M | transformer | 127M | 0,764 | 26 |
| **sukkela-33M** | static | 33M | 0,678 | 6.824 |
| sukkela-16M | static | 16M | 0,663 | 7.888 |
| sukkela-8M | static | 8M | 0,648 | 7.200 |

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo corre en CPU. En float32 ocupa 131 MB de memoria; en int8, 33 MB.
- GPU recomendadas: no aplica; cualquier GPU es innecesaria para la inferencia. En caso de usarse, el cuello de botella sería el ancho de banda de memoria, no el cómputo.
- Cabe en cualquier dispositivo: móvil, navegador, Raspberry Pi o contenedor con poca RAM.
- Opciones de despliegue: librería `model2vec` (`StaticModel.from_pretrained("samuli/sukkela-33M")`), Sentence Transformers (`SentenceTransformer("samuli/sukkela-33M")`), o la subcarpeta `int8` para la versión cuantizada. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a embeddings estáticos.
- Rendimiento: 6.824 documentos/s en CPU con 16 hilos (Intel i9-9920X, batch 32, textos de 33 palabras de media). La latencia por lote no se detalla en la información disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Media nDCG@10 (13 conjuntos) | Documentos/s CPU | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| sukkela-33M | static (model2vec) | 33M | 0,678 | 6.824 | MIT | Hugging Face |
| sukkela-16M | static (model2vec) | 16M | 0,663 | 7.888 | no disponible en la información | Hugging Face |
| sukkela-8M | static (model2vec) | 8M | 0,648 | 7.200 | no disponible en la información | Hugging Face |
| naapuri-hplt-127M | transformer | 127M | 0,764 | 26 | no disponible en la información | Hugging Face |
| naapuri-bge-m3-568M | transformer | 568M | 0,825 | 16 | no disponible en la información | Hugging Face |

La model card menciona también `blink-multilingual-64M` en la tabla de resultados, pero los datos de esa fila están truncados en la información disponible. Frente a los transformers de la misma familia, sukkela-33M pierde entre 0,09 y 0,15 puntos de nDCG medio a cambio de dos órdenes de magnitud más de throughput en CPU.

## Limitaciones y advertencias

- Precisión inferior a los transformers: la media de nDCG@10 (0,678 en la tabla comparativa de la model card; 0,657 en la tabla detallada) queda por debajo de naapuri-hplt-127M (0,718–0,764) y bge-m3 (0,744–0,770). No es adecuado cuando la precisión de recuperación es crítica sin una etapa de reordenación.
- Rendimiento débil en búsqueda por palabras clave de catálogo: nDCG@10 de 0,207 en `finna-keywords`, muy por debajo del resto de conjuntos.
- Al ser un modelo estático con promedio de tokens, no modela orden de palabras ni sintaxis; consultas largas o con matices pueden degradarse.
- Cobertura lingüística limitada a finés e inglés; otros idiomas no están soportados.
- Resultados de benchmarks declarados por el autor y no verificados (`verified: false` en el model-index), y varios conjuntos son internos o con corpus reducido, lo que limita la comparabilidad.
- No genera texto: no sirve para tareas generativas, razonamiento, código ni agentes.
- Licencia MIT: permite uso comercial sin restricciones, pero el autor no ofrece garantías sobre sesgos ni calidad en dominios no evaluados.
- La información disponible no documenta sesgos específicos, datos de entrenamiento ni riesgos de alucinación (no aplica al no generar texto).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuli/sukkela-33M
- Modelo hermano sukkela-16M: https://huggingface.co/samuli/sukkela-16M
- Modelo hermano sukkela-8M: https://huggingface.co/samuli/sukkela-8M
- Transformer naapuri-hplt-127M: https://huggingface.co/samuli/naapuri-hplt-127M
- Transformer naapuri-bge-m3-568M: https://huggingface.co/samuli/naapuri-bge-m3-568M
- Repositorio model2vec: https://github.com/MinishLab/model2vec
- Sentence Transformers: https://www.sbert.net
- Conjunto sukkela-questions: https://huggingface.co/datasets/samuli/sukkela-questions
- Conjunto finna-keywords: https://huggingface.co/datasets/samuli/finna-keywords
- Belebele: https://huggingface.co/datasets/facebook/belebele
- WebFAQ retrieval: https://huggingface.co/datasets/PaDaS-Lab/webfaq-retrieval
- MIRACL: https://huggingface.co/datasets/miracl/miracl
- FSLDR: https://huggingface.co/datasets/TurkuNLP/FSLDR
