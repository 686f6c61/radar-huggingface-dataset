# turkish-nlp-suite/tr_core_news_md

## Resumen

`tr_core_news_md` es el pipeline mediano de spaCy para turco publicado por el proyecto turkish-nlp-suite (Duygu Altinok). No es un modelo generativo, sino una cadena de procesamiento lingüístico completo para análisis de texto en turco: tokenización, etiquetado POS, morfología, lematización, análisis sintáctico de dependencias y reconocimiento de entidades nombradas. Se distribuye como paquete spaCy versión 3.4.2 y está pensado para ejecutarse en CPU.

El componente diferencial es su representación léxica: incorpora 50.000 vectores de palabra Floret de 300 dimensiones, entrenados sobre el corpus MC4 en turco. Esto permite que el modelo tenga cobertura léxica amplia sin cargar un transformer, manteniendo el tamaño del repositorio en alrededor de 0,5 GB.

Su relevancia práctica reside en que el turco es una lengua aglutinante y de morfología rica, donde los modelos NER y POS genéricos multilingües rinden peor. Este pipeline está entrenado específicamente sobre UD Turkish BOUN, el Turkish Wiki NER Dataset y PANX/WikiANN, con 1.572 etiquetas repartidas entre sus cuatro componentes supervisados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline spaCy sobre tok2vec con vectores de palabra Floret; componentes tagger, morphologizer, trainable_lemmatizer, parser y ner |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento a nivel de documento, sin ventana fija declarada) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Turco (tr) |
| Licencia | CC-BY-SA 4.0 |
| Formato de pesos | Paquete spaCy (no se publican pesos en formato safetensors ni GGUF) |
| Version | 3.4.2 |
| Compatibilidad spaCy | >=3.4.2,<3.5.0 |
| Vectores | 50.000 vectores unicos de 300 dimensiones (Floret, corpus MC4) |
| Tamano del repositorio | 0,5 GB |
| Etiquetas | 1.572 etiquetas en 4 componentes |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura estándar de pipeline spaCy v3: un `tok2vec` compartido que produce representaciones contextuales de token y alimenta a cinco componentes en cascada (`tagger`, `morphologizer`, `trainable_lemmatizer`, `parser` y `ner`). El `tok2vec` combina la tabla de embeddings estáticos con una codificación contextual entrenada, de modo que la precisión de los componentes supervisados depende tanto de los vectores Floret como del ajuste del tok2vec sobre los datos anotados.

Los datos de entrenamiento declarados son tres:

- UD Turkish BOUN (Universal Dependencies), para POS, morfología, lematización y dependencias.
- Turkish Wiki NER Dataset, de Duygu Altinok (Co-one Istanbul), para NER.
- PANX/WikiANN, para ampliar la cobertura de entidades.

Los vectores de palabra provienen de Floret entrenados sobre el corpus MC4 en turco, publicados como `tr_vectors_web_md`. No se documenta en la información disponible el uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo por otro lado ajeno a un modelo de etiquetado de tokens.

## Capacidades

- Tokenización y segmentación de texto en turco.
- Etiquetado POS fino (XPOS), con 119 etiquetas declaradas para el tagger.
- Etiquetado POS universal (UPOS) mediante morphologizer.
- Análisis morfológico con rasgos UFeats (caso, número, persona, tiempo, polaridad, evidencia, aspecto).
- Lematización entrenable, con un accuracy declarado de 0,8172.
- Análisis sintáctico de dependencias (parser), con UAS 0,7275 y LAS 0,6355.
- Reconocimiento de entidades nombradas (NER), con F-score 0,8894.
- Segmentación de oraciones, con F-score 0,8349.
- Ejecución en CPU sin GPU, con tiempos de inferencia bajos propios de spaCy.
- No es un modelo generativo: no admite tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Extracción de entidades en documentos turcos: noticias, contratos o informes donde se necesitan nombres de personas, organizaciones y lugares con un F-score de 0,8894. Al ejecutarse en CPU, es viable procesar volúmenes grandes sin coste de GPU.
- Enriquecimiento de corpus para investigación lingüística: análisis morfológico completo (caso, número, posesivo, tiempo) sobre textos turcos, útil en proyectos de lingüística computacional que trabajan con el paralelismo entre XPOS y rasgos UFeats.
- Preprocesado para sistemas downstream de clasificación de texto o búsqueda: la lematización y el etiquetado POS permiten normalizar términos y construir índices o características léxicas más precisos en una lengua aglutinante.
- Análisis de opiniones y redes sociales: segmentación de oraciones y dependencias para identificar sujetos, objetos y modificadores en comentarios de usuarios turcos, como paso previo a modelos de sentimiento.
- Indexación semántica y búsqueda en documentos: el parser produce relaciones de dependencia que pueden alimentar extractores de tripletas o sistemas de base de conocimiento.
- Procesamiento por lotes en entornos sin GPU: servidores de bajo coste o contenedores CPU que ingieren flujos continuos de texto turco y devuelven anotaciones estructuradas en formato Doc/JSON de spaCy.
- Construcción de datasets anotados asistida: el pipeline sirve como preetiquetador para revisión humana en tareas de NER o dependencias, reduciendo el esfuerzo manual.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index de la model card (todos con `verified: false`, es decir, no verificados de forma independiente):

| Tarea | Metrica | Valor |
|---|---|---|
| NER | Precision | 0,8890 |
| NER | Recall | 0,8897 |
| NER | F-score | 0,8894 |
| TAG (XPOS) | Accuracy | 0,9142 |
| POS (UPOS) | Accuracy | 0,9052 |
| MORPH (UFeats) | Accuracy | 0,8893 |
| LEMMA | Accuracy | 0,8172 |
| Unlabeled dependencies | UAS | 0,7275 |
| Labeled dependencies | LAS | 0,6355 |
| SENT | F-score | 0,8349 |

No se han publicado en la información disponible resultados comparativos frente a otros modelos turcos, ni cifras de rendimiento (throughput o latencia) medidas en hardware concreto.

## Requisitos de hardware

- Inferencia en CPU: es el escenario de diseño del modelo; admite despliegue sin GPU.
- VRAM estimada: no disponible; el paquete ocupa aproximadamente 0,5 GB en disco y la mayor parte de los vectores reside en memoria principal.
- GPU recomendadas: no se requiere GPU; cualquier GPU consumer sería redundante. No hay datos de aceleración con CUDA para este paquete.
- Cabe en GPU consumer: sí, pero no es necesario; el modelo está orientado a CPU.
- Opciones de despliegue: `pip install` del paquete spaCy y carga con `spacy.load("tr_core_news_md")`; servidores HTTP propios con FastAPI o similar; contenedores Docker sin pasarela CUDA.
- Compatibilidad: spaCy >=3.4.2,<3.5.0, lo que limita el uso con versiones más recientes del framework.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos verificables de otros modelos turcos equivalentes en la información proporcionada que permitan una comparación numérica rigurosa. Los modelos de la propia familia de turkish-nlp-suite (p. ej. variantes pequeña o grande del pipeline turco de spaCy) y los modelos multilingües de spaCy comparables no están documentados aquí con sus métricas. Los datos que el autor declara son los de la tabla de benchmarks anterior y no se acompañan de cifras de modelos alternativos.

## Limitaciones y advertencias

- Licencia CC-BY-SA 4.0: permite uso comercial, pero obliga a atribución y a compartir obras derivadas bajo la misma licencia, lo que puede ser un impedimento en productos propietarios.
- El model-index declara los resultados como no verificados; conviene validarlos en el dominio concreto de aplicación antes de comprometerse con umbrales de calidad.
- Solo soporta turco; no es multilingüe.
- El LAS de 0,6355 es la métrica más baja del pipeline, lo que indica que el análisis de dependencias puede ser insuficiente para extracción de relaciones sensible a etiquetas.
- Dependencia fija de spaCy 3.4.x: puede quedar fuera de soporte con versiones más recientes del framework.
- Se han publicado 8 "likes" y unas 4.562 descargas, lo que sugiere una comunidad reducida y, por tanto, menor validación independiente.
- No se documentan sesgos lingüísticos concretos ni coberturas dialectales del turco; los datos de entrenamiento provienen principalmente de UD Turkish BOUN, Wikipedia y el corpus MC4, lo que puede sesgar hacia texto escrito y enciclopédico.
- El tamaño del repo (0,5 GB) y la carga de 50.000 vectores de 300 dimensiones implican consumo de RAM apreciable en despliegues de alta concurrencia.
- El parser no está entrenado para dominio conversacional informal; el rendimiento en redes sociales o transcripciones puede degradarse respecto a los valores declarados.

## Enlaces

- Hugging Face: https://huggingface.co/turkish-nlp-suite/tr_core_news_md
- Repositorio de modelos: https://github.com/turkish-nlp-suite/turkish-spacy-models
- UD Turkish BOUN: https://github.com/UniversalDependencies/UD_Turkish-BOUN
- Turkish Wiki NER Dataset: https://github.com/turkish-nlp-suite/NER-datasets/tree/main/Turkish-Wiki-NER-Dataset
- PANX/WikiANN: http://hlt.sztaki.hu/resources/hunnerwiki.html
- Vectores Floret: https://huggingface.co/turkish-nlp-suite/tr_vectors_web_md
- DOI: 10.57967/hf/0093
