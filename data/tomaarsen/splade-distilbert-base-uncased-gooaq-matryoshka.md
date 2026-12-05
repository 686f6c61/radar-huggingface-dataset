# tomaarsen/splade-distilbert-base-uncased-gooaq-matryoshka

## Resumen

splade-distilbert-base-uncased-gooaq-matryoshka es un codificador disperso (sparse encoder) de recuperacion de informacion, desarrollado por tomaarsen sobre el modelo base distilbert-base-uncased de Hugging Face. Implementa la arquitectura SPLADE (Sparse Lexical and Expansion), que combina la expansion de terminos propia de los modelos de lenguaje con la eficiencia de las representaciones lexicas dispersas, produciendo vectores de alta dimension con muy pocos componentes activos. El modelo esta afinado sobre el dataset Gooaq con negativos duros y emplea una perdida Matryoshka dispersa, lo que permite truncar las dimensiones de salida en tiempo de inferencia.

El modelo resuelve el problema de la busqueda semantica en entornos donde el coste de almacenamiento e inferencia es critico: al generar representaciones con una esparsidad superior al 98 % en consultas y al 98,9 % en corpus, el calculo de similitud mediante producto escalar disperso resulta mucho mas barato que la comparacion densa. Con 66.985.530 parametros (aproximadamente 67 millones) y un tamano de repositorio de 0,3 GB, es un modelo ligero orientado a motores de busqueda, sistemas RAG y recuperacion a gran escala.

Su relevancia actual radica en la combinacion de dos tecnicas: la esparsidad aprendida de SPLADE, que ofrece interpretabilidad lexica y compatibilidad con indices invertidos, y el enfoque Matryoshka, que permite ajustar el equilibrio entre precision y coste computacional sin reentrenar. La licencia Apache 2.0 facilita su adopcion en produccion, aunque su soporte linguistico se limita al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DistilBERT) con cabeza SPLADE de proyeccion a vocabulario |
| Parametros totales | 66.985.530 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilbert-base-uncased, un transformer encoder de 6 capas y 66 millones de parametros, sobre el que se anade una cabeza de proyeccion SPLADE que mapea cada token a una distribucion sobre el vocabulario (con activacion ReLU y regularizacion de esparsidad). El resultado es un vector disperso de dimension igual al vocabulario del tokenizador, donde cada componente representa la importancia agregada de un termino, incluyendo expansiones semanticas de terminos no presentes literalmente en el texto.

El entrenamiento se realizo sobre el dataset tomaarsen/gooaq-hard-negatives (99.000 ejemplos, segun la etiqueta dataset_size), con una combinacion de perdidas: CachedSpladeLoss, SparseMatryoshkaLoss, FlopsLoss y SparseMultipleNegativesRankingLoss. La inclusion de FlopsLoss penaliza el coste computacional de las representaciones, incentivando la esparsidad; SparseMatryoshkaLoss permite que el modelo aprenda representaciones truncables a multiples dimensiones, de modo que se puede seleccionar un subconjunto de dimensiones activas en inferencia con una perdida de precision controlada. Los negativos duros del dataset mejoran la discriminacion entre documentos relevantes y distractores cercanos.

## Capacidades

- Generacion de representaciones dispersas para recuperacion de informacion (sparse retrieval) en ingles.
- Expansion de terminos: el vector resultante incluye pesos para terminos no presentes en el texto original, mejorando el recall semantico.
- Truncamiento Matryoshka: permite reducir el numero de dimensiones activas en inferencia para ajustar coste y precision.
- Compatibilidad con indices invertidos y motores de busqueda lexicos gracias a la naturaleza dispersa de las representaciones.
- Extraccion de caracteristicas (feature-extraction) mediante la libreria sentence-transformers.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un modelo de embedding, no generativo.
- Capacidades multilingues limitadas al ingles.

## Casos de uso

- Busqueda semantica en motores de recuperacion: el modelo genera vectores dispersos que pueden indexarse en motores como Elasticsearch o Lucene, combinando la interpretabilidad lexica con la expansion semantica de SPLADE, lo que mejora el recall frente a BM25 puro.
- Sistemas RAG (retrieval-augmented generation): actua como recuperador en pipelines de generacion aumentada, donde su baja esparsidad (46,5 dimensiones activas por consulta de media) reduce el coste de almacenamiento y el tiempo de calculo de similitudes frente a embeddings densos.
- Recuperacion a gran escala con restricciones de memoria: con una esparsidad del 99,85 % en consultas, el indice invertido resultante ocupa ordenes de magnitud menos que un indice denso equivalente, adecuado para corpus de millones de documentos en infraestructura modesta.
- Filtrado y deduplicacion de documentos: la representacion dispersa permite comparar documentos mediante producto escalar disperso, identificando duplicados o near-duplicates en pipelines de limpieza de datos.
- Busqueda en dominios con vocabulario especializado (preguntas y respuestas, documentacion tecnica): el afinado sobre Gooaq, un dataset de pares pregunta-respuesta, lo hace adecuado para recuperacion de respuestas en ingles.
- Ajuste fino del equilibrio precision-coste en produccion: gracias a Matryoshka, se puede truncar el vector a menos dimensiones activas para reducir latencia en escenarios de alto QPS, aceptando una perdida controlada de nDCG.
- Recuperacion en entornos con requisitos de interpretabilidad: al ser un modelo disperso, es posible inspeccionar que terminos contribuyen a la puntuacion de relevancia, algo inviable con embeddings densos.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados):

| Metrica | NanoMSMARCO | NanoNFCorpus |
|---|---|---|
| Dot Accuracy@1 | 0,44 | 0,46 |
| Dot Accuracy@3 | 0,66 | 0,54 |
| Dot Accuracy@5 | 0,78 | 0,58 |
| Dot Accuracy@10 | 0,82 | 0,62 |
| Dot Precision@1 | 0,44 | 0,46 |
| Dot Precision@3 | 0,22 | 0,34 |
| Dot Precision@5 | 0,156 | 0,30 |
| Dot Precision@10 | 0,082 | 0,248 |
| Dot Recall@1 | 0,44 | 0,0375 |
| Dot Recall@3 | 0,66 | 0,0655 |
| Dot Recall@5 | 0,78 | 0,0961 |
| Dot Recall@10 | 0,82 | 0,1400 |
| Dot nDCG@10 | 0,6231 | no disponible |
| Dot MRR@10 | 0,5597 | no disponible |
| Dot MAP@100 | 0,5694 | no disponible |

Metricas de esparsidad y coste (identicas en ambos conjuntos segun la model card):

| Metrica | Valor |
|---|---|
| Query active dims | 46,54 |
| Query sparsity ratio | 0,9985 |
| Corpus active dims | 313,53 |
| Corpus sparsity ratio | 0,9897 |
| Avg FLOPs | 13,87 |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision FP32 (67 millones de parametros, aproximadamente 268 MB de pesos); en FP16, unos 134 MB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; el modelo cabe holgadamente en tarjetas consumer como RTX 3060, RTX 4060, RTX 4090, e incluso en CPU para cargas moderadas.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: sentence-transformers (libreria nativa), Text Embeddings Inference (TEI, etiqueta text-embeddings-inference en el repo), y exportacion a ONNX para inferencia optimizada. No se documenta soporte nativo para vLLM, llama.cpp u Ollama, ya que no es un modelo generativo.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El bajo numero de FLOPs medios (13,87) sugiere un coste de similitud muy reducido, pero no se aportan mediciones de latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| splade-distilbert-base-uncased-gooaq-matryoshka | 66,99 M | no disponible | Sparse encoder (SPLADE) | apache-2.0 | Hugging Face |
| splade-v3 (naver) | no disponible | no disponible | Sparse encoder (SPLADE) | no disponible | Hugging Face |
| BGE-M3 (BAAI) | no disponible | no disponible | Denso + disperso + multi-vector | MIT | Hugging Face |
| E5-base-v2 (Microsoft) | no disponible | no disponible | Denso | MIT | Hugging Face |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada para establecer una comparacion cuantitativa con estos modelos. La ventaja diferencial de este modelo frente a los densos es su esparsidad (99,85 % en consultas), que reduce el coste de almacenamiento e inferencia en recuperacion a gran escala.

## Limitaciones y advertencias

- Solo soporta ingles; no se ha entrenado ni evaluado en otros idiomas.
- Es un modelo de embedding para recuperacion, no un modelo generativo: no produce texto, no razona y no soporta tool calling.
- Riesgo de sesgos heredados de distilbert-base-uncased y del dataset Gooaq, que pueden reflejar sesgos de genero, raza o dominio en las representaciones.
- La expansion de terminos de SPLADE puede introducir ruido semantico en dominios muy especializados, generando falsos positivos en la recuperacion.
- Los resultados de benchmarks son declarados por el autor y no estan verificados (verified: false en la model card); deben tomarse con cautela.
- El truncamiento Matryoshka implica un compromiso entre coste y precision: reducir dimensiones activas degrada el nDCG, por lo que debe validarse en el dominio de produccion.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base distilbert-base-uncased conserva su propia licencia (Apache 2.0), sin restricciones adicionales conocidas.
- No se documenta la longitud maxima de contexto soportada; debe validarse empiricamente antes de usarlo con documentos largos.
- El modelo tiene un numero muy bajo de descargas (119) y likes (1), lo que sugiere poca validacion comunitaria en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tomaarsen/splade-distilbert-base-uncased-gooaq-matryoshka
- Modelo base distilbert-base-uncased: https://huggingface.co/distilbert/distilbert-base-uncased
- Dataset gooaq-hard-negatives: https://huggingface.co/datasets/tomaarsen/gooaq-hard-negatives
- Paper SPLADE (arXiv:2101.06983): https://arxiv.org/abs/2101.06983
- Paper SPLADE v2 (arXiv:2107.05720): https://arxiv.org/abs/2107.05720
- Paper Matryoshka Representation Learning (arXiv:2205.13147): https://arxiv.org/abs/2205.13147
- Paper Multiple Negatives Ranking (arXiv:1705.00652): https://arxiv.org/abs/1705.00652
- Paper Sentence-BERT (arXiv:1908.10084): https://arxiv.org/abs/1908.10084
- Paper DistilBERT (arXiv:1910.01108): https://arxiv.org/abs/1910.01108
- Paper FLOPs regularization (arXiv:2205.04733): https://arxiv.org/abs/2205.04733
- Paper dense retrieval (arXiv:2004.05665): https://arxiv.org/abs/2004.05665
- Paper contrastive learning (arXiv:1807.03748): https://arxiv.org/abs/1807.03748
