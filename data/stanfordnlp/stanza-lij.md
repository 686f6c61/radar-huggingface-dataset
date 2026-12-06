# stanfordnlp/stanza-lij

## Resumen

Stanza-lij es el paquete de modelos de procesamiento del lenguaje natural de la librería Stanza (Stanford NLP) específicamente entrenado para el ligur, una lengua romance minoritaria hablada en la Liguria (Italia) y en comunidades emigrantes. No se trata de un modelo generativo de lenguaje, sino de una colección de modelos de etiquetado (token classification) que cubren tareas clásicas de la cadena de análisis lingüístico: segmentación de frases, tokenización, lematización, etiquetado morfosintáctico (POS), análisis de dependencias y reconocimiento de entidades nombradas.

El modelo se distribuye como un paquete de la librería Stanza, que actúa como orquestador de los distintos modelos neuronales subyacentes. Cada componente se entrena de forma independiente y se empaqueta en este repositorio, que ocupa 2,4 GB. La relevancia de este modelo radica en que proporciona herramientas de análisis lingüístico de calidad para una lengua de bajos recursos, donde las alternativas comerciales o multilingües suelen tener un rendimiento muy inferior.

La licencia Apache 2.0 y la integración con la librería Stanza lo hacen adecuado para investigación en lingüística computacional, preservación de lenguas minoritarias y pipelines de NLP para el ligur. No dispone de capacidades generativas, de razonamiento ni de tool calling: es un modelo puramente analítico.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelos neuronales de la librería Stanza; típicamente BiLSTM y/o transformers según componente) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesamiento por frases/oraciones) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ligur (lij) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de Stanza (formato propio de la librería; no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza es un conjunto de herramientas de análisis lingüístico que encadena modelos neuronales para distintas tareas: tokenización, segmentación de frases, lematización, etiquetado POS, análisis de dependencias y NER. La arquitectura concreta de cada componente no se detalla en la model card; en la librería Stanza los componentes suelen basarse en redes BiLSTM con embeddings contextualizados o en modelos transformer, según la versión y el idioma. El repositorio ocupa 2,4 GB, lo que sugiere la inclusión de múltiples componentes con embeddings de cierto tamaño.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del corpus para el ligur ni si se aplicaron técnicas de ajuste fino supervisado o destilación. La model card indica únicamente que el repositorio se generó automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, sin detalles adicionales sobre el proceso de entrenamiento.

## Capacidades

- Tokenización y segmentación de frases en ligur.
- Lematización de formas verbales y nominales.
- Etiquetado morfosintáctico (POS tagging) con el inventario de etiquetas de Stanza.
- Análisis de dependencias sintácticas (parseo).
- Reconocimiento de entidades nombradas (NER).
- Análisis de texto en bruto de extremo a extremo mediante la API de Stanza.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada exclusivamente al ligur (lij).

## Casos de uso

- Análisis lingüístico de corpus en ligur: investigadores pueden procesar textos históricos o contemporáneos para obtener lemas, categorías gramaticales y estructuras de dependencias, facilitando estudios diacrónicos y sociolingüísticos.
- Preservación digital de lengua minoritaria: digitalización y anotación automática de textos en ligur para archivos lingüísticos y proyectos de documentación.
- Construcción de treebanks anotados: el análisis de dependencias permite generar anotaciones sintácticas que pueden revisarse manualmente y reutilizarse en la investigación.
- Extracción de entidades en textos ligures: identificación de topónimos, antropónimos y organizaciones en documentos locales o prensa regional.
- Enseñanza de la lengua ligur: herramientas de análisis gramatical para materiales didácticos y ejercicios interactivos.
- Pipelines de NLP para lenguas romances minoritarias: integración como componente específico del ligur en sistemas multilingües que usan Stanza para otros idiomas.
- Preprocesamiento para tareas posteriores: tokenización y lematización como paso previo a búsqueda, indexación o clasificación de documentos en ligur.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El paquete completo ocupa 2,4 GB en disco, pero la carga en memoria depende de los componentes que se instancien.
- GPU recomendadas: no disponible. Stanza puede ejecutarse en CPU; para GPU, cualquier tarjeta con suficiente memoria para los componentes cargados (una RTX 3060 o superior es suficiente en la mayoría de configuraciones, aunque no se especifica).
- Cabe en GPU de consumo: sí, previsiblemente, dado el tamaño del paquete, aunque no hay datos oficiales.
- Opciones de despliegue: librería Stanza (Python) sobre PyTorch; también puede usarse a través de la API de Stanza. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-lij | Ligur | Tokenización, POS, lematización, dependencias, NER | Apache 2.0 | Hugging Face |
| Stanza para otras lenguas romances (p. ej. italiano, francés) | Italiano, francés, etc. | Mismas tareas | Apache 2.0 | Hugging Face |
| spaCy para lenguas minoritarias | Depende del idioma | Tokenización, POS, dependencias, NER | MIT (librería) | No hay modelo específico para ligur disponible en la información |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en ligur; no funciona para otros idiomas.
- No es un modelo generativo: no puede producir texto, razonar ni responder preguntas.
- El rendimiento en ligur puede verse limitado por la escasez de corpus de entrenamiento para una lengua minoritaria.
- Riesgo de errores en la anotación de formas poco frecuentes, dialectalismos o variantes ortográficas.
- La licencia Apache 2.0 permite uso comercial, pero no se especifican restricciones adicionales sobre los datos de entrenamiento.
- El repositorio se generó automáticamente; la model card no documenta el proceso de entrenamiento ni las métricas de calidad.
- No hay garantías de mantenimiento o actualización más allá de la fecha indicada (2026-12-06).
- Para producción, conviene validar el rendimiento en el dominio concreto antes de desplegar.

## Enlaces

- [Hugging Face: stanfordnlp/stanza-lij](https://huggingface.co/stanfordnlp/stanza-lij)
- [Sitio web de Stanza](https://stanfordnlp.github.io/stanza)
- [Repositorio GitHub de Stanza](https://github.com/stanfordnlp/stanza)
- [Repositorio de modelos de Hugging Face de Stanza](https://github.com/stanfordnlp/huggingface-models)
