# stanfordnlp/stanza-wo

## Resumen

Stanza es un conjunto de herramientas desarrollado por el Stanford NLP Group para el análisis lingüístico de múltiples lenguas, desde texto en bruto hasta análisis sintáctico y reconocimiento de entidades. Este repositorio concreto, `stanfordnlp/stanza-wo`, contiene los modelos entrenados para el wolof (código ISO `wo`), una lengua nigerocongolesa hablada principalmente en Senegal, Gambia y Mauritania.

El modelo se distribuye como un paquete de la librería Stanza, que internamente emplea redes neuronales para tareas de etiquetado a nivel de token (tokenización, lematización, etiquetado POS, análisis de dependencias y reconocimiento de entidades nombradas). La versión empaquetada es la 1.16.0, etiquetada como `v1.16.0` en el repositorio.

Su relevancia radica en que el wolof es una lengua con recursos computacionales escasos; disponer de un pipeline de análisis lingüístico completo y con licencia Apache 2.0 facilita la investigación en lingüística computacional y el desarrollo de aplicaciones de PLN para esta lengua. El repositorio ocupa 2,6 GB, lo que refleja el conjunto de pesos y recursos asociados al pipeline multietapa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes neuronales de Stanza (pipeline de tokenizacion, lematizacion, POS, dependencias y NER); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | wolof (wo) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (paquete de la libreria Stanza; tamano del repo 2,6 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni los datos de entrenamiento. Stanza se describe como una coleccion de herramientas para el analisis linguistico que va desde texto en bruto hasta analisis sintactico y reconocimiento de entidades, empleando modelos neuronales de etiquetado a nivel de token. El pipeline para el wolof cubre las etapas habituales de Stanza (tokenizacion, lematizacion, etiquetado de partes de la oracion, dependencias y NER), aunque no se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de RLHF o ajuste supervisado mas alla del entrenamiento supervisado tipico de estos modelos.

El repositorio se genero automaticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y la model card indica que fue actualizado por ultima vez el 10 de diciembre de 2026. No se documentan innovaciones tecnicas especificas (decodificacion especulativa, atencion lineal, etc.) en la informacion proporcionada.

## Capacidades

- Tokenizacion y segmentacion de texto en wolof.
- Lematizacion de palabras.
- Etiquetado de partes de la oracion (POS tagging).
- Analisis de dependencias sintacticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto en bruto de extremo a extremo mediante el pipeline de Stanza.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas al wolof en este repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Analisis linguistico de corpus en wolof: el pipeline permite tokenizar, lematizar y etiquetar POS un corpus de texto en bruto, lo que facilita estudios morfologicos y sintacticos sobre esta lengua de recursos escasos.
- Extraccion de entidades nombradas: se puede emplear para identificar personas, lugares y organizaciones en textos en wolof, util para tareas de indexacion o mineria de informacion.
- Construccion de treebanks anotados: el analisis de dependencias permite generar anotaciones sintacticas que alimenten recursos linguisticos para el wolof.
- Preprocesamiento para otros sistemas de PLN: la tokenizacion y lematizacion sirven como etapa previa para modelos de traduccion automatica o clasificacion de texto en wolof.
- Investigacion en linguistica computacional: comparacion de fenomenos gramaticales del wolof mediante anotaciones automaticas a gran escala.
- Educacion y docencia: uso del analisis morfosintactico para apoyar la ensenanza del wolof o la documentacion linguistica.
- Desarrollo de aplicaciones de busqueda o recuperacion de informacion en wolof: la lematizacion mejora la coincidencia entre consultas y documentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamano del repositorio (2,6 GB) incluye los recursos del pipeline, pero no se desglosa el consumo en memoria por etapa.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la libreria Stanza (Python) es la via oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo de tarea | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-wo | Wolof (wo) | Pipeline linguistico (tokenizacion, POS, dependencias, NER) | Apache 2.0 | no disponible | Hugging Face |
| Otros modelos Stanza por lengua | Multiples lenguas | Pipeline linguistico | Apache 2.0 | no disponible | Hugging Face (coleccion Stanza) |
| Modelos especificos de wolof | Wolof | Variable | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre corpus linguisticos, puede heredar sesgos de las fuentes utilizadas.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero las anotaciones automaticas pueden contener errores, especialmente en lenguas con pocos recursos como el wolof.
- Limitaciones de contexto o idioma: el modelo esta especializado exclusivamente en wolof; no cubre otras lenguas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los corpus de entrenamiento subyacentes, no detalladas.
- Caveats para produccion: no se documentan requisitos de hardware ni metricas de latencia; conviene validar el rendimiento en el dominio concreto antes de desplegar.
- La model card fue generada automaticamente y carece de detalles sobre entrenamiento y evaluacion.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-wo
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
