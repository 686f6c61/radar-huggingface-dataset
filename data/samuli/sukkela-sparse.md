# samuli/sukkela-sparse

## Resumen

sukkela-sparse es un recuperador disperso (sparse retriever) para finlandés desarrollado por samuli, publicado como parte de la familia Sukkela. Se presenta como una alternativa directa a BM25 que, además de coincidir en términos exactos, encuentra documentos que emplean palabras relacionadas: convierte un texto en un vector de pesos sobre un vocabulario de 64.000 tokens (casi todos cero) y puntúa un documento mediante el producto escalar con la consulta. La codificación es una simple búsqueda en tabla.

El modelo se construye a partir de sukkela-33M, un modelo denso de embeddings finlandés, siguiendo el enfoque de shimmer (de Minish) para inglés y el formato `SparseStaticModel` de la librería model2vec. El fichero de pesos ocupa 7,2 MB y se ejecuta íntegramente en CPU, sin necesidad de PyTorch.

Su relevancia radica en que combina la infraestructura de búsqueda de BM25 (índice invertido, consultas que solo tocan los términos de la query) con la capacidad de expansión semántica de un modelo denso. En 16 conjuntos de evaluación de recuperación (13 en finlandés, 3 en inglés o cruzados) obtiene 0,753 de nDCG@10 de media, frente a 0,634 del mejor BM25 finlandés construido por el autor y 0,654 del modelo denso sukkela-33M. El contexto de lectura por documento está limitado a 2.048 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sparse static embeddings (model2vec `SparseStaticModel`); tabla de pesos por token, sin transformer en inferencia |
| Parametros totales | 1.744.529 (pesos en safetensors) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens por documento (aproximadamente 1.000 a 1.500 palabras finlandesas) |
| Tipos de cuantizacion | no disponible (los pesos son estáticos y el fichero ocupa 7,2 MB; no requiere cuantización) |
| Idiomas soportados | finlandés (fi) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería model2vec) |
| Vocabulario | 64.000 tokens |
| Modelo base | samuli/sukkela-33M |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo no es un transformer en tiempo de inferencia: es un conjunto de embeddings estáticos en formato sparse. Cada token del vocabulario (64.000) tiene asociado un peso, y el vector de un documento se construye asignando peso no solo a sus propios tokens, sino también a hasta 80 tokens vecinos cuyos vectores en sukkela-33M presentan una similitud coseno de 0,4 o superior. Por ejemplo, "Asumistukea voi hakea Kelasta." recibe peso también en *asuminen*, *asunto*, *tuki*, *haetaan* y en los términos ingleses *housing*, *support* y *apply*. Los pesos se saturan y se normalizan por longitud del documento, como en BM25.

Las consultas, en cambio, conservan únicamente sus propios tokens, ponderados por su poder informativo. La puntuación es el producto escalar entre vector de consulta y vector de documento, es decir, una suma sobre los tokens compartidos. La expansión semántica reside en el índice, de modo que una búsqueda solo consulta los pocos tokens de la query, igual que BM25. Los hiperparámetros (número de tokens relacionados, umbral de similitud, saturación y normalización por longitud) se ajustaron sobre conjuntos de desarrollo separados. No se especifican en la información disponible el número de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Recuperación de información dispersa (sparse retrieval) sobre documentos en finlandés e inglés.
- Expansión semántica de términos: encuentra documentos con palabras relacionadas o traducciones, no solo coincidencias exactas.
- Codificación de documentos y consultas por separado (`encode_document` y `encode_query`), requisito imprescindible para un uso correcto.
- Puntuación mediante índice invertido, compatible con la infraestructura típica de BM25.
- Ejecución en CPU sin PyTorch, con codificación por búsqueda en tabla.
- Soporte de búsqueda monolingüe en finlandés, monolingüe en inglés y cruzada finlandés-inglés en ambas direcciones.
- Integración con model2vec (`SparseStaticModel`) y con Sentence Transformers (`SparseEncoder`).
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de razonamiento: es exclusivamente un codificador para recuperación.

## Casos de uso

- Motor de búsqueda interno en finlandés: sustituir BM25 en un buscador corporativo manteniendo el índice invertido, ganando capacidad de encontrar documentos con sinónimos y variantes morfológicas (por ejemplo, *asumistuki* frente a *asunto* y *tuki*).
- Recuperación aumentada (RAG) para asistentes en finlandés: usar el modelo como recuperador de pasajes antes de un LLM generador; su coste en CPU y su tamaño de 7,2 MB permiten desplegarlo junto al generador sin GPU adicional.
- Búsqueda cruzada finlandés-inglés: un usuario formula la consulta en inglés y recupera documentación en finlandés (0,837 nDCG@10 en Belebele en→fi) o al revés (0,846 en fi→en), útil en bases de conocimiento bilingües.
- Búsqueda de preguntas frecuentes y soporte al cliente: el modelo obtiene 0,970 nDCG@10 en el conjunto sukkela-questions con consultas naturales y 0,959 con palabras clave, lo que lo hace adecuado para emparejar preguntas de usuarios con respuestas canónicas.
- Recuperación sobre corpus web y FAQ: con 0,696 nDCG@10 en WebFAQ fi, sirve para localizar respuestas en colecciones de preguntas y respuestas de dominio público o de atención ciudadana.
- Búsqueda de documentación larga por pasajes: aunque lee como máximo 2.048 tokens por documento, dividiendo textos largos en fragmentos se puede indexar documentación técnica, jurídica o administrativa y recuperar el pasaje relevante.
- Indexación de bajo coste en entornos con recursos limitados: al ejecutarse en CPU y ocupar 7,2 MB, encaja en servicios edge, contenedores pequeños o pipelines por lotes donde no hay GPU disponible.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (nDCG@10, no verificados de forma independiente):

| Conjunto de evaluación | nDCG@10 |
|---|---|
| Belebele fi (pregunta → pasaje) | 0,942 |
| Belebele en→fi (pregunta en inglés → pasaje en finlandés) | 0,837 |
| Belebele fi→en (pregunta en finlandés → pasaje en inglés) | 0,846 |
| WebFAQ fi | 0,696 |
| MIRACL fi (corpus reducido) | 0,576 |
| FSLDR fi (consultas dev, 10k distractores, documentos completos, primeros 2.048 tokens) | 0,533 |
| sukkela-questions (consultas naturales) | 0,970 |
| sukkela-questions (palabras clave) | 0,959 |
| finna-keywords | 0,211 |
| Media en 16 conjuntos (13 fi, 3 en o cruzados) | 0,753 |

Comparación declarada por el autor: 0,753 de media frente a 0,634 del mejor BM25 finlandés construido y 0,654 del modelo denso sukkela-33M.

## Requisitos de hardware

- VRAM: no requiere GPU; el modelo se ejecuta en CPU.
- Tamaño en disco: 7,2 MB el fichero de pesos; el repositorio ocupa 0,0 GB según Hugging Face.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente.
- Cabe en cualquier GPU consumer, pero no es necesario usarla.
- Opciones de despliegue: model2vec (`model2vec[sparse]==0.12.1`) con `SparseStaticModel`, o Sentence Transformers (`SparseEncoder`, probado con la versión 6.3, requiere `trust_remote_code=True`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en la información proporcionada; la codificación es una búsqueda en tabla y la búsqueda solo consulta los tokens de la query, por lo que el coste es comparable al de BM25.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | Idiomas | Licencia | nDCG@10 de referencia |
|---|---|---|---|---|---|---|
| sukkela-sparse | Sparse estático (model2vec) | 1,74 M | 2.048 tokens | fi, en | MIT | 0,753 (media de 16 conjuntos) |
| sukkela-33M (denso) | Embeddings densos | no disponible | no disponible | fi, en | no disponible | 0,654 (media de 16 conjuntos) |
| BM25 finlandés (construido por el autor) | Léxico | no aplica | no aplica | fi | no aplica | 0,634 (media de 16 conjuntos) |
| shimmer (Minish) | Sparse estático (model2vec) | no disponible | no disponible | en | no disponible | no disponible |

Los datos de sukkela-33M, BM25 y shimmer proceden de la model card de sukkela-sparse; no se dispone de resultados comparables de shimmer en los conjuntos finlandeses.

## Limitaciones y advertencias

- Sesgos: no se documentan sesgos específicos; al derivarse de sukkela-33M y de un vocabulario de 64.000 tokens, hereda las limitaciones de cobertura léxica del modelo base.
- Alucinación: al ser un recuperador y no un generador, no produce texto; el riesgo de recuperar pasajes irrelevantes existe, especialmente en dominios con vocabulario muy específico (finna-keywords obtiene solo 0,211 nDCG@10).
- Límite de contexto: lee como máximo 2.048 tokens por documento (unas 1.000 a 1.500 palabras finlandesas); los documentos más largos deben dividirse en pasajes, lo que puede fragmentar la información.
- Idiomas: solo finlandés e inglés; no hay soporte para castellano ni otras lenguas.
- Uso correcto de la API: es imprescindible usar `encode_query` para consultas y `encode_document` para documentos; mezclar ambos métodos degrada los resultados.
- Licencia MIT: permite uso comercial y modificación, pero conviene conservar el aviso de copyright.
- Resultados no verificados: los benchmarks son declarados por el autor (`verified: false`) y no han sido reproducidos de forma independiente.
- Madurez: el modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuli/sukkela-sparse
- Modelo base sukkela-33M: https://huggingface.co/samuli/sukkela-33M
- shimmer (Minish), inspiración: https://huggingface.co/minishlab/shimmer
- Librería model2vec: https://github.com/MinishLab/model2vec
- Sentence Transformers: https://www.sbert.net
- Conjunto sukkela-questions: https://huggingface.co/datasets/samuli/sukkela-questions
- Conjunto finna-keywords: https://huggingface.co/datasets/samuli/finna-keywords
- Conjunto Belebele: https://huggingface.co/datasets/facebook/belebele
- Conjunto WebFAQ retrieval: https://huggingface.co/datasets/PaDaS-Lab/webfaq-retrieval
- Conjunto MIRACL: https://huggingface.co/datasets/miracl/miracl
- Conjunto FSLDR: https://huggingface.co/datasets/TurkuNLP/FSLDR
