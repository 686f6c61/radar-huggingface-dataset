# veripazari/tr_core_news_lg

## Resumen

`tr_core_news_lg` es el pipeline grande de procesamiento de lenguaje natural para turco del proyecto TrSpaCy, desarrollado originalmente por Duygu Altinok dentro de turkish-nlp-suite y reempaquetado por VeriPazari como archivo comunitario. No es un modelo generativo ni un LLM: es un pipeline de spaCy (version 3.4.2) compuesto por tok2vec, tagger, morphologizer, lemmatizer entrenable, parser y reconocedor de entidades nombradas (NER), orientado a tareas clasicas de PLN sobre texto en turco.

El modelo resuelve el etiquetado linguistico completo de una frase turca: tokenizacion, analisis morfologico, lematizacion, analisis de dependencias y extraccion de entidades. Su relevancia radica en que el turco es una lengua aglutinante y de orden flexible, lo que complica el analisis morfologico y sintactico; disponer de un pipeline preentrenado con 1552 etiquetas repartidas entre tres componentes ahorra meses de anotacion y entrenamiento a quien necesite procesar corpus turcos.

El repositorio ocupa 0,7 GB e incluye 200.000 vectores de palabras unicos de 300 dimensiones derivados de vectores Floret entrenados sobre el corpus MC4. Esta etiquetado como `token-classification` en el Hub y su licencia es CC BY-SA 4.0, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline spaCy con tok2vec (embeddings contextuales), tagger, morphologizer, trainable_lemmatizer y parser dependency-based |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (limitado por la longitud de documento que procese spaCy; no es un modelo de contexto largo) |
| Tipos de cuantizacion | no disponible (pesos spaCy nativos; no se distribuyen variantes GGUF ni cuantizadas) |
| Idiomas soportados | turco (tr) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | modelo spaCy empaquetado (no safetensors ni GGUF); version 3.4.2, compatible con spaCy >=3.4.2,<3.5.0 |
| Vectores | 200.000 vectores unicos de 300 dimensiones (Floret, corpus MC4) |
| Etiquetas | 1552 etiquetas en 3 componentes (tagger, morphologizer, ner) |
| Tamano del repositorio | 0,7 GB |

## Arquitectura y entrenamiento

El pipeline sigue la arquitectura estandar de spaCy 3.x: un componente `tok2vec` compartido que produce representaciones contextuales de token a partir de embeddings estaticos y una CNN, alimentando despues cabezas especificas. El `tagger` asigna etiquetas XPOS con esquema detalado (1552 etiquetas posibles contando tagger y morphologizer), el `morphologizer` predice rasgos universales UFeats (caso, numero, persona, tiempo, aspecto, polaridad, etc.), el `trainable_lemmatizer` genera lemas, y el `parser` produce arboles de dependencias con etiquetas UD. El componente NER completa el analisis con entidades nombradas.

Los datos de entrenamiento declarados son el treebank UD Turkish BOUN para tareas morfosintacticas, el Turkish Wiki NER Dataset de Duygu Altinok para NER, el corpus PANX/WikiANN para entidades y los vectores Floret de turco grande (MC4) para las representaciones lexicas. No se documenta el numero de tokens de entrenamiento ni si hubo fases de ajuste fino especificas mas alla del entrenamiento supervisado sobre estos corpus. La innovacion tecnica principal es el uso de vectores Floret (subword) para manejar la morfologia aglutinante del turco, donde una sola palabra puede acumular varios morfemas.

## Capacidades

- Tokenizacion y segmentacion de texto en turco.
- Etiquetado gramatical (POS) con precision declarada del 90,7 % en UPOS y 91,2 % en XPOS.
- Analisis morfologico completo (UFeats) con precision del 89,1 %.
- Lematizacion con precision del 82,3 %.
- Analisis de dependencias sintacticas (UAS 73,5 %, LAS 63,7 %).
- Reconocimiento de entidades nombradas (NER) con F1 de 88,9 %.
- Segmentacion de frases con F1 de 84,5 %.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo discriminativo de etiquetado.
- Capacidad multilingue limitada al turco exclusivamente.

## Casos de uso

- Extraccion de entidades en corpus turcos: usar el componente NER para identificar personas, organizaciones y lugares en noticias, informes o redes sociales, con un F1 cercano al 89 % que resulta suficiente para tareas de enriquecimiento de datos a gran escala.
- Analisis morfologico para motores de busqueda en turco: el morphologizer permite normalizar variantes flexivas y derivativas (aglutinacion) antes de indexar, mejorando la recuperacion frente a busquedas por cadena exacta.
- Preprocesado para pipelines de NLP aguas abajo: el parser y el lematizador generan arboles de dependencias y lemas que alimentan clasificadores, sistemas de extraccion de relaciones o modelos de resumen sobre texto turco.
- Construccion de treebanks y anotacion asistida: usar el pipeline como preanotador en herramientas como Prodigy o Label Studio para acelerar la creacion de corpus anotados en turco, revisando manualmente las predicciones.
- Analisis de sentimiento y mineria de opiniones: la lematizacion y el POS tagging permiten extraer terminos canonicos y patrones sintacticos (sujeto-verbo) en resenas de productos o comentarios, base para clasificadores supervisados.
- Moderacion de contenido y deteccion de entidades sensibles: el NER puede localizar nombres de personas y organizaciones en textos generados por usuarios para anonimizacion o cumplimiento normativo.
- Investigacion linguistica sobre turco: el etiquetado UD completo permite estudios cuantitativos de frecuencia morfologica, estructuras de dependencia y variacion dialectal sobre corpus grandes.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente):

| Tarea | Metrica | Valor |
|---|---|---|
| NER | Precision | 0,8954 |
| NER | Recall | 0,8828 |
| NER | F1 | 0,8890 |
| TAG (XPOS) | Accuracy | 0,9119 |
| POS (UPOS) | Accuracy | 0,9068 |
| Morph (UFeats) | Accuracy | 0,8913 |
| Lemma | Accuracy | 0,8232 |
| Dependencias no etiquetadas | UAS | 0,7348 |
| Dependencias etiquetadas | LAS | 0,6373 |
| Segmentacion de frases | F1 | 0,8447 |

No se han publicado en la informacion disponible resultados comparativos con otros modelos turcos ni cifras de latencia o throughput.

## Requisitos de hardware

- Inferencia en CPU: el pipeline spaCy completo cabe en memoria RAM convencional (menos de 2 GB en carga, dado el repositorio de 0,7 GB con vectores), por lo que funciona en portatiles sin GPU.
- GPU recomendadas: no requiere GPU; si se usa, cualquier GPU con al menos 4 GB de VRAM (GTX 1650, RTX 3050) es suficiente para procesar lotes de documentos.
- Cabe en cualquier GPU de consumo actual; no hay requisito de VRAM significativo.
- Opciones de despliegue: spaCy nativo (`spacy.load`), servidores de inferencia propios con FastAPI o Flask envolviendo el pipeline, y procesamiento por lotes con `nlp.pipe` para throughput alto.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; en CPU, un pipeline tok2vec de este tamano suele procesar decenas de miles de tokens por segundo, pero no se aporta cifra oficial.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tr_core_news_lg (este) | Pipeline spaCy (tok2vec + NER + parser) | Turco | no disponible | no aplica | CC BY-SA 4.0 | Hugging Face |
| tr_core_news_md | Pipeline spaCy mediano | Turco | no disponible | no aplica | CC BY-SA 4.0 | Hugging Face (turkish-nlp-suite) |
| tr_core_news_sm | Pipeline spaCy pequeno | Turco | no disponible | no aplica | CC BY-SA 4.0 | Hugging Face (turkish-nlp-suite) |
| Modelos BERT turcos (p. ej. BERTurk) | Transformer encoder | Turco | ~110M-340M | 512 tokens | MIT / Apache 2.0 | Hugging Face |

La comparativa con los modelos pequeno y mediano de la misma familia es la mas directa: comparten arquitectura y licencia, y difieren en tamano de vectores y capacidad. Frente a un encoder tipo BERTurk, este pipeline ofrece etiquetado linguistico listo para usar sin ajuste fino, mientras que BERTurk requiere entrenamiento especifico para cada tarea. No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo exclusivamente para turco; no procesa otros idiomas.
- No es un modelo generativo: no puede responder preguntas ni mantener conversaciones.
- La licencia CC BY-SA 4.0 obliga a compartir las obras derivadas bajo la misma licencia y a atribuir al autor, lo que puede ser incompatible con productos comerciales cerrados.
- Los resultados de benchmarks son declarados por el autor y no estan verificados de forma independiente (`verified: false`).
- El pipeline esta fijado a spaCy >=3.4.2,<3.5.0; versiones mas recientes de spaCy pueden no cargarlo sin conversion.
- El rendimiento en dependencias es moderado (LAS 0,637), por lo que el analisis sintactico no es apto para tareas que exijan precision alta sin revision.
- Riesgo de errores en textos informales, dialectos, jerga o dominios muy alejados de los corpus de entrenamiento (noticias y Wikipedia).
- El repositorio es un archivo de terceros (VeriPazari) del modelo original de turkish-nlp-suite; conviene verificar la integridad y preferir el repositorio original si esta disponible.
- No se documentan sesgos especificos, pero al entrenarse sobre Wikipedia y noticias puede reflejar los sesgos de esas fuentes.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/veripazari/tr_core_news_lg
- Repositorio original: https://huggingface.co/turkish-nlp-suite/tr_core_news_lg
- Plataforma del compilador: https://veripazari.com.tr
- Repositorio del autor (turkish-nlp-suite): https://github.com/turkish-nlp-suite/turkish-spacy-models
- Treebank UD Turkish BOUN: https://github.com/UniversalDependencies/UD_Turkish-BOUN
- Turkish Wiki NER Dataset: https://github.com/turkish-nlp-suite/NER-datasets/tree/main/Turkish-Wiki-NER-Dataset
- Corpus PANX/WikiANN: http://hlt.sztaki.hu/resources/hunnerwiki.html
- Vectores Floret turcos: https://huggingface.co/turkish-nlp-suite/tr_vectors_web_lg
