# turkish-nlp-suite/tr_core_news_lg

## Resumen

`tr_core_news_lg` es el pipeline grande de spaCy para turco desarrollado por Duygu Altinok dentro del proyecto turkish-nlp-suite (TrSpaCy). No es un modelo generativo, sino un conjunto de componentes de procesamiento lingüístico entrenados para análisis morfosintáctico y reconocimiento de entidades nombradas en turco: etiquetado POS, morfología, lematización, análisis de dependencias y NER.

El pipeline se apoya en vectores de palabra Floret de 200.000 entradas y 300 dimensiones, entrenados sobre el corpus MC4 en turco, y agrupa los componentes `tok2vec`, `tagger`, `morphologizer`, `trainable_lemmatizer` y `parser`, con un esquema de 1.552 etiquetas repartidas entre tres componentes. Su relevancia radica en cubrir una lengua aglutinante y de recursos limitados como el turco con un pipeline listo para producción, integrado en la API estándar de spaCy (versión 3.4.2) y con licencia CC-BY-SA-4.0.

La versión publicada data de noviembre de 2022 y el repositorio ocupa aproximadamente 1,0 GB, principalmente por los vectores y los pesos del pipeline. Está orientado a tareas de extracción de información y preprocesamiento lingüístico, no a generación de texto ni a razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de spaCy (componentes tok2vec, tagger, morphologizer, trainable_lemmatizer y parser) con vectores de palabra Floret de 300 dimensiones |
| Parametros totales | No disponible (el autor no publica el recuento de parametros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (el modelo procesa documentos completos por frases y tokens, sin ventana de contexto generativa) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | Pesos de spaCy (paquete instalable de spaCy 3.4.2); tamano del repositorio de 1,0 GB |

Otros datos tecnicos relevantes:

| Parametro | Valor |
|---|---|
| Nombre del pipeline | tr_core_news_lg |
| Version | 3.4.2 |
| Compatibilidad | spaCy >=3.4.2, <3.5.0 |
| Componentes | tok2vec, tagger, morphologizer, trainable_lemmatizer, parser (el esquema incluye tambien NER segun los benchmarks declarados) |
| Vectores | 200.000 vectores unicos de 300 dimensiones (Floret) |
| Etiquetas | 1.552 etiquetas en 3 componentes |
| Pipeline por defecto | tok2vec, tagger, morphologizer, trainable_lemmatizer, parser |
| Autor | Duygu Altinok (turkish-nlp-suite) |
| DOI | 10.57967/hf/0094 |
| Descargas | 612 |
| Likes | 9 |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura de pipelines de spaCy 3.x: un componente `tok2vec` que produce representaciones contextuales de token a partir de los vectores fijos, seguido de cabezas de clasificacion por token para el etiquetado POS (`tagger`), la morfologia (`morphologizer`), la lematizacion entrenable (`trainable_lemmatizer`) y el analisis de dependencias (`parser`). Los vectores de palabra son Floret estáticos de 200.000 entradas y 300 dimensiones, entrenados sobre el corpus MC4 en turco, que se usan como entrada y no se actualizan durante el entrenamiento de las cabezas.

Los datos de entrenamiento citados por el autor son el treebank UD Turkish BOUN (Universal Dependencies), el Turkish Wiki NER Dataset de Duygu Altinok (Co-one Istanbul), el conjunto PANX/WikiANN y los vectores Floret del corpus MC4. No se indica en la informacion disponible el numero total de tokens de entrenamiento, ni si se emplearon tecnicas de ajuste tipo RLHF o DPO (no aplicables a un modelo discriminativo de este tipo). Tampoco se documentan innovaciones tecnicas adicionales mas alla del uso de vectores Floret y de la lematizacion entrenable nativa de spaCy.

## Capacidades

- Etiquetado de partes de la oracion (POS, UPOS) con una precision declarada del 90,68%.
- Etiquetado de subcategorias finas (XPOS) con una precision declarada del 91,19%.
- Analisis morfologico (rasgos UFeats) con una precision declarada del 89,13%.
- Lematizacion entrenable con una precision declarada del 82,32%.
- Analisis de dependencias: UAS de 0,735 y LAS de 0,637 segun los datos declarados.
- Reconocimiento de entidades nombradas (NER) con F1 declarado de 0,889.
- Segmentacion de frases con F-score declarado de 0,845.
- Procesamiento de texto turco con tokenizacion adaptada a una lengua aglutinante.
- No soporta generacion de texto, tool calling, razonamiento multi-paso, vision ni audio.

## Casos de uso

- Extraccion de entidades en noticias y contenidos web en turco: el componente NER (F1 ≈ 0,889) permite detectar personas, organizaciones y lugares en corpus periodisticos para construir indices o bases de conocimiento.
- Normalizacion y preprocesamiento lingüistico para busqueda: la lematizacion (82,3%) y el etiquetado POS permiten reducir terminos a su lema y filtrar por categoria gramatical antes de indexar en un motor de busqueda.
- Analisis de opiniones y reseñas: el pipeline POS y morfologico facilita extraer adjetivos, verbos y polaridad estructural en resenas de productos en turco.
- Construccion de corpus anotados para investigacion: las etiquetas POS, morfologicas y de dependencias sirven como anotacion automatica previa en proyectos de linguistica computacional con turco.
- Moderacion y clasificacion de contenido en plataformas turcoparlantes: el analisis de dependencias y NER ayuda a identificar menciones a entidades y estructuras sintacticas en textos de usuarios.
- Enriquecimiento de datos para pipelines de analitica: la segmentacion de frases y el analisis de dependencias permiten dividir documentos largos y extraer relaciones simples entre terminos antes de alimentar otros modelos.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados de forma independiente):

| Tarea | Metrica | Valor |
|---|---|---|
| NER | Precision | 0,8954 |
| NER | Recall | 0,8828 |
| NER | F-score | 0,8890 |
| TAG (XPOS) | Accuracy | 0,9119 |
| POS (UPOS) | Accuracy | 0,9068 |
| MORPH (UFeats) | Accuracy | 0,8913 |
| LEMMA | Accuracy | 0,8232 |
| Dependencias no etiquetadas | UAS (F-score) | 0,7348 |
| Dependencias etiquetadas | LAS (F-score) | 0,6373 |
| SENTS | F-score | 0,8447 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos turcos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la documentacion del modelo; con un repositorio de 1,0 GB, el uso en CPU es viable para procesamiento por lotes de documentos.
- GPU recomendadas: no especificadas por el autor; el pipeline puede ejecutarse en CPU y, si se usa `spacy.require_gpu()`, en GPU consumer (por ejemplo, RTX 3060 o superiores) sin requisitos documentados.
- Cabe en GPU consumer: si, aunque no es necesario para inferencia; el modelo esta pensado para ejecutarse en CPU.
- Opciones de despliegue: instalacion como paquete de spaCy (`python -m spacy download` o `pip install` del repositorio), ejecucion en servidores con CPU, integracion en servicios Python y contenedores. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tr_core_news_lg | No disponible | No disponible | NER F1 0,889; POS 0,907; UAS 0,735 | CC-BY-SA-4.0 | Hugging Face (spaCy) |
| Otros modelos spaCy turcos (tr_core_news_md, tr_core_news_sm) | No disponibles | No disponibles | No disponibles en la informacion proporcionada | No disponible | No disponible |
| Alternativas turcas de NER/POS basadas en transformers | No disponibles | No disponibles | No disponibles en la informacion proporcionada | No disponible | No disponible |

No hay datos suficientes en la informacion proporcionada para una comparativa cuantitativa con modelos alternativos.

## Limitaciones y advertencias

- Modelo discriminativo: no genera texto, no responde preguntas y no soporta razonamiento ni tool calling.
- Cobertura limitada al turco; no se documentan capacidades multilingues.
- El rendimiento declarado no esta verificado de forma independiente (`verified: false` en el model-index), por lo que los valores deben tomarse como referencia del autor.
- El analisis de dependencias tiene un LAS de 0,637, relativamente bajo, lo que limita su uso en tareas de extraccion de relaciones precisas.
- La licencia CC-BY-SA-4.0 exige atribucion y compartir derivados bajo la misma licencia, lo que puede condicionar el uso comercial y la integracion en productos propietarios.
- El modelo se publico en 2022 y depende de spaCy 3.4.2, por lo que su compatibilidad con versiones mas recientes de spaCy no esta garantizada.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si puede haber errores de etiquetado en entidades y en lemas poco frecuentes.
- No se documentan sesgos conocidos ni el proceso de evaluacion etica del modelo.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/turkish-nlp-suite/tr_core_news_lg)
- [Repositorio turkish-spacy-models (autor)](https://github.com/turkish-nlp-suite/turkish-spacy-models)
- [UD Turkish BOUN](https://github.com/UniversalDependencies/UD_Turkish-BOUN)
- [Turkish Wiki NER Dataset](https://github.com/turkish-nlp-suite/NER-datasets/tree/main/Turkish-Wiki-NER-Dataset)
- [PANX/WikiANN](http://hlt.sztaki.hu/resources/hunnerwiki.html)
- [Vectores Floret turcos (tr_vectors_web_lg)](https://huggingface.co/turkish-nlp-suite/tr_vectors_web_lg)
- [DOI del modelo](https://doi.org/10.57967/hf/0094)
