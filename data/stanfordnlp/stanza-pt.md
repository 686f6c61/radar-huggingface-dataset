# stanfordnlp/stanza-pt

## Resumen

Stanza-pt es el paquete de modelos linguisticos de Stanza para portugues, desarrollado por el Stanford NLP Group. Stanza es una coleccion de herramientas para el analisis linguistico de texto crudo que cubre desde la tokenizacion y el etiquetado morfosintactico hasta el analisis sintactico de dependencias y el reconocimiento de entidades nombradas. Este repositorio concreto contiene los pesos y recursos necesarios para procesar portugues con el pipeline completo de Stanza.

El modelo se publica bajo licencia Apache 2.0 y se distribuye a traves de la libreria `stanza`, no como un modelo generativo al uso. La tarea declarada en el Hub es `token-classification`, aunque el paquete incluye varios componentes (tokenizador, lematizador, POS tagger, parser de dependencias y NER) que se ejecutan de forma secuencial. La version etiquetada en este repositorio es la v1.16.0.

Es relevante para proyectos de procesamiento del lenguaje natural en portugues que necesiten un analisis linguistico profundo y reproducible sin depender de servicios en la nube, especialmente en pipelines academicos o de investigacion donde se requiere trazabilidad de las anotaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de Stanza (tokenizador, lematizador, POS tagger, parser de dependencias y NER) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | portugues (pt) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos propios de Stanza (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza emplea una arquitectura de pipeline con componentes neuronales independientes que se encadenan: tokenizacion, expansion de contracciones, lematizacion, etiquetado POS y de rasgos morfologicos, analisis de dependencias y reconocimiento de entidades. Cada componente se basa en redes neuronales (tipicamente BiLSTM con embeddings contextuales o variantes de transformers, segun la version) entrenadas sobre treebanks y corpus anotados. La model card no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos deben considerarse no disponibles.

La innovacion principal de Stanza no reside en un unico modelo sino en la integracion coherente de todos los componentes bajo una misma API y en la cobertura multilingue con modelos especificos por idioma. El repositorio se genera automaticamente mediante el script `hugging_stanza.py` del proyecto `stanfordnlp/huggingface-models`, lo que garantiza reproducibilidad de las versiones publicadas.

## Capacidades

- Tokenizacion y segmentacion de oraciones en portugues.
- Lematizacion de formas verbales y nominales.
- Etiquetado morfosintactico (POS) con rasgos gramaticales (genero, numero, tiempo, etc.).
- Analisis sintactico de dependencias (Universal Dependencies).
- Reconocimiento de entidades nombradas (personas, organizaciones, lugares, etc.).
- Procesamiento por lotes sobre texto crudo mediante la API de Stanza.
- No incluye generacion de texto, razonamiento, codigo ni capacidades multimodales.
- No dispone de tool calling, function calling ni modos de razonamiento multi-paso.

## Casos de uso

- Anotacion linguistica de corpus en portugues: el pipeline completo permite generar arboles de dependencias y etiquetas POS para corpus de investigacion de forma reproducible.
- Extraccion de entidades en documentos: integrado en un pipeline de ingestion, el componente NER identifica personas, organizaciones y lugares en textos portugueses para su indexacion o enriquecimiento.
- Preprocesamiento para motores de busqueda o sistemas de recuperacion: la lematizacion y el POS tagging mejoran la normalizacion de consultas y documentos en portugues.
- Analisis de sentimiento y mineria de opiniones: las etiquetas morfosintacticas y de dependencias sirven como caracteristicas para modelos downstream en encuestas o resenas.
- Construccion de treebanks y validacion de anotaciones: util para equipos que crean o revisan corpus anotados siguiendo el estandar Universal Dependencies.
- Ensenanza e investigacion en linguistica computacional: permite a estudiantes explorar analisis sintactico sobre textos reales sin infraestructura adicional.
- Normalizacion de texto para TTS o ASR en portugues: la tokenizacion y lematizacion ayudan a preparar transcripciones y guiones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 23,4 GB, pero la inferencia carga solo los componentes necesarios del pipeline, con un consumo de memoria muy inferior al tamano del repo.
- Ejecutable en CPU para volúmenes moderados; GPU opcional para acelerar el procesamiento por lotes.
- Cabe en GPUs de consumo (por ejemplo, RTX 3060 o superiores) e incluso en equipos sin GPU dedicada.
- Despliegue mediante la libreria `stanza` (Python); no esta pensado para vLLM, llama.cpp, Ollama ni TGI, que estan orientados a modelos generativos.
- Latencia y throughput no disponibles; dependen del hardware y del tamano del lote.

## Comparativa con modelos similares

| Modelo | Idiomas | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanza-pt | Portugues | Tokenizacion, lematizacion, POS, dependencias, NER | Apache 2.0 | Hugging Face, pip |
| spaCy (modelos pt) | Portugues | Tokenizacion, POS, dependencias, NER | MIT (libreria); modelos con licencias propias | pip, Hugging Face |
| UDPipe (modelos pt) | Portugues | Tokenizacion, POS, dependencias | CC BY-NC-SA (segun modelo) | Repositorio UFAL |

La comparacion detallada de rendimiento entre estos sistemas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en portugues; no procesa otros idiomas.
- No es un modelo generativo: no produce texto libre ni responde a instrucciones.
- El rendimiento en dominios muy especificos (clinico, legal) puede degradarse si difieren del corpus de entrenamiento.
- La model card no documenta sesgos especificos; como cualquier modelo entrenado con corpus anotados, puede heredar sesgos de las fuentes.
- Riesgo de errores en la tokenizacion de texto informal, redes sociales o abreviaturas no estandar.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los treebanks subyacentes si se redistribuyen los pesos.
- El repositorio es grande (23,4 GB) y la descarga inicial puede ser costosa; conviene cachear los modelos localmente en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-pt
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub: https://github.com/stanfordnlp/stanza
- Repositorio de generacion de modelos: https://github.com/stanfordnlp/huggingface-models
