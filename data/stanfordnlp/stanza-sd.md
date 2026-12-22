# stanfordnlp/stanza-sd

## Resumen

Stanza para sindhi (`stanfordnlp/stanza-sd`) es el paquete de modelos de análisis lingüístico de la suite Stanza, desarrollada por el Stanford NLP Group, para el idioma sindhi (código ISO `sd`). No es un modelo generativo: es un conjunto de modelos de etiquetado de tokens y análisis sintáctico pensados para procesar texto en sindhi y producir anotaciones lingüísticas estructuradas (segmentación, morfología, dependencias y reconocimiento de entidades).

El repositorio se publica bajo la etiqueta `token-classification` de Hugging Face y se consume a través de la librería `stanza`, no mediante `transformers`. La versión empaquetada es la 1.16.0 (tag `v1.16.0`), con una tarjeta generada automáticamente por el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`.

Su relevancia radica en que el sindhi es un idioma de bajos recursos con pocas alternativas de análisis lingüístico de calidad; Stanza ofrece una pipeline completa y reproducible, con licencia Apache 2.0, que cubre desde la tokenización hasta el análisis de dependencias y el NER.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle (pipeline de modelos neuronales de Stanza para tokenización, POS, lematización, dependencias y NER) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en el formato propio de Stanza) |
| Idiomas soportados | Sindhi (`sd`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato de checkpoint de Stanza (no safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza es una colección de herramientas de análisis lingüístico que encadena varios modelos neuronales especializados por tarea: tokenización, etiquetado morfosintáctico (UPOS/XPOS), lematización, análisis de dependencias y reconocimiento de entidades nombradas. La información disponible no detalla la arquitectura concreta de cada componente para el modelo de sindhi, ni el número de parámetros, ni el volumen o composición de los datos de entrenamiento, ni si se aplicaron técnicas de ajuste como RLHF o DPO (en un pipeline de análisis lingüístico este tipo de ajuste no es el habitual).

El repositorio ocupa 9,0 GB, lo que refleja que agrupa múltiples componentes y sus recursos asociados (vocabularios, embeddings y checkpoints) para el idioma sindhi. El modelo se actualiza periódicamente: la versión empaquetada es la 1.16.0 y la tarjeta se regenera automáticamente en cada publicación.

## Capacidades

- Tokenización y segmentación de texto en sindhi.
- Etiquetado de partes de la oración (POS) y rasgos morfológicos.
- Lematización.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento por lotes de documentos mediante la API de Stanza.
- Integración con la pipeline de Stanza para otros idiomas, permitiendo procesar corpus multilingües con la misma interfaz.
- No dispone de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni modo de razonamiento extendido.

## Casos de uso

- Análisis lingüístico de corpus en sindhi: extracción de POS, lemas y árboles de dependencias para investigación en lingüística computacional o estudios de bajos recursos.
- Construcción de corpus anotados: generación automática de anotaciones morfosintácticas y sintácticas que luego se revisan manualmente para entrenar otros modelos.
- Extracción de entidades en documentos en sindhi: detección de nombres de personas, organizaciones y lugares en noticias o textos administrativos.
- Indexación y búsqueda semántica sobre texto en sindhi: la lematización y el etiquetado permiten normalizar términos antes de indexar en un motor de búsqueda.
- Preprocesamiento para pipelines de NLP descendentes: tokenización y análisis sintáctico como paso previo a clasificación de texto, resumen o traducción automática.
- Análisis de contenido en redes sociales o prensa digital en sindhi: procesamiento por lotes de grandes volúmenes de texto para estudios de opinión o seguimiento temático.
- Sistemas de asistencia lingüística: corrección y análisis gramatical de texto en sindhi en herramientas educativas o de edición.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el tamaño del repositorio (9,0 GB) incluye todos los componentes y recursos, no solo los pesos de inferencia, por lo que no permite derivar una cifra fiable de VRAM.
- GPU recomendadas: no disponible. Los modelos de Stanza son ligeros en comparación con LLM y suelen ejecutarse en CPU; para lotes grandes se recomienda GPU, pero no hay datos concretos publicados en esta ficha.
- Compatibilidad con GPU de consumo: no disponible de forma explícita; por la naturaleza de la suite, es esperable que funcione en GPU de consumo, pero no se confirma en la información disponible.
- Opciones de despliegue: librería `stanza` (Python), con soporte de ejecución en CPU y GPU; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idiomas | Tareas | Licencia | Disponibilidad |
|---|---|---|---|---|
| `stanfordnlp/stanza-sd` | Sindhi | Tokenización, POS, lematización, dependencias, NER | Apache 2.0 | Hugging Face (librería Stanza) |
| Otros paquetes de Stanza por idioma | Un idioma por paquete | Mismas tareas | Apache 2.0 | Hugging Face (librería Stanza) |
| Modelos de NLP para sindhi en Hugging Face | Sindhi | Variable según modelo | Variable | Hugging Face |

No se dispone en la información proporcionada de datos de rendimiento ni de especificaciones de modelos alternativos concretos para sindhi, por lo que la comparativa se limita a la categoría y la licencia.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en sindhi; no procesa otros idiomas.
- Al ser un pipeline de análisis lingüístico, no genera texto ni responde preguntas; no debe usarse como LLM.
- No se dispone de información sobre sesgos, tasas de alucinación ni métricas de precisión para este paquete concreto.
- La calidad del análisis depende de la disponibilidad y calidad de los datos de entrenamiento para sindhi, un idioma de bajos recursos; pueden aparecer errores en dominios especializados o texto ruidoso.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones de los recursos incluidos en el repositorio (9,0 GB) antes de redistribuirlo.
- El formato de pesos es específico de Stanza, por lo que no es directamente convertible a GGUF ni a otros formatos de inferencia estándar.
- La tarjeta se genera automáticamente; no incluye documentación detallada de arquitectura ni de evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-sd
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
