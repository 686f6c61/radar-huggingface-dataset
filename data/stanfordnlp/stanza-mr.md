# stanfordnlp/stanza-mr

## Resumen

Stanza-mr es el paquete de modelos de procesamiento linguistico para marati (mr) desarrollado por el Stanford NLP Group dentro del proyecto Stanza. No es un modelo generativo, sino una coleccion de componentes de analisis linguistico (tokenizacion, etiquetado morfosintactico, lematizacion, analisis de dependencias y reconocimiento de entidades nombradas) entrenados especificamente para el marati. El repositorio se publica como un unico artefacto de 20,6 GB que agrupa todos los modelos y recursos necesarios para ejecutar el pipeline completo de Stanza en este idioma.

El modelo se distribuye bajo licencia Apache 2.0 y se integra en la libreria Stanza, lo que permite procesar texto en marati desde Python con una API unificada. Su relevancia radica en que el marati, con mas de 80 millones de hablantes, cuenta con relativamente pocos recursos NLP de calidad; Stanza ofrece un pipeline completo, mantenido y versionado (version 1.16.0) que cubre desde la segmentacion de oraciones hasta el analisis sintactico y el reconocimiento de entidades.

La ficha se centra en el uso practico del paquete: que tareas cubre, como se despliega y que limitaciones presenta. Al tratarse de un modelo discriminativo de etiquetado de tokens y analisis sintactico, no debe confundirse con un modelo de lenguaje generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de Stanza (tokenizacion, POS, lematizacion, dependencias y NER); arquitectura interna no detallada en la informacion disponible |
| Parametros totales | No disponible (el repositorio pesa 20,6 GB e incluye multiples componentes y recursos) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Marati (mr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos propios de Stanza (libreria `stanza`); no se distribuye en safetensors ni GGUF |
| Version | 1.16.0 (etiqueta v1.16.0) |
| Tarea declarada | Token classification |
| Tamano del repositorio | 20,6 GB |

## Arquitectura y entrenamiento

Stanza es un conjunto de herramientas de analisis linguistico que encadena varios modelos neuronales especializados: segmentacion de oraciones y tokens, etiquetado de partes de la oracion (UPOS y rasgos morfologicos), lematizacion, analisis de dependencias sintacticas y reconocimiento de entidades nombradas. Cada componente se entrena de forma supervisada sobre corpus anotados del idioma correspondiente. La informacion disponible no detalla la arquitectura interna concreta de cada componente (por ejemplo, si emplea biLSTM, transformers o una combinacion), ni el numero de tokens de entrenamiento, ni si se aplicaron tecnicas de ajuste como RLHF o DPO, que no son habituales en este tipo de modelos discriminativos.

El repositorio se genera automaticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, lo que garantiza coherencia entre versiones del paquete y del modelo. La version documentada es la 1.16.0, con actualizacion del repositorio en diciembre de 2026. No se han publicado en la informacion disponible detalles sobre la composicion del dataset de entrenamiento ni sobre innovaciones tecnicas especificas para el marati.

## Capacidades

- Segmentacion de texto en oraciones y tokens para marati.
- Etiquetado morfosintactico (partes de la oracion y rasgos gramaticales).
- Lematizacion de formas verbales y nominales.
- Analisis de dependencias sintacticas (parseo de constituyentes y dependencias).
- Reconocimiento de entidades nombradas (NER) en texto marati.
- Procesamiento por lotes de documentos mediante la API de Stanza en Python.
- No dispone de generacion de texto, razonamiento, codigo ni capacidades multimodales.
- No soporta tool calling ni function calling.
- No es un modelo de agentes ni de razonamiento multi-paso.
- Capacidad multilingue limitada al marati en este repositorio; Stanza ofrece paquetes separados para otros idiomas.

## Casos de uso

- Analisis linguistico de corpus en marati: investigadores que necesitan anotar textos con POS, lemas y dependencias para estudios morfosintacticos o para construir corpus anotados.
- Extraccion de entidades nombradas en noticias y documentos: el componente NER permite identificar personas, organizaciones y lugares en texto marati para tareas de indexacion o vigilancia de medios.
- Preprocesamiento para pipelines de NLP: tokenizacion y lematizacion como paso previo a sistemas de busqueda, clasificacion o clustering de documentos en marati.
- Construccion de bases de conocimiento: el analisis de dependencias y el NER facilitan la extraccion de relaciones y entidades para grafos de conocimiento en marati.
- Normalizacion y limpieza de texto: la lematizacion y el etiquetado morfologico ayudan a reducir la variabilidad morfologica en tareas de recuperacion de informacion.
- Investigacion en linguistica computacional comparada: el pipeline permite comparar fenomenos sintacticos del marati con otros idiomas cubiertos por Stanza usando la misma API.
- Sistemas de accesibilidad o asistencia linguistica: analisis gramatical de oraciones para herramientas educativas o de correccion en marati.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio pesa 20,6 GB, por lo que el almacenamiento en disco debe contemplar ese tamano.
- GPU recomendadas: no especificadas por el autor; Stanza puede ejecutarse en CPU y en GPU, pero no se detallan modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: libreria `stanza` de Python (instalacion via pip), con ejecucion en CPU o GPU; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanza-mr | Marati | Tokenizacion, POS, lemas, dependencias, NER | Apache 2.0 | Hugging Face / Stanza |
| Stanza para hindi (stanza-hi) | Hindi | Mismo pipeline | Apache 2.0 | Hugging Face / Stanza |
| spaCy para marati | Marati | Pipeline linguistico (segun modelos disponibles) | MIT (libreria) | No confirmado para marati |
| IndicNLP / modelos Indic | Varios idiomas indios | Tokenizacion, POS, NER | Variable | Repositorios de investigacion |

La comparativa se limita a alternativas del mismo ecosistema o categoria; no se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Al ser un modelo discriminativo, no genera texto ni responde preguntas; no debe usarse como sustituto de un LLM.
- El rendimiento depende de la calidad de los corpus anotados de marati utilizados en el entrenamiento; no se documentan metricas en la informacion disponible.
- Riesgo de errores en texto informal, dialectos o dominios alejados de los datos de entrenamiento.
- El repositorio es especifico para marati; no cubre otros idiomas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los recursos incluidos en el paquete.
- El tamano del repositorio (20,6 GB) puede ser un cuello de botella en entornos con almacenamiento limitado.
- La informacion sobre arquitectura interna, contexto y cuantizacion no esta disponible, lo que dificulta estimar requisitos de hardware con precision.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-mr
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
