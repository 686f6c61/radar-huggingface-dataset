# SamModelLab/bina-embed-en-12m

## Resumen

Bina-Embed-En-12M es un modelo de embeddings estaticos en ingles desarrollado por SamModelLab, publicado en Hugging Face con licencia Apache 2.0. Pertenece a la familia de modelos tipo model2vec: no contiene capas Transformer ni requiere PyTorch en inferencia, sino que proyecta cada texto a un espacio de 384 dimensiones mediante una tabla de embeddings de vocabulario precalculada. El modelo promedia los vectores de los tokens y aplica normalizacion L2, por lo que es un modelo de bolsa de palabras sin orden secuencial.

Su relevancia radica en la relacion calidad-tamano: la tabla de pesos ocupa 12,4 MB en int8 (con 32.000 entradas WordPiece y escalas FP16 por fila), y gracias al entrenamiento con Matryoshka se puede recortar en tiempo de ejecucion a 128 dimensiones (4,2 MB) o 64 dimensiones (2,1 MB). En CPU alcanza 28.934 textos por segundo a 384 dimensiones, lo que lo hace adecuado para busqueda semantica, reranking, clasificacion y clustering en entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings estaticos tipo model2vec (tabla de vocabulario, sin capas Transformer) |
| Parametros totales | 12,3 M (segun la model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (sin ventana de atencion; promedia los tokens del texto) |
| Tipos de cuantizacion | int8 (pesos de tabla con escalas FP16 por fila); soporta recorte Matryoshka a 128d y 64d |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | No especificado en la informacion disponible (tabla int8 de 12.352.000 bytes; tokenizer.json de 0,72 MB) |

## Arquitectura y entrenamiento

El modelo sigue el enfoque de embeddings estaticos de model2vec: cada token del vocabulario WordPiece (32.000 entradas) tiene un vector asociado en una tabla, y la representacion del texto se obtiene promediando los vectores de sus tokens y normalizando el resultado con L2. No hay capas Transformer, ni atencion, ni mecanismo de contexto posicional, de modo que el modelo no representa el orden de las palabras ni roles sintacticos.

La cuantizacion int8 reduce la tabla a 12,4 MB, incluyendo escalas FP16 por fila, lo que unido al soporte Matryoshka permite recortar las dimensiones a 128 (4,2 MB) o 64 (2,1 MB) sin reentrenar. La evaluacion publicada se realizo con una media de pesos de dos semillas (42 y 137), denominada K_dual_11hn_soup. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, algo esperable en un modelo de este tipo.

## Capacidades

- Generacion de embeddings de texto en ingles para busqueda semantica, similitud y recuperacion.
- Reranking de candidatos recuperados mediante similitud coseno.
- Clasificacion de texto mediante clasificadores sobre los embeddings (p. ej. intenciones, emociones, temas).
- Clustering de documentos o frases por similitud vectorial.
- Deteccion de pares duplicados y clasificacion de pares.
- Ejecucion completamente offline en CPU, sin dependencia de PyTorch.
- Recorte Matryoshka de dimensiones (384d, 128d, 64d) para ajustar coste y almacenamiento.
- No soporta tool calling, agentes, razonamiento multi-paso ni generacion de texto.
- No soporta vision ni audio.

## Casos de uso

- Busqueda semantica en navegador o aplicaciones cliente: al ejecutarse en CPU sin PyTorch y ocupar 12,4 MB en int8, se puede integrar en una extension de navegador o app de escritorio para indexar y consultar documentos locales.
- Reranking de resultados en motores de busqueda de bajo coste: con una puntuacion de 68,93 en la categoria Reranking de MTEB 2.28.19, sirve como segunda fase sobre candidatos recuperados por BM25.
- Clasificacion de intenciones en chatbots ligeros: entrena un clasificador simple (regresion logistica o kNN) sobre los embeddings de 384d; su resultado en MassiveIntentClassification es 63,40.
- Deduplicacion y deteccion de preguntas duplicadas: en SprintDuplicateQuestions obtiene 91,62 y en TwitterURLCorpus 82,83, lo que permite detectar contenido repetido a gran escala.
- Clustering de articulos y documentos: util para agrupar noticias o papers en pipelines sin GPU; en TwentyNewsgroupsClustering obtiene 33,69 y en MedrxivClusteringS2S 25,98.
- Recuperacion en dispositivos con recursos limitados: con el recorte a 128d (4,2 MB) se puede desplegar en Raspberry Pi o moviles para indexar pequenos corpus.
- Filtrado semantico previo en pipelines de datos: procesar millones de textos por segundo en CPU para descartar duplicados o clasificar antes de pasar a un modelo mayor.

## Benchmarks y rendimiento

Resultados oficiales en MTEB 2.28.19 (28 tareas, 6 categorias), comparados con modelos estaticos y con BAAI/bge-small-en-v1.5:

| Modelo | Tipo | Parametros | Tamano en disco | Nano13 | Retr4 (BEIR) | Rerank | STS | PairCl | Classi | Clust | Core15 Avg | All28 Avg |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BAAI/bge-small-en-v1.5 | Transformer | 33,4 M | ~133 MB | 60,88 | 48,66 | 74,26 | 82,63 | 90,75 | 67,63 | 39,88 | 64,84 | 63,00 |
| Bina-Embed-En-12M (384d, int8) | Static | 12,3 M | 12,4 MB | 48,30 | 38,10 | 68,93 | 72,44 | 87,22 | 58,36 | 29,84 | 56,29 | 52,58 |
| Bina-Embed-En-12M (128d, int8) | Static MRL | 4,1 M | 4,2 MB | 43,39 | 34,59 | 67,97 | 71,98 | 85,42 | 56,40 | 29,95 | 54,55 | 49,37 |
| erikkaum/lattice-retrieval (1024d) | Static | 31,3 M | 125,0 MB | 53,06 | 40,62 | 67,97 | 70,81 | 87,98 | 58,34 | 31,48 | 56,93 | 55,13 |
| minishlab/blink-8M (256d) | Static | 7,7 M | 31,0 MB | 51,82 | 40,26 | 67,35 | 70,09 | 88,04 | 57,28 | 29,91 | 56,25 | 54,19 |
| minishlab/potion-retrieval-32M (512d) | Static | 32,0 M | ~128 MB | 51,07 | 39,03 | 63,93 | 70,31 | 87,26 | 54,56 | 31,07 | 55,00 | 53,17 |
| sentence-transformers/static-retrieval-mrl-en-v1 | Static | 31,0 M | ~124 MB | 50,31 | 38,36 | 63,00 | 69,38 | 86,70 | 51,29 | 28,78 | 53,54 | 52,04 |

Rendimiento en CPU (Colab): 28.934 textos/segundo (34,56 ms por 1.000 textos) a 384d, y 31.983 textos/segundo (31,27 ms por 1.000 textos) a 128d.

Tareas individuales destacadas del modelo a 384d: SciDocsRR 81,39; STSBenchmark 78,56; SprintDuplicateQuestions 91,62; Banking77Classification 74,45; MassiveIntentClassification (en) 63,40; SciFact 61,76; NFCorpus 27,70; FiQA2018 18,99.

## Requisitos de hardware

- VRAM estimada: 0 GB en GPU; inferencia en CPU. La tabla en int8 ocupa 12,4 MB (384d), 4,2 MB (128d) o 2,1 MB (64d).
- GPU recomendadas: no necesita GPU; puede ejecutarse en cualquier CPU moderna, incluidos entornos modestos como Colab CPU o Raspberry Pi.
- Cabe en cualquier hardware consumer: es un modelo disenado explicitamente para ejecucion en CPU sin PyTorch.
- Opciones de despliegue: compatible con el ecosistema model2vec (libreria model2vec), integrable en pipelines de recuperacion con bibliotecas de embeddings estaticos; no se han publicado instrucciones especificas para vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: 28.934 textos/segundo (34,56 ms por 1.000 textos) a 384d y 31.983 textos/segundo (31,27 ms por 1.000 textos) a 128d en CPU de Colab.

## Comparativa con modelos similares

| Modelo | Parametros | Dimensiones | Tamano | Core15 Avg | All28 Avg | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Bina-Embed-En-12M | 12,3 M | 384/128/64 | 12,4 MB (int8, 384d) | 56,29 | 52,58 | Apache 2.0 | Hugging Face |
| minishlab/blink-8M | 7,7 M | 256 | 31,0 MB | 56,25 | 54,19 | No disponible | Hugging Face |
| minishlab/potion-retrieval-32M | 32,0 M | 512 | ~128 MB | 55,00 | 53,17 | No disponible | Hugging Face |
| erikkaum/lattice-retrieval | 31,3 M | 1024 | 125,0 MB (int8: 31,3 MB) | 56,93 | 55,13 | No disponible | Hugging Face |
| BAAI/bge-small-en-v1.5 | 33,4 M | 384 | ~133 MB | 64,84 | 63,00 | No disponible | Hugging Face |

Bina-Embed-En-12M es el mas compacto del grupo (12,4 MB frente a 31-133 MB) y supera a potion-retrieval-32M y static-retrieval-mrl-en-v1 en la media All28, aunque queda por detras de blink-8M y lattice-retrieval en recuperacion. Frente al Transformer bge-small-en-v1.5, la diferencia de calidad es de unos 10 puntos en All28 a cambio de una reduccion de tamano de aproximadamente 10x y la eliminacion total de PyTorch.

## Limitaciones y advertencias

- Al promediar tokens sin atencion, el modelo pierde el orden de las palabras: frases con las mismas palabras en roles distintos pueden obtener puntuaciones similares.
- Solo soporta ingles; el rendimiento en otros idiomas no esta disponible y previsiblemente sera bajo.
- Los resultados en recuperacion (Retr4: 38,10; NanoBEIR-13: 48,30) son inferiores a los de modelos Transformer como bge-small-en-v1.5, por lo que no es adecuado para tareas de retrieval de alta precision sin combinar con reranking o modelos mayores.
- La licencia Apache 2.0 permite uso comercial con atribucion; no presenta restricciones adicionales conocidas.
- Al ser un modelo estatico, no maneja razonamiento, generacion ni contexto largo; no debe usarse para tareas que requieran comprension secuencial.
- El repositorio tiene 0 descargas y 0 likes y el modelo fue creado en diciembre de 2026, por lo que la validacion comunitaria es practicamente nula.
- El sesgo se hereda de los datos de entrenamiento del autor, que no se detallan en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SamModelLab/bina-embed-en-12m
- Modelo de referencia model2vec (familia tecnica): https://huggingface.co/minishlab/potion-retrieval-32M
- Blink-8M (comparativa): https://huggingface.co/minishlab/blink-8M
- Lattice-retrieval (comparativa): https://huggingface.co/erikkaum/lattice-retrieval
- BAAI/bge-small-en-v1.5 (comparativa): https://huggingface.co/BAAI/bge-small-en-v1.5
- Evaluacion MTEB: https://github.com/embeddings-benchmark/mteb
