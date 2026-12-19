# samuli/sukkela-16M

## Resumen

sukkela-16M es un modelo de embeddings estáticos para búsqueda, desarrollado por el usuario samuli y publicado en Hugging Face. Pertenece a la familia Sukkela ("sukkela" es finlandés coloquial para "rápido") y está especializado en recuperación de información en finlandés, con soporte adicional de inglés y de coincidencia cruzada inglés-finlandés. Técnicamente no es un transformer: es una tabla de tokens de 64k entradas por 256 dimensiones (16,4 millones de parámetros) en formato model2vec, de modo que codificar un texto consiste en una búsqueda en tabla y un promedio de vectores.

Su relevancia práctica reside en la relación velocidad/tamaño: al no ejecutar capas de atención, se puede ejecutar en CPU, en un móvil o en el navegador, con un rendimiento de aproximadamente 7.888 documentos por segundo en CPU (16 hilos de un Intel i9-9920X, textos finlandeses de 33 palabras de media, batch 32), frente a 26 documentos por segundo de un transformer de 127M parámetros. Con solo 66 MB en float32 y 16 MB en int8, cubre casos en los que un modelo neuronal de recuperación sería demasiado lento o demasiado grande. La licencia es MIT y el repositorio ocupa 0,2 GB.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo estático de embeddings (model2vec): tabla de tokens 64k × 256 y promedio de vectores; sin capas transformer |
| Parámetros totales | 16.384.000 (16M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no hay ventana de atención; la representación es una media de tokens) |
| Tipos de cuantización | float32 (66 MB) e int8 (16 MB, subcarpeta `int8`, misma precisión de búsqueda con diferencia máxima de 0,002 nDCG@10) |
| Idiomas soportados | Finés (fi) e inglés (en), incluida coincidencia cruzada en→fi y fi→en |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `model2vec`; compatible con `sentence-transformers`) |

## Arquitectura y entrenamiento

sukkela-16M es un modelo de embeddings estáticos en el formato de la librería model2vec: una tabla de embeddings de tokens de 64.000 entradas por 256 dimensiones, sin mecanismo de atención ni capas de transformer. La codificación de un texto se reduce a una consulta en la tabla por cada token y un promedio de los vectores resultantes, lo que elimina el coste cuadrático de la atención y permite inferencia determinista y muy rápida en CPU. Las consultas y los documentos se codifican de la misma forma, sin prefijos.

La información disponible no detalla el corpus de entrenamiento, el número de tokens utilizados, la técnica de destilación desde un transformer ni si hubo etapas de ajuste supervisado o preferencias. El modelo se distribuye en dos precisiones (float32 e int8) con precisión de búsqueda prácticamente idéntica. La familia Sukkela incluye además sukkela-33M (64k × 512, 33M parámetros) y sukkela-8M (32k × 256, 8M parámetros), y el autor ofrece como alternativa de mayor precisión el transformer naapuri-hplt-127M.

## Capacidades

- Generación de embeddings de frases y documentos para búsqueda densa y similitud semántica (pipeline `feature-extraction`, tarea `sentence-similarity`).
- Recuperación de pasajes en finlandés con una sola consulta y vectores por documento.
- Coincidencia cruzada inglés-finlandés: consultas en inglés contra pasajes en finlandés y viceversa.
- Ejecución en CPU, dispositivos móviles y navegador gracias a la ausencia de capas neuronales.
- Compatibilidad con `model2vec.StaticModel` y con `SentenceTransformer`.
- Cuantización int8 con pérdida despreciable de precisión (0,002 nDCG@10 como máximo).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio: es un codificador de texto, no un modelo generativo.

## Casos de uso

- Búsqueda en corpus finlandeses de tamaño medio: indexar documentos con vectores de 256 dimensiones y recuperar los más relevantes mediante similitud coseno; el modelo logra 0,867 nDCG@10 en Belebele fi (pregunta → pasaje), adecuado para buscadores de documentación, archivos o bases de conocimiento en finés.
- Búsqueda bilingüe inglés-finlandés: una consulta en inglés puede recuperar pasajes en finlandés (0,782 nDCG@10) y una consulta en finlandés recuperar pasajes en inglés (0,788), lo que sirve para portales con contenido mixto o para usuarios que preguntan en inglés sobre documentación finlandesa.
- Búsqueda en el navegador o en el cliente: con 16 MB en int8, el modelo se puede cargar en una aplicación web y calcular embeddings localmente sin enviar el texto a un servidor, útil para privacidad y para reducir latencia.
- Filtrado y deduplicación de grandes volúmenes de texto: a unos 7.888 documentos por segundo en CPU, es viable procesar millones de documentos en una máquina sin GPU para agrupar duplicados o prefiltrar candidatos antes de un reranker más costoso.
- Recuperación aumentada en sistemas con restricciones de cómputo: como primera etapa de un pipeline RAG en finlandés, recuperando candidatos rápidamente y dejando la reranqueación a un modelo mayor como naapuri-hplt-127M o naapuri-bge-m3-568M.
- Búsqueda por palabras clave y títulos: el modelo obtiene 0,654 nDCG@10 en finna-titles y 0,269 en finna-keywords, por lo que es utilizable para búsqueda de títulos, aunque con menor calidad en consultas de palabras clave sueltas.
- Clasificación y clustering ligero de textos: los embeddings permiten agrupar documentos por similitud o entrenar clasificadores lineales sobre las representaciones, con coste de extracción muy bajo.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en tarea de recuperación, métrica nDCG@10:

| Conjunto de evaluación | nDCG@10 |
|---|---|
| Belebele fi (pregunta → pasaje) | 0,867 |
| Belebele en→fi (pregunta en inglés → pasaje en finlandés) | 0,782 |
| Belebele fi→en (pregunta en finlandés → pasaje en inglés) | 0,788 |
| WebFAQ fi | 0,624 |
| MIRACL fi (corpus reducido) | 0,495 |
| FSLDR fi (consultas dev, 10k distractores) | 0,393 |
| sukkela-questions (natural) | 0,774 |
| sukkela-questions (keywords) | 0,679 |
| finna-keywords | 0,192 |

La model card incluye además una comparativa de búsqueda densa sobre diez conjuntos (media de nDCG@10) y velocidad en CPU:

| Modelo | Tipo | Parámetros | Media nDCG@10 | Documentos/s en CPU |
|---|---|---:|---:|---:|
| naapuri-bge-m3-568M | transformer | 568M | 0,770 | 16 |
| bge-m3 | transformer | 568M | 0,744 | no disponible |
| naapuri-hplt-127M | transformer | 127M | 0,718 | 26 |
| sukkela-33M | estático | 33M | 0,657 | 6.824 |
| sukkela-16M | estático | 16M | 0,643 | 7.888 |
| sukkela-8M | estático | 8M | 0,628 | 7.200 |

Medición de velocidad: 16 hilos de un Intel i9-9920X, textos finlandeses cortos (33 palabras de media), batch 32.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo pesa 66 MB en float32 y 16 MB en int8 y se ejecuta en CPU.
- GPU recomendadas: no aplica. Cualquier GPU sirve, pero no aporta ventaja significativa frente a CPU.
- Cabe en cualquier dispositivo: móvil, Raspberry Pi o navegador; el consumo de memoria es inferior a 100 MB.
- Opciones de despliegue: `model2vec` (`StaticModel.from_pretrained`), `sentence-transformers`, y cualquier entorno Python con CPU; no se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI, que están orientadas a modelos generativos.
- Latencia y throughput: aproximadamente 7.888 documentos por segundo en CPU (16 hilos de Intel i9-9920X, batch 32, textos de 33 palabras), frente a 26 documentos por segundo de naapuri-hplt-127M.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Media nDCG@10 (búsqueda) | Velocidad CPU (docs/s) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| sukkela-16M | estático | 16M | 0,643 | 7.888 | MIT | Hugging Face |
| sukkela-33M | estático | 33M | 0,657 | 6.824 | MIT | Hugging Face |
| sukkela-8M | estático | 8M | 0,628 | 7.200 | MIT | Hugging Face |
| naapuri-hplt-127M | transformer | 127M | 0,718 | 26 | no disponible | Hugging Face |
| naapuri-bge-m3-568M | transformer | 568M | 0,770 | 16 | no disponible | Hugging Face |
| bge-m3 | transformer | 568M | 0,744 | no disponible | no disponible | Hugging Face |

sukkela-16M sacrifica entre 0,075 y 0,127 puntos de nDCG@10 frente a los transformers de la familia naapuri a cambio de dos a tres órdenes de magnitud más de velocidad y un tamaño entre 8 y 35 veces menor. Frente a sus hermanos estáticos, sukkela-33M gana 0,014 puntos de media con el doble de parámetros, mientras que sukkela-16M es el más rápido de los tres.

## Limitaciones y advertencias

- Al ser un modelo estático, la representación es un promedio de embeddings de tokens: pierde el orden de las palabras y las relaciones sintácticas, lo que limita su precisión en consultas complejas o ambiguas.
- Los resultados de benchmarks son declarados por el autor y no están verificados (`verified: false`); conviene reproducirlos en el propio corpus antes de decidir.
- Rendimiento bajo en consultas de palabras clave: 0,192 nDCG@10 en finna-keywords y 0,269 en finna-titles, muy por debajo de los conjuntos de preguntas naturales.
- Cobertura lingüística limitada a finés e inglés; no se han publicado resultados en otros idiomas.
- No hay información sobre datos de entrenamiento, sesgos ni composición del corpus, por lo que no se pueden evaluar sesgos conocidos.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La licencia MIT permite uso comercial sin restricciones conocidas, pero la ausencia de documentación sobre el origen de los datos de entrenamiento impide verificar su procedencia.
- El modelo tiene un uso muy reducido en el Hub (72 descargas, 0 likes), por lo que la comunidad y el soporte son mínimos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuli/sukkela-16M
- Modelo hermano sukkela-33M: https://huggingface.co/samuli/sukkela-33M
- Modelo hermano sukkela-8M: https://huggingface.co/samuli/sukkela-8M
- Transformer naapuri-hplt-127M: https://huggingface.co/samuli/naapuri-hplt-127M
- Transformer naapuri-bge-m3-568M: https://huggingface.co/samuli/naapuri-bge-m3-568M
- Librería model2vec: https://github.com/MinishLab/model2vec
- Sentence Transformers: https://www.sbert.net
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset WebFAQ retrieval: https://huggingface.co/datasets/PaDaS-Lab/webfaq-retrieval
- Dataset MIRACL: https://huggingface.co/datasets/miracl/miracl
- Dataset FSLDR: https://huggingface.co/datasets/TurkuNLP/FSLDR
- Dataset sukkela-questions: https://huggingface.co/datasets/samuli/sukkela-questions
- Dataset finna-keywords: https://huggingface.co/datasets/samuli/finna-keywords
