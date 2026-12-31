# SamModelLab/bina-embed-en-12m

## Resumen

Bina-Embed-En-12M es un modelo de embeddings estáticos para inglés desarrollado por SamModelLab, publicado el 27 de diciembre de 2026 en Hugging Face. Pertenece a la familia de modelos Model2Vec: no contiene capas Transformer en tiempo de inferencia, sino una tabla de embeddings de tokens que produce representaciones vectoriales de 384 dimensiones mediante suma ponderada de tokens. Es un modelo de 12,3 millones de parámetros y su repositorio ocupa 0,1 GB.

Resuelve el problema de desplegar búsqueda semántica, reranking y clasificación de texto en entornos sin GPU, con latencia mínima y huella de memoria muy reducida. Frente a modelos estáticos de mayor tamaño, el autor reporta que lidera las tareas de Reranking (68,93), STS (72,44) y Classification (58,36) en MTEB 2.28.19 entre todos los modelos estáticos evaluados, con un promedio Core-15 de 56,29.

Su relevancia ahora radica en la combinación de precisión y compacidad: ofrece una variante Matryoshka de 128 dimensiones (4,1 millones de parámetros, 16,4 MB en FP32 y 4,2 MB en int8) con 71,98 en STS, y una versión int8 completa de 12,4 MB que se puede ejecutar sin PyTorch. Está integrado en `model2vec` y `sentence-transformers`.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estáticos basados en tabla de tokens (Model2Vec, sin capas Transformer) |
| Parametros totales | 12.288.000 (12,3 M) en 384d; 4,1 M en la porción Matryoshka de 128d |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 (`model.safetensors`, 49,2 MB) e INT8 (`model_int8.safetensors`, 12,4 MB; recortable a 4,2 MB en 128d y 2,1 MB en 64d) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors; tokenizer.json de 0,72 MB |
| Dimension de salida | 384d (con Matryoshka MRL a 128d) |
| Librerias compatibles | model2vec, sentence-transformers |
| Pipeline | feature-extraction |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Model2Vec, que sustituye las capas de atención y feed-forward de un Transformer por una única tabla de embeddings de tokens estática. La codificación de un texto se reduce a recuperar los vectores de sus tokens y combinarlos, lo que elimina el coste cuadrático de la atención y permite inferencia pura en CPU. Incluye una estructura Matryoshka (MRL) que permite truncar el vector a 128 dimensiones o incluso 64 sin reentrenar, con degradación controlada.

La model card no detalla el número de tokens de entrenamiento, la composición del corpus, ni si hubo destilación, RLHF o DPO. Tampoco se especifica la ventana máxima de entrada. El repositorio publica tanto pesos FP32 (49,2 MB) como INT8 con escalas por fila en FP16 (64 KB), orientados a despliegue sin PyTorch.

## Capacidades

- Generación de embeddings de texto en inglés para similitud semántica (STS), reranking, clasificación y clustering.
- Recuperación de información mediante similitud coseno (ad-hoc retrieval).
- Truncamiento Matryoshka a 128d y 64d con coste y tamaño proporcionalmente menores.
- Ejecución completamente offline en CPU, sin GPU ni PyTorch en el caso del formato int8.
- Carga nativa en `model2vec` y en `sentence-transformers`.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, audio ni tool calling: es exclusivamente un modelo de extracción de características.

## Casos de uso

- Búsqueda semántica en aplicaciones de escritorio y móviles: con 12,4 MB en int8 y sin PyTorch, se puede empaquetar el índice local y codificar consultas en CPU sin depender de la nube.
- Reranking de resultados de búsqueda: dado que puntúa 68,93 en Reranking y 81,39 en SciDocsRR, puede reordenar las primeras N candidatas devueltas por un recuperador léxico (BM25) a coste casi nulo.
- Clasificación de intenciones en asistentes conversacionales: con 63,40 en MassiveIntentClassification (en) y 74,45 en Banking77Classification, sirve para enrutado de peticiones con un clasificador lineal sobre sus embeddings.
- Deduplicación y agrupación de documentos: 91,62 en SprintDuplicateQuestions y 82,83 en TwitterURLCorpus lo hacen apto para detectar contenido repetido en pipelines de ingesta.
- Filtrado previo en sistemas RAG de alto volumen: el autor reporta 28.934 textos/s en CPU (34,56 ms por 1.000 textos) en 384d y 31.983 textos/s en 128d, suficiente para prefiltrar grandes corpus antes de un modelo más caro.
- Etiquetado de grandes volúmenes de texto en entornos con restricciones de memoria: el truncado a 128d (4,2 MB int8) permite incrustar y almacenar millones de vectores en un servidor modesto.
- Clasificación de correos o tickets en backend: con embeddings de 384d y un clasificador supervisado ligero se obtiene un coste de inferencia marginal por documento.

## Benchmarks y rendimiento

Evaluados cabeza a cabeza en MTEB 2.28.19 (28 tareas en 6 categorías) con similitud coseno en coma flotante:

| Modelo | Tipo | Params | FP32 | INT8 | Rerank | STS | Classi | PairCl | Clust | Retr4 (BEIR) | Core15 Avg | Nano13 | All28 Avg |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BAAI/bge-small-en-v1.5 | Transformer | 33,4M | 133,5 MB | — | 74,26 | 82,63 | 67,63 | 90,75 | 39,88 | 48,66 | 64,84 | 60,88 | 63,00 |
| **Bina-Embed-En-12M (384d)** | **Static** | **12,3M** | **49,2 MB** | **12,4 MB** | **68,93** | **72,44** | **58,36** | 87,22 | 29,84 | 38,10 | 56,29 | 48,30 | 52,58 |
| **Bina-Embed-En-12M (128d MRL)** | **Static (MRL)** | **4,1M** | **16,4 MB** | **4,2 MB** | 67,97 | 71,98 | 56,40 | 85,42 | 29,95 | 34,59 | 54,55 | 43,39 | 49,37 |
| erikkaum/lattice-retrieval (1024d) | Static | 31,3M | 125,0 MB | 31,3 MB | 67,97 | 70,81 | 58,34 | 87,98 | 31,48 | 40,62 | 56,93 | 53,06 | 55,13 |
| minishlab/blink-8M (256d) | Static | 7,7M | 30,7 MB | 7,7 MB | 67,35 | 70,09 | 57,28 | 88,04 | 29,91 | 40,26 | 56,25 | 51,82 | 54,19 |
| minishlab/potion-retrieval-32M (512d) | Static | 32,3M | 129,2 MB | 32,3 MB | 63,93 | 70,31 | 54,56 | 87,26 | 31,07 | 39,03 | 55,00 | 51,07 | 53,17 |
| sentence-transformers/static-retrieval-mrl-en-v1 | Static (1024d) | 31,3M | 125,0 MB | 31,3 MB | 63,00 | 69,38 | 51,29 | 86,70 | 28,78 | 38,36 | 53,54 | 50,31 | 52,04 |

Los tamaños se calculan a precisión idéntica (FP32 = params × 4 B; INT8 = params × 1 B más 64 KB de escalas FP16 por fila). Retr4 = SciFact, NFCorpus, FiQA2018 y ArguAna. Core15 Avg es la media de las 15 tareas no NanoBEIR.

Subconjunto de tareas Core MTEB (384d / 128d):

| Tarea | Categoría | Bina 384d | Bina 128d | blink-8M | lattice | potion-32M | static-mrl | bge-small |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| AskUbuntuDupQuestions | Reranking | 56,47 | 56,11 | 56,53 | 56,25 | 53,66 | 54,29 | 62,58 |
| SciDocsRR | Reranking | 81,39 | 79,84 | 78,17 | 79,70 | 74,20 | 71,72 | 85,94 |
| STSBenchmark | STS | 78,56 | 77,37 | 76,41 | 76,58 | 74,10 | 74,02 | 85,86 |
| SICK-R | STS | 66,31 | 66,60 | 63,78 | 65,03 | 66,51 | 64,74 | 79,41 |
| Banking77Classification | Classif. | 74,45 | 72,19 | 73,86 | 73,53 | 69,69 | 69,09 | 81,75 |
| EmotionClassification | Classif. | 37,22 | 34,95 | 35,33 | 38,31 | 36,95 | 28,37 | 50,39 |
| MassiveIntentClassification (en) | Classif. | 63,40 | 62,05 | 62,65 | 63,18 | 57,03 | 56,42 | 70,76 |
| TwitterURLCorpus | PairClass | 82,83 | 81,80 | 82,84 | 82,97 | 82,13 | 81,75 | 84,84 |
| SprintDuplicateQuestions | PairClass | 91,62 | 89,04 | 93,24 | 92,99 | 92,39 | 91,65 | 96,67 |
| TwentyNewsgroupsClustering | Clustering | 33,69 | 33,11 | 32,73 | 35,97 | 37,11 | 33,99 | 48,63 |
| MedrxivClusteringS2S | Clustering | 25,98 | 26,78 | 27,10 | 26,99 | 25,04 | 2... | ... |

Nota: los valores de la tabla completa de 15 tareas no están disponibles íntegramente en la información proporcionada.

Throughput medido por el autor en Colab CPU: 28.934 textos/s (34,56 ms por 1.000 textos) a 384d y 31.983 textos/s (31,27 ms por 1.000 textos) a 128d.

## Requisitos de hardware

- Inferencia pura en CPU; no requiere GPU en absoluto, ya que el modelo no tiene capas Transformer.
- VRAM estimada: 0 GB en CPU; en caso de usar GPU, bastan 49,2 MB en FP32 o 12,4 MB en int8 para los pesos, más el índice de embeddings.
- Cabe en cualquier GPU de gama consumidor, incluida una RTX 4090, e incluso en un Raspberry Pi o contenedor sin acelerador.
- Opciones de despliegue: `model2vec` (nativo), `sentence-transformers`, y la tabla int8 ejecutable sin PyTorch. No se mencionan soportes de vLLM ni TGI, que no aplican a arquitecturas estáticas de este tipo.
- Latencia: 34,56 ms por 1.000 textos en 384d y 31,27 ms en 128d en CPU de Colab; throughput de 28.934 y 31.983 textos/s respectivamente.

## Comparativa con modelos similares

| Modelo | Tipo | Params | Dimension | FP32 | INT8 | STS | Rerank | Core15 Avg | Licencia |
|---|---|---|---:|---:|---:|---:|---:|---:|---|
| Bina-Embed-En-12M (384d) | Static | 12,3M | 384/MRL 128 | 49,2 MB | 12,4 MB | 72,44 | 68,93 | 56,29 | Apache 2.0 |
| minishlab/blink-8M | Static | 7,7M | 256 | 30,7 MB | 7,7 MB | 70,09 | 67,35 | 56,25 | No disponible |
| erikkaum/lattice-retrieval | Static | 31,3M | 1024 | 125,0 MB | 31,3 MB | 70,81 | 67,97 | 56,93 | No disponible |
| minishlab/potion-retrieval-32M | Static | 32,3M | 512 | 129,2 MB | 32,3 MB | 70,31 | 63,93 | 55,00 | No disponible |
| sentence-transformers/static-retrieval-mrl-en-v1 | Static | 31,3M | 1024/MRL | 125,0 MB | 31,3 MB | 69,38 | 63,00 | 53,54 | No disponible |
| BAAI/bge-small-en-v1.5 | Transformer | 33,4M | 384 | 133,5 MB | — | 82,63 | 74,26 | 64,84 | No disponible |

Bina-Embed-En-12M obtiene el mejor STS y Reranking entre los modelos estáticos comparados con un tercio de los parámetros de lattice-retrieval y static-mrl-en-v1. En recuperación ad-hoc (NanoBEIR-13, BEIR-5) queda por detrás de blink-8M (51,82 frente a 48,30 en Nano13) y de lattice-retrieval (53,06). Un Transformer denso como bge-small-en-v1.5 sigue superando a todos con un coste de tamaño y cómputo sustancialmente mayor.

## Limitaciones y advertencias

- Como modelo de bolsa de tokens estático, no modela el orden de las palabras ni la negación; puede producir similitudes poco fiables en frases que se diferencian solo por el orden o por una negación.
- Rendimiento de recuperación ad-hoc por debajo de modelos estáticos especializados en retrieval: NanoBEIR-13 48,30 y BEIR-5 38,92, inferiores a blink-8M y lattice-retrieval.
- Solo inglés: no hay soporte multilingüe declarado.
- La model card no detalla la ventana máxima de entrada ni la política de truncado, por lo que textos largos pueden perder información sin aviso.
- Riesgo de alucinación no aplica directamente (no genera texto), pero los embeddings pueden producir falsos positivos en umbrales de similitud.
- Sesgos del corpus de entrenamiento no documentados: no se especifica la composición del dataset.
- Licencia Apache 2.0: permite uso comercial con atribución y cumplimiento de la cláusula de patentes; conviene revisar las obligaciones de notificación en producción.
- Las imágenes de benchmarks del repositorio (assets/benchmarks_suites.png y benchmarks_pareto.png) no se han podido verificar como datos numéricos independientes; los valores proceden de la tabla de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/SamModelLab/bina-embed-en-12m
- Papel o documentación de Model2Vec: no disponible en la información proporcionada
- Repositorio del autor SamModelLab: no disponible
- Demo o espacio asociado: no disponible
