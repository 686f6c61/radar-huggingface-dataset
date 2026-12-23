# samuli/sukkela-33M

## Resumen

sukkela-33M es un modelo de embeddings estaticos para busqueda en finlandes desarrollado por samuli. Se implementa en formato model2vec y consiste en una tabla de tokens de 64.000 entradas por 512 dimensiones (32.768.000 parametros en total). Al ser un modelo estatico, la codificacion de un texto se reduce a una busqueda en tabla y un promedio de vectores, sin pasar por capas de transformer, lo que permite ejecutarlo en CPU, movil o navegador con una latencia muy baja.

El modelo forma parte de la familia Sukkela (palabra coloquial finlandesa para "rapido") junto a sukkela-16M y sukkela-8M, y esta disenado para recuperacion de informacion y similitud semantica en finlandes, con soporte adicional de ingles y de emparejamiento cruzado ingles-finlandes. Su relevancia actual radica en que ofrece un rendimiento competitivo frente a BM25 en consultas parafraseadas o en otro idioma, con un coste computacional ordenes de magnitud inferior al de los transformers densos.

La licencia es MIT, el repositorio ocupa 0,3 GB y el modelo se distribuye en safetensors, con una variante int8 en subcarpeta que reduce el tamano a la cuarta parte manteniendo la precision de busqueda.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo estatico de embeddings (model2vec): tabla de tokens 64k x 512 con promedio de vectores |
| Parametros totales | 32.768.000 (32,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo estatico sin ventana de atencion; la codificacion se hace por promedio de tokens) |
| Tipos de cuantizacion | float32 (131 MB) e int8 (33 MB, subcarpeta `int8`) |
| Idiomas soportados | Finlandes (fi) e ingles (en), con emparejamiento cruzado fi-en |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria model2vec) |

## Arquitectura y entrenamiento

sukkela-33M no es un transformer: es un modelo de embeddings estaticos en formato model2vec. Consta de una unica tabla de embeddings de 64.000 tokens por 512 dimensiones, y la representacion de un texto se obtiene mediante una busqueda en tabla de cada token seguida de un promedio ponderado. No hay capas de atencion, ni contexto posicional, ni mecanismo de pooling aprendido mas alla del promedio. El modelo se puede cargar tanto con la libreria `model2vec` (`StaticModel.from_pretrained`) como con Sentence Transformers (`SentenceTransformer`), y consultas y documentos se codifican de la misma forma, sin prefijos.

La model card no detalla el proceso de entrenamiento (datos, numero de tokens, destilacion, composicion del dataset ni uso de RLHF/DPO), por lo que esos datos no estan disponibles. La model card si indica que el modelo esta pensado para busqueda en finlandes y que forma parte de una familia con tres tamanos (33M, 16M y 8M) y una variante dispersa (sukkela-sparse) mencionada en las tablas comparativas.

## Capacidades

- Generacion de embeddings de frases y documentos para recuperacion de informacion y similitud semantica.
- Busqueda en finlandes con consultas parafraseadas o formuladas con palabras distintas a las del documento.
- Emparejamiento cruzado ingles-finlandes: consulta en ingles contra pasaje en finlandes y viceversa.
- Codificacion rapida en CPU, movil y navegador por su naturaleza de tabla de busqueda y promedio.
- Compatibilidad con model2vec y Sentence Transformers.
- Variante int8 con la misma precision de busqueda (diferencia maxima declarada de 0,007 nDCG@10).
- No es un modelo generativo: no soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.

## Casos de uso

- Busqueda semantica en sitios web finlandeses: el modelo codifica consultas y documentos en milisegundos en CPU, lo que permite desplegar busqueda vectorial en servidores sin GPU y con latencia baja para catalogos de decenas de miles de documentos.
- Recuperacion aumentada (RAG) sobre corpus en finlandes: se usa como primer recuperador o reranker ligero en pipelines RAG, aprovechando que codifica documentos largos por promedio de tokens sin coste de atencion cuadratica.
- Busqueda bilingue ingles-finlandes: con nDCG@10 de 0,799 en Belebele en→fi y 0,810 en fi→en, permite que usuarios que consultan en ingles recuperen documentacion en finlandes y viceversa sin traducir.
- Clasificacion y agrupamiento de textos finlandeses: los embeddings de 512 dimensiones sirven para clustering de tickets, deduplicacion de documentos o clasificacion por similitud con prototipos.
- Ejecucion en navegador o dispositivos moviles: al pesar 33 MB en int8 y no requerir GPU, se puede integrar en aplicaciones web o apps moviles para busqueda local sin servidor.
- Filtrado previo en pipelines de recuperacion: por su velocidad (6.824 documentos por segundo en CPU segun la model card), se usa para reducir un corpus grande a un conjunto candidato antes de un reranker transformer mas preciso.
- Deteccion de similitud entre preguntas frecuentes: permite emparejar consultas de usuarios con una base de FAQs en finlandes aunque la formulacion difiera del texto original.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (no verificados):

| Tarea | Dataset | Metrica | Valor |
|---|---|---|---|
| Retrieval | Belebele fi (question → passage) | nDCG@10 | 0,884 |
| Retrieval | Belebele en→fi (English question → Finnish passage) | nDCG@10 | 0,799 |
| Retrieval | Belebele fi→en (Finnish question → English passage) | nDCG@10 | 0,810 |
| Retrieval | WebFAQ fi | nDCG@10 | 0,632 |
| Retrieval | MIRACL fi (corpus reducido) | nDCG@10 | 0,499 |
| Retrieval | FSLDR fi (dev queries, 10k distractores) | nDCG@10 | 0,407 |
| Retrieval | sukkela-questions (natural) | nDCG@10 | 0,798 |
| Retrieval | sukkela-questions (keywords) | nDCG@10 | 0,689 |
| Retrieval | finna-keywords | nDCG@10 | 0,207 |

La model card incluye ademas una comparativa de velocidad y precision media sobre 13 conjuntos de evaluacion retenidos:

| Modelo | Tipo | Parametros | nDCG@10 medio | Documentos/segundo en CPU |
|---|---|---:|---:|---:|
| naapuri-hplt-127M | transformer | 127M | 0,764 | 26 |
| naapuri-bge-m3-568M | transformer | 568M | 0,825 | 16 |
| sukkela-33M | static | 33M | 0,678 | 6.824 |
| sukkela-16M | static | 16M | 0,663 | 7.888 |
| sukkela-8M | static | 8M | 0,648 | 7.200 |

Las mediciones de velocidad se hicieron con 16 hilos de un Intel i9-9920X, textos finlandeses cortos (33 palabras de media) y lote de 32.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el modelo pesa 131 MB en float32 y 33 MB en int8, por lo que cabe en RAM de cualquier dispositivo.
- GPU recomendadas: no aplica; el modelo esta disenado para ejecutarse en CPU. Funciona en cualquier GPU si se desea, pero no aporta ventaja frente a CPU.
- Cabe en GPU de consumo: si, aunque su uso natural es CPU, movil o navegador.
- Opciones de despliegue: libreria `model2vec` (`StaticModel.from_pretrained`), Sentence Transformers (`SentenceTransformer`), y variante int8 mediante `subfolder="int8"`.
- Latencia y throughput estimados: 6.824 documentos por segundo en CPU (16 hilos de Intel i9-9920X, textos de 33 palabras, lote 32), segun la model card.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | nDCG@10 medio (13 sets) | Documentos/segundo CPU | Licencia |
|---|---|---:|---:|---:|---|
| sukkela-33M | estatico | 33M | 0,678 | 6.824 | MIT |
| sukkela-16M | estatico | 16M | 0,663 | 7.888 | No disponible |
| sukkela-8M | estatico | 8M | 0,648 | 7.200 | No disponible |
| naapuri-hplt-127M | transformer | 127M | 0,764 | 26 | No disponible |
| naapuri-bge-m3-568M | transformer | 568M | 0,825 | 16 | No disponible |

La model card tambien compara sukkela-33M con BM25 en escenarios concretos: en consultas parafraseadas (Turku paraphrase) sukkela-33M obtiene 0,783 frente a 0,680 de BM25, y en emparejamiento cruzado en→fi obtiene 0,799 frente a 0,242 de BM25. En cambio, BM25 supera a sukkela-33M en busqueda por palabras clave exactas (sukkela-questions keywords: 0,943 de BM25 frente a 0,689) y en nombres y titulos (finna-titles-int: 0,738 frente a 0,670). La variante sukkela-sparse, no disponible en este repositorio, mejora a ambos en varios de esos conjuntos.

## Limitaciones y advertencias

- Modelo estatico sin atencion: no captura orden de palabras ni dependencias de largo alcance; la representacion es un promedio de embeddings de tokens.
- Rendimiento bajo en busqueda por palabras clave exactas, nombres propios y titulos (nDCG@10 de 0,689 en sukkela-questions keywords y 0,207 en finna-keywords), donde BM25 es claramente superior.
- En MIRACL fi (corpus reducido) obtiene 0,499, ligeramente por debajo de BM25 (0,511).
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica directamente al no ser generativo, pero los embeddings pueden producir falsos positivos en similitud semantica.
- Cobertura idiomatica limitada a finlandes e ingles; no se declara soporte para otras lenguas.
- Licencia MIT: permite uso comercial sin restricciones declaradas, pero conviene revisar los terminos de los modelos y datasets de los que deriva el entrenamiento, que no se detallan en la model card.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (`verified: false`).
- La model card no documenta el proceso de entrenamiento ni la composicion de datos, lo que dificulta evaluar riesgos de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/samuli/sukkela-33M
- sukkela-16M: https://huggingface.co/samuli/sukkela-16M
- sukkela-8M: https://huggingface.co/samuli/sukkela-8M
- naapuri-hplt-127M: https://huggingface.co/samuli/naapuri-hplt-127M
- naapuri-bge-m3-568M: https://huggingface.co/samuli/naapuri-bge-m3-568M
- Repositorio model2vec: https://github.com/MinishLab/model2vec
- Sentence Transformers: https://www.sbert.net
- Dataset Belebele: https://huggingface.co/datasets/facebook/belebele
- Dataset WebFAQ retrieval: https://huggingface.co/datasets/PaDaS-Lab/webfaq-retrieval
- Dataset MIRACL: https://huggingface.co/datasets/miracl/miracl
- Dataset FSLDR: https://huggingface.co/datasets/TurkuNLP/FSLDR
- Dataset sukkela-questions: https://huggingface.co/datasets/samuli/sukkela-questions
- Dataset finna-keywords: https://huggingface.co/datasets/samuli/finna-keywords
