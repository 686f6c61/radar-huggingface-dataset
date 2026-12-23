# stanfordnlp/stanza-cu

## Resumen

Stanza-cu es el paquete de modelos de procesamiento del lenguaje natural de la librería Stanza de Stanford NLP para el antiguo eslavo eclesiástico (código de idioma `cu`). No se trata de un modelo generativo, sino de una colección de modelos de análisis lingüístico que cubre el pipeline completo de Stanza: tokenización, análisis morfológico, lematización, etiquetado de partes de la oración, análisis de dependencias y reconocimiento de entidades nombradas.

El modelo se publica bajo la etiqueta `token-classification` en Hugging Face, con la librería `stanza` como interfaz de uso, y se corresponde con la versión 1.16.0 del pipeline de Stanza. El repositorio ocupa 2,7 GB, lo que refleja que contiene los pesos de todos los componentes del pipeline para este idioma, no un único modelo.

Su relevancia radica en que ofrece análisis lingüístico de alta precisión para un idioma histórico de bajos recursos, algo poco habitual en el ecosistema NLP. Es útil para proyectos de humanidades digitales, filología eslava y corpus históricos. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de Stanza (tokenización, POS, morfología, lematización, dependencias y NER); arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Antiguo eslavo eclesiástico (`cu`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos propios de Stanza (cargados mediante la librería `stanza`); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de los componentes neuronales del pipeline. Stanza es un conjunto de herramientas de análisis lingüístico que encadena varios modelos especializados: tokenización, etiquetado morfosintáctico, lematización, análisis de dependencias y reconocimiento de entidades. El paquete `stanza-cu` agrupa todos los modelos entrenados específicamente para el antiguo eslavo eclesiástico.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas específicas de este paquete. La model card indica únicamente que el repositorio se generó automáticamente con el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, en la versión 1.16.0 de Stanza.

## Capacidades

- Tokenización de texto en antiguo eslavo eclesiástico.
- Etiquetado de partes de la oración (POS tagging).
- Análisis morfológico y lematización.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER), según la etiqueta `token-classification` del modelo.
- Procesamiento por lotes mediante la librería Stanza.
- No se dispone de información sobre soporte de tool calling, agentes, modo de razonamiento o capacidades multimodales; estas no son funciones propias de un pipeline de análisis lingüístico.

## Casos de uso

- Filología eslava y humanidades digitales: análisis sintáctico y morfológico de corpus de antiguo eslavo eclesiástico para estudios académicos, aprovechando el pipeline completo de Stanza para obtener lemas, categorías gramaticales y árboles de dependencias.
- Construcción de corpus anotados: generación automática de anotaciones morfosintácticas y sintácticas sobre textos históricos para entrenar o validar otros modelos.
- Búsqueda y recuperación en textos históricos: la lematización y el etiquetado POS permiten indexar y consultar corpus por lema o categoría gramatical.
- Análisis de entidades en textos religiosos y literarios: extracción de nombres propios y entidades relevantes en documentos históricos mediante el componente NER.
- Investigación lingüística comparada: comparación de estructuras sintácticas entre el antiguo eslavo eclesiástico y lenguas eslavas modernas usando las salidas de dependencias.
- Enriquecimiento de bibliotecas digitales: procesamiento de colecciones de manuscritos digitalizados para añadir capas de anotación lingüística accesibles al público.
- Integración en pipelines de NLP para idiomas de bajos recursos: uso como referencia de análisis lingüístico en proyectos que combinan varios idiomas históricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 2,7 GB en disco, pero no se indica la memoria necesaria en ejecución.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: carga mediante la librería `stanza` (Python). No se indica soporte de vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de pipeline.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanza-cu | Antiguo eslavo eclesiástico (`cu`) | Pipeline lingüístico completo (tokenización, POS, lematización, dependencias, NER) | Apache 2.0 | Hugging Face, librería Stanza |
| Otros paquetes Stanza por idioma | Diferentes idiomas | Mismo pipeline | Apache 2.0 | Hugging Face, librería Stanza |
| Herramientas NLP alternativas para idiomas históricos | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de modelos comparables específicos para el antiguo eslavo eclesiástico con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para el antiguo eslavo eclesiástico; no debe esperarse un rendimiento adecuado en otras lenguas eslavas modernas.
- Al tratarse de un idioma histórico de bajos recursos, la cobertura y la calidad pueden ser inferiores a las de paquetes Stanza para idiomas con más datos.
- No es un modelo generativo: no produce texto libre ni responde a instrucciones; su uso se limita al análisis lingüístico estructurado.
- No se dispone de información sobre sesgos, tasas de alucinación o limitaciones de contexto específicas.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los datos de entrenamiento originales, no detalladas en la información disponible.
- El tamaño del repositorio (2,7 GB) implica requisitos de almacenamiento considerables para el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-cu
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
