# stanfordnlp/stanza-zh-hant

## Resumen

Stanza para chino tradicional (zh-hant) es el paquete de modelos lingüísticos de la suite Stanza, desarrollada por el Stanford NLP Group. No es un modelo generativo, sino un conjunto de modelos de etiquetado de tokens y análisis sintáctico orientados al procesamiento del lenguaje natural (PLN) en chino tradicional: segmentación de palabras, etiquetado morfosintáctico (POS), análisis de dependencias y reconocimiento de entidades nombradas (NER).

El repositorio corresponde a la versión 1.16.0 de Stanza y se distribuye bajo licencia Apache 2.0, con un tamaño de 5,8 GB que refleja la inclusión de múltiples componentes (tokenizador, tagger, parser y NER) y sus recursos asociados. Su relevancia radica en que ofrece un pipeline de análisis lingüístico listo para producción, entrenado específicamente para chino tradicional, un idioma con escasez de herramientas NLP de calidad en comparación con el chino simplificado.

La ficha se basa únicamente en la información disponible en Hugging Face y en la documentación pública del proyecto Stanza; los detalles de arquitectura interna y datos de entrenamiento no están documentados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (suite de modelos neuronales de token-classification y dependency parsing de Stanza) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino tradicional (zh-hant) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (distribuido como paquete Stanza; el repo ocupa 5,8 GB) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna de los componentes. Stanza, en su versión actual, emplea redes neuronales para las distintas tareas del pipeline (tokenización, POS tagging, parsing de dependencias y NER), pero no se especifican en la información disponible ni el tipo exacto de red, ni el número de parámetros, ni el volumen o composición de los datos de entrenamiento, ni si se aplicaron técnicas de ajuste como RLHF o DPO.

El modelo se identifica como versión 1.16.0, etiquetada como `v1.16.0` en el repositorio, y la model card indica que fue generada automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`. No se describen innovaciones técnicas concretas en la información proporcionada.

## Capacidades

- Segmentación de palabras en chino tradicional (tokenización).
- Etiquetado morfosintáctico (POS tagging) y token-classification.
- Análisis de dependencias sintácticas (dependency parsing).
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto en chino tradicional (zh-hant) como idioma principal.
- Integración con la librería Stanza para construir pipelines de análisis lingüístico.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión, audio, tool calling ni agentes.

## Casos de uso

- Análisis lingüístico de corpus en chino tradicional: el pipeline permite segmentar, etiquetar y analizar sintácticamente textos para investigación en lingüística computacional, con salida estructurada de dependencias y POS.
- Extracción de entidades nombradas en documentos: útil para identificar personas, organizaciones y lugares en textos en chino tradicional, por ejemplo en archivística o análisis de prensa.
- Preprocesamiento para sistemas de búsqueda y recuperación: la segmentación y el etiquetado POS facilitan la indexación y el análisis de consultas en chino tradicional.
- Anonimización y moderación de contenido: el NER permite localizar entidades sensibles en textos antes de su publicación o almacenamiento.
- Construcción de árboles de dependencias para análisis de sentimiento o extracción de relaciones: el parser de dependencias aporta la estructura sintáctica necesaria para tareas downstream.
- Integración en pipelines de PLN académicos o industriales que ya usan Stanza: al ser un paquete oficial de la suite, se carga directamente con la librería Stanza y se combina con otros idiomas del mismo framework.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repositorio ocupa 5,8 GB en disco, lo que da una cota inferior del espacio de almacenamiento necesario.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: librería Stanza (Python); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-zh-hant | Chino tradicional | Tokenización, POS, parsing, NER | Apache 2.0 | Hugging Face / Stanza |
| stanfordnlp/stanza-zh-hans | Chino simplificado | Tokenización, POS, parsing, NER | Apache 2.0 | Hugging Face / Stanza |
| Otros modelos de PLN para chino tradicional | No disponible | No disponible | No disponible | No disponible |

La comparación con alternativas concretas no está disponible en la información proporcionada; el modelo más directamente comparable es la variante para chino simplificado de la misma suite Stanza.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluación de sesgos.
- No hay información sobre tasas de alucinación o errores de etiquetado; al ser un modelo de clasificación, el riesgo se manifiesta como errores de segmentación, POS, parsing o NER.
- El alcance lingüístico se limita al chino tradicional (zh-hant); no se documenta soporte multilingüe.
- La licencia Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar los términos completos antes de desplegar en producción.
- No se especifican límites de longitud de contexto ni requisitos de memoria en la información disponible.
- La model card advierte de que fue generada automáticamente, por lo que puede carecer de detalles técnicos exhaustivos.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-zh-hant
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
