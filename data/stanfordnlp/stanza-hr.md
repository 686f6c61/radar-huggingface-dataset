# stanfordnlp/stanza-hr

## Resumen

Stanza-hr es el paquete de modelos lingüísticos de Stanza para el idioma croata (código ISO `hr`), desarrollado por el Stanford NLP Group. Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, ofreciendo modelos de última generación para múltiples idiomas.

Este repositorio contiene la versión 1.16.0 del modelo para croata, etiquetado como `token-classification` en Hugging Face, aunque Stanza en su conjunto integra una pipeline completa de procesamiento lingüístico (tokenización, lematización, POS tagging, análisis de dependencias y NER). El modelo se distribuye bajo licencia Apache 2.0 y está pensado para su uso a través de la librería Stanza, no como un modelo de lenguaje generativo.

Su relevancia radica en que proporciona análisis lingüístico preciso para croata, un idioma eslavo meridional con recursos limitados en comparación con inglés u otros idiomas mayoritarios, y lo hace dentro de un ecosistema unificado y mantenido activamente por Stanford NLP.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline de modelos neuronales de Stanza para token-classification y análisis lingüístico) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Croata (`hr`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de Stanza (repo de 4.9 GB; formato específico de la librería Stanza, no disponible en detalle) |

## Arquitectura y entrenamiento

La información proporcionada no detalla la arquitectura interna concreta del modelo. Stanza, en su conjunto, emplea modelos neuronales basados en redes recurrentes y transformers para las distintas tareas de la pipeline lingüística (tokenización, lematización, etiquetado morfosintáctico, análisis de dependencias y reconocimiento de entidades). El modelo está etiquetado en Hugging Face como `token-classification` y se usa mediante la librería `stanza`.

No se han proporcionado datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. El repositorio fue creado el 2 de marzo de 2022 y actualizado el 20 de diciembre de 2026, con la versión 1.16.0 etiquetada como `v1.16.0`.

## Capacidades

- Análisis lingüístico del croata: tokenización, lematización y etiquetado morfosintáctico (POS tagging).
- Análisis sintáctico de dependencias.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto en croata dentro de la pipeline unificada de Stanza.
- Integración con la librería Stanza para su uso en Python.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.

## Casos de uso

- Procesamiento de corpus en croata: extracción de lemas, categorías gramaticales y estructuras de dependencias para investigación lingüística o construcción de datasets anotados.
- Reconocimiento de entidades nombradas en textos croatas: identificación de personas, organizaciones y lugares en documentos para tareas de indexación o extracción de información.
- Análisis de opiniones y reseñas: preprocesado lingüístico de reseñas en croata (tokenización, POS, lematización) antes de alimentar modelos de clasificación o análisis de sentimiento.
- Construcción de pipelines de búsqueda y recuperación: normalización y lematización de documentos croatas para mejorar la coincidencia en motores de búsqueda.
- Anotación automática de corpus para entrenamiento: generación de etiquetas morfosintácticas y sintácticas que sirvan como preanotación en proyectos de anotación manual.
- Extracción de información estructurada: combinación de NER y análisis de dependencias para extraer relaciones y entidades de documentos administrativos o periodísticos en croata.
- Análisis de redes sociales: procesamiento de publicaciones en croata para estudios sociolingüísticos o de opinión pública.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 4.9 GB, lo que da una idea del espacio en disco necesario para los pesos.
- GPU recomendadas: no disponible. Stanza puede ejecutarse en CPU y en GPU; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible en detalle; al tratarse de modelos de análisis lingüístico de tamaño moderado, es habitual que funcionen en GPU de consumo, pero no se confirma en la información.
- Opciones de despliegue: librería Stanza (Python); no se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanza-hr | Croata | Análisis lingüístico completo (token-classification y pipeline) | Apache 2.0 | Hugging Face / Stanza |
| No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El modelo está especializado exclusivamente en croata (`hr`); no cubre otros idiomas.
- No es un modelo generativo: no debe usarse para generación de texto, razonamiento ni conversación.
- No se dispone de información sobre sesgos conocidos ni sobre el dominio de los datos de entrenamiento.
- Riesgo de alucinación: no aplica en el sentido habitual de modelos generativos, pero el etiquetado automático puede contener errores en textos fuera del dominio de entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las condiciones habituales de atribución y aviso de licencia.
- El repositorio ocupa 4.9 GB, lo que implica requisitos de almacenamiento considerables.
- La información sobre arquitectura, parámetros y benchmarks no está disponible, lo que limita la evaluación previa a su uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-hr
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
