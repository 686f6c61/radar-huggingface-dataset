# stanfordnlp/stanza-de

## Resumen

Stanza-de es el paquete de modelos de procesamiento del lenguaje natural para aleman del proyecto Stanza, desarrollado por el Stanford NLP Group. No se trata de un unico modelo generativo, sino de una coleccion de modelos especializados que cubren la cadena completa de analisis linguistico: tokenizacion, segmentacion de frases, analisis morfologico (POS y rasgos), lematizacion, analisis de dependencias y reconocimiento de entidades nombradas (NER). El repositorio se publica a traves de la libreria Stanza y se etiqueta en Hugging Face como `token-classification`.

Su relevancia radica en que ofrece un pipeline linguistico completo y listo para produccion para el aleman, con pesos entrenados sobre treebanks de referencia (entre ellos el German UD, dependiendo de la version del paquete) y con una licencia permisiva Apache 2.0 que facilita su integracion en productos comerciales. El repositorio, de aproximadamente 36,7 GB, agrupa todos los modelos y recursos auxiliares del idioma, incluyendo el diccionario de lematizacion.

La version documentada en esta ficha es la 1.16.0 (tag `v1.16.0`), con actualizacion del repositorio en diciembre de 2026. Esta ficha describe el paquete tal como se distribuye desde Hugging Face y la libreria Stanza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales (BiLSTM/transformer segun componente) para tokenizacion, POS, lemas, dependencias y NER |
| Parametros totales | no disponible (repositorio agregado de multiples modelos; 36,7 GB en total) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa documentos por frases; sin ventana fija documentada) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | aleman (de) |
| Licencia | Apache 2.0 (el diccionario de lemas incorpora entradas de Wiktionary bajo CC BY-SA 4.0) |
| Formato de pesos | pesos propios de Stanza (no safetensors ni GGUF) |
| Version | 1.16.0 |
| Libreria | stanza |
| Pipeline HF | token-classification |

## Arquitectura y entrenamiento

Stanza es un toolkit de analisis linguistico que encadena varios modelos neuronales especializados. Para el aleman, el paquete incluye un tokenizador y segmentador de frases, un etiquetador morfologico (UPOS, rasgos y lemas), un parser de dependencias y un reconocimiento de entidades. Historicamente Stanza emplea redes BiLSTM con embeddings contextuales, aunque las versiones recientes incorporan componentes basados en transformers. No se detalla en la informacion disponible la composicion exacta de cada componente para esta version.

El entrenamiento se realiza sobre treebanks anotados, tipicamente del Universal Dependencies para el aleman, ademas de corpus especificos para NER y para la lematizacion. El diccionario del lematizador aleman incorpora entradas derivadas de Wiktionary en aleman, con modificaciones documentadas en la pagina de modelos combinados de Stanza. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion exacta del dataset ni sobre el uso de RLHF o DPO, ya que no son procedimientos habituales en este tipo de modelos de etiquetado.

La innovacion principal del paquete es la integracion de toda la cadena de analisis en una unica API coherente, con modelos optimizados para CPU y GPU, y con la posibilidad de procesar texto en bruto directamente. La version 1.16.0 corresponde a una actualizacion de mantenimiento del repositorio.

## Capacidades

- Tokenizacion y segmentacion de frases en aleman.
- Etiquetado morfologico: categorias gramaticales (UPOS), rasgos morfologicos y lematizacion.
- Analisis sintactico de dependencias (parseo de constituyentes y dependencias segun el modelo incluido).
- Reconocimiento de entidades nombradas (personas, organizaciones, lugares, etc.).
- Procesamiento de texto en bruto sin necesidad de preprocesado manual.
- Soporte multilingue limitado al aleman en este paquete.
- No incluye generacion de texto, razonamiento, codigo ni capacidades multimodales.
- No soporta tool calling ni razonamiento multi-paso; es un modelo de etiquetado y analisis.

## Casos de uso

- Preprocesado linguistico para pipelines de NLP: usar el paquete para tokenizar, lematizar y etiquetar POS antes de alimentar modelos de clasificacion o busqueda, aprovechando que cubre toda la cadena en una sola API.
- Extraccion de entidades en documentos alemanes: aplicar el componente NER para identificar personas, organizaciones y lugares en contratos, noticias o informes, con etiquetas listas para indexar.
- Analisis sintactico para sistemas de extraccion de relaciones: el parseo de dependencias permite construir arboles que alimentan reglas o modelos de extraccion de relaciones en dominios como legal o financiero.
- Normalizacion y lematizacion para motores de busqueda en aleman: reducir variantes morfologicas a lemas mejora la recuperacion en indices Elasticsearch o Solr.
- Enriquecimiento de corpus para investigacion linguistica: anotar grandes volumenes de texto aleman con POS, lemas y dependencias para estudios de linguistica de corpus.
- Moderacion y analisis de contenido en plataformas: identificar entidades y estructura gramatical en comentarios o resenas en aleman para clasificacion posterior.
- Construccion de datasets de entrenamiento: generar anotaciones automaticas que sirvan como punto de partida para etiquetado manual o para destilacion en modelos mas pequenos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El paquete completo ocupa unos 36,7 GB en disco, aunque en la practica solo se descargan los componentes necesarios para el idioma y la tarea.
- Inferencia en CPU viable para lotes moderados; Stanza esta optimizado para ejecucion en CPU.
- GPU opcional: acelera el procesamiento por lotes en tarjetas consumer como RTX 3060 o superiores; no requiere VRAM elevada porque los modelos individuales son de tamano moderado.
- Despliegue mediante la libreria Stanza (Python) y su API de pipeline; no esta pensado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Throughput y latencia no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanza-de | Aleman | Tokenizacion, POS, lemas, dependencias, NER | Apache 2.0 | Hugging Face y libreria Stanza |
| spaCy (modelos de aleman) | Aleman | Tokenizacion, POS, lemas, dependencias, NER | MIT (modelos) | pip y GitHub |
| Trankit | Multilingue (incluye aleman) | Pipeline completo UD | MIT | GitHub |
| UDPipe | Multilingue | Tokenizacion, POS, lemas, dependencias | Modelos con licencias variables | GitHub y web |

No se dispone de datos comparativos de rendimiento entre estas herramientas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo cubre el aleman; no es un modelo multilingue ni generativo.
- El rendimiento depende del dominio: los treebanks de entrenamiento suelen ser de texto periodistico o literario, por lo que el rendimiento puede degradarse en jerga tecnica o texto informal.
- Riesgo de errores en la lematizacion de palabras compuestas o neologismos no presentes en el diccionario.
- El diccionario de lemas incorpora contenido de Wiktionary bajo CC BY-SA 4.0; si se redistribuyen esos datos hay que respetar la atribucion y el share-alike de esa parte.
- La licencia Apache 2.0 del resto del paquete permite uso comercial, pero conviene revisar la combinacion con la parte CC BY-SA.
- No apto para generacion de texto, resumen, traduccion ni tareas que requieran comprension semantica profunda.
- El repositorio es grande (36,7 GB); conviene descargar solo los componentes necesarios para evitar costes de almacenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-de
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub: https://github.com/stanfordnlp/stanza
- Modelos combinados (diccionario aleman): https://stanfordnlp.github.io/stanza/combined_models.html#german-wiktionary
- Entradas de lemas de Wiktionary convertidas: https://github.com/stanfordnlp/handparsed-treebank/tree/master/german-lemmas-wiki
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Wiktionary en aleman: https://de.wiktionary.org/
