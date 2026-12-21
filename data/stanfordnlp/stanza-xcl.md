# stanfordnlp/stanza-xcl

## Resumen

Stanza-xcl es el paquete de modelos lingüísticos de la suite Stanza (Stanford NLP) para el armenio clásico (código ISO 639-3 `xcl`). No es un modelo generativo ni un LLM: es un conjunto de modelos de etiquetado de tokens y análisis sintáctico entrenados específicamente para el procesamiento de textos en armenio clásico, una lengua histórica con una tradición textual muy amplia (siglos V-XIX) y escasa representación en herramientas NLP modernas.

El repositorio, de 2,3 GB, contiene los modelos de la versión 1.16.0 de Stanza para esta lengua: tokenización, análisis morfológico (POS, rasgos morfológicos, lemas), análisis de dependencias y reconocimiento de entidades nombradas. La pipeline declarada en Hugging Face es `token-classification` y la librería asociada es `stanza`.

Su relevancia radica en que cubre una lengua de bajos recursos con un pipeline completo y listo para usar dentro del ecosistema Stanza, bajo licencia Apache 2.0, lo que facilita su uso en proyectos de humanidades digitales, filología y corpus históricos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelos neuronales de la suite Stanza para tokenización, POS, morfología, dependencias y NER; la model card no detalla la arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelos a nivel de oración/frase, no de contexto largo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | armenio clásico (`xcl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de la librería Stanza (repositorio de 2,3 GB; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura concreta de los modelos incluidos en el paquete. Stanza es una colección de herramientas de análisis lingüístico que cubre desde texto bruto hasta análisis sintáctico y reconocimiento de entidades, y para cada lengua distribuye un conjunto de modelos neuronales especializados por tarea (tokenización, etiquetado POS y morfológico, lematización, parsing de dependencias y NER).

Tampoco se documentan en la información disponible el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de ajuste como RLHF o DPO (poco habituales en modelos de etiquetado). El repositorio se genera automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y la versión corresponde a la etiqueta v1.16.0 de Stanza.

## Capacidades

- Tokenización de texto en armenio clásico.
- Etiquetado morfológico: categoría gramatical (POS), rasgos morfológicos y lematización.
- Análisis sintáctico de dependencias.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento por oraciones y documentos completos mediante la pipeline de Stanza.
- Integración con la API de Stanza en Python.
- No incluye generación de texto, razonamiento, código, visión ni tool calling.

## Casos de uso

- Filología y edición de textos clásicos: procesar corpus de armenio clásico para obtener análisis morfológico y sintáctico automático que acelere la anotación y el estudio de textos históricos.
- Humanidades digitales: construir corpus anotados (POS, dependencias, entidades) para investigación lingüística y estudios diacrónicos del armenio.
- Búsqueda y recuperación en archivos históricos: la lematización y el etiquetado permiten indexar documentos clásicos y mejorar búsquedas por forma léxica o categoría gramatical.
- Extracción de entidades en textos históricos: identificar nombres propios, lugares y organizaciones en crónicas y documentos eclesiásticos o legales.
- Enseñanza e investigación del armenio clásico: generar anotaciones de apoyo para estudiantes e investigadores que necesitan analizar oraciones y estructuras sintácticas.
- Pipelines de preservación digital: integrar Stanza en flujos de digitalización de manuscritos y textos impresos para enriquecer los metadatos lingüísticos de las colecciones.
- Análisis comparativo de lenguas históricas: usar la pipeline como base para estudios comparados con otras lenguas cubiertas por Stanza.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card; al tratarse de modelos de etiquetado por tarea (no LLM), el consumo es bajo y puede ejecutarse en CPU.
- GPU recomendadas: no se especifican; cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente, y la ejecución en CPU es viable.
- Cabe en GPU consumer: sí, con margen amplio, dado que no es un modelo generativo de gran tamaño.
- Opciones de despliegue: librería `stanza` (Python); no se documentan exportaciones a vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Lengua | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanza-xcl (este modelo) | Armenio clásico (`xcl`) | Tokenización, POS, morfología, dependencias, NER | Apache 2.0 | Hugging Face / Stanza |
| Otros paquetes Stanza por lengua | Según lengua | Mismo conjunto de tareas | Apache 2.0 | Hugging Face / Stanza |
| Modelos específicos de armenio moderno (p. ej. pipelines de spaCy o UDPipe) | Armenio moderno (`hye`) | POS, dependencias | Variable | Variable |

No se dispone en la información proporcionada de comparativas cuantitativas con alternativas concretas para armenio clásico; la oferta de herramientas NLP para esta lengua es muy reducida.

## Limitaciones y advertencias

- Cobertura limitada a una única lengua (`xcl`), el armenio clásico; no es un modelo multilingüe.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- No se documentan métricas de calidad (F1, precisión, recall) en la información disponible, por lo que el rendimiento real debe validarse en el corpus de destino.
- Riesgo de errores en textos con ortografía histórica variable, abreviaturas o ediciones poco normalizadas, habitual en corpus clásicos.
- La licencia Apache 2.0 permite uso comercial, pero el modelo está orientado a análisis lingüístico y no a aplicaciones generativas.
- El repositorio ocupa 2,3 GB, lo que puede ser relevante en entornos con almacenamiento limitado.
- La model card se genera automáticamente; conviene consultar la documentación de Stanza para detalles de uso y versiones.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-xcl
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
