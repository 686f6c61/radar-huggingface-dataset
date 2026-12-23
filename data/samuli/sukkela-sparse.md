# samuli/sukkela-sparse

## Resumen

sukkela-sparse es un recuperador disperso (sparse retriever) para finés desarrollado por samuli, publicado bajo licencia MIT. Se presenta como una alternativa directa a la búsqueda por palabras clave BM25 que, además de coincidencias exactas, encuentra documentos que emplean términos relacionados. Convierte un texto en un vector de pesos sobre un vocabulario de 64.000 tokens, casi todos nulos, y puntúa un documento mediante el producto escalar con la consulta.

El modelo se construye a partir de sukkela-33M, siguiendo la idea de shimmer de Minish (versión inglesa de blink-8M), y se distribuye en el formato `SparseStaticModel` de model2vec. El archivo del modelo ocupa 7,3 MB y se ejecuta en CPU: la codificación es una simple búsqueda en tabla, sin necesidad de PyTorch. Está pensado para índices invertidos, de modo que una búsqueda solo consulta los pocos tokens de la consulta, igual que BM25.

Su relevancia actual radica en que ofrece recuperación semántica ligera y desplegable en entornos con recursos mínimos. En 16 conjuntos de búsqueda reservados (13 en finés, 3 en inglés o multilingües) obtiene una media de 0,753 nDCG@10, frente a 0,634 del mejor BM25 en finés y 0,655 del modelo denso sukkela-33M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo estático disperso (model2vec `SparseStaticModel`), codificación por tabla de búsqueda |
| Parametros totales | 1.755.051 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens por documento (aproximadamente 1.000-1.500 palabras en finés) |
| Tipos de cuantizacion | no disponible (el modelo es estático y ya ocupa 7,3 MB) |
| Idiomas soportados | finés (fi), inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato `SparseStaticModel` de model2vec) |

## Arquitectura y entrenamiento

sukkela-sparse no es un transformer generativo, sino un codificador estático disperso derivado de sukkela-33M. Cada documento reparte su peso entre tokens relacionados: cada token se enlaza con hasta 80 tokens cuyos vectores en sukkela-33M tienen una similitud coseno de 0,4 o superior. Por ejemplo, la frase "Asumistukea voi hakea Kelasta" también recibe peso en términos como *asuminen*, *asunto*, *tuki*, *haetaan* y los ingleses *housing*, *support* y *apply*. Los pesos se saturan y se normalizan por longitud de documento, como en BM25.

Las consultas conservan únicamente sus propios tokens, ponderados según su informatividad. La puntuación es el producto escalar de ambos vectores, es decir, la suma sobre los tokens compartidos. Como la expansión reside en el índice, la búsqueda solo consulta los pocos tokens de la consulta, lo que permite usar un índice invertido convencional. Los hiperparámetros (número de tokens relacionados, umbral de similitud, saturación y normalización por longitud) se ajustaron en conjuntos de desarrollo separados. No se dispone de datos sobre el volumen de tokens de entrenamiento ni sobre el uso de RLHF o DPO.

## Capacidades

- Recuperación de información dispersa en finés e inglés, con expansión semántica a términos relacionados.
- Codificación de consultas y documentos por separado (`encode_query` y `encode_document`).
- Puntuación mediante producto escalar sobre índices invertidos, compatible con BM25.
- Búsqueda cross-lingual entre inglés y finés (consultas en un idioma sobre pasajes en el otro).
- Ejecución en CPU sin PyTorch, con integración en model2vec y Sentence Transformers (`SparseEncoder`).
- No dispone de generación de texto, razonamiento, tool calling ni capacidades multimodales.

## Casos de uso

- Búsqueda en catálogos y portales públicos finlandeses: el modelo sustituye a BM25 en un índice invertido existente y añade coincidencias por términos relacionados, con un archivo de 7,3 MB y ejecución en CPU.
- Recuperación cross-lingual inglés-finés: permite que una consulta en inglés recupere pasajes en finés (0,839 nDCG@10 en Belebele en→fi) en sistemas de documentación bilingües.
- Preguntas y respuestas sobre corpus documentales: con 0,942 nDCG@10 en Belebele fi, es adecuado para localizar el pasaje que responde a una pregunta antes de pasarlo a un modelo generativo.
- Búsqueda de palabras clave sobre documentos largos: en el conjunto finna-keywords obtiene 0,210 nDCG@10, por lo que conviene usarlo con consultas naturales o palabras clave bien definidas y documentos troceados en pasajes de hasta 2.048 tokens.
- Sistemas de recuperación en entornos sin GPU: al codificar por tabla de búsqueda y ocupar 7,3 MB, puede desplegarse en servidores modestos o en el borde.
- Filtrado previo en pipelines RAG: como primera etapa de recuperación sobre índices invertidos, reduce el número de candidatos que se envían a un reordenador denso o a un LLM.
- Búsqueda en archivos y bases de conocimiento internas: la integración con model2vec y Sentence Transformers facilita incorporarlo a pipelines existentes de Python sin dependencias pesadas.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados) en tareas de recuperación, métrica nDCG@10:

| Conjunto | nDCG@10 |
|---|---|
| Belebele fi (pregunta → pasaje) | 0,942 |
| Belebele en→fi (pregunta en inglés → pasaje en finés) | 0,839 |
| Belebele fi→en (pregunta en finés → pasaje en inglés) | 0,846 |
| WebFAQ fi | 0,694 |
| MIRACL fi (corpus reducido) | 0,574 |
| FSLDR fi (consultas dev, 10k distractores, documentos completos, primeros 2.048 tokens) | 0,538 |
| sukkela-questions (natural) | 0,969 |
| sukkela-questions (keywords) | 0,958 |
| finna-keywords | 0,210 |
| Media en 16 conjuntos reservados (13 fi, 3 en/cross-lingual) | 0,753 |

Referencias comparativas indicadas por el autor: 0,634 para el mejor BM25 en finés y 0,655 para el modelo denso sukkela-33M.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo ocupa 7,3 MB y se ejecuta en CPU.
- GPU recomendadas: no aplica; cualquier CPU es suficiente.
- Cabe en cualquier equipo, incluidos dispositivos de gama baja, por su tamaño y su codificación por tabla de búsqueda.
- Opciones de despliegue: model2vec (`model2vec[sparse]==0.12.1`) y Sentence Transformers (`SparseEncoder`, probado con la versión 6.3). No se indica soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput: no disponibles; el autor solo indica que la codificación es una búsqueda en tabla y que la búsqueda consulta únicamente los tokens de la consulta.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|---|
| sukkela-sparse | Disperso estático (finés/inglés) | 1.755.051 | 2.048 tokens | MIT | 0,753 nDCG@10 de media en 16 conjuntos |
| sukkela-33M | Denso estático (finés) | no disponible | no disponible | no disponible | 0,655 nDCG@10 según el autor |
| BM25 en finés | Léxico | no aplica | no aplica | no aplica | 0,634 nDCG@10 según el autor |
| shimmer (Minish) | Disperso estático (inglés) | no disponible | no disponible | no disponible | Inspiración del modelo; construido desde blink-8M |

## Limitaciones y advertencias

- Solo cubre finés e inglés; no hay soporte para otros idiomas.
- Lee como máximo 2.048 tokens por documento (unas 1.000-1.500 palabras en finés); los documentos más largos deben dividirse en pasajes.
- Rendimiento bajo en consultas de palabras clave sobre finna-keywords (0,210 nDCG@10), muy inferior al de consultas naturales.
- Los resultados de benchmarks son declarados por el autor y no están verificados.
- Al ser un modelo estático sin generación, no puede resolver tareas de razonamiento, resumen ni respuesta directa.
- No se dispone de información sobre sesgos, riesgo de alucinación (limitado a la recuperación) ni datos de entrenamiento.
- Licencia MIT: permite uso comercial sin restricciones conocidas, aunque conviene revisar la licencia del modelo base sukkela-33M, que no se detalla en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuli/sukkela-sparse
- Modelo base: https://huggingface.co/samuli/sukkela-33M
- Repositorio model2vec: https://github.com/MinishLab/model2vec
- Modelo shimmer (inspiración): https://huggingface.co/minishlab/shimmer
- Sentence Transformers: https://www.sbert.net
- Conjunto sukkela-questions: https://huggingface.co/datasets/samuli/sukkela-questions
- Conjunto finna-keywords: https://huggingface.co/datasets/samuli/finna-keywords
