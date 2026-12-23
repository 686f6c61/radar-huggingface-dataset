# stanfordnlp/stanza-yrl

## Resumen

Stanza-yrl es el paquete de modelos de procesamiento lingüístico de la librería Stanza (Stanford NLP) para el nheengatu (código ISO 639-3 `yrl`), una lengua tupí-guaraní hablada en la cuenca del Amazonas. No se trata de un modelo generativo ni de un LLM, sino de un conjunto de modelos especializados de análisis lingüístico (tokenización, etiquetado morfosintáctico, análisis de dependencias y reconocimiento de entidades) empaquetados en un repositorio de 0,5 GB y etiquetados en el Hub como `token-classification`.

El modelo se distribuye a través de la librería Stanza, un toolkit de la Universidad de Stanford que ofrece pipelines de análisis lingüístico para decenas de idiomas con una interfaz común. Para el nheengatu, Stanza proporciona un pipeline entrenado que permite procesar texto en esta lengua de bajos recursos, algo poco habitual en herramientas NLP de propósito general.

Su relevancia radica en que el nheengatu cuenta con muy pocos recursos computacionales; disponer de un pipeline Stanza con licencia Apache 2.0 facilita la investigación lingüística, la documentación y el desarrollo de aplicaciones de preservación cultural para una lengua con millones de hablantes históricos y una comunidad actual reducida pero activa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos estadísticos/neuronales de Stanza para tokenización, POS, dependencias y NER) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento por oraciones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Nheengatu (`yrl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Repositorio Stanza (pesos y recursos del pipeline; 0,5 GB) |

## Arquitectura y entrenamiento

Stanza es una colección de herramientas de análisis lingüístico construida sobre modelos neuronales (redes recurrentes y transformers según la tarea) que cubren desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades. El paquete `stanza-yrl` contiene el pipeline específico para nheengatu, con modelos entrenados para las tareas que Stanza soporta en esta lengua.

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de ajuste como RLHF o DPO; estos datos no aparecen en la model card. El repositorio se actualiza automáticamente mediante el script `hugging_stanza.py` del proyecto `stanfordnlp/huggingface-models`, y la versión actual corresponde a Stanza 1.16.0 (etiqueta `v1.16.0`).

## Capacidades

- Tokenización y segmentación de texto en nheengatu.
- Etiquetado morfosintáctico (POS tagging) y análisis morfológico.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER), según las tareas disponibles en el pipeline de Stanza para esta lengua.
- Procesamiento por oraciones mediante la interfaz unificada de Stanza.
- Integración con el resto de pipelines multilingües de Stanza.
- No incluye generación de texto, razonamiento, código, matemáticas ni capacidades multimodales.
- No dispone de tool calling ni soporte de agentes.

## Casos de uso

- Documentación y preservación lingüística: procesar corpus de nheengatu para obtener anotaciones morfosintácticas y sintácticas que sirvan de base a diccionarios y gramáticas descriptivas.
- Investigación académica en lenguas de bajos recursos: generar datos anotados automáticamente para estudios tipológicos y comparativos dentro de la familia tupí-guaraní.
- Construcción de corpus anotados: usar el pipeline para preanotar textos y acelerar la revisión manual en proyectos de anotación colaborativa.
- Extracción de entidades en textos históricos o etnográficos: identificar nombres propios, topónimos y entidades relevantes en documentos en nheengatu.
- Aplicaciones educativas: integrar el pipeline en herramientas de aprendizaje de la lengua que resalten categorías gramaticales o estructuras sintácticas.
- Normalización y preprocesado para otros sistemas NLP: emplear la tokenización y el etiquetado como paso previo a modelos posteriores entrenados sobre nheengatu.
- Análisis de textos comunitarios: procesar materiales producidos por comunidades hablantes para estudios sociolingüísticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa aproximadamente 0,5 GB, por lo que cabe holgadamente en memoria RAM convencional.
- Inferencia en CPU es viable para volúmenes moderados de texto; no requiere GPU.
- GPU opcional (cualquier GPU consumer, por ejemplo RTX 3060 o superior) para acelerar el procesamiento de grandes corpus.
- Despliegue mediante la librería Python `stanza`; no se distribuye en formatos GGUF, vLLM ni Ollama.
- Latencia y throughput no disponibles; dependen del hardware y del tamaño del texto.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanza-yrl | Nheengatu (`yrl`) | Tokenización, POS, dependencias, NER | Apache 2.0 | Hugging Face / Stanza |
| spaCy (pipelines multilingües) | Varios; nheengatu no disponible | Tokenización, POS, dependencias, NER | MIT (librería) | GitHub / pip |
| UDPipe (modelos UD) | Varios; nheengatu no disponible | Tokenización, POS, dependencias | MIT / según modelo | GitHub |

No se conocen alternativas públicas específicas para nheengatu con la misma cobertura de tareas; los toolkits generalistas (spaCy, UDPipe) no ofrecen pipeline para esta lengua en la información disponible.

## Limitaciones y advertencias

- Modelo especializado en una única lengua (`yrl`); no es un modelo generativo ni un LLM.
- Al tratarse de una lengua de bajos recursos, la calidad de las anotaciones puede ser inferior a la de idiomas con corpus abundantes; no se publican métricas en la model card.
- Riesgo de errores en textos con ortografía no estandarizada o variantes dialectales.
- No apto para tareas de generación, razonamiento o diálogo.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías.
- El repositorio se regenera automáticamente; conviene fijar la versión (`v1.16.0`) para reproducibilidad.
- No se especifican datos de sesgo; al derivar de corpus limitados, puede reflejar sesgos de las fuentes de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-yrl
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
