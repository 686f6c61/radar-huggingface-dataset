# stanfordnlp/stanza-hr

## Resumen

Stanza-hr es el paquete de modelos linguisticos de Stanza para el croata (codigo ISO `hr`), desarrollado por el Stanford NLP Group. Stanza es una coleccion de herramientas para el analisis linguistico de mas de 70 idiomas que cubre todo el pipeline, desde la tokenizacion hasta el analisis sintactico y el reconocimiento de entidades nombradas. Este repositorio concreto contiene los pesos y recursos necesarios para procesar texto en croata.

El modelo se distribuye a traves de la libreria `stanza` y se etiqueta en Hugging Face con el pipeline `token-classification`, aunque en la practica agrupa varios componentes (tokenizador, lematizador, etiquetador POS, parser de dependencias y NER) entrenados especificamente para el croata. La version empaquetada en este repositorio es la 1.16.0, con licencia Apache 2.0, lo que permite uso comercial sin restricciones adicionales.

Es relevante para investigadores y desarrolladores que necesitan procesar corpus en croata con un pipeline linguistico completo y mantenido, sin tener que entrenar modelos propios. El repositorio ocupa 4,3 GB, un tamano que refleja la inclusion de multiples componentes y vocabularios del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline Stanza (redes neuronales por componente: tokenizador, lematizador, POS, parser de dependencias y NER) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | croata (hr) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos propios de Stanza (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza emplea una arquitectura modular en la que cada tarea del pipeline linguistico se resuelve con un modelo neuronal independiente. El tokenizador y el etiquetador POS suelen basarse en redes recurrentes o transformers ligeros, mientras que el parser de dependencias y el NER utilizan arquitecturas especificas para etiquetado de secuencias. Los modelos se entrenan sobre corpus anotados del idioma correspondiente; en el caso del croata, Stanza se apoya en treebanks y corpus anotados disponibles publicamente, aunque la model card no detalla la composicion exacta del dataset ni el numero de tokens de entrenamiento.

La model card no proporciona informacion sobre el volumen de datos, el uso de RLHF/DPO ni innovaciones tecnicas concretas. El repositorio se genera automaticamente mediante el script `hugging_stanza.py` del proyecto `stanfordnlp/huggingface-models`, lo que garantiza consistencia entre versiones.

## Capacidades

- Tokenizacion y segmentacion de oraciones en croata.
- Lematizacion de formas verbales.
- Etiquetado morfosintactico (POS tagging) con inventario de etiquetas de Stanza.
- Analisis de dependencias sintacticas (dependency parsing).
- Reconocimiento de entidades nombradas (NER) en croata.
- Procesamiento por lotes mediante la API de Stanza.
- Integracion con el ecosistema Stanza (Python) y con el pipeline `token-classification` de Hugging Face.
- No soporta tool calling, agentes, vision ni audio: es un modelo puramente linguistico.
- Capacidad multilingue limitada al croata en este repositorio; Stanza ofrece paquetes equivalentes para otros idiomas.

## Casos de uso

- Analisis de corpus academicos en croata: extraccion de lemas, POS y dependencias para estudios linguisticos o de humanidades digitales, aprovechando que el pipeline cubre todas las capas en una sola pasada.
- Construccion de indices de busqueda lematizados: usar el lematizador y el POS tagger para normalizar terminos en motores de busqueda sobre documentacion en croata.
- Extraccion de entidades en noticias o informes: el componente NER permite identificar personas, organizaciones y lugares en textos periodisticos croatas para tareas de monitorizacion o resumen.
- Preprocesamiento para modelos de lenguaje: generar anotaciones linguisticas (POS, dependencias) que sirvan como caracteristicas en sistemas downstream o para augmentacion de datos.
- Analisis de sentimiento o clasificacion de textos: el POS tagging y las dependencias ayudan a construir reglas o caracteristicas para clasificadores en croata.
- Ensenanza de idiomas y herramientas educativas: mostrar analisis gramaticales y dependencias sintacticas a estudiantes de croata.
- Verificacion gramatical basica: detectar inconsistencias de concordancia o estructuras anomalas a partir de las etiquetas POS y el arbol de dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el pipeline de Stanza puede ejecutarse en CPU para inferencia, aunque los modelos neuronales se benefician de GPU.
- GPU recomendadas: cualquier GPU con al menos 4-8 GB de VRAM es suficiente para inferencia por lotes; A100 o H100 no son necesarias salvo para procesamiento masivo.
- Cabe en GPU de consumo: si, practicamente cualquier GPU consumer reciente (RTX 3060 o superior) puede ejecutar el pipeline.
- Opciones de despliegue: libreria `stanza` (Python), servidor Stanza, integracion con Hugging Face `transformers` a traves del pipeline `token-classification`.
- Latencia y throughput: no disponible; dependen del hardware y del tamano del lote.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-hr | Croata | Pipeline completo (tokenizacion, lema, POS, dependencias, NER) | Apache 2.0 | Hugging Face, libreria Stanza |
| spaCy (modelos para croata) | Croata | Pipeline linguistico (tokenizacion, POS, dependencias, NER) | MIT (modelos variables) | spaCy, Hugging Face |
| UDPipe (modelos para croata) | Croata | Tokenizacion, lema, POS, dependencias | Modelos con licencias variables | Repositorio UDPipe |
| CLASSLA (modelos para croata) | Croata | Pipeline linguistico para eslavo del sur | Licencias variables | Repositorio CLASSLA |

La comparacion detallada de rendimiento entre estos sistemas no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente para croata; no procesa otros idiomas sin cambiar de paquete.
- La calidad depende de la variedad linguistica del texto de entrada; el croata tiene variantes regionales y el modelo puede degradarse en textos muy informales o dialectales.
- Riesgo de errores en la lematizacion y el POS tagging en palabras ambiguas o desconocidas.
- El NER puede fallar en entidades poco frecuentes o en dominios especializados.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las licencias de los corpus de entrenamiento subyacentes si se redistribuyen los pesos.
- No es un modelo generativo: no produce texto, solo anotaciones linguisticas.
- El repositorio ocupa 4,3 GB, lo que puede ser excesivo para entornos con almacenamiento limitado.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-hr
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
