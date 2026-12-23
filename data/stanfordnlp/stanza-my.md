# stanfordnlp/stanza-my

## Resumen

Stanza-my es el paquete de modelos de procesamiento del lenguaje natural para birmano (my) desarrollado por el Stanford NLP Group dentro del proyecto Stanza. No es un modelo generativo, sino una coleccion de modelos de etiquetado de tokens y analisis linguistico (tokenizacion, lematizacion, POS tagging, analisis de dependencias y reconocimiento de entidades nombradas) entrenados especificamente para el idioma birmano. La libreria Stanza permite pasar de texto sin procesar a analisis sintactico y reconocimiento de entidades en mas de 70 idiomas.

Este repositorio corresponde a la version 1.16.0 del modelo y se distribuye bajo licencia Apache 2.0. Su relevancia radica en que el birmano es un idioma de bajos recursos con poca cobertura en herramientas NLP de calidad, y Stanza ofrece una alternativa mantenida y de codigo abierto para pipelines linguisticos en produccion o investigacion. El repositorio ocupa 3,6 GB, lo que refleja el conjunto completo de modelos neuronales incluidos para las distintas tareas del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales para etiquetado de tokens y analisis de dependencias (pipeline Stanza; arquitectura concreta no disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Birmano (my) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de la libreria Stanza (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza es un conjunto de herramientas para el analisis linguistico de multiples idiomas que cubre desde texto sin procesar hasta analisis sintactico y reconocimiento de entidades. El pipeline para birmano incluye modelos neuronales para las distintas tareas linguisticas (tokenizacion, POS tagging, lematizacion, dependencias y NER), aunque la model card no detalla la arquitectura concreta de cada componente ni los datos de entrenamiento empleados.

La model card indica que el modelo se preparo automaticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y que la version corresponde a la etiqueta v1.16.0. No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Tokenizacion de texto en birmano.
- Etiquetado de partes de la oracion (POS tagging).
- Lematizacion.
- Analisis de dependencias sintacticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto sin procesar hasta analisis linguistico completo mediante la libreria Stanza.
- Soporte multilingue a nivel de framework (Stanza cubre mas de 70 idiomas), aunque este repositorio concreto solo incluye birmano.
- No es un modelo generativo: no realiza generacion de texto, razonamiento, codigo ni tool calling.

## Casos de uso

- Analisis linguistico de corpus en birmano: investigadores pueden procesar grandes volumenes de texto birmano para obtener POS tags, dependencias y entidades, facilitando estudios morfosintacticos y de corpus.
- Construccion de pipelines de NLP para birmano: integracion en aplicaciones que necesiten tokenizar y analizar texto birmano antes de tareas posteriores como clasificacion o extraccion de informacion.
- Extraccion de entidades nombradas en documentos birmanos: identificacion de personas, organizaciones y lugares en noticias o textos administrativos para sistemas de indexacion o busqueda.
- Preprocesamiento para modelos de traduccion automatica: generar analisis linguistico de calidad como paso previo a sistemas de traduccion birmano-castellano o birmano-ingles.
- Investigacion en linguistica computacional de idiomas de bajos recursos: uso como linea base para comparar metodos en birmano, un idioma con escasa cobertura en herramientas NLP.
- Sistemas de busqueda y recuperacion de informacion en birmano: normalizacion y analisis de consultas y documentos para mejorar la recuperacion en motores de busqueda especializados.
- Educacion y aprendizaje de birmano: herramientas de analisis gramatical para estudiantes y docentes que necesiten descomponer oraciones en sus componentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el repositorio ocupa 3,6 GB en disco, lo que da una cota superior del espacio de almacenamiento necesario.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; los modelos de Stanza suelen ejecutarse en CPU, pero no se confirma en la informacion.
- Opciones de despliegue: libreria Stanza (Python), con soporte para ejecucion en CPU y GPU segun la configuracion del framework.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanza-my | Birmano | Tokenizacion, POS, lematizacion, dependencias, NER | Apache 2.0 | Hugging Face, libreria Stanza |
| spaCy (modelos para birmano) | Birmano | No disponible de forma oficial para birmano | MIT (framework) | No disponible para birmano |
| UDPipe | Multiples idiomas | Tokenizacion, POS, dependencias | MPL 2.0 | Universal Dependencies |
| Stanza (otros idiomas) | Mas de 70 idiomas | Pipeline linguistico completo | Apache 2.0 | Hugging Face, libreria Stanza |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: no aplica de forma directa al ser un modelo de etiquetado, aunque los errores de etiquetado pueden propagarse en pipelines posteriores.
- Limitaciones de contexto o idioma: el modelo esta entrenado exclusivamente para birmano; no debe usarse con otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion y sin restricciones copyleft, pero conviene revisar los terminos completos de la licencia.
- Caveats para produccion: la model card no documenta la arquitectura ni los datos de entrenamiento, lo que dificulta evaluar su robustez en dominios especificos; el repositorio de 3,6 GB puede ser pesado para despliegues con recursos limitados; se recomienda validar el rendimiento en el dominio concreto antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-my
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
