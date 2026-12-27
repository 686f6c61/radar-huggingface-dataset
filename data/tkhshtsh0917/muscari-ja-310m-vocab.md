# tkhshtsh0917/muscari-ja-310m-vocab

## Resumen
muscari-ja-310m-vocab es un codificador disperso aprendido (learned sparse retrieval) para japones, desarrollado por el usuario tkhshtsh0917 y construido sobre el encoder ModernBERT de cl-nagoya/ruri-v3-pt-310m. Genera representaciones dispersas cuyas dimensiones corresponden a los 102.400 tokens del vocabulario, al estilo de SPLADE, de modo que pueden indexarse y consultarse directamente con invertidos como Lucene, OpenSearch o Elasticsearch.

El modelo resuelve el problema de recuperacion de informacion en japones manteniendo la precision de un retriever denso (nivel similar a ruri-v3-310m en las 16 tareas de JMTEB-lite: 0,760 frente a 0,757 a 512 tokens y 0,782 frente a 0,776 a 8.192) pero conservando interpretabilidad por dimension y latencia de busqueda muy baja: 4,4 ms por consulta sobre 105.064 documentos en Lucene con un hilo de CPU.

Su relevancia actual radica en que ofrece una alternativa abierta (Apache 2.0) a los retrievers densos para busqueda japonesa, sin necesidad de `trust_remote_code` si se usa la utilidad `load_model` de la libreria muscari, y con licencias de los datos de ajuste documentadas.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (ModernBERT) con cabeza de codificacion dispersa SPLADE; modelo de sentence-transformers |
| Parametros totales | 315.304.960 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por defecto; configurable a 8.192 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; tamano del repo 1,3 GB |

## Arquitectura y entrenamiento
El modelo parte del encoder cl-nagoya/ruri-v3-pt-310m (a su vez basado en sbintuitions/modernbert-ja-310m, ModernBERT de 310M) y se ajusta como codificador disperso aprendido con output indexable por token de vocabulario de 102.400 dimensiones. Se entrenó en una sola ejecucion sobre 330.078 filas, cada una compuesta por una consulta, un positivo y cuatro negativos, con perdida contrastiva. La longitud de entrenamiento fue de 256 tokens por texto.

Los datos provienen de cl-nagoya/ruri-v3-dataset-ft (auto-wiki-qa-nemotron, jsquad, jaquad, mkqa, miracl, mr-tydi, quiz-works), hpprc/mqa-ja (FAQ web, CC0) y hotchpotch/JFWIR (paginas web con consultas generadas). El modelo aplica prefijos de prompt ("検索クエリ: " para consultas y "検索文書: " para documentos) mediante `encode_query` y `encode_document`. No se ha publicado el preentrenamiento original del encoder.

## Capacidades
- Recuperacion de informacion dispersa en japones: genera vectores dispersos con pesos por token de vocabulario (estilo SPLADE) compatibles con indices invertidos.
- Similitud por producto escalar (`model.similarity`) para ranking de documentos.
- Indexacion en motores como Lucene, OpenSearch, Elasticsearch o Qdrant.
- Soporte de textos largos hasta 8.192 tokens ajustando `max_seq_length`.
- Re-ranking en pipelines de recuperacion.
- Integracion con Sentence Transformers y con text-embeddings-inference.
- Carga sin `trust_remote_code` si se usa `muscari.load_model`.
- Modelo solo para japones; no soporta multimodalidad, tool calling ni agentes.

## Casos de uso
- Busqueda documental interna en japones: indexar corpus empresariales en Elasticsearch u OpenSearch con vectores dispersos y obtener resultados en milisegundos por consulta, gracias a la compatibilidad directa con indices invertidos y a la latencia medida de 4,4 ms por consulta sobre 105.064 documentos.
- Motores de busqueda web o vertical sobre paginas japonesas: su evaluacion en JaCWIR (0,917 nDCG@10) indica buen rendimiento en pares consulta-pagina generados, adecuado para ranking de paginas.
- Pregunta-respuesta sobre articulos academicos y documentos extensos: con contexto de 8.192 tokens alcanza 0,973 a 0,997 en las tareas NLP Journal, util para buscar en actas y articulos.
- Re-ranking de resultados de un retriever inicial: el modelo ofrece 0,818 de media en cinco tareas de reranking (0,936 en JaCWIR reranking), lo que permite refinar listas de candidatos.
- Recuperacion en entornos con pocos recursos de calculo: las dimensiones dispersas permiten ejecutar la busqueda en CPU sin GPU y con memoria contenida, al no requerir busqueda vectorial aproximada.
- Construccion de recomendadores o busqueda facetada: las dimensiones interpretables por token facilitan analizar por que un documento coincide con una consulta y construir filtros basados en terminos activados.
- Evaluacion y prototipado de IR en japones: integrable via sentence-transformers o text-embeddings-inference para experimentos academicos o pruebas de concepto reproducibles.

## Benchmarks y rendimiento
Resultados publicados por el autor en JMTEB-lite (nDCG@10), comparados con el modelo denso cl-nagoya/ruri-v3-310m:

| Tarea | muscari 512 | ruri-v3-310m 512 | muscari 8.192 | ruri-v3-310m 8.192 |
|---|---:|---:|---:|---:|
| Jaqket (lite) | 0,743 | 0,739 | 0,718 | 0,733 |
| Mr. TyDi (lite) | 0,623 | 0,622 | 0,622 | 0,622 |
| JaGovFaqs | 0,733 | 0,773 | 0,732 | 0,773 |
| NLP Journal title-abs | 0,980 | 0,979 | 0,980 | 0,979 |
| NLP Journal title-intro | 0,898 | 0,873 | 0,973 | 0,965 |
| NLP Journal abs-intro | 0,963 | 0,947 | 0,990 | 0,990 |
| NLP Journal abs-article | 0,966 | 0,949 | 0,997 | 0,996 |
| JaCWIR (lite) | 0,917 | 0,840 | 0,917 | 0,840 |
| MIRACL (lite) | 0,711 | 0,705 | 0,711 | 0,706 |
| Mintaka | 0,191 | 0,336 | 0,191 | 0,336 |
| MultiLongDoc | 0,351 | 0,359 | 0,538 | 0,440 |
| ESCI (reranking) | 0,825 | 0,839 | 0,825 | 0,839 |
| JQaRA (lite, reranking) | 0,717 | 0,699 | 0,717 | 0,699 |
| JaCWIR (lite, reranking) | 0,936 | 0,876 | 0,935 | 0,876 |
| MIRACL (reranking) | 0,687 | 0,684 | 0,687 | 0,684 |
| MultiLongDoc (reranking) | 0,924 | 0,888 | 0,984 | 0,935 |
| Media recuperacion (11 tareas) | 0,734 | 0,738 | 0,761 | 0,762 |
| Media reranking (5 tareas) | 0,818 | 0,797 | 0,829 | 0,807 |
| Media total (16 tareas) | 0,760 | 0,757 | 0,782 | 0,776 |

Ademas, latencia de busqueda de 4,4 ms por consulta sobre 105.064 documentos en Lucene con un hilo de CPU (consulta ya codificada). El autor advierte que una unica ejecucion por modelo implica que diferencias de 0,02 o menores no son significativas.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en la documentacion; el modelo tiene 315M parametros y pesos en safetensors (repo de 1,3 GB), por lo que en fp32 rondaria ~1,2 GB y en fp16/bf16 ~0,6 GB.
- GPU recomendadas: no especificadas por el autor; por tamano es viable en RTX 3090/4090, A100 o H100, aunque el caso de uso principal (busqueda en indice invertido) puede ejecutarse en CPU.
- Cabe en GPU de consumo: si, en cualquier GPU con >= 2 GB de VRAM en cuantizacion reducida o >= 4 GB en precision completa; no se han publicado cifras concretas.
- Opciones de despliegue: Sentence Transformers, `muscari.load_model`, text-embeddings-inference; indexacion en Lucene, OpenSearch, Elasticsearch o Qdrant.
- Latencia y throughput: 4,4 ms por consulta en Lucene sobre 105.064 documentos con un hilo de CPU; throughput de codificacion no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Tipo | Media JMTEB-lite 16 tareas (512) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|---|
| muscari-ja-310m-vocab | 315M | 512 (hasta 8.192) | Disperso SPLADE | 0,760 | Apache 2.0 | Hugging Face (145 descargas) |
| cl-nagoya/ruri-v3-310m | 310M | no disponible | Denso | 0,757 | Apache 2.0 | Hugging Face |
| cl-nagoya/ruri-v3-pt-310m | 310M | no disponible | Encoder base | no disponible | Apache 2.0 | Hugging Face |
| muscari-ja-310m-sae | no disponible | no disponible | Disperso (SAE) | no disponible | no disponible | Hugging Face |

El modelo denso ruri-v3-310m es el principal punto de comparacion: tiene rendimiento agregado casi identico (0,757 frente a 0,760), pero muscari destaca en JaCWIR, NLP Journal title-intro y reranking, mientras que ruri-v3-310m es superior en JaGovFaqs y Mintaka. muscari-ja-310m-sae es una variante del mismo autor entrenada sobre las mismas filas, que pierde como maximo 0,005 al recortar vectores y es mas rapida en busqueda.

## Limitaciones y advertencias
- Solo japones: no esta entrenado ni evaluado para otros idiomas.
- Entrenado con 256 tokens por texto; el uso con 8.192 tokens requiere configuracion manual y su evaluacion es limitada.
- Peor rendimiento que el modelo denso en JaGovFaqs (0,733 frente a 0,773) y en Mintaka (0,191 frente a 0,336).
- No recortar los vectores: 64 pesos por consulta y 256 por documento pueden costar hasta 0,054 de rendimiento; para recortes se recomienda muscari-ja-310m-sae.
- Posible solapamiento con datos de entrenamiento: Mr. TyDi, MIRACL y preguntas tipo quiz (Jaqket) aparecen entre las fuentes de entrenamiento, por lo que los resultados en esas tareas no son independientes.
- La evaluacion consta de una sola ejecucion por modelo, de modo que diferencias <= 0,02 no son concluyentes.
- Incertidumbre legal sobre la aplicacion de licencias CC BY-SA de algunos datasets a los pesos, y el preentrenamiento del encoder no es publico; el autor indica que no es una evaluacion legal.
- Para usar con Sentence Transformers se necesita `trust_remote_code=True`; con `muscari.load_model` no.
- Licencia Apache 2.0 permite uso comercial, pero las restricciones de los datasets subyacentes conviene revisarlas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-vocab
- Modelo base: https://huggingface.co/cl-nagoya/ruri-v3-pt-310m
- ModernBERT japones base: https://huggingface.co/sbintuitions/modernbert-ja-310m
- Modelo denso comparable: https://huggingface.co/cl-nagoya/ruri-v3-310m
- Variante SAE: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-sae
- Documentacion de evaluacion: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-vocab/blob/main/docs/evaluation.md
- Documentacion de entrenamiento: https://huggingface.co/tkhshtsh0917/muscari-ja-310m-vocab/blob/main/docs/training.md
- Documentacion de la libreria muscari: https://tkhshtsh0917.github.io/muscari/
- Guia de motores de busqueda: https://tkhshtsh0917.github.io/muscari/guides/search-engine/
- Repositorio GitHub: https://github.com/tkhshtsh0917/muscari
- Paquete PyPI muscari: https://pypi.org/project/muscari/
- Dataset cl-nagoya/ruri-v3-dataset-ft: https://huggingface.co/datasets/cl-nagoya/ruri-v3-dataset-ft
- Dataset hpprc/mqa-ja: https://huggingface.co/datasets/hpprc/mqa-ja
- Dataset hotchpotch/JFWIR: https://huggingface.co/datasets/hotchpotch/JFWIR
