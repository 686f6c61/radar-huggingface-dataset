# tkhshtsh0917/astilbe-ja-310m

## Resumen

astilbe-ja-310m es un modelo de recuperación de información (retrieval) en japonés basado en representaciones multi-vectoriales. Lo desarrolla el usuario de Hugging Face tkhshtsh0917 dentro del proyecto astilbe, y se distribuye bajo licencia Apache 2.0. A diferencia de un encoder denso clásico, produce un vector de 128 dimensiones por token y puntúa la relevancia mediante interacción tardía (late interaction) al estilo ColBERT (MaxSim), lo que permite un reranking más fino sin necesidad de un segundo modelo.

El modelo parte del encoder `cl-nagoya/ruri-v3-pt-310m` (ModernBERT, 314.611.968 parámetros) y se afina con destilación de las puntuaciones de `cl-nagoya/ruri-v3-reranker-310m` sobre 75.136 filas de consulta, un positivo y cuatro negativos. Está pensado para búsqueda y reranking en japonés, con una ventana de entrenamiento de 512 tokens que el autor extiende a 8.192 tokens en inferencia.

Su relevancia actual reside en que, según las cifras publicadas por el autor, supera al modelo denso `ruri-v3-310m` en la media de las 16 tareas de JMTEB-lite (0,771 frente a 0,757 a 512 tokens; 0,818 frente a 0,776 a 8.192 tokens), con una mejora especialmente marcada en documentos largos (MultiLongDoc pasa de 0,300 a 0,725). Se carga directamente con Sentence Transformers sin `trust_remote_code`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer (ModernBERT, heredado de `cl-nagoya/ruri-v3-pt-310m`) con salida multi-vectorial (un vector de 128 dimensiones por token) y puntuación por late interaction (MaxSim, estilo ColBERT) |
| Parametros totales | 314.611.968 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Entrenado a 512 tokens; en inferencia admite hasta 8.192 tokens mediante `model[0].document_length = 8192`. Las consultas se leen hasta 256 tokens |
| Tipos de cuantizacion | No se documentan formatos de cuantizacion de pesos; el autor reporta cuantizacion a 4 bits de los vectores dentro de un índice PLAID (18 % de los bytes de vectores float16, con una pérdida de 0,003 a 512 tokens y 0,007 en documentos largos) |
| Idiomas soportados | Japonés (ja) exclusivamente |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; librería `sentence-transformers` (>= 6.3) con `MultiVectorEncoder` |

## Arquitectura y entrenamiento

El modelo hereda el backbone encoder de `cl-nagoya/ruri-v3-pt-310m`, un ModernBERT de 310M parámetros, y añade una cabeza multi-vectorial que emite 128 dimensiones por token. La similitud entre consulta y documento se calcula con MaxSim (interacción tardía), de modo que cada token de la consulta se compara con todos los del documento y se agrega el máximo. `encode_query` y `encode_document` insertan automáticamente los prefijos `検索クエリ: ` y `検索文書: `. Para reducir el tamaño del índice, el autor documenta `HierarchicalTokenPooling(pool_factor=2, num_protected_tokens=4)`, que protege los cuatro primeros tokens (token de inicio y prompt de documento) porque, con el valor por defecto de 1, el pooling a un tercio de vectores degrada la media 0,060 en lugar de 0,010.

El entrenamiento es una destilación de las puntuaciones de `cl-nagoya/ruri-v3-reranker-310m` sobre 75.136 filas compuestas por una consulta, un positivo y cuatro negativos. Los datos provienen de `cl-nagoya/ruri-v3-dataset-ft` (preguntas y respuestas sobre Wikipedia: `auto-wiki-qa-nemotron`, `jsquad`, `jaquad`, `mkqa`), `hpprc/mqa-ja` y `hotchpotch/JFWIR`. El autor indica que ninguna fila de afinado contiene texto derivado de MS MARCO, que Mr. TyDi y MIRACL figuran entre las fuentes de entrenamiento (por lo que las métricas en esas tareas no son independientes del entrenamiento) y que también incluye preguntas tipo cuestionario, como en Jaqket. Estas son las ponderaciones de la versión 0.2.0; el autor advierte de que un índice construido con la versión 0.1.0 debe reconstruirse.

## Capacidades

- Generación de embeddings multi-vectoriales por token (128 dimensiones por token) para recuperación y reranking en japonés.
- Puntuación por late interaction (MaxSim) entre consulta y documento, utilizable como reranker de precisión sobre candidatos de una primera fase.
- Ventana de contexto extensible: 512 tokens por defecto en documentos, ampliable a 8.192 en inferencia; consultas hasta 256 tokens.
- Prefijos de tarea automáticos para consulta y documento (no hay que añadirlos manualmente al texto).
- Compresión de vectores mediante `HierarchicalTokenPooling` con protección de los cuatro primeros tokens.
- Compatible con índices PLAID y con cuantización de vectores a 4 bits.
- No dispone de generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multimodales (visión o audio): es exclusivamente un modelo de extracción de características.

## Casos de uso

- Búsqueda documental en japonés sobre corpus medianos: se indexan documentos cortos (hasta 512 tokens) con un vector de 128 dimensiones por token y se recupera con MaxSim; el modelo supera al denso `ruri-v3-310m` en la media de recuperación de JMTEB-lite (0,748 frente a 0,738).
- Reranking de precisión en un pipeline de dos fases: una primera etapa (por ejemplo, densa o BM25) selecciona de 20 a 50 candidatos y astilbe-ja-310m los reordena; el autor recomienda este patrón para corpus grandes y documenta una media de 0,820 en las 5 tareas de reranking a 512 tokens.
- Búsqueda sobre documentos largos (informes, artículos, patentes): configurando `model[0].document_length = 8192` se pasa de 0,300 a 0,725 en MultiLongDoc, frente al 0,440 del modelo denso base.
- Búsqueda de preguntas y respuestas sobre Wikipedia japonesa: con 0,815 en Jaqket (lite) a 8.192 tokens frente a 0,733 del denso, resulta adecuado para asistentes que localizan pasajes de origen antes de pasar el texto a un LLM.
- Sistemas internos de recuperación de conocimiento (FAQ técnicas, boletines corporativos, publicaciones): 0,977 en NLP Journal title-intro y 0,990 en abs-intro a 8.192 tokens muestran solidez en emparejamiento título-resumen-introducción.
- Reranking de resultados de búsqueda web a escala: con cuantización a 4 bits en PLAID, el índice ocupa el 18 % de los bytes de vectores float16, a cambio de perder 0,003 a 512 tokens y 0,007 en documentos largos.
- Recuperación multilingüe hacia documentos japoneses: el modelo solo procesa japonés, pero encaja como etapa final en pipelines MIRACL, donde obtiene 0,760 frente a 0,705 del denso (lite, 512 tokens), siempre que la consulta se traduzca previamente al japonés.
- Reranking de búsqueda de comercio electrónico: puntuación directa de relevancia consulta-producto para listados japoneses (documentado en ESCI reranking: 0,830 a 512 y 8.192 tokens).

## Benchmarks y rendimiento

Resultados nDCG@10 a JMTEB-lite publicados por el autor, comparados con `cl-nagoya/ruri-v3-310m` (un único run por modelo; en negrita, ventaja superior a 0,02):

| Tarea | astilbe 512 | ruri-v3-310m 512 | astilbe 8.192 | ruri-v3-310m 8.192 |
|---|---:|---:|---:|---:|
| Jaqket (lite) | 0,745 | 0,739 | **0,815** | 0,733 |
| Mr. TyDi (lite) | **0,664** | 0,622 | **0,666** | 0,622 |
| JaGovFaqs | 0,742 | **0,773** | 0,742 | **0,773** |
| NLP Journal title-abs | 0,986 | 0,979 | 0,986 | 0,979 |
| NLP Journal title-intro | **0,901** | 0,873 | 0,977 | 0,965 |
| NLP Journal abs-intro | 0,953 | 0,947 | 0,990 | 0,990 |
| NLP Journal abs-article | 0,953 | 0,949 | 0,997 | 0,996 |
| JaCWIR (lite) | **0,938** | 0,840 | **0,938** | 0,840 |
| MIRACL (lite) | **0,760** | 0,705 | **0,760** | 0,706 |
| Mintaka | 0,287 | **0,336** | 0,287 | **0,336** |
| MultiLongDoc | 0,300 | **0,359** | **0,725** | 0,440 |
| ESCI, reranking | 0,830 | 0,839 | 0,830 | 0,839 |
| JQaRA (lite), reranking | **0,722** | 0,699 | **0,722** | 0,699 |
| JaCWIR (lite), reranking | **0,950** | 0,876 | **0,950** | 0,876 |
| MIRACL, reranking | **0,713** | 0,684 | **0,713** | 0,684 |
| MultiLongDoc, reranking | 0,887 | 0,888 | **0,985** | 0,935 |
| Media, 11 de recuperación | 0,748 | 0,738 | **0,808** | 0,762 |
| Media, 5 de reranking | **0,820** | 0,797 | **0,840** | 0,807 |
| Media, 16 tareas | 0,771 | 0,757 | **0,818** | 0,776 |

Notas del autor sobre la medición: con tres semillas de entrenamiento distintas, la media de las tareas de recuperación varió 0,008 a 512 tokens y MultiLongDoc hasta 0,057. A 512 tokens, la ventaja procede de JaCWIR (sin sus dos tareas los modelos están igualados); a 8.192, más de la mitad de la ventaja en recuperación procede de MultiLongDoc. Los modelos se entrenaron con datos distintos y Mr. TyDi, MIRACL y preguntas de cuestionario (Jaqket) están entre las fuentes de entrenamiento.

## Requisitos de hardware

- VRAM estimada: el modelo tiene 314.611.968 parámetros; en fp16 los pesos ocupan unos 0,63 GB, más activaciones y el overhead de los vectores por token. Debe añadirse aparte la memoria del índice vectorial, que en este modelo es mayor que la de un denso: a 512 tokens, entre 2 y 85 veces los bytes de un modelo denso según la longitud de los documentos.
- GPU recomendadas: al tratarse de un encoder de 0,3B, cabe en GPU de consumo con holgura; el cuello de botella real es el almacenamiento y la búsqueda en el índice PLAID, no la VRAM de inferencia.
- Puede ejecutarse en GPU de consumo (por ejemplo, RTX 3090, RTX 4090 e inferiores con memoria suficiente para los lotes) y en CPU para cargas pequeñas o pruebas; no se publican cifras de latencia ni throughput en la información disponible.
- Opciones de despliegue: `sentence-transformers` >= 6.3 con `MultiVectorEncoder`, Text Embeddings Inference (etiqueta `text-embeddings-inference` en el repositorio), endpoints compatibles de Hugging Face, e índices PLAID para búsqueda a escala. No se menciona soporte de GGUF, llama.cpp ni Ollama.
- Integración: no requiere `trust_remote_code`; basta con Sentence Transformers.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Contexto | Media 16 tareas JMTEB-lite (512 / 8.192) | Licencia |
|---|---|---:|---|---:|---|
| astilbe-ja-310m (este) | 310M | multi-vector ColBERT (late interaction) | 512 entrenado, 8.192 en inferencia | 0,771 / 0,818 | Apache 2.0 |
| cl-nagoya/ruri-v3-310m | 310M | denso | 512 (ampliable) | 0,757 / 0,776 | no disponible en la información proporcionada |
| cl-nagoya/ruri-v3-reranker-310m | 310M | reranker cross-encoder | no disponible | no disponible | no disponible en la información proporcionada |

El modelo base de preentrenamiento es `cl-nagoya/ruri-v3-pt-310m`, del que astilbe hereda el encoder. No se han indicado en la información disponible otros modelos comparables con resultados en JMTEB-lite.

## Limitaciones y advertencias

- Solo japonés: no soporta consultas ni documentos en otros idiomas.
- Inferior al modelo denso en tres escenarios concretos: FAQ gubernamentales (JaGovFaqs, 0,742 frente a 0,773), documentos que consisten únicamente en un nombre (Mintaka, 0,287 frente a 0,336) y documentos largos truncados a 512 tokens (MultiLongDoc, 0,300 frente a 0,359).
- Índice más grande: a 512 tokens ocupa entre 2 y 85 veces los bytes de un modelo denso según la longitud de los documentos; hay que planificar almacenamiento y latencia de búsqueda en consecuencia.
- Riesgo de contaminación de benchmarks: Mr. TyDi, MIRACL y preguntas de cuestionario (Jaqket) proceden del entrenamiento, de modo que sus resultados no son una medida independiente de generalización.
- Varianza entre semillas: 0,008 en la media de recuperación a 512 tokens y hasta 0,057 en MultiLongDoc, según el autor; las comparativas se basan en un solo run por modelo.
- Al usar `HierarchicalTokenPooling`, es obligatorio proteger los cuatro primeros tokens con `num_protected_tokens=4`; con el valor por defecto (1) la degradación de la media pasa de 0,010 a 0,060.
- Versiones de índice: las ponderaciones corresponden a la versión 0.2.0; un índice construido con la 0.1.0 debe reconstruirse.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene verificar las licencias de los datasets de entrenamiento citados (`mkqa` CC BY 3.0, `jsquad` CC BY-SA 4.0, `jaquad` CC BY-SA 3.0) si se redistribuyen datos derivados.
- No es un modelo generativo: no debe usarse para tareas de generación de texto, razonamiento ni tool calling.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/astilbe-ja-310m
- Repositorio de código (astilbe v1.0.0): https://github.com/tkhshtsh0917/astilbe/tree/v1.0.0
- Documentación: https://tkhshtsh0917.github.io/astilbe/
- Guía de primera fase de recuperación: https://tkhshtsh0917.github.io/astilbe/guides/first-stage/
- Guía de compresión de vectores: https://tkhshtsh0917.github.io/astilbe/guides/compression/
- Evaluación en detalle: https://huggingface.co/tkhshtsh0917/astilbe-ja-310m/blob/main/docs/evaluation.md
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-pt-310m
- Modelo denso comparado: https://huggingface.co/cl-nagoya/ruri-v3-310m
- Reranker profesor (destilación): https://huggingface.co/cl-nagoya/ruri-v3-reranker-310m
- Dataset `cl-nagoya/ruri-v3-dataset-ft`: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft
- Versión anterior de pesos (v0.1.0): https://huggingface.co/tkhshtsh0917/astilbe-ja-310m/tree/v0.1.0
