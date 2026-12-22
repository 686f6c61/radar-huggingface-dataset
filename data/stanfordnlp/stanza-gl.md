# stanfordnlp/stanza-gl

## Resumen

Stanza-gl es el paquete de modelos lingüísticos de Stanza para el gallego (código ISO `gl`), desarrollado por el Stanford Natural Language Processing Group (stanfordnlp). Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, ofreciendo modelos de procesamiento del lenguaje natural de última generación para múltiples idiomas.

Este repositorio concreto contiene los modelos entrenados para gallego, empaquetados para su uso con la librería `stanza` de Python. El pipeline declarado es `token-classification`, orientado a tareas como el etiquetado de partes de la oración (POS), el reconocimiento de entidades nombradas (NER) y otras tareas de etiquetado secuencial. La versión del modelo es la 1.16.0, etiquetada como `v1.16.0` en el repositorio.

Su relevancia radica en que proporciona un pipeline lingüístico completo y listo para producción para un idioma con recursos limitados como el gallego, con licencia Apache 2.0 y bajo la infraestructura mantenida de Stanza, lo que facilita su integración en proyectos de análisis de texto, extracción de información y procesamiento de corpus en gallego.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline de modelos neuronales de Stanza para token-classification) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Gallego (`gl`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de Stanza (repositorio de 5.2 GB; formato concreto no disponible) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna ni los datos de entrenamiento. Stanza es un conjunto de herramientas de análisis lingüístico que encadena varios modelos neuronales para tareas como tokenización, lematización, etiquetado POS, análisis de dependencias y reconocimiento de entidades nombradas. El pipeline declarado en este repositorio es `token-classification`.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas en la model card proporcionada. La versión del modelo es la 1.16.0 y el repositorio se actualizó por última vez el 20 de diciembre de 2026.

## Capacidades

- Análisis lingüístico del gallego mediante el pipeline `token-classification` de Stanza.
- Etiquetado de partes de la oración (POS) y etiquetado secuencial de tokens.
- Reconocimiento de entidades nombradas (NER), según el alcance general de Stanza.
- Procesamiento de texto crudo a análisis lingüístico estructurado dentro del ecosistema Stanza.
- Integración con la librería Python `stanza`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, tool calling ni agentes en la información disponible.
- Capacidades multilingües: limitadas al gallego en este repositorio concreto.

## Casos de uso

- Etiquetado POS de corpus en gallego: el modelo permite anotar automáticamente textos gallegos con categorías gramaticales, útil para construir corpus lingüísticos anotados y estudios de lingüística computacional.
- Reconocimiento de entidades nombradas en documentos gallegos: extracción de nombres de personas, organizaciones y lugares en textos administrativos, periodísticos o legales en gallego.
- Preprocesamiento para pipelines de búsqueda y recuperación: la tokenización y el etiquetado lingüístico facilitan la normalización y el análisis de consultas y documentos en gallego.
- Análisis de contenido en medios de comunicación gallegos: procesamiento de noticias y artículos para extraer estructura gramatical y entidades, apoyando tareas de monitorización y clasificación.
- Investigación en lingüística de corpus: análisis sintáctico y morfológico de grandes volúmenes de texto gallego para estudios académicos.
- Integración en aplicaciones de procesamiento documental: extracción de información estructurada de formularios y documentos en gallego dentro de flujos automatizados.
- Anotación asistida para creación de datasets: generación de etiquetas preliminares que luego se revisan manualmente, acelerando la construcción de recursos anotados en gallego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería `stanza` de Python (integración nativa con el repositorio); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Nota: el tamaño del repositorio es de 5.2 GB, lo que da una referencia del espacio en disco necesario para almacenar los modelos.

## Comparativa con modelos similares

| Modelo | Idioma | Pipeline | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-gl | Gallego (`gl`) | token-classification | Apache 2.0 | Hugging Face (652 descargas) |
| Otros paquetes de Stanza por idioma | Otros idiomas | token-classification y otros | Apache 2.0 | Hugging Face |
| Modelos lingüísticos específicos para gallego (p. ej. Freeling, spaCy) | Gallego | Varios | Variable | No disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento con alternativas en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no aplica de forma directa a un pipeline de etiquetado, pero no se documenta el comportamiento ante texto fuera de dominio.
- Limitaciones de contexto o idioma: el modelo está entrenado específicamente para gallego; su uso con otros idiomas o con texto mixto no está garantizado.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y aviso de cambios; no se documentan restricciones adicionales.
- Caveats para producción: no se documentan métricas de precisión ni evaluación en la model card; se recomienda validar el rendimiento en el dominio objetivo antes de desplegar. El repositorio ocupa 5.2 GB, lo que implica requisitos de almacenamiento considerables.
- La model card indica que el repositorio se preparó automáticamente con `hugging_stanza.py`, por lo que la documentación detallada puede ser limitada.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-gl
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
