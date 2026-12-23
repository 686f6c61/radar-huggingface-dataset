# samuli/sukkela-16M

## Resumen

sukkela-16M es un modelo de embeddings estáticos para búsqueda en finés desarrollado por el autor samuli, publicado en Hugging Face bajo licencia MIT. Pertenece a la familia Sukkela ("sukkela" significa "rápido" en finés coloquial) y está construido en formato model2vec: una tabla de tokens de 64.000 entradas por 256 dimensiones, lo que suma 16,4 millones de parámetros. No es un transformer, sino un modelo estático en el que codificar un texto consiste en una búsqueda en tabla y un promedio, lo que permite ejecutarlo en CPU, en un móvil o incluso en el navegador.

El modelo resuelve recuperación de información y similitud semántica en finés, incluyendo coincidencia cruzada inglés-finés. Su relevancia radica en la relación velocidad/calidad: procesa del orden de 7.888 documentos por segundo en CPU con 16 hilos de un Intel i9-9920X, frente a los 26 documentos por segundo de un transformer de 127M parámetros de la misma familia, a costa de una precisión media inferior (0,663 frente a 0,764 de nDCG@10 en el conjunto de 13 tareas de evaluación del autor).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Estática (model2vec): tabla de tokens 64k × 256 con pooling por promedio |
| Parametros totales | 16.384.000 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo estático sin atención; sin límite de contexto explícito) |
| Tipos de cuantizacion | float32 (66 MB) e int8 (16 MB, subcarpeta `int8`) |
| Idiomas soportados | Finés (fi) e inglés (en), incluyendo emparejamiento cruzado en→fi y fi→en |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

sukkela-16M es un modelo de embeddings estáticos en formato model2vec. No emplea mecanismos de atención ni capas transformer: cada token se representa mediante una fila de una tabla de 64.000 entradas por 256 dimensiones, y la representación de una frase se obtiene promediando las filas correspondientes a sus tokens. El resultado es un vector de 256 dimensiones que se usa para similitud semántica y recuperación. Las consultas y los documentos se codifican del mismo modo, sin prefijos.

No se dispone de información sobre el corpus de entrenamiento, el número de tokens utilizados, la composición del dataset ni si hubo etapas de ajuste (RLHF, DPO u otras). Tampoco se documentan innovaciones técnicas adicionales más allá del propio formato model2vec y de la versión cuantizada en int8, que ocupa una cuarta parte del tamaño con una diferencia máxima de 0,002 en nDCG@10 según el autor.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y recuperación de información.
- Búsqueda monolingüe en finés y bilingüe inglés-finés en ambos sentidos.
- Codificación rápida en CPU, móvil y navegador gracias a la naturaleza estática del modelo.
- Compatibilidad con la librería model2vec (`StaticModel`) y con Sentence Transformers (`SentenceTransformer`).
- Cuantización int8 con precisión prácticamente idéntica a float32.
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes: es exclusivamente un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica en corpus finlandeses: el modelo indexa documentos y consultas como vectores de 256 dimensiones y permite recuperar pasajes relevantes aunque la pregunta esté formulada con palabras distintas a las del texto; en el conjunto de paráfrasis de Turku obtiene 0,783 de nDCG@10 frente a 0,680 de BM25.
- Búsqueda bilingüe inglés-finés: al codificar consultas y documentos en un espacio compartido, permite que una pregunta en inglés recupere pasajes en finés (0,782 de nDCG@10 en Belebele en→fi) y viceversa (0,788 en fi→en), algo que BM25 no resuelve (0,242 y 0,291 respectivamente).
- Despliegue en dispositivos con recursos limitados: con 16 MB en int8 y codificación por búsqueda en tabla, es adecuado para aplicaciones móviles o extensiones de navegador que necesiten búsqueda local sin GPU.
- Filtrado y deduplicación de grandes volúmenes de documentos: a 7.888 documentos por segundo en CPU, permite procesar corpus masivos en minutos para agrupar textos similares o eliminar duplicados.
- Recuperación en sistemas RAG de bajo coste: puede actuar como primera etapa de recuperación sobre corpus finlandeses antes de un reranker más costoso, reduciendo el número de candidatos que pasan a la siguiente fase.
- Búsqueda en catálogos y archivos con preguntas naturales: en el conjunto sukkela-questions (preguntas naturales) obtiene 0,774 de nDCG@10, útil para interfaces de búsqueda sobre bases de datos documentales.
- Clasificación y clustering de textos finlandeses: los embeddings de 256 dimensiones sirven como características de entrada para modelos de clasificación o para agrupar documentos por temática.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (nDCG@10, no verificados):

| Conjunto | Tarea | nDCG@10 |
|---|---|---|
| Belebele fi (question → passage) | Recuperación | 0,867 |
| Belebele en→fi (English question → Finnish passage) | Recuperación | 0,782 |
| Belebele fi→en (Finnish question → English passage) | Recuperación | 0,788 |
| WebFAQ fi | Recuperación | 0,624 |
| MIRACL fi (corpus reducido) | Recuperación | 0,495 |
| FSLDR fi (dev queries, 10k distractores) | Recuperación | 0,393 |
| sukkela-questions (natural) | Recuperación | 0,774 |
| sukkela-questions (keywords) | Recuperación | 0,679 |
| finna-keywords | Recuperación | 0,192 |

Comparativa de la familia Sukkela y modelos relacionados (media de nDCG@10 en 13 conjuntos de evaluación del autor):

| Modelo | Tipo | Parámetros | nDCG@10 medio | Documentos/s en CPU |
|---|---|---|---|---|
| naapuri-hplt-127M | Transformer | 127M | 0,764 | 26 |
| naapuri-bge-m3-568M | Transformer | 568M | 0,825 | 16 |
| sukkela-33M | Estático | 33M | 0,678 | 6.824 |
| sukkela-16M | Estático | 16M | 0,663 | 7.888 |
| sukkela-8M | Estático | 8M | 0,648 | 7.200 |

Velocidad medida con 16 hilos de un Intel i9-9920X, textos finlandeses cortos (33 palabras de media), batch 32.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo ocupa 66 MB en float32 y 16 MB en int8 en memoria.
- GPU recomendadas: no aplica; el modelo está diseñado para ejecutarse en CPU.
- Cabe en cualquier dispositivo con al menos 16 MB de memoria libre, incluidos móviles y navegadores.
- Opciones de despliegue: librería model2vec (`StaticModel.from_pretrained`), Sentence Transformers (`SentenceTransformer`), y la subcarpeta `int8` para la versión cuantizada.
- Latencia y throughput: 7.888 documentos por segundo en CPU con 16 hilos de un Intel i9-9920X (textos de 33 palabras, batch 32).

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | nDCG@10 medio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sukkela-16M | Estático (model2vec) | 16M | 0,663 | MIT | Hugging Face |
| sukkela-33M | Estático (model2vec) | 33M | 0,678 | MIT | Hugging Face |
| sukkela-8M | Estático (model2vec) | 8M | 0,648 | MIT | Hugging Face |
| naapuri-hplt-127M | Transformer | 127M | 0,764 | No disponible | Hugging Face |
| naapuri-bge-m3-568M | Transformer | 568M | 0,825 | No disponible | Hugging Face |

sukkela-16M se sitúa en el punto medio de la familia estática: es más preciso que sukkela-8M (0,663 frente a 0,648) y ligeramente menos que sukkela-33M (0,678), pero con la mayor velocidad de los tres (7.888 documentos por segundo). Frente a los transformers de la misma familia, sacrifica precisión (0,663 frente a 0,764 y 0,825) a cambio de una velocidad dos órdenes de magnitud superior.

## Limitaciones y advertencias

- Es un modelo estático sin atención: no captura dependencias de largo alcance ni orden de palabras más allá del promedio de embeddings de tokens.
- En consultas basadas en palabras clave exactas, nombres o títulos, rinde peor que BM25: 0,689 frente a 0,943 en sukkela-questions (keywords) y 0,192 en finna-keywords, donde BM25 obtiene 0,738.
- En documentos largos leídos completos, su ventaja sobre BM25 depende del tipo de consulta; en preguntas con formulación muy distinta al texto es donde más aporta.
- Solo cubre finés e inglés; no hay soporte documentado para otros idiomas.
- Los resultados de benchmarks son declarados por el autor y no están verificados de forma independiente.
- No es un modelo generativo: no puede usarse para responder preguntas, resumir ni generar texto.
- La licencia MIT permite uso comercial sin restricciones documentadas, pero conviene revisar las condiciones de los datasets de evaluación citados si se reproducen sus resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuli/sukkela-16M
- sukkela-33M: https://huggingface.co/samuli/sukkela-33M
- sukkela-8M: https://huggingface.co/samuli/sukkela-8M
- naapuri-hplt-127M: https://huggingface.co/samuli/naapuri-hplt-127M
- naapuri-bge-m3-568M: https://huggingface.co/samuli/naapuri-bge-m3-568M
- Librería model2vec: https://github.com/MinishLab/model2vec
- Sentence Transformers: https://www.sbert.net
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset MIRACL: https://huggingface.co/datasets/miracl/miracl
- Dataset FSLDR: https://huggingface.co/datasets/TurkuNLP/FSLDR
- Dataset WebFAQ: https://huggingface.co/datasets/PaDaS-Lab/webfaq-retrieval
- Dataset sukkela-questions: https://huggingface.co/datasets/samuli/sukkela-questions
- Dataset finna-keywords: https://huggingface.co/datasets/samuli/finna-keywords
