# stanfordnlp/stanza-hbo

## Resumen

Stanza-hbo es el paquete de modelos lingüísticos de la suite Stanza (Stanford NLP) para hebreo antiguo (código ISO 639-3 `hbo`). No es un modelo generativo, sino un conjunto de modelos de etiquetado de tokens y análisis sintáctico entrenados para procesar texto en hebreo antiguo: tokenización, lematización, etiquetado morfosintáctico (POS), análisis de dependencias y reconocimiento de entidades nombradas.

Lo desarrolla el grupo Stanford NLP y se distribuye bajo licencia Apache 2.0 a través de Hugging Face, con la librería `stanza` como interfaz de uso. La versión empaquetada es la 1.16.0, con un repositorio de 2,7 GB que contiene los pesos de los distintos componentes del pipeline.

Su relevancia radica en que el hebreo antiguo es un idioma de bajos recursos con muy pocas herramientas de análisis automático disponibles; Stanza ofrece un pipeline completo y mantenido para investigación filológica, corpus históricos y proyectos de humanidades digitales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de Stanza (tokenización, POS, lematización, dependencias y NER); arquitectura interna no detallada en la model card |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos distribuidos en el formato propio de Stanza) |
| Idiomas soportados | Hebreo antiguo (`hbo`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Formato de la librería Stanza (repositorio de 2,7 GB) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de los componentes ni los datos de entrenamiento empleados (número de tokens, composición del corpus, técnicas de ajuste). Stanza es una colección de herramientas de análisis lingüístico que cubre desde texto crudo hasta análisis sintáctico y reconocimiento de entidades, con modelos entrenados por idioma.

El paquete corresponde a la versión 1.16.0 de Stanza, etiquetada como `v1.16.0` en el repositorio, y fue generado automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`. La última actualización registrada del repositorio es del 20 de diciembre de 2026.

## Capacidades

- Tokenización de texto en hebreo antiguo.
- Etiquetado morfosintáctico (POS tagging) y análisis morfológico.
- Lematización.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER), según el pipeline estándar de Stanza.
- Procesamiento por lotes de documentos mediante la librería `stanza`.
- No es un modelo generativo: no produce texto, no razona ni soporta tool calling ni agentes.
- No dispone de modo de razonamiento ni capacidades multimodales (visión, audio).

## Casos de uso

- Análisis filológico de textos bíblicos y extra-bíblicos en hebreo antiguo: el pipeline permite obtener lemas, categorías gramaticales y estructuras de dependencias de corpus como la Biblia hebrea o inscripciones, facilitando búsquedas morfológicas y estudios de variación lingüística.
- Construcción de corpus anotados para investigación: investigadores pueden procesar grandes volúmenes de texto y generar anotaciones automáticas que después se revisan manualmente, acelerando la creación de treebanks y corpus etiquetados.
- Humanidades digitales y edición crítica: integración en flujos de trabajo que comparan variantes textuales, detectan nombres propios o lugares (NER) y generan índices léxicos de ediciones digitales.
- Enseñanza e investigación académica: apoyo a estudiantes de hebreo bíblico mediante análisis automático de pasajes para consultar morfología y sintaxis.
- Recuperación de información en corpus históricos: indexación y búsqueda por lema o categoría gramatical sobre colecciones digitalizadas de hebreo antiguo.
- Pipelines de preprocesamiento para modelos posteriores: generar representaciones anotadas (POS, dependencias) que alimenten tareas de clasificación o extracción de información en corpus de hebreo antiguo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 2,7 GB, por lo que se recomienda al menos ese espacio en disco para almacenar los pesos.
- VRAM estimada para inferencia: no disponible en la model card; al tratarse de modelos de etiquetado de tokens de tamaño moderado, es habitual que funcionen en GPU consumer, aunque no se especifica el requisito exacto.
- GPU recomendadas: no disponible.
- Ejecución en CPU: viable para procesamiento por lotes, aunque la latencia no está documentada.
- Opciones de despliegue: la librería `stanza` (instalación vía pip) es la vía oficial; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanza-hbo | Hebreo antiguo (`hbo`) | Pipeline lingüístico completo (tokenización, POS, lemas, dependencias, NER) | Apache 2.0 | Hugging Face / Stanza |
| Otros paquetes Stanza por idioma | Distintos idiomas | Mismo pipeline | Apache 2.0 | Hugging Face / Stanza |
| Herramientas filológicas específicas de hebreo bíblico (p. ej. ETCBC/BHSA) | Hebreo antiguo | Anotación morfosintáctica y sintáctica | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en hebreo antiguo (`hbo`); no debe esperarse buen rendimiento en hebreo moderno ni en otros idiomas.
- No es un modelo generativo: no responde preguntas ni mantiene conversaciones.
- La model card no documenta sesgos, tasas de alucinación ni métricas de precisión; la calidad de la anotación automática debe validarse en el dominio concreto de uso.
- La longitud de contexto y el comportamiento con documentos muy largos no están especificados.
- Licencia Apache 2.0: permite uso comercial y modificación con atribución, pero conviene revisar las condiciones de los corpus de entrenamiento subyacentes, no detallados en la model card.
- El repositorio se actualiza automáticamente; fijar la versión (`v1.16.0`) es recomendable para reproducibilidad en producción.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-hbo
- Web oficial de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
