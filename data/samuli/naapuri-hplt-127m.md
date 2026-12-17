# samuli/naapuri-hplt-127M

## Resumen

naapuri-hplt-127M es un modelo de embeddings de frases en finés orientado a búsqueda densa, desarrollado por el usuario samuli y construido mediante fine-tuning de HPLT BERT 2.0 Finnish (HPLT/hplt_bert_base_2_0_fin-Latn). Convierte consultas y documentos en vectores de 768 dimensiones de forma que textos con significado similar quedan próximos en el espacio vectorial. El nombre proviene del finés "naapuri" (vecino), en referencia a la búsqueda del vecino más cercano.

El modelo tiene 127,5 millones de parámetros, 12 capas y una ventana de lectura de 512 tokens (aproximadamente 280 palabras en finés). Su relevancia actual radica en que ofrece un equilibrio entre precisión y coste computacional: alcanza un nDCG@10 medio de 0,764 en 13 conjuntos de evaluación en finés, superando a modelos multilingües más grandes como multilingual-e5-base (278M, 0,741) o gte-multilingual-base (305M, 0,738), y quedando por encima de EmbeddingGemma 2 (744M, 0,680) o Qwen3-Embedding-0.6B (596M, 0,654).

Está publicado bajo licencia Apache 2.0, con pesos en safetensors y exportación ONNX, y se integra con la librería sentence-transformers. Su público objetivo son equipos que construyen sistemas de búsqueda, recuperación aumentada (RAG) o similitud semántica sobre corpus en finés y, en menor medida, bilingües finés-inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT de 12 capas (transformer encoder bidireccional), salida de 768 dimensiones |
| Parametros totales | 127.507.200 (127,5M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens (unos 280 palabras en finés) |
| Tipos de cuantizacion | No disponible (el repo incluye exportación ONNX; no se detallan tipos de cuantización) |
| Idiomas soportados | Finés (fi) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo es un BERT base de 12 capas y 127,5 millones de parámetros derivado de HPLT BERT 2.0 Finnish, un modelo de lenguaje enmascarado entrenado por el proyecto HPLT sobre grandes volúmenes de texto en finés. La arquitectura requiere código propio del modelo base, por lo que es necesario cargarlo con `trust_remote_code=True` en sentence-transformers. Las consultas y los documentos se codifican de la misma forma, sin prefijos diferenciados, y la salida es un vector de 768 dimensiones por texto.

El fine-tuning se realizó para tareas de recuperación densa en finés, según la model card ("Fine-tuned fr...", texto truncado en la información disponible). Los datos concretos de entrenamiento (número de tokens, composición del dataset, uso de pérdidas contrastivas, hard negatives o destilación) no están disponibles en la información proporcionada. Tampoco se detallan innovaciones técnicas adicionales como decodificación especulativa o atención lineal; el modelo es un encoder estándar de atención completa.

## Capacidades

- Generación de embeddings de frases y documentos de 768 dimensiones para similitud semántica y búsqueda densa.
- Recuperación de pasajes y respuestas en finés (evaluado en Belebele, WebFAQ, MIRACL reducido, FSLDR y otros).
- Búsqueda bilingüe finés-inglés: preguntas en inglés recuperan pasajes en finés y viceversa (Belebele en→fi y fi→en).
- Similitud de paráfrasis (corpus de paráfrasis de Turku).
- Búsqueda en dominios especializados: textos legales (Finlex), registros bibliográficos y de archivo (Finna) y preguntas del Parlamento finés (sukkela-questions).
- Codificación de consultas naturales, por palabras clave y parafraseadas, sin necesidad de prefijos distintos.
- No es un modelo generativo: no produce texto, no tiene tool calling, ni modo de razonamiento, ni capacidades multimodales.

## Casos de uso

- Búsqueda semántica en sitios web y portales en finés: el modelo codifica las consultas de los usuarios y los documentos indexados en vectores de 768 dimensiones, permitiendo recuperar resultados por significado y no solo por coincidencia léxica, con un nDCG@10 de 0,764 de media en los conjuntos evaluados.
- RAG sobre documentación corporativa o administración pública finlandesa: con 512 tokens de ventana se indexan fragmentos de normativa (Finlex) y actas parlamentarias; el modelo obtiene 0,722 en consultas legales en lenguaje natural y 0,868 en preguntas naturales sobre el Parlamento.
- Atención al cliente y FAQ automatizadas: en el conjunto WebFAQ (7.355 preguntas) logra 0,770, por lo que puede emparejar preguntas de usuarios con respuestas de una base de conocimiento en finés.
- Búsqueda bilingüe finés-inglés: equipos que mantienen documentación en inglés pero atienden consultas en finés pueden usar el mismo índice vectorial; el modelo obtiene 0,764 en preguntas inglesas recuperando pasajes finlandeses y 0,829 en el sentido inverso.
- Búsqueda en catálogos bibliográficos y de archivo: con 0,796 en títulos de Finna, es adecuado para sistemas de descubrimiento que emparejan títulos con registros de bibliotecas y archivos.
- Deduplicación y agrupación de textos: la similitud de paráfrasis (0,855 en el corpus de Turku) permite detectar noticias duplicadas, reclamaciones repetidas o documentos casi idénticos en corpus finlandeses.
- Clasificación y enrutamiento por similitud: los embeddings pueden alimentar clasificadores ligeros (k-NN, regresión logística) para enrutar tickets o moderar contenido sin entrenar un modelo grande.
- Búsqueda sobre documentos largos con ventanas solapadas: para textos que superan los 512 tokens, se dividen en fragmentos solapados y se indexan por separado; el modelo obtiene 0,393 en FSLDR (consulta contra documento web largo), el mejor resultado de la comparativa.

## Benchmarks y rendimiento

Resultados de búsqueda densa medidos en nDCG@10 (mayor es mejor), documentos leídos hasta 512 tokens, ejecutados por el autor con el mismo script y los prompts propios de cada modelo:

| Modelo | Parametros | Media | Belebele | Belebele en | Belebele en→fi | Belebele fi→en | MIRACL* | WebFAQ | FSLDR* | Paraphrase | Finlex lay | Finna titles | SQ natural | SQ keywords | SQ paraphrased |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| naapuri-bge-m3-568M | 568M | 0,825 | 0,943 | 0,960 | 0,932 | 0,921 | 0,765 | 0,800 | 0,361 | 0,913 | 0,708 | 0,792 | 0,933 | 0,903 | 0,795 |
| bge-m3 | 568M | 0,801 | 0,933 | 0,956 | 0,915 | 0,905 | 0,774 | 0,799 | 0,338 | 0,901 | 0,690 | 0,749 | 0,888 | 0,835 | 0,726 |
| **naapuri-hplt-127M** | 127M | **0,764** | **0,908** | **0,831** | **0,764** | **0,829** | **0,592** | **0,770** | **0,393** | **0,855** | **0,722** | **0,796** | **0,868** | **0,870** | **0,739** |
| multilingual-e5-base | 278M | 0,741 | 0,917 | 0,958 | 0,878 | 0,795 | 0,734 | 0,761 | 0,310 | 0,833 | 0,495 | 0,679 | 0,848 | 0,789 | 0,631 |
| gte-multilingual-base | 305M | 0,738 | 0,897 | 0,946 | 0,892 | 0,854 | 0,736 | 0,702 | 0,293 | 0,812 | 0,626 | 0,685 | 0,814 | 0,741 | 0,596 |
| multilingual-e5-small | 118M | 0,694 | 0,883 | 0,949 | 0,777 | 0,691 | 0,730 | 0,713 | 0,284 | 0,754 | 0,460 | 0,656 | 0,842 | 0,758 | 0,519 |
| EmbeddingGemma 2 | 744M† | 0,680 | 0,884 | 0,946 | 0,893 | 0,841 | 0,704 | 0,693 | 0,271 | 0,672 | 0,412 | 0,651 | 0,721 | 0,705 | 0,446 |
| sukkela-33M (estatico) | 33M | 0,678 | 0,884 | 0,883 | 0,799 | 0,810 | 0,499 | 0,632 | 0,406 | 0,783 | 0,429 | 0,670 | 0,799 | 0,689 | 0,535 |
| Qwen3-Embedding-0.6B | 596M | 0,654 | 0,855 | 0,958 | 0,799 | 0,659 | 0,703 | 0,678 | 0,278 | 0,703 | 0,417 | 0,628 | 0,750 | 0,694 | 0,375 |
| snowflake-arctic-embed-m-v2.0 | 305M | 0,597 | 0,773 | 0,950 | 0,729 | 0,543 | 0,690 | 0,638 | 0,224 | 0,677 | 0,393 | 0,624 | 0,628 | 0,587 | 0,302 |
| granite-embedding-107m-multilingual | 107M | 0,541 | 0,726 | 0,922 | 0,752 | 0,627 | 0,657 | 0,582 | 0,185 | 0,639 | 0,209 | 0,517 | 0,522 | 0,471 | 0,224 |

Composición de los conjuntos de evaluación:

| Conjunto | Consultas | Tarea |
|---|---:|---|
| Belebele | 900 | pregunta → pasaje (finés) |
| Belebele en | 900 | lo mismo en inglés |
| Belebele en→fi | 900 | pregunta en inglés → pasaje en finés |
| Belebele fi→en | 900 | pregunta en finés → pasaje en inglés |
| MIRACL* | 1.000 | pregunta humana → párrafo de Wikipedia |
| WebFAQ | 7.355 | pregunta de FAQ → respuesta |
| FSLDR* | 225 | consulta → documento web largo |
| Paraphrase | 6.651 | frase → su paráfrasis (corpus de paráfrasis de Turku) |
| Finlex lay | 90 | pregunta en lenguaje natural → texto legal |
| Finna titles | 1.500 | título → registro de biblioteca o archivo (interno) |
| SQ natural | 325 | pregunta → pasaje legal o parlamentario (sukkela-questions) |
| SQ keywords | 323 | lo mismo, consultas por palabras clave |
| SQ paraphrased | 318 | lo mismo, preguntas parafraseadas |

Notas de la model card: † EmbeddingGemma 2 cuenta sus partes de imagen y audio; la búsqueda de texto usa menos parámetros. \* MIRACL usa un corpus reducido, no los 1,9 millones de pasajes oficiales. FSLDR usa las consultas de desarrollo, sus documentos y 10.000 documentos aleatorios adicionales. Las consultas de sukkela-questions (SQ) fueron escritas por un LLM con un estilo cercano a los datos de entrenamiento, lo que puede favorecer a este modelo.

Comparativa de velocidad (16 hilos de un Intel i9-9920X, textos cortos en finés de 33 palabras de media, batch 32):

| Modelo | Tipo | Parametros | nDCG@10 medio | Documentos por segundo en CPU |
|---|---|---:|---:|---:|
| naapuri-hplt-127M | transformer | 127M | 0,764 | 26 |
| naapuri-bge-m3-568M | transformer | 568M | 0,825 | 16 |
| sukkela-33M | estático | 33M | 0,678 | 6.824 |
| sukkela-16M | estático | 16M | 0,663 | 7.888 |
| sukkela-8M | estático | 8M | 0,648 | 7.200 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Con 127,5 millones de parámetros en fp32 los pesos ocupan unos 510 MB; en fp16 unos 255 MB; en int8 unos 128 MB (estimación a partir del número de parámetros, no publicada por el autor).
- GPU recomendadas: no disponible. Por tamaño, cualquier GPU con al menos 1-2 GB de VRAM libre puede ejecutar el modelo en fp16; no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, por tamaño de pesos (127M de parámetros) es viable en tarjetas de consumo con poca VRAM, aunque la información no detalla pruebas en modelos concretos como RTX 4090.
- Opciones de despliegue: sentence-transformers (requiere `trust_remote_code=True`), exportación ONNX incluida en el repositorio; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: en CPU (16 hilos de Intel i9-9920X, textos de 33 palabras, batch 32) procesa 26 documentos por segundo. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | nDCG@10 medio | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| naapuri-hplt-127M | 127M | 512 tokens | 0,764 | Apache 2.0 | Hugging Face (sentence-transformers, ONNX) |
| naapuri-bge-m3-568M | 568M | no disponible (modelo derivado de bge-m3) | 0,825 | no disponible en la información | Hugging Face |
| bge-m3 | 568M | no disponible en la información | 0,801 | no disponible en la información | Hugging Face (BAAI) |
| multilingual-e5-base | 278M | no disponible en la información | 0,741 | no disponible en la información | Hugging Face (intfloat) |
| gte-multilingual-base | 305M | no disponible en la información | 0,738 | no disponible en la información | Hugging Face (Alibaba-NLP) |
| multilingual-e5-small | 118M | no disponible en la información | 0,694 | no disponible en la información | Hugging Face (intfloat) |
| EmbeddingGemma 2 | 744M (total, incluye imagen y audio) | no disponible en la información | 0,680 | no disponible en la información | Hugging Face (google) |
| sukkela-33M | 33M (estático) | no disponible en la información | 0,678 | no disponible en la información | Hugging Face |
| Qwen3-Embedding-0.6B | 596M | no disponible en la información | 0,654 | no disponible en la información | Hugging Face (Qwen) |
| granite-embedding-107m-multilingual | 107M | no disponible en la información | 0,541 | no disponible en la información | Hugging Face (IBM) |

Frente a su alternativa más directa por tamaño, multilingual-e5-small (118M, 0,694), naapuri-hplt-127M gana 0,070 puntos de media y destaca especialmente en dominios finlandeses (Finlex lay 0,722 frente a 0,460; Finna titles 0,796 frente a 0,656). Frente a modelos multilingües de 278-305M, también supera en media, aunque pierde en Belebele en inglés y en MIRACL reducido. La versión naapuri-bge-m3-568M (0,825) es la única de la comparativa que lo supera con claridad, a costa de 4,5 veces más parámetros y un throughput en CPU de 16 frente a 26 documentos por segundo.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información proporcionada. Al estar especializado en finés y entrenado sobre corpus finlandeses, su comportamiento en otros idiomas es limitado.
- Riesgo de alucinación: no aplica en el sentido generativo (es un encoder), pero los embeddings pueden producir falsos positivos de similitud en dominios fuera de su distribución de entrenamiento.
- Limitaciones de contexto: la ventana es de 512 tokens (unos 280 palabras en finés); los documentos más largos deben dividirse en ventanas solapadas, lo que puede fragmentar información.
- Limitaciones de idioma: el soporte declarado es finés e inglés; en Belebele en inglés obtiene 0,831, notablemente inferior a su resultado en finés (0,908), por lo que la búsqueda monolingüe en inglés es un punto débil.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no se indican restricciones adicionales.
- Caveats para producción: requiere `trust_remote_code=True`, lo que implica ejecutar código del repositorio; conviene auditar ese código antes de desplegar. El conjunto MIRACL evaluado es reducido (no el corpus oficial de 1,9 millones de pasajes) y las consultas de sukkela-questions fueron generadas por un LLM con un estilo cercano a los datos de entrenamiento, lo que puede inflar los resultados en ese subconjunto. No hay datos publicados de rendimiento en GPU ni de cuantización.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samuli/naapuri-hplt-127M
- Modelo base: https://huggingface.co/HPLT/hplt_bert_base_2_0_fin-Latn
- naapuri-bge-m3-568M: https://huggingface.co/samuli/naapuri-bge-m3-568M
- bge-m3: https://huggingface.co/BAAI/bge-m3
- multilingual-e5-base: https://huggingface.co/intfloat/multilingual-e5-base
- multilingual-e5-small: https://huggingface.co/intfloat/multilingual-e5-small
- gte-multilingual-base: https://huggingface.co/Alibaba-NLP/gte-multilingual-base
- EmbeddingGemma 2: https://huggingface.co/google/embeddinggemma-2
- sukkela-33M: https://huggingface.co/samuli/sukkela-33M
- sukkela-16M: https://huggingface.co/samuli/sukkela-16M
- sukkela-8M: https://huggingface.co/samuli/sukkela-8M
- Qwen3-Embedding-0.6B: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- snowflake-arctic-embed-m-v2.0: https://huggingface.co/Snowflake/snowflake-arctic-embed-m-v2.0
- granite-embedding-107m-multilingual: https://huggingface.co/ibm-granite/granite-embedding-107m-multilingual
