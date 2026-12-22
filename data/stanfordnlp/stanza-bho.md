# stanfordnlp/stanza-bho

## Resumen

Stanza-bho es el paquete de modelos lingüísticos de la suite Stanza (Stanford NLP) para el idioma bhojpuri (código ISO `bho`), una lengua indoaria hablada principalmente en el norte de la India y Nepal. No es un modelo generativo, sino un conjunto de modelos de etiquetado de tokens y análisis lingüístico que cubre tareas como tokenización, POS tagging, lematización, análisis morfológico, dependencias y reconocimiento de entidades nombradas.

El modelo se distribuye como repositorio de 1,2 GB bajo licencia Apache 2.0, con la librería `stanza` como interfaz de uso. La versión publicada corresponde a la release 1.16.0 de Stanza, etiquetada como `v1.16.0` en el repositorio, y la model card indica que fue generada automáticamente mediante el script `hugging_stanza.py`.

Su relevancia radica en que ofrece análisis lingüístico de grado académico para un idioma de bajos recursos como el bhojpuri, donde las alternativas open source son escasas. Es útil para pipelines de NLP que necesiten procesar texto en bhojpuri con anotaciones estructurales (POS, dependencias, NER) de forma reproducible y con licencia permisiva.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (suite de modelos neuronales de Stanza para análisis lingüístico; la model card no detalla arquitecturas internas) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Bhojpuri (`bho`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (paquete de Stanza; el repositorio ocupa 1,2 GB) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna de los modelos que componen el paquete. Stanza, como framework, utiliza tradicionalmente modelos neuronales basados en redes recurrentes y transformers para sus distintos componentes (tokenización, POS, lematización, dependencias y NER), pero la información disponible no especifica qué arquitectura concreta se emplea para el modelo de bhojpuri ni el tamaño de cada componente.

Tampoco se detallan los datos de entrenamiento: no se indica el número de tokens, la composición del corpus, ni si se aplicaron técnicas de ajuste como RLHF o DPO. La model card únicamente indica que el paquete se generó automáticamente con `hugging_stanza.py` y que corresponde a la versión 1.16.0 de Stanza. No se documentan innovaciones técnicas específicas para este modelo.

## Capacidades

- Análisis lingüístico de texto en bhojpuri: tokenización, segmentación de frases y etiquetado de tokens.
- Etiquetado de partes de la oración (POS tagging) y análisis morfológico.
- Lematización.
- Análisis sintáctico de dependencias.
- Reconocimiento de entidades nombradas (NER), según la cobertura habitual de Stanza para el idioma.
- Procesamiento por lotes mediante la librería `stanza` en Python.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües: limitadas al bhojpuri en este repositorio.

## Casos de uso

- Análisis de corpus en bhojpuri para investigación lingüística: el pipeline de Stanza permite anotar textos con POS, lemas y dependencias para estudios morfosintácticos y construcción de treebanks.
- Construcción de datasets etiquetados: usar el modelo para preanotar grandes volúmenes de texto en bhojpuri y luego revisar manualmente, acelerando la creación de corpus anotados.
- Extracción de entidades en documentos: aplicar NER sobre noticias, textos administrativos o redes sociales en bhojpuri para identificar personas, lugares y organizaciones.
- Indexación y búsqueda semántica ligera: la lematización y el POS tagging permiten normalizar términos antes de indexar, mejorando la recuperación en motores de búsqueda para este idioma.
- Preprocesamiento para modelos generativos: usar Stanza como paso previo de tokenización y segmentación antes de alimentar un modelo de lenguaje o un sistema de traducción.
- Análisis de opiniones y redes sociales: segmentar y etiquetar publicaciones en bhojpuri para estudios de contenido o moderación asistida.
- Integración en pipelines de NLP multilingües: al formar parte de la suite Stanza, puede combinarse con modelos de otros idiomas en un mismo flujo de procesamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El repositorio ocupa 1,2 GB, lo que da una cota superior aproximada del espacio en disco necesario, pero no se especifica el consumo en memoria durante la inferencia.
- GPU recomendadas: no disponible. Stanza puede ejecutarse en CPU y en GPU; no se indican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible. Dado el tamaño del paquete, es probable que pueda ejecutarse en GPU de gama media, pero no hay datos confirmados.
- Opciones de despliegue: la librería `stanza` de Python es la vía oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| Stanza-bho | Bhojpuri | Suite de análisis lingüístico (token-classification) | Apache 2.0 | Hugging Face / Stanza |
| Otros modelos de Stanza para lenguas indoarias | Hindi, bengalí, etc. | Suite de análisis lingüístico | Apache 2.0 | Hugging Face / Stanza |
| Modelos NER/POS específicos para bhojpuri | Bhojpuri | Token-classification | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan, pero al tratarse de un modelo entrenado con corpus limitados de un idioma de bajos recursos, es probable que presente sesgos derivados de la composición del corpus.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí puede haber errores de etiquetado en textos fuera de dominio o con ortografía no estándar.
- Limitaciones de contexto o idioma: el modelo está entrenado únicamente para bhojpuri; no se garantiza su funcionamiento en hindi, nepalí u otras lenguas relacionadas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; no hay restricciones adicionales documentadas.
- Caveats para producción: la model card fue generada automáticamente y no incluye métricas de evaluación ni detalles de entrenamiento; conviene validar el rendimiento en el dominio concreto antes de desplegarlo. El repositorio de 1,2 GB puede ser pesado para entornos con recursos limitados.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-bho
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
