# stanfordnlp/stanza-bg

## Resumen

Stanza-bg es el paquete de modelos lingüísticos de Stanza para el búlgaro (código ISO `bg`), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización de texto crudo hasta el análisis sintáctico y el reconocimiento de entidades nombradas, ofreciendo modelos de última generación para multitud de idiomas. Este repositorio concreto contiene los pesos y pipelines entrenados específicamente para el procesamiento del búlgaro.

El modelo se distribuye a través de la librería Stanza (versión 1.16.0) y se etiqueta en Hugging Face con el pipeline `token-classification`, aunque en la práctica agrupa varios componentes de anotación lingüística: segmentación de frases, tokenización, lematización, etiquetado POS, análisis de dependencias y reconocimiento de entidades. Está pensado para integrarse en flujos de NLP clásico (procesamiento de corpus, extracción de información, análisis sintáctico) más que para generación de texto.

Su relevancia radica en que proporciona un pipeline completo y listo para usar en búlgaro con licencia Apache 2.0, lo que facilita su uso tanto en investigación como en producción. El repositorio ocupa 8,8 GB, reflejando que incluye múltiples modelos (no un único transformer) para las distintas tareas del pipeline.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos Stanza (tokenización, POS, lematización, dependencias, NER); arquitecturas neuronales internas no detalladas en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | búlgaro (bg) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos gestionados por la librería Stanza; repositorio de 8,8 GB) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de los modelos que componen el paquete. Stanza se caracteriza por emplear modelos neuronales (redes recurrentes y, en versiones recientes, arquitecturas basadas en transformers) para cada etapa del pipeline lingüístico: segmentación de frases, tokenización, etiquetado de partes de la oración, lematización, análisis de dependencias y reconocimiento de entidades nombradas. Cada componente se entrena de forma independiente sobre corpus anotados del idioma correspondiente.

No se dispone en la información proporcionada de datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO (poco habituales en pipelines de análisis lingüístico). El repositorio corresponde a la versión 1.16.0 del modelo, etiquetada como `v1.16.0`, y fue generado automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

## Capacidades

- Tokenización y segmentación de frases en búlgaro.
- Etiquetado de partes de la oración (POS tagging).
- Lematización de formas superficiales.
- Análisis de dependencias sintácticas (parseo).
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto crudo de extremo a extremo mediante el pipeline de Stanza.
- Integración con la librería Stanza y su API de Python.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al búlgaro en este repositorio (Stanza ofrece otros paquetes por idioma).

## Casos de uso

- Análisis sintáctico de corpus en búlgaro: permite obtener árboles de dependencias de textos crudos para estudios lingüísticos o construcción de treebanks, usando el componente de parseo del pipeline.
- Extracción de entidades nombradas: identificación de personas, organizaciones y lugares en documentos búlgaros para tareas de enriquecimiento de información o indexación.
- Preprocesado para pipelines de NLP aguas abajo: tokenización, lematización y POS tagging como pasos previos a clasificación de texto, búsqueda o sistemas de recuperación de información en búlgaro.
- Anonimización y moderación de contenido: la detección de entidades permite localizar nombres propios en textos para su sustitución o revisión.
- Procesamiento de documentos administrativos o periodísticos en búlgaro: análisis morfosintáctico para resumen extractivo, extracción de relaciones o construcción de bases de conocimiento.
- Investigación lingüística computacional: generación de anotaciones de referencia para idioma búlgaro y comparación de fenómenos morfosintácticos.
- Enseñanza de lenguas asistida por ordenador: análisis gramatical automático de frases en búlgaro para herramientas de aprendizaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible; los pipelines Stanza pueden ejecutarse tanto en CPU como en GPU.
- Compatibilidad con GPU de consumo: no confirmada en la información disponible; el tamaño del repositorio (8,8 GB) sugiere que conviene disponer de espacio en disco suficiente y, preferiblemente, memoria de GPU para un rendimiento óptimo.
- Opciones de despliegue: librería Stanza (Python), con posibilidad de ejecución en CPU o GPU según la configuración del entorno.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo de tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-bg | Búlgaro | Pipeline lingüístico completo (tokenización, POS, dependencias, NER) | Apache 2.0 | Hugging Face / librería Stanza |
| spaCy (modelos búlgaros) | Búlgaro | Pipeline lingüístico (tokenización, POS, dependencias, NER) | MIT (librería) | Disponibilidad de modelos búlgaros limitada |
| UDPipe (modelos búlgaros) | Búlgaro | Tokenización, POS, lematización, dependencias | Modelos con licencias variables | Repositorio LINDAT/CLARIAH |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en búlgaro; no procesa otros idiomas.
- No es un modelo generativo: no debe usarse para generación de texto, diálogo ni razonamiento.
- Posibles sesgos derivados de los corpus de entrenamiento utilizados por Stanza; no documentados en la información disponible.
- Riesgo de errores en textos con ortografía no estándar, jerga o dominios alejados del corpus de entrenamiento.
- El rendimiento en NER y parseo puede degradarse en dominios especializados (biomedicina, legal) no representados en los datos de entrenamiento.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones de los corpus subyacentes empleados por Stanza.
- El repositorio tiene un tamaño elevado (8,8 GB), lo que implica requisitos de almacenamiento y tiempos de descarga considerables.
- No se documentan limitaciones específicas de longitud de contexto en la información disponible.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/stanfordnlp/stanza-bg)
- [Sitio web de Stanza](https://stanfordnlp.github.io/stanza)
- [Repositorio GitHub de Stanza](https://github.com/stanfordnlp/stanza)
- [Repositorio de modelos de Hugging Face de Stanza](https://github.com/stanfordnlp/huggingface-models)
