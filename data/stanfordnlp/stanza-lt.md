# stanfordnlp/stanza-lt

## Resumen

Stanza-lt es el paquete de modelos lingüísticos de Stanza para el lituano (código ISO `lt`), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas para el análisis lingüístico de texto en crudo que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, ofreciendo modelos de última generación para múltiples idiomas. Este repositorio concreto contiene los modelos entrenados específicamente para el lituano.

El modelo se distribuye como un pipeline de `token-classification` dentro de la librería Stanza (versión 1.16.0), y no como un modelo generativo de propósito general. Su función es procesar texto en lituano y producir anotaciones lingüísticas estructuradas: segmentación de frases y palabras, lematización, etiquetado morfosintáctico (POS), análisis de dependencias y reconocimiento de entidades.

Es relevante para proyectos de procesamiento del lenguaje natural en lituano que necesiten un pipeline lingüístico completo, reproducible y de código abierto (licencia Apache 2.0). El repositorio ocupa 8,6 GB, lo que refleja que agrupa varios modelos neuronales (tokenizador, lematizador, tagger, parser y NER) junto con sus vocabularios y embeddings.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline neuronal de Stanza (tokenizacion, lematizacion, POS, dependencias y NER); no disponible el detalle de cada submodelo |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | lituano (lt) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos propios de Stanza (no safetensors ni GGUF); tamano del repo 8,6 GB |

## Arquitectura y entrenamiento

Stanza es un toolkit de analisis linguistico que encadena varios submodelos neuronales: un tokenizador y segmentador de frases, un lematizador, un etiquetador morfosintactico (POS/UPOS), un analizador de dependencias y un reconocimiento de entidades nombradas. Cada componente se entrena de forma supervisada sobre corpus anotados del idioma correspondiente. La model card no detalla la arquitectura interna de cada submodelo, el numero de tokens de entrenamiento ni la composicion exacta de los datos para el lituano.

El paquete se publica con la version 1.16.0 (etiqueta `v1.16.0`) y se genera automaticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`. No se documenta en la informacion disponible si hubo RLHF, DPO ni innovaciones tecnicas especificas mas alla del pipeline estandar de Stanza.

## Capacidades

- Segmentacion de texto en frases y tokens para lituano.
- Lematizacion de palabras.
- Etiquetado morfosintactico (part-of-speech tagging).
- Analisis de dependencias sintacticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento por lotes de documentos en lituano mediante la libreria Stanza.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Capacidad multilingue limitada al lituano en este repositorio.

## Casos de uso

- Analisis linguistico de corpus en lituano: uso del pipeline para anotar grandes colecciones de texto con POS, lemas y dependencias, util en investigacion linguistica y construccion de treebanks.
- Extraccion de entidades en documentos lituanos: aplicar el componente NER para identificar personas, organizaciones y lugares en noticias o informes.
- Preprocesamiento para busqueda y recuperacion: la lematizacion y el etiquetado POS permiten normalizar terminos antes de indexar en motores de busqueda en lituano.
- Analisis de sentimiento o clasificacion de textos: las anotaciones sintacticas y morfologicas sirven como caracteristicas de entrada para clasificadores posteriores.
- Construccion de herramientas educativas de lengua lituana: visualizacion de arboles de dependencias y etiquetas gramaticales para estudiantes.
- Enriquecimiento de bases de datos documentales: extraccion estructurada de entidades y relaciones en archivos administrativos en lituano.
- Investigacion comparativa entre lenguas balticas: uso del pipeline estandarizado de Stanza para comparar fenomenos morfosintacticos entre lituano y otras lenguas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el paquete completo ocupa 8,6 GB en disco, pero la memoria en ejecucion depende de los submodelos cargados.
- GPU recomendadas: no disponible; Stanza puede ejecutarse en CPU y en GPU CUDA.
- Cabe en GPU de consumo: no disponible de forma concreta; al ser un pipeline de modelos linguisticos pequenos, es probable que quepa en GPUs de consumo, pero no se confirma en la informacion.
- Opciones de despliegue: libreria Stanza (Python) sobre PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanza-lt | Lituano | Pipeline linguistico (tokenizacion, POS, dependencias, NER) | Apache 2.0 | Hugging Face / Stanza |
| spaCy (modelos para lituano) | Lituano | Pipeline linguistico (POS, dependencias, NER) | MIT (libreria); modelos con licencias propias | spaCy / GitHub |
| UDPipe (modelos UD para lituano) | Lituano | Tokenizacion, POS, lematizacion, dependencias | Varía segun modelo | LINDAT / GitHub |

La comparacion detallada de rendimiento entre estos pipelines no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especifico de un solo idioma (lituano); no funciona para otros idiomas.
- No es un modelo generativo: no puede usarse para chat, generacion de texto ni razonamiento.
- Riesgo de errores en textos con ortografia no estandar, jerga o dominios muy especializados, dado que los modelos se entrenan sobre corpus anotados generales.
- La calidad del NER y del analisis de dependencias depende del dominio y del registro del texto de entrada.
- No se documentan sesgos especificos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus de entrenamiento subyacentes si se redistribuyen derivados.
- El repositorio es grande (8,6 GB), lo que puede complicar su despliegue en entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-lt
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de generacion de modelos: https://github.com/stanfordnlp/huggingface-models
