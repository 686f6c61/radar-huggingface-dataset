# turkish-nlp-suite/tr_core_news_trf

## Resumen

`tr_core_news_trf` es un pipeline de procesamiento de lenguaje natural para turco construido sobre spaCy (TrSpaCy) y publicado por el proyecto turkish-nlp-suite. Integra cinco componentes entrenados —etiquetado gramatical, morfologizacion, lematizacion, analisis de dependencias y reconocimiento de entidades nombradas— sobre un transformer BERT turco, de modo que un unico objeto permite obtener analisis linguistico completo de un texto en turco.

El modelo resuelve la necesidad de una cadena de analisis linguistica de calidad para turco, una lengua aglutinante y de morfologia rica donde los enfoques basados en reglas o en embeddings estaticos rinden peor en tareas como la segmentacion morfologica o el etiquetado de casos. Al apoyarse en `dbmdz/bert-base-turkish-cased` y en datos de Universal Dependencies (`UD_Turkish-BOUN`) junto con corpus NER (Turkish Wiki NER Dataset, PANX/WikiANN), ofrece precisiones en torno al 91 % en NER y POS, con un esquema de hasta 1572 etiquetas repartidas entre los componentes.

Es relevante para desarrolladores que necesitan extraer entidades, lemas, dependencias y morfologia en turco dentro de un pipeline de spaCy sin montar por separado modelos de BERT, tagger y parser. La version del paquete es 3.4.2 y requiere spaCy entre 3.4.2 y 3.5.0. El repositorio pesa 2.6 GB y la licencia es CC-BY-SA-4.0, con obligacion de atribucion y de compartir obras derivadas bajo la misma licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer BERT (base, cased) envuelto en pipeline de spaCy con componentes tagger, morphologizer, trainable_lemmatizer, parser y ner |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (es un pipeline de etiquetado por token, no un modelo generativo) |
| Tipos de cuantizacion | no disponible (pesos en formato spaCy, sin cuantizaciones publicadas) |
| Idiomas soportados | turco (tr) |
| Licencia | CC-BY-SA-4.0 |
| Formato de pesos | paquete de modelo spaCy (no se indica GGUF ni safetensors; el repo ocupa 2.6 GB) |
| Version del modelo | 3.4.2 |
| spaCy requerido | >=3.4.2,<3.5.0 |
| Vectores estaticos | 0 claves, 0 vectores unicos (0 dimensiones) |
| Componentes del pipeline | transformer, tagger, morphologizer, trainable_lemmatizer, parser, ner |
| Numero de etiquetas | 1572 en 4 componentes |

## Arquitectura y entrenamiento

El modelo combina un transformer BERT turco cased (`dbmdz/bert-base-turkish-cased`) como encoder con las cabezas especificas de spaCy para etiquetado de partes de la oracion, morfologia (rasgos UFeats), lematizacion entrenable, analisis de dependencias y NER. El transformer se usa como componente `transformer` del pipeline y alimenta al resto de cabezas; no hay indicios de decodificacion especulativa ni de atencion lineal, sino de un clasificador por token estandar sobre representaciones contextuales.

Los datos de entrenamiento declarados son: UD Turkish BOUN para POS, morfologia, lemas, dependencias y segmentacion de frases; Turkish Wiki NER Dataset (de Duygu Altinok, Co-one Istanbul) y PANX/WikiANN para las entidades nombradas; y el modelo base `dbmdz/bert-base-turkish-cased` de la Bayerische Staatsbibliothek como punto de partida. La model card no detalla numero de tokens de entrenamiento, composicion exacta del dataset, ni si hubo RLHF o DPO (no aplica en un modelo discriminativo). El esquema de etiquetas es muy amplio (1572 etiquetas repartidas entre tagger, morphologizer, parser y ner).

## Capacidades

- Etiquetado de partes de la oracion (POS / UPOS) y etiquetado XPOS en turco.
- Segmentacion morfologica con rasgos UFeats (caso, numero, persona, tiempo, evidencialidad, polaridad, etc.).
- Lematizacion entrenable.
- Analisis de dependencias sintacticas (UAS y LAS).
- Segmentacion de frases (sentence segmentation).
- Reconocimiento de entidades nombradas (NER) con etiquetas del esquema de los datasets turcos.
- Pipeline de spaCy con un solo objeto para procesar texto turco, con integracion via `nlp` de spaCy.
- Sin capacidades multilingues: solo turco.
- No es un modelo generativo: no hay chat, tool calling, agentes ni modo de razonamiento.

## Casos de uso

- Extraccion de entidades en documentos turcos: utilizar el componente `ner` para detectar personas, organizaciones y lugares en contratos, noticias o formularios, aprovechando el F de 0.9131 reportado en NER para automatizar la indexacion de archivos.
- Normalizacion y busqueda lexica: aplicar lematizacion y POS para construir indices de busqueda con reduccion de variantes morfologicas (por ejemplo, agrupar todas las formas de un verbo turco bajo su lema).
- Analisis sintactico para resumen y extraccion de relaciones: usar el parser de dependencias (UAS 0.7989, LAS 0.7190) para localizar sujetos, objetos y modificadores en articulos turcos y alimentar un pipeline de extraccion de hechos.
- Preprocesamiento para otros modelos: tokenizar, segmentar frases y etiquetar entidades antes de pasar el texto a un traductor o a un clasificador especifico, reduciendo el ruido de un texto morfologicamente complejo.
- Analisis de morfologia para linguistas y desarrolladores de herramientas de normalizacion turca: extraer rasgos como caso, tiempo o evidencialidad de cada token para estudiar variacion linguistica o construir reglas de correccion.
- Enriquecimiento de catalogo o base de datos de clientes: procesar direcciones, nombres de empresa y localidades en turco con el NER para limpiar y estandarizar registros de CRM.
- Analisis de redes sociales y comentarios: segmentar frases y etiquetar POS y morfologia para detectar topics y analizar sentimiento con reglas sobre lemas y dependencias.

## Benchmarks y rendimiento

Los datos son declarados por el autor (no verificados) en el `model-index` de la model card:

| Tarea | Metrica | Valor |
|---|---|---|
| NER | Precision | 0.9135 |
| NER | Recall | 0.9127 |
| NER | F-score | 0.9131 |
| TAG | Accuracy XPOS | 0.9174 |
| POS | Accuracy UPOS | 0.9094 |
| MORPH | Accuracy UFeats | 0.9145 |
| LEMMA | Accuracy | 0.8782 |
| Dependencias sin etiqueta | UAS (F-score) | 0.7989 |
| Dependencias etiquetadas | LAS (F-score) | 0.7190 |
| SENTS | F-score de frases | 0.8765 |

No se han publicado mas resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Repositorio de 2.6 GB en disco; los pesos corresponden a un BERT base cased mas las cabezas de spaCy.
- VRAM estimada para inferencia: no disponible de forma explicita; al ser un BERT base, el uso de memoria de GPU tipico es de unos pocos GB en fp32 y de aproximadamente 1-2 GB en fp16 (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: no especificadas; por el tamano del encoder cabe en GTX 1660, RTX 3060, RTX 4090, A100 o H100. En CPU tambien funciona aunque a menor velocidad.
- Cabe en GPU de consumo: si, un BERT base es asequible para GPUs de gama media.
- Opciones de despliegue: la via oficial es spaCy (con GPU via `spacy[cuda]` o `spacy-transformers`); no se indican binarios GGUF, ni integracion con vLLM, Ollama o TGI (no aplica a un modelo discriminativo).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tr_core_news_trf (este) | Pipeline spaCy sobre BERT base cased turco | no disponible | no disponible | NER F 0.913, POS 0.909, LAS 0.719 | CC-BY-SA-4.0 | Hugging Face, repo turkish-nlp-suite |
| dbmdz/bert-base-turkish-cased | Modelo base BERT turco (sin cabezas de tarea) | BERT base (aprox. 110 M, no detallado aqui) | no disponible | No es un pipeline de tareas; es el encoder base | no disponible | Hugging Face |
| Modelos spaCy `tr_core_news_*` no transformer | Pipeline spaCy estadistico clasico | no disponible | no disponible | Menor que la version transformer (dato no disponible) | no disponible | Repositorio turkish-spacy-models |

No se dispone de otros modelos comparables con datos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos: el entrenamiento usa datasets de noticias y Wikipedia turcas, por lo que los sesgos de esos corpus pueden reflejarse en NER y en la distribucion de etiquetas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero si hay errores de etiquetado y de lematizacion en entidades y palabras poco frecuentes; NER, POS y morfologia rondan el 91 % de acierto, no son perfectos.
- Contexto e idioma: solo turco; no hay soporte multilingue y no es un modelo generativo.
- Licencia CC-BY-SA-4.0: permite uso comercial y derivados con obligacion de atribucion y de compartir la obra derivada bajo la misma licencia, lo que debe tenerse en cuenta en productos propietarios.
- Versionado: el modelo declara version 3.4.2 y requiere spaCy `>=3.4.2,<3.5.0`; versiones mas recientes de spaCy pueden no ser compatibles sin conversion.
- El repo es pesado (2.6 GB) y el componente `transformer` puede no cargar en maquinas con recursos limitados; conviene evaluar el coste de memoria antes de llevarlo a produccion.
- El esquema de etiquetas es muy grande (1572 etiquetas en 4 componentes) y las etiquetas de `tagger` son combinaciones complejas (p. ej. `ANum_With`, `Noun_With_Verb`), lo que puede complicar la interpretacion si no se conoce el detalle del esquema.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/turkish-nlp-suite/tr_core_news_trf
- Repositorio de modelos turcos para spaCy: https://github.com/turkish-nlp-suite/turkish-spacy-models
- Universal Dependencies Turkish BOUN: https://github.com/UniversalDependencies/UD_Turkish-BOUN
- Turkish Wiki NER Dataset: https://github.com/turkish-nlp-suite/NER-datasets/tree/main/Turkish-Wiki-NER-Dataset
- PANX/WikiANN: http://hlt.sztaki.hu/resources/hunnerwiki.html
- dbmdz Turkish BERT (cased): https://huggingface.co/dbmdz/bert-base-turkish-cased
- DOI del modelo: 10.57967/hf/0086
- Perfil del autor: https://github.com/turkish-nlp-suite/turkish-spacy-models
