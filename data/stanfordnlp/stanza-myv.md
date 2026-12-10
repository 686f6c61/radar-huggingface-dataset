# stanfordnlp/stanza-myv

## Resumen

Stanza-myv es el paquete de modelos linguísticos de Stanza para el erzya (myv), una lengua urálica hablada principalmente en Mordovia (Rusia). Stanza es una colección de herramientas de análisis lingüístico desarrollada por el Stanford NLP Group que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades. Este repositorio concreto contiene los modelos entrenados para el pipeline de erzya en la versión 1.16.0.

El modelo se distribuye como un pipeline de procesamiento completo (tokenización, lematización, etiquetado POS, análisis de dependencias y NER) bajo licencia Apache 2.0. Su relevancia radica en que el erzya es una lengua de bajos recursos: disponer de un pipeline de análisis morfosintáctico entrenado y mantenido facilita la investigación lingüística, la documentación de la lengua y el desarrollo de herramientas de procesamiento para comunidades con pocos hablantes.

El repositorio ocupa 2,6 GB, lo que refleja que incluye múltiples componentes (modelos neuronales y recursos léxicos) más que un único checkpoint. Está pensado para usarse a través de la librería `stanza`, no como un modelo generativo independiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline neuronal de Stanza (tokenización, POS, lematización, dependencias, NER); no disponible el detalle exacto de cada componente |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (modelos entrenados en PyTorch, sin versiones GGUF oficiales) |
| Idiomas soportados | erzya (myv) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos PyTorch dentro del paquete de Stanza (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza es un toolkit de análisis lingüístico que encadena varios modelos neuronales: tokenización y segmentación de frases, etiquetado de partes de la oración (UPOS/XPOS), rasgos morfológicos (UFeats), lematización, análisis de dependencias (parser de árboles) y reconocimiento de entidades nombradas. Cada componente se entrena de forma supervisada sobre corpus anotados, en este caso para el erzya, presumiblemente a partir de treebanks y corpus anotados disponibles para esta lengua (el detalle exacto de los datos de entrenamiento no se especifica en la model card).

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de técnicas de RLHF o DPO, ya que no se trata de un modelo generativo. La innovación principal es la integración de todos los componentes en un pipeline único y mantenido, con actualizaciones periódicas (versión 1.16.0 en este repositorio).

## Capacidades

- Tokenización y segmentación de frases en erzya.
- Etiquetado de partes de la oración (POS) y rasgos morfológicos.
- Lematización.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER) mediante token-classification.
- Procesamiento de texto crudo de extremo a extremo a través de la API de Stanza.
- No soporta generación de texto, razonamiento, código ni tool calling.
- No soporta visión ni audio.
- Capacidades multilingües limitadas a esta variante: el modelo solo cubre erzya.

## Casos de uso

- Anotación lingüística de corpus en erzya: usar el pipeline para obtener POS, lemas y dependencias de textos recopilados, facilitando la creación de corpus anotados para investigación.
- Documentación y preservación de la lengua: análisis morfosintáctico automatizado de textos en erzya para proyectos de documentación lingüística.
- Búsqueda y recuperación de información: indexar textos en erzya utilizando lemas y etiquetas POS para mejorar la búsqueda.
- Extracción de entidades nombradas: identificar personas, lugares y organizaciones en textos en erzya para aplicaciones de extracción de información.
- Análisis sintáctico para estudios comparativos: emplear las dependencias generadas para investigaciones de tipología lingüística en lenguas urálicas.
- Preprocesamiento para otros modelos: usar la tokenización y el análisis de Stanza como paso previo a modelos de traducción o clasificación que trabajen con erzya.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; al tratarse de modelos neuronales pequeños (no un LLM), es probable que quepa en GPU consumer de gama media, pero no se especifica.
- GPU recomendadas: no disponible; el pipeline puede ejecutarse en CPU para volúmenes moderados.
- Cabe en GPU consumer: probablemente sí, pero no confirmado en la información disponible.
- Opciones de despliegue: librería `stanza` (Python), con soporte de ejecución en CPU y GPU.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-myv | Erzya (myv) | Pipeline de análisis lingüístico | Apache 2.0 | no aplica | Hugging Face |
| Otros paquetes Stanza por lengua | Diversas lenguas | Pipeline de análisis lingüístico | Apache 2.0 | no aplica | Hugging Face |
| UDPipe (modelos por lengua) | Diversas lenguas | Pipeline de análisis morfosintáctico | Varía | no aplica | Repositorios UDPipe |

No se dispone de datos de rendimiento comparativo para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en erzya; no es un modelo generativo ni un LLM.
- El rendimiento depende de la calidad y cobertura de los corpus de entrenamiento, que no se detallan.
- Posibles sesgos derivados de la composición del corpus de entrenamiento (dominio, género textual, variantes dialectales).
- Riesgo de errores en textos con ortografía no estándar o dominios alejados del corpus de entrenamiento.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los corpus subyacentes si se redistribuyen datos.
- El tamaño del repositorio (2,6 GB) puede ser elevado para despliegues con recursos limitados.
- No se especifican limitaciones de longitud de contexto; el comportamiento en documentos muy largos no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-myv
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
