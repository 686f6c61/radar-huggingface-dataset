# stanfordnlp/stanza-hr

## Resumen

Stanza-hr es el paquete de modelos de procesamiento del lenguaje natural para croata (código ISO `hr`) desarrollado por el Stanford NLP Group dentro del proyecto Stanza. No se trata de un modelo generativo ni de un transformer de gran tamano, sino de una coleccion de pipelines de analisis linguistico (tokenizacion, lematizacion, etiquetado POS, analisis de dependencias y reconocimiento de entidades nombradas) entrenados especificamente para este idioma. El repositorio se publica bajo la etiqueta `token-classification` y se distribuye con la libreria Stanza.

El modelo resuelve la tarea de anotacion linguistica completa sobre texto croata en bruto: desde la segmentacion en frases y palabras hasta la generacion de arboles de dependencias sintacticas y la deteccion de entidades. Es relevante para investigadores y desarrolladores que necesitan procesar corpus en croata con herramientas de calidad academica, y para pipelines de NLP que requieren un analisis morfosintactico fiable en un idioma de recursos medios como el croata.

El repo ocupa 4.3 GB, lo que refleja que contiene multiples componentes (modelos neuronales por tarea) mas los recursos lexicos asociados. La licencia Apache 2.0 permite uso comercial y modificacion. La ultima actualizacion del repositorio data de diciembre de 2026, lo que indica mantenimiento continuo dentro del ecosistema Stanza.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de Stanza (tokenizacion, POS, lematizacion, dependencias, NER); no es un transformer generativo unico |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesa por frases; depende del componente) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | croata (hr) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (distribucion via libreria Stanza; el repo contiene los artefactos del pipeline) |

## Arquitectura y entrenamiento

Stanza es un framework de analisis linguistico que combina tokenizacion, etiquetado de partes de la oracion (POS), lematizacion, analisis de dependencias y reconocimiento de entidades nombradas en un pipeline secuencial. Cada componente se implementa tipicamente con redes neuronales recurrentes (BiLSTM) sobre representaciones de palabras y caracteres, siguiendo la linea del trabajo original de Qi et al. (2020) "Stanza: A Python Natural Language Processing Toolkit for Many Human Languages". El modelo croata se entrena sobre treebanks y corpus anotados del idioma, aunque la model card no detalla el numero de tokens ni la composicion exacta del dataset.

No se dispone de informacion sobre el uso de RLHF, DPO ni tecnicas de alineacion, ya que no es un modelo generativo. La innovacion principal del paquete es la integracion de todos los niveles de analisis en una unica API con salida CoNLL-U, y la disponibilidad de modelos especificos por idioma con calidad cercana al estado del arte en tareas de parsing.

## Capacidades

- Tokenizacion y segmentacion de frases en texto croata.
- Etiquetado de partes de la oracion (POS tagging) con inventario morfosintactico.
- Lematizacion de formas superficiales a su lema.
- Analisis de dependencias sintacticas (dependency parsing) con salida de arboles.
- Reconocimiento de entidades nombradas (NER) sobre texto croata.
- Procesamiento por lotes de documentos y corpus.
- Integracion con la API de Stanza en Python y salida en formato CoNLL-U.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Analisis de corpus linguisticos en croata: investigadores pueden procesar grandes volumenes de texto y obtener anotaciones CoNLL-U para estudios morfosintacticos y sintacticos.
- Construccion de treebanks y recursos anotados: el pipeline genera dependencias y POS que sirven como preanotacion para revision humana en proyectos de anotacion.
- Extraccion de entidades en documentos croatas: el componente NER permite identificar personas, organizaciones y lugares en noticias o informes.
- Preprocesamiento para busqueda y recuperacion: la lematizacion y el POS tagging mejoran la normalizacion de terminos en motores de busqueda sobre textos croatas.
- Analisis de sentimiento y mineria de opiniones: el pipeline proporciona la base morfosintactica sobre la que se construyen clasificadores posteriores.
- Ensenanza de lenguas y linguistica computacional: generacion de analisis gramaticales automaticos para materiales didacticos o investigacion en didactica del croata.
- Integracion en pipelines de NLP multilingue: al formar parte de Stanza, el modelo croata puede combinarse con otros idiomas del mismo framework para aplicaciones multilingues.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repo ocupa 4.3 GB en disco; se recomienda al menos 8 GB de RAM para cargar el pipeline completo en memoria.
- Inferencia en CPU viable para procesamiento por lotes; GPU (por ejemplo, RTX 3090, A100) acelera el procesamiento de grandes corpus.
- Cabe en GPU de consumo (RTX 3060 12 GB o superior) sin problemas, ya que los componentes son modelos pequenos comparados con LLM generativos.
- Despliegue mediante la libreria Stanza en Python; no requiere vLLM ni llama.cpp.
- La latencia depende del componente y del tamano del lote; no se dispone de cifras de throughput publicadas.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-hr | Croata | Tokenizacion, POS, lema, dependencias, NER | Apache 2.0 | Hugging Face, Stanza |
| spaCy (modelo croata) | Croata | Tokenizacion, POS, dependencias, NER | MIT (libreria); modelos con licencias variables | spaCy, Hugging Face |
| UDPipe (modelo croata) | Croata | Tokenizacion, POS, lema, dependencias | Modelos con licencias variables | LINDAT, GitHub |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico para croata: no procesa otros idiomas.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- La calidad depende del dominio y del registro del texto; el rendimiento puede degradarse en textos muy informales o ruidosos.
- Riesgo de errores en la lematizacion y el parsing en oraciones largas o ambiguas.
- No se han publicado metricas de sesgo ni evaluaciones de robustez en la informacion disponible.
- Aunque la licencia Apache 2.0 permite uso comercial, conviene verificar las licencias de los treebanks y corpus subyacentes usados en el entrenamiento.
- El repo es grande (4.3 GB) y puede requerir gestion de almacenamiento en entornos con recursos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-hr
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub: https://github.com/stanfordnlp/stanza
- Repositorio de modelos Hugging Face: https://github.com/stanfordnlp/huggingface-models
