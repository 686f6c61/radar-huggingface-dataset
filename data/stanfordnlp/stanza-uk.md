# stanfordnlp/stanza-uk

## Resumen

Stanza-uk es el paquete de modelos lingüísticos de Stanza para el ucraniano (`uk`), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización y el etiquetado morfosintáctico (POS, morfología, lemas) hasta el análisis sintáctico de dependencias y el reconocimiento de entidades nombradas (NER), todo ello sobre texto en bruto.

El repositorio, publicado con licencia Apache 2.0 y versión 1.16.0.2, se distribuye bajo la etiqueta de pipeline `token-classification` y la librería `stanza`. No es un modelo generativo ni un modelo de lenguaje: es un conjunto de modelos supervisados de etiquetado de secuencias que alimentan el pipeline de procesamiento de lenguaje natural de Stanza para ucraniano.

Su relevancia radica en que ofrece análisis lingüístico de alta precisión para una lengua eslava con recursos comparativamente limitados, con un único punto de descarga (12,4 GB de repositorio) que integra todos los componentes del pipeline y se actualiza de forma periódica. Es una pieza estándar en investigaciones de PLN multilingüe y en pipelines de procesamiento de corpus en ucraniano.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelos de etiquetado de secuencias de Stanza; arquitectura de red neuronal del pipeline) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelos por oración, no de contexto extendido) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Ucraniano (`uk`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (modelos `.pt` de Stanza alojados en el repositorio) |

## Arquitectura y entrenamiento

Stanza emplea un pipeline de modelos neuronales supervisados de etiquetado de secuencias (tokenización, POS/morfología, lematización, dependencias y NER) entrenados sobre corpus anotados del ucraniano. La model card no detalla la arquitectura interna concreta, el número de parámetros ni el volumen de tokens de entrenamiento.

No se dispone de información sobre el conjunto de datos de entrenamiento, el uso de RLHF/DPO (no aplica a un modelo discriminativo) ni innovaciones técnicas específicas más allá del pipeline estándar de Stanza. El repositorio corresponde a la versión 1.16.0.2 del pipeline, actualizada el 26 de diciembre de 2026.

## Capacidades

- Segmentación de oraciones y tokenización en ucraniano.
- Etiquetado morfosintáctico (POS) y análisis morfológico.
- Lematización.
- Análisis sintáctico de dependencias.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto en bruto de extremo a extremo mediante la librería Stanza.
- No soporta generación de texto, código, matemáticas, visión, audio, tool calling ni razonamiento multi-paso; es un modelo de análisis lingüístico, no generativo.

## Casos de uso

- Análisis de corpus en ucraniano: extracción de POS, lemas y árboles de dependencias para investigación lingüística o construcción de corpus anotados.
- Reconocimiento de entidades nombradas en noticias ucranianas: detección de personas, organizaciones y lugares en artículos para indexación o monitorización.
- Preprocesado para pipelines de NLP: tokenización, segmentación y lematización antes de tareas descendentes como búsqueda o clasificación.
- Normalización y limpieza de datos: lematización de vocabulario para sistemas de búsqueda o de recomendación.
- Análisis sintáctico para extracción de relaciones: árboles de dependencias para identificación de sujeto-verbo-objeto en textos legales o administrativos.
- Procesamiento por lotes offline: análisis de grandes volúmenes de documentos ucranianos en entornos sin requisitos de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Los modelos de etiquetado de secuencias de Stanza son ligeros por componente, aunque el repositorio completo ocupa 12,4 GB en disco.
- GPU recomendadas: no disponible en la información proporcionada; modelos de esta categoría suelen ejecutarse en GPU de gama media o incluso en CPU.
- Cabe en consumer GPU: no disponible de forma explícita; por la naturaleza del modelo (etiquetado de secuencias, sin generación) no requiere VRAM elevada, pero no se aportan cifras.
- Opciones de despliegue: librería Stanza (Python); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-uk | Pipeline de análisis lingüístico (token-classification) | Ucraniano (`uk`) | Apache 2.0 | Hugging Face, librería Stanza |
| Otros pipelines de Stanza (p. ej. stanza-ru, stanza-pl) | Pipeline de análisis lingüístico | Ruso, polaco, etc. | Apache 2.0 | Hugging Face, librería Stanza |
| Otros pipelines de PLN para ucraniano (spaCy, UDPipe) | Análisis lingüístico | Ucraniano | Variable | No disponible en la información proporcionada |

Nota: no se dispone de datos de rendimiento comparativo en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo discriminativo de análisis lingüístico, no un modelo de lenguaje: no genera texto, código ni respuestas.
- Idioma restringido exclusivamente al ucraniano; no procesa otros idiomas.
- Longitud máxima de contexto no especificada; los modelos por oración no están diseñados para secuencias muy largas.
- Sesgos: no se documentan sesgos conocidos en la model card, pero dependen de los corpus de entrenamiento (no disponibles).
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede haber errores de etiquetado en dominios o registros fuera del dominio de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de licencia.
- El repositorio se prepara automáticamente mediante `hugging_stanza.py`, por lo que la documentación técnica detallada puede ser limitada.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-uk
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
