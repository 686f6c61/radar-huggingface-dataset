# turkish-nlp-suite/tr_core_news_trf

## Resumen

`tr_core_news_trf` es un pipeline de procesamiento del lenguaje natural para turco distribuido en formato spaCy y publicado por el proyecto turkish-nlp-suite bajo el repositorio oficial de TrSpaCy. Integra en un único pipeline spaCy cinco componentes entrenados: etiquetado gramatical (tagger), morfología (morphologizer), lematización entrenable, análisis sintáctico de dependencias (parser) y reconocimiento de entidades nombradas (ner), todos ellos sobre una torre transformer compartida.

El modelo se apoya en `dbmdz/bert-base-turkish-cased` como encoder y se entrenó con recursos anotados de referencia para el turco: UD Turkish BOUN, el Turkish Wiki NER Dataset y PANX/WikiANN. Su relevancia radica en ofrecer un pipeline completo y listo para producción en una lengua morfológicamente rica y de recursos limitados, con una versión mínima de spaCy (>=3.4.2, <3.5.0) y un esquema de etiquetas muy granular (1572 etiquetas repartidas en cuatro componentes).

El paquete ocupa 2,6 GB en el repositorio de Hugging Face, cuenta con 146 descargas y 21 likes en la plataforma, y se distribuye con licencia CC-BY-SA-4.0, lo que condiciona su uso comercial por la cláusula de compartición bajo la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline spaCy con torre transformer compartida basada en `dbmdz/bert-base-turkish-cased` (BERT) y cinco componentes: tagger, morphologizer, trainable_lemmatizer, parser y ner |
| Parametros totales | No disponible (el repositorio declara 2,6 GB de tamaño total; no se indica el recuento de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (modelo en formato spaCy; no se publican variantes cuantizadas) |
| Idiomas soportados | Turco (tr) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | Paquete spaCy (librería spacy, versión 3.4.2); tamaño del repositorio 2,6 GB |
| Version del modelo | 3.4.2 |
| Compatibilidad spaCy | >=3.4.2, <3.5.0 |
| Pipeline por defecto | transformer, tagger, morphologizer, trainable_lemmatizer, parser, ner |
| Vectores estaticos | 0 claves, 0 vectores (0 dimensiones) |
| Dimension de anotacion | 1572 etiquetas en 4 componentes |
| DOI | doi:10.57967/hf/0086 |

## Arquitectura y entrenamiento

El modelo sigue el patrón de pipelines transformer de spaCy: un componente `transformer` cargado con `dbmdz/bert-base-turkish-cased` genera representaciones contextuales que alimentan al resto de componentes (tagger, morphologizer, trainable lemmatizer, parser y ner). No se trata de un modelo generativo, sino de un conjunto de cabezales de clasificación de tokens y de análisis de dependencias sobre una torre BERT cased en turco.

Los datos de entrenamiento declarados por el autor son el corpus UD Turkish BOUN (Universald Dependencies, turco), el Turkish Wiki NER Dataset (Duygu Altinok, Co-one Istanbul) y PANX/WikiANN (Pan et al.). El repositorio no detalla el número de tokens utilizados, la composición exacta del dataset, ni si se aplicaron fases de RLHF o DPO (no procede en un modelo discriminativo de este tipo). Tampoco se describe ninguna innovación técnica destacada como decodificación especulativa o atención lineal; la contribución principal es la integración de cinco componentes en un pipeline spaCy coherente y compatible con TrSpaCy.

## Capacidades

- Reconocimiento de entidades nombradas (NER) en turco: el componente `ner` está incluido en el pipeline y reporta una F1 de 0,9131 en la evaluación declarada.
- Etiquetado gramatical (POS y XPOS): identifica categorías como NOUN, VERB, ADJ, ADP, DET, PRON, PUNCT, NUM, SYM, entre otras, a partir del esquema de etiquetas del componente `tagger`.
- Análisis morfológico (morphologizer): anota rasgos como Case, Number, Person, Tense, Aspect, Mood, VerbForm, Polarity, NumType, PronType, Evident y rasgos de posesión (`Number[psor]`, `Person[psor]`).
- Lematización entrenable: el componente `trainable_lemmatizer` maneja la alta flexión del turco.
- Análisis sintáctico de dependencias: el componente `parser` produce árboles de dependencias etiquetadas (UAS 0,7989 y LAS 0,7190 en la evaluación declarada).
- Segmentación de oraciones: el pipeline incluye capacidades de `SENTS`, con F-Score de 0,8765 según los datos declarados.
- Soporte multilingüe: no disponible; el modelo está entrenado únicamente para turco (código de idioma `tr`).
- Tool calling / function calling: no disponible; no es un modelo generativo ni expone interfaces de herramientas.
- Capacidades de agentes y razonamiento multi-paso: no disponible; el modelo es un componente de análisis lingüístico, no un modelo de conversación.
- Capacidades multimodales (visión, audio): no disponibles.
- Thinking mode: no disponible.

## Casos de uso

- Extracción de entidades para chatbots y asistentes en turco: el componente `ner` con F1 de 0,9131 permite detectar nombres de personas, organizaciones y lugares en turnos de conversación; se integraría como paso previo a la resolución de intenciones y a la consulta a bases de conocimiento.
- Indexación y búsqueda semántica de documentos turcos: el parser y el lematizador marcan la estructura sintáctica y normalizan las formas flexionadas, lo que mejora la precisión en búsquedas sobre corpus legales, periodísticos o currículos donde las variantes morfológicas son frecuentes.
- Anonimización de datos personales en textos turcos: la combinación de NER (personas, organizaciones, localizaciones) con POS permite detectar y enmascarar entidades sensibles antes de almacenar o compartir documentos, cumpliendo requisitos tipo KVKK.
- Procesamiento de contratos y artículos periodísticos: el `tagger` y el `parser` facilitan la extracción de sujetos y complementos en oraciones complejas; el lematizador normaliza las formas verbales y permite clústeres de tópicos por vértice verbal.
- Preprocesamiento para tareas de NLP descendentes: el pipeline puede actuar como capa de análisis para clasificación de textos, sentimiento o extracción de términos, aportando tokenización, POS, lema y dependencias al modelo de destino.
- Muestreo lingüístico y análisis de corpus en investigación: los 1572 esquemas de etiquetas cubren rasgos morfológicos finos (aspecto, evidencialidad, posesión), útiles para estudios diacrónicos o de dialectos del turco.
- Procesado por lotes de grandes volúmenes: al ser un pipeline spaCy estándar, se puede ejecutar con `nlp.pipe` sobre lotes de documentos y desplegarse como servicio HTTP mediante spaCy o un wrapper propio.

## Benchmarks y rendimiento

Los datos siguientes son los declarados por el autor del modelo (campo `model-index` de la model card). Todos figuran como no verificados (`verified: false`).

| Tarea | Metrica | Valor |
|---|---|---|
| NER | Precision | 0,9135450185 |
| NER | Recall | 0,9127138178 |
| NER | F1 | 0,913129229 |
| TAG (XPOS) | Accuracy | 0,9174219957 |
| POS (UPOS) | Accuracy | 0,9094402673 |
| MORPH (UFeats) | Accuracy | 0,9145220588 |
| LEMMA | Accuracy | 0,8782380178 |
| UNLABELED_DEPENDENCIES | UAS | 0,7988988989 |
| LABELED_DEPENDENCIES | LAS | 0,7189673288 |
| SENTS | F-Score | 0,8765432099 |

No se han publicado en la información disponible otros resultados de benchmarks (MMLU, GSM8K, etc.), que por otra parte no aplican a un modelo discriminativo de análisis lingüístico.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 2,6 GB, y el encoder subyacente es un BERT turco de tamaño base (tamaño no confirmado en los datos disponibles); en la práctica la torre BERT en fp32 suele ocupar entre 1 y 2 GB de VRAM y el pipeline completo con cabezales puede requerir alrededor de 3-4 GB, aunque estas cifras son estimaciones habituales, no datos publicados.
- GPU recomendadas: no disponible en la información proporcionada. Por arquitectura (BERT base), cualquier GPU con >=4 GB de VRAM puede ejecutar el pipeline; tarjetas como RTX 3060, RTX 4070, RTX 4090, A10, A100 o H100 serían adecuadas, si bien no se han publicado mediciones específicas.
- Cabida en GPU de consumo: previsiblemente sí en cualquier GPU con >=4 GB, pero no confirmado por el autor.
- Opciones de despliegue: carga directa como paquete spaCy (versión compatible >=3.4.2, <3.5.0); servicio HTTP mediante `spacy serve` o wrappers propios; contenedores Docker con spaCy; integración con TrSpaCy. No se ha publicado soporte para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles en los datos proporcionados.

## Comparativa con modelos similares

| Modelo | Libreria | Tareas | Contexto / encoder | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `turkish-nlp-suite/tr_core_news_trf` | spaCy | Tagger, morphologizer, lemmatizer, parser, ner | BERT turco cased, longitud de contexto no disponible | CC-BY-SA-4.0 | Hugging Face, 146 descargas, 21 likes |
| `dbmdz/bert-base-turkish-cased` (encoder base) | Transformers | Representaciones contextuales (uso general) | BERT cased, contexto no confirmado en este dataset | No disponible en la información proporcionada | Hugging Face |
| `turkish-nlp-suite` otros pipelines TrSpaCy (p. ej., `tr_core_news_sm`/`tr_core_news_md`) | spaCy | Mismas tareas en versión no transformer | Sin transformer | No disponible en la información proporcionada | Hugging Face |
| Modelos NER turcos tipo BERTurk NER (`savasy/bert-base-turkish-ner-cased`) | Transformers | NER únicamente | BERT base turco | No disponible en la información proporcionada | Hugging Face |

La comparación se limita a referencias indirectas: no se dispone de datos de contexto, licencia ni benchmarks de los modelos alternativos en la información proporcionada. Respecto a alternativas especializadas (NER puro), `tr_core_news_trf` destaca por aportar también morfología, lematización y análisis de dependencias en un único pipeline; frente a los pipelines pequeños de TrSpaCy, el componente transformer debería aportar mayor precisión a costa de más tamaño (2,6 GB) y requisitos de GPU.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no se han documentado sesgos específicos del modelo en la model card.
- Riesgo de alucinación: no procede en sentido estricto, pero sí existen errores de etiquetado (precisión 0,9135 en NER, LAS 0,7190 en dependencias) que pueden propagarse en tareas aguas abajo y requerir verificación humana en dominios sensibles.
- Limitaciones de contexto: no se documenta la longitud máxima de entrada; los componentes dependen del encoder BERT subyacente y los textos muy largos deberán procesarse por fragmentos.
- Idiomas soportados: solo turco. El esquema de etiquetas (1572 etiquetas) está específicamente entrenado para las particularidades morfológicas del turco y su uso sobre otros idiomas o textos mixtos con abundante inglés puede degradar la precisión.
- Restricciones de licencia: CC-BY-SA-4.0 obliga a atribución y a compartir derivados bajo la misma licencia. Para productos propietarios o servicios en los que no se quiera liberar el código ni los modelos derivados, esta licencia puede no ser aceptable; en ese caso convendría evaluar alternativas con licencias permisivas.
- Compatibilidad: spaCy debe estar en el rango >=3.4.2, <3.5.0; las versiones modernas de spaCy (3.5+, 3.6+, 3.7+) pueden no ser compatibles sin conversión.
- Dominio: los datos de entrenamiento provienen de Wikipedia, Universal Dependencies BOUN y WikiANN; el rendimiento en dominios especializados (legal, médico, financiero) puede diferir del reportado en el benchmark oficial.
- Estado de los benchmarks: todos los valores están marcados como `verified: false`, es decir, no verificados de forma independiente.
- Tamaño del repositorio: 2,6 GB de descarga, a considerar en entornos con ancho de banda o almacenamiento limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/turkish-nlp-suite/tr_core_news_trf
- UD Turkish BOUN: https://github.com/UniversalDependencies/UD_Turkish-BOUN
- Turkish Wiki NER Dataset: https://github.com/turkish-nlp-suite/NER-datasets/tree/main/Turkish-Wiki-NER-Dataset
- PANX/WikiANN: http://hlt.sztaki.hu/resources/hunnerwiki.html
- dbmdz Turkish BERT cased: https://huggingface.co/dbmdz/bert-base-turkish-cased
- Autor / repositorio de modelos turcos para spaCy: https://github.com/turkish-nlp-suite/turkish-spacy-models
- Perfil del autor en GitHub: https://github.com/turkish-nlp-suite
- DOI: doi:10.57967/hf/0086 (enlace resolver: https://doi.org/10.57967/hf/0086)
