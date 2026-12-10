# stanfordnlp/stanza-ko

## Resumen

Stanza-ko es el paquete de modelos linguisticos de Stanza para coreano, desarrollado por el Stanford NLP Group. Stanza es una coleccion de herramientas para el analisis linguistico de mas de 70 idiomas que cubre el pipeline completo desde texto en bruto hasta analisis sintactico y reconocimiento de entidades. Este repositorio concreto contiene los modelos entrenados especificamente para el coreano, empaquetados para su uso con la libreria `stanza`.

El modelo se publica bajo la tarea `token-classification` en Hugging Face, aunque en la practica agrupa varios componentes del pipeline de Stanza (tokenizacion, etiquetado POS, lematizacion, analisis de dependencias y NER) entrenados sobre treebanks y corpus coreanos. La version empaquetada es la 1.16.0 y el repositorio ocupa aproximadamente 5,3 GB, lo que refleja el conjunto completo de pesos y recursos auxiliares.

Es relevante para investigadores y desarrolladores que necesitan procesamiento linguistico profundo del coreano (analisis morfosintactico, dependencias, entidades) con una licencia permisiva Apache 2.0 y una integracion sencilla mediante la libreria Stanza. No es un modelo generativo ni un LLM: es un conjunto de modelos discriminativos de PNL clasica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de Stanza (tokenizacion, POS, lematizacion, dependencias y NER); arquitectura interna no detallada en la model card |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa a nivel de frase/oracion, no ventana de contexto definida) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de Stanza (formato propio de la libreria; el repo pesa 5,3 GB) |

## Arquitectura y entrenamiento

Stanza es un toolkit de analisis linguistico que encadena varios modelos neuronales: segmentacion de frases y tokens, etiquetado de partes de la oracion (POS), lematizacion, analisis de dependencias y reconocimiento de entidades nombradas. Cada componente se entrena de forma supervisada sobre treebanks y corpus anotados del idioma correspondiente. La model card no detalla la arquitectura interna concreta (tipo de red, capas, dimensiones) ni el volumen de datos de entrenamiento empleado para el coreano.

La version empaquetada es la 1.16.0, etiquetada como `v1.16.0` en el repositorio, y la tarjeta se genera automaticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`. No se documentan en la informacion disponible detalles sobre RLHF, DPO ni innovaciones de decodificacion.

## Capacidades

- Tokenizacion y segmentacion de texto coreano en frases y tokens.
- Etiquetado de partes de la oracion (POS tagging) para coreano.
- Lematizacion de tokens coreanos.
- Analisis de dependencias sintacticas (dependency parsing).
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto en bruto de extremo a extremo mediante el pipeline de Stanza.
- Capacidades multilingues: limitadas al coreano en este repositorio (Stanza dispone de paquetes equivalentes para otros idiomas).
- No incluye generacion de texto, razonamiento, codigo, matematicas, vision, tool calling ni modo de razonamiento.

## Casos de uso

- Analisis morfosintactico de corpus coreanos: extraer etiquetas POS y lemas de grandes volumenes de texto para estudios linguisticos o construccion de corpus anotados.
- Preprocesamiento para pipelines de PNL en coreano: tokenizar y lematizar antes de alimentar modelos de clasificacion, busqueda o recuperacion de informacion.
- Extraccion de entidades nombradas: identificar personas, organizaciones y lugares en documentos coreanos para tareas de enriquecimiento de datos o monitorizacion.
- Analisis de dependencias para extraccion de relaciones: usar el arbol de dependencias para derivar relaciones sujeto-predicado-objeto en textos coreanos.
- Construccion de bases de conocimiento: combinar NER y analisis sintactico para poblar grafos de conocimiento a partir de noticias o documentacion en coreano.
- Investigacion en linguistica computacional del coreano: emplear el pipeline como baseline o componente de referencia en experimentos academicos.
- Normalizacion y anotacion de datos para entrenamiento de otros modelos: generar etiquetas POS y dependencias que sirvan como datos auxiliares.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; el repositorio pesa 5,3 GB, aunque el consumo en ejecucion depende de los componentes cargados.
- GPU recomendadas: no especificadas; al tratarse de modelos de PNL clasica de tamano moderado, es habitual ejecutarlos en CPU o en GPU consumer.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del paquete, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: libreria Stanza (Python) sobre CPU o GPU; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-ko | Coreano | Pipeline linguistico (POS, dependencias, NER) | Apache 2.0 | Hugging Face, libreria Stanza |
| Paquetes Stanza de otros idiomas (p. ej. stanza-es, stanza-en) | Otros idiomas | Mismo pipeline | Apache 2.0 | Hugging Face, libreria Stanza |
| Otros toolkits de PNL para coreano (p. ej. KoNLPy, Kiwi) | Coreano | Tokenizacion y POS | Varía | Repositorios propios |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la model card; al entrenarse sobre corpus anotados, puede heredar sesgos de dichas fuentes.
- Riesgo de alucinacion: no aplica en el sentido generativo, pero los modelos discriminativos pueden producir etiquetas erroneas en dominios alejados del entrenamiento.
- Limitaciones de contexto o idioma: el paquete esta especializado exclusivamente en coreano; no procesa otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribucion; conviene revisar las condiciones de los corpus de entrenamiento subyacentes.
- Caveats para produccion: no es un modelo generativo ni un LLM; requiere la libreria Stanza para su uso y no se documentan cuantizaciones ni formatos alternativos de despliegue.
- La model card se genera automaticamente y carece de detalles sobre arquitectura interna, datos de entrenamiento y metricas.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-ko
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
