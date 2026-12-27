# samuli/sukkela-sparse

## Resumen
sukkela-sparse es un recuperador disperso (sparse retriever) para finés desarrollado por samuli, concebido como alternativa directa a BM25 que además recupera documentos con vocabulario relacionado. Transforma un texto en un peso por cada uno de los 64.000 tokens de su vocabulario (casi todos nulos) y puntúa el documento mediante el producto escalar con la consulta; la codificación consiste en una simple consulta a tabla, sin red neuronal en inferencia.

Deriva de sukkela-33M (tag v16) y se inspira en shimmer de MinishLab, usando el formato `SparseStaticModel` de model2vec. El fichero de pesos ocupa 7,3 MB, funciona en CPU y está pensado para búsqueda sobre corpus finlandeses y bilingües fi/en, incluyendo consultas cruzadas inglés-finés.

Su relevancia radica en que supera a BM25 en finés sin necesidad de índices de vecinos ni GPU: en 16 conjuntos de evaluación retenidos (13 finlandeses y 3 en inglés o bilingües) promedia 0,753 nDCG@10 frente a 0,634 del mejor BM25 finés y 0,663 del modelo denso sukkela-33M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo estático disperso (model2vec `SparseStaticModel`): lookup de embeddings con expansión a tokens relacionados |
| Parametros totales | 1.755.051 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Máximo 2.048 tokens por documento (unas 1.000-1.500 palabras en finés) |
| Tipos de cuantizacion | No disponible (pesos estáticos, inferencia por tabla de búsqueda) |
| Idiomas soportados | Finés (fi) e inglés (en), incluyendo recuperación cruzada fi↔en |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura es propia de model2vec: un modelo estático que representa cada token mediante un vector fijo obtenido de sukkela-33M, sin Transformer en tiempo de inferencia. Para documentos, cada token se expande a hasta 80 tokens cuyo vector en sukkela-33M tiene coseno igual o superior a 0,4; los pesos se saturan y normalizan por longitud del documento siguiendo el esquema de BM25. Para consultas, se conservan únicamente los tokens propios, ponderados por su carácter informativo. La puntuación final es el producto escalar entre vector de consulta y vector de documento, que equivale a sumar los tokens compartidos. La expansión se materializa en el índice, por lo que la búsqueda solo consulta los pocos tokens de la consulta, igual que BM25 con índice invertido. Los hiperparámetros (número de tokens relacionados, umbral de similitud, saturación y normalización) se ajustaron sobre conjuntos de desarrollo separados.

No se dispone de información sobre el número de tokens de entrenamiento, composición del corpus, uso de RLHF o DPO ni otras innovaciones adicionales fuera de las descritas en la model card.

## Capacidades
- Recuperación de información dispersa mediante índice invertido, compatible con infraestructura tipo BM25.
- Expansión semántica de documentos hacia tokens relacionados, incluyendo traducciones cross-lingüe (por ejemplo, un documento finlandés obtiene peso en tokens en inglés como *housing*, *support* o *apply*).
- Codificación diferenciada de consultas (`encode_query`) y documentos (`encode_document`), necesaria para el funcionamiento correcto.
- Filtrado y puntuación por productos escalares sobre matrices dispersas de scipy.
- Uso en CPU sin PyTorch ni aceleradores GPU.
- Integración con Sentence Transformers vía `SparseEncoder` y con model2vec (`SparseStaticModel`), probado con model2vec 0.12.1 y Sentence Transformers 6.3.
- No dispone de generación de texto, razonamiento, tool calling ni capacidades multimodales; su alcance es exclusivamente la extracción de características y la recuperación.

## Casos de uso
- Búsqueda en corpus finlandeses: sustituir BM25 en un índice invertido existente sin cambios arquitectónicos, obteniendo recuperación de documentos con términos relacionados (por ejemplo, consultas sobre *asumistuki* recuperan documentos que emplean *asunto* o *tuki*).
- Búsqueda bilingüe inglés-finés: consultas en inglés pueden recuperar pasajes en finés con nDCG@10 de 0,839 en Belebele, útil en bases de conocimiento finlandesas con usuarios internacionales.
- Sistemas de preguntas y respuestas sobre documentación técnica: indexar pasajes de hasta 2.048 tokens y recuperar los candidatos mejor puntuados para un lector posterior.
- Búsqueda en catálogos y ficheros bibliográficos (evaluado en finna-keywords, si bien con nDCG@10 de 0,210): adecuado como primera fase cuando se dispone de metadatos en finés.
- Servicios de búsqueda en entornos con recursos limitados: 7,3 MB de pesos y ejecución en CPU permiten desplegar la recuperación dentro de funciones serverless o contenedores pequeños.
- Filtrado previo en pipelines RAG: recuperación de pasajes candidatos con índice invertido y reordenación posterior con un modelo denso o un reranker.
- Análisis de documentación de atención al ciudadano en finés (por ejemplo, guías de prestaciones), donde la terminología muestra variantes léxicas que BM25 no captura.

## Benchmarks y rendimiento
Resultados declarados por el autor (nDCG@10, no verificados):

| Conjunto | nDCG@10 |
|---|---|
| Belebele fi (pregunta → pasaje) | 0,942 |
| Belebele en→fi (pregunta en inglés → pasaje en finés) | 0,839 |
| Belebele fi→en (pregunta en finés → pasaje en inglés) | 0,846 |
| WebFAQ fi | 0,694 |
| MIRACL fi (corpus reducido) | 0,574 |
| FSLDR fi (consultas dev, 10.000 distractores, documentos completos, primeros 2.048 tokens) | 0,538 |
| sukkela-questions (natural) | 0,969 |
| sukkela-questions (palabras clave) | 0,958 |
| finna-keywords | 0,210 |
| Media en 16 conjuntos retenidos (13 fi, 3 en/bilingües) | 0,753 |

Comparación declarada en la model card: 0,753 de media para sukkela-sparse, 0,634 para el mejor BM25 finés construido por el autor y 0,663 para el modelo denso sukkela-33M.

## Requisitos de hardware
- No requiere GPU: la inferencia es una consulta a tabla y el proceso completo corre en CPU.
- Memoria principal: el fichero de pesos es de 7,3 MB; el consumo dominado por el índice invertido del corpus, no por el modelo.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier equipo, incluidos portátiles y entornos serverless con límites estrictos de memoria.
- Opciones de despliegue: model2vec (`pip install "model2vec[sparse]==0.12.1"`) con `SparseStaticModel`; Sentence Transformers con `SparseEncoder` y `trust_remote_code=True`; integrable en infraestructura de índice invertido tipo Lucene/Elasticsearch/BM25 por su estructura dispersa.
- Latencia y throughput: no se han publicado cifras concretas; el autor indica que la codificación es una consulta a tabla y que la búsqueda solo toca los tokens de la consulta, como BM25.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | nDCG@10 (media) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| sukkela-sparse | Disperso estático (fi/en) | 1.755.051 | 2.048 tokens | 0,753 (16 conjuntos del autor) | MIT | Hugging Face (94 descargas) |
| sukkela-33M (denso) | Denso estático (model2vec) | No disponible | No disponible | 0,663 (mismos conjuntos) | No disponible | Hugging Face |
| BM25 finés (construido por el autor) | Léxico | No aplica | No aplica | 0,634 (mismos conjuntos) | No aplica | Implementación propia |
| shimmer (MinishLab) | Disperso estático (en) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos comparativos adicionales con otros recuperadores finlandeses en la información proporcionada.

## Limitaciones y advertencias
- Lee como máximo los primeros 2.048 tokens de cada documento (aproximadamente 1.000-1.500 palabras en finés); los documentos más largos deben trocearse en pasajes o el resto se ignora.
- Los resultados son declarados por el autor y figuran como no verificados; algunos conjuntos son propios (sukkela-questions, finna-keywords), lo que puede favorecer al modelo.
- Rendimiento bajo en finna-keywords (0,210 nDCG@10) y limitado en MIRACL fi con corpus reducido (0,574) y FSLDR (0,538): conviene validar en el dominio objetivo antes de producción.
- Orientado principalmente al finés; el inglés aparece sobre todo en contextos bilingües y como expansión de tokens finlandeses.
- Al ser un modelo estático con expansión léxica, no captura negación, orden de palabras ni razonamiento composicional; puede recuperar documentos con términos relacionados pero semánticamente divergentes.
- Riesgo de falsos positivos por la expansión a hasta 80 tokens relacionados: términos polisémicos pueden activar pesos en documentos no pertinentes.
- La licencia MIT permite uso comercial sin restricciones conocidas, siempre que se conserve el aviso de copyright.
- Requiere usar `encode_query` y `encode_document` de forma diferenciada; emplear la función equivocada degrada la calidad de recuperación.
- No realización de generación ni razonamiento: no sustituye a un LLM en tareas de respuesta, solo aporta recuperación.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/samuli/sukkela-sparse
- Modelo base: https://huggingface.co/samuli/sukkela-33M
- Inspiración (shimmer, MinishLab): https://huggingface.co/minishlab/shimmer
- Biblioteca model2vec: https://github.com/MinishLab/model2vec
- Sentence Transformers: https://www.sbert.net
