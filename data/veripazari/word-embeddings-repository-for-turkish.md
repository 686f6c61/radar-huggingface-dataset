# veripazari/Word-Embeddings-Repository-for-Turkish

## Resumen

El repositorio `veripazari/Word-Embeddings-Repository-for-Turkish` es un archivo de documentación en turco de un proyecto de embeddings de palabras para el idioma turco, originalmente desarrollado por el colectivo Turkish-Word-Embeddings y reempaquetado por la plataforma VeriPazarı. No se trata de un modelo de lenguaje generativo, sino de un repositorio de vectores estáticos (word2vec, GloVe, fastText) y de recursos asociados (corpus, conjuntos de evaluación intrínseca y extrínseca) para tareas de procesamiento del lenguaje natural en turco.

El proyecto busca construir un depósito completo de vectores de palabras para el turco aplicando cada método de vectorización sobre distintos corpus y dimensiones, y evaluándolos en tareas de analogía, similitud, análisis de sentimiento, reconocimiento de entidades y etiquetado morfosintáctico. La model card cita el artículo arXiv 2405.07778 como referencia principal del trabajo.

Es relevante ahora porque centraliza corpus abiertos en turco (BOUN Web Corpus, HuaweiCorpus, Turkish CoNLL17) y conjuntos de evaluación estandarizados, lo que facilita la reproducibilidad en una lengua con recursos comparativamente escasos. El repositorio de Hugging Face tiene 0 descargas, 0 likes y un tamaño de 0.0 GB, por lo que los pesos no parecen estar alojados en esta réplica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Embeddings de palabras estáticos (word2vec, GloVe, fastText) y contextuales previstos (BERT, ELMo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo generativo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | turco (tr) |
| Licencia | MIT |
| Formato de pesos | no disponible en esta réplica (el repo pesa 0.0 GB) |

## Arquitectura y entrenamiento

El proyecto no define una arquitectura única, sino un marco comparativo. En una primera fase se generan vectores con tres métodos estáticos: word2vec (en sus variantes skip-gram y CBOW, según las referencias 1310.4546 y 1301.3781), GloVe y fastText (1607.04606). En fases posteriores se contemplan métodos contextuales como BERT (1810.04805) y ELMo (1802.05365). Cada método se aplica con distintos corpus y distintas dimensiones de vector, y se evalúa en tareas de analogía y similitud.

Los corpus de entrenamiento citados son el BOUN Web Corpus, el HuaweiCorpus y el Turkish CoNLL17 Corpus. No se especifica en la información disponible el número de tokens, la composición exacta del dataset ni si hubo ajuste fino con RLHF o DPO (no aplicable a embeddings estáticos). La innovación principal es la estandarización de recursos de evaluación: conjuntos intrínsecos como el de Güngör et al. (29.364 ejemplos de analogía sintáctica), el de Kurt (3.296 ejemplos de analogía semántica), WordSimTr (140 pares) y AnlamVer (500 pares), además de conjuntos extrínsecos para análisis de sentimiento, NER y PoS.

## Capacidades

- Generación de representaciones vectoriales de palabras en turco mediante word2vec, GloVe y fastText.
- Soporte previsto para representaciones contextuales con BERT y ELMo (según la hoja de ruta del proyecto).
- Evaluación de analogías sintácticas y semánticas sobre conjuntos estandarizados.
- Evaluación de similitud semántica con WordSimTr y AnlamVer.
- Evaluación extrínseca en análisis de sentimiento (tres datasets), reconocimiento de entidades nombradas y etiquetado PoS.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo.
- No dispone de modo thinking, visión ni audio.

## Casos de uso

- Análisis de sentimiento en turco: los embeddings sirven como capa de entrada para clasificadores entrenados sobre los datasets Turkish Movie, Turkish Sentiment Analysis y Turkish Twitter, con volúmenes de 16.100, 286.854 y 1.055 frases de entrenamiento respectivamente.
- Reconocimiento de entidades nombradas: se pueden usar como características para modelos secuenciales sobre el corpus de periódicos nacionales turcos con etiquetas NER (28.468 frases de entrenamiento).
- Etiquetado morfosintáctico (PoS): útiles como representación de entrada para taggers entrenados sobre UD BOUN Treebank (8.782 frases de entrenamiento).
- Búsqueda semántica y similitud léxica: los vectores permiten calcular distancias entre palabras para sistemas de recuperación de información o expansión de consultas en turco.
- Resolución de analogías léxicas: evaluación y uso en tareas que requieren relaciones morfológicas del turco, gracias al conjunto de analogía sintáctica de Güngör et al.
- Investigación en lingüística computacional: comparación sistemática de métodos de vectorización (word2vec, GloVe, fastText, BERT, ELMo) sobre una misma lengua y corpus, facilitando estudios de reproducibilidad.
- Preprocesamiento para pipelines de NLP en turco: los embeddings pueden alimentar modelos posteriores de clasificación, clustering o deduplicación de textos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe los conjuntos de evaluación y las metodologías, pero no incluye tablas con métricas numéricas (precisión, recall, F1, correlación de Spearman) para los modelos entrenados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al tratarse de embeddings estáticos, el coste depende de la dimensión del vector y del tamaño del vocabulario, no de parámetros de un transformer.
- GPU recomendadas: no disponible; los embeddings estáticos suelen ejecutarse en CPU sin problemas.
- Compatibilidad con GPU de consumo: previsiblemente sí para los métodos estáticos (word2vec, GloVe, fastText), aunque no se aportan cifras concretas.
- Opciones de despliegue: la model card menciona `gensim==4.3.1` para word2vec, `tensorflow==2.10` para la implementación de word2vec en TensorFlow y `elmoformanylangs==0.0.4` para ELMo. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros repositorios de embeddings para turco ni métricas que permitan establecer una comparación cuantitativa.

## Limitaciones y advertencias

- Esta réplica en Hugging Face tiene un tamaño de 0.0 GB, por lo que no contiene los pesos ni los vectores; solo documentación. Es necesario acudir al repositorio original de GitHub para obtener los artefactos.
- Es un repositorio de embeddings, no un modelo de lenguaje: no genera texto ni mantiene conversaciones.
- Los sesgos de los corpus subyacentes (BOUN Web Corpus, HuaweiCorpus, CoNLL17) pueden reflejar sesgos sociales o de dominio presentes en los textos turcos recopilados.
- La cobertura lingüística se limita al turco; no se contemplan otros idiomas.
- La licencia MIT permite uso comercial, pero conviene verificar las licencias de los corpus y datasets de evaluación enlazados, que pueden tener condiciones distintas.
- La documentación está en turco y ha sido traducida por VeriPazarı; pueden existir discrepancias con la fuente original.
- No se especifican dimensiones de vector, tamaños de vocabulario ni hiperparámetros concretos en la información disponible, lo que dificulta la reproducibilidad sin consultar el repositorio original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/Word-Embeddings-Repository-for-Turkish
- Repositorio original en GitHub: https://github.com/Turkish-Word-Embeddings/Word-Embeddings-Repository-for-Turkish
- Wiki del proyecto: https://github.com/Turkish-Word-Embeddings/Word-Embeddings-Repository-for-Turkish/wiki
- Release v1.0.0: https://github.com/Turkish-Word-Embeddings/Word-Embeddings-Repository-for-Turkish/releases/tag/v1.0.0
- Artículo principal: https://arxiv.org/abs/2405.07778
- Plataforma VeriPazarı: https://veripazari.com.tr
- BOUN Web Corpus: https://tulap.cmpe.boun.edu.tr/entities/corpus/c9f404aa-64da-4be5-a173-99b141bde7bd
- HuaweiCorpus: https://github.com/onurgu/linguistic-features-in-turkish-word-representations/releases/tag/v1.0
- Turkish CoNLL17 Corpus: http://vectors.nlpl.eu/repository/
- Referencia word2vec (1310.4546): https://arxiv.org/abs/1310.4546
- Referencia word2vec (1301.3781): https://arxiv.org/abs/1301.3781
- Referencia GloVe: https://nlp.stanford.edu/pubs/glove.pdf
- Referencia fastText (1607.04606): https://arxiv.org/abs/1607.04606
- Referencia BERT (1810.04805): https://arxiv.org/abs/1810.04805
- Referencia ELMo (1802.05365): https://arxiv.org/abs/1802.05365
- Referencia UD BOUN Treebank (2002.10416): https://arxiv.org/abs/2002.10416
- Conjunto de analogía de Kurt: https://github.com/bunyamink/word-embedding-models/tree/master/datasets/analogy
- WordSimTr: https://wlv.openrepository.com/handle/2436/623576
- AnlamVer: https://aclanthology.org/C18-1323/
- Dataset de sentimiento en Hugging Face: https://huggingface.co/datasets/winvoker/turkish-sentiment-analysis-dataset
- Issue de elmoformanylangs: https://github.com/HIT-SCIR/ELMoForManyLangs/issues/100
