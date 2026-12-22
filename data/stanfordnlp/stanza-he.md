# stanfordnlp/stanza-he

## Resumen

Stanza para hebreo (`stanfordnlp/stanza-he`) es el paquete de modelos de procesamiento del lenguaje natural del proyecto Stanza del grupo Stanford NLP, especializado en el análisis lingüístico del hebreo. No es un modelo generativo, sino una colección de modelos de etiquetado de tokens y análisis sintáctico que cubre la cadena clásica de NLP: tokenización, segmentación de frases, lematización, etiquetado morfosintáctico (POS), análisis de dependencias y reconocimiento de entidades nombradas (NER).

El paquete se publica bajo la librería `stanza` (versión de modelo 1.16.0) y se distribuye con pesos entrenados específicamente para hebreo, un idioma con escritura sin vocales y morfología rica que plantea retos particulares de segmentación y análisis. Su relevancia actual radica en que ofrece una alternativa de código abierto (licencia Apache 2.0) y mantenida activamente para pipelines de análisis lingüístico en producción, sin depender de APIs propietarias.

El repositorio ocupa 21,0 GB, un tamaño que refleja que agrupa múltiples componentes (varios modelos y recursos) en un único paquete, no un único checkpoint. La información disponible no detalla la arquitectura interna ni el número de parámetros de cada componente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (paquete de modelos de etiquetado de tokens y análisis sintáctico de Stanza) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | formato nativo de Stanza (no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna de los componentes del paquete. Por la naturaleza del proyecto Stanza y la tarea declarada (`token-classification`), se trata de modelos de análisis lingüístico entrenados para tokenización, POS, dependencias y NER, pero no se detallan el tipo de red, el número de capas, los datos de entrenamiento ni si hubo ajuste con RLHF o DPO.

La model card indica únicamente que el paquete corresponde a la versión de modelo 1.16.0 (etiquetada `v1.16.0` en el repositorio) y que la tarjeta y el repositorio se generaron automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, con última actualización el 20 de diciembre de 2026. No se proporcionan innovaciones técnicas específicas ni detalles del dataset.

## Capacidades

- Tokenización y segmentación de frases en hebreo.
- Lematización y etiquetado morfosintáctico (POS) para hebreo.
- Análisis sintáctico de dependencias.
- Reconocimiento de entidades nombradas (NER) en hebreo.
- Integración con la librería Stanza para pipelines de análisis lingüístico.
- Procesamiento por lotes sobre texto sin procesar.
- No es un modelo generativo: no produce texto libre ni razonamiento conversacional.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: limitadas al hebreo en este paquete.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.

## Casos de uso

- Análisis lingüístico de corpus en hebreo: procesar grandes colecciones de texto para obtener tokenización, POS y dependencias, útil en investigación lingüística y humanidades digitales.
- Extracción de entidades nombradas en documentos hebreos: identificar personas, organizaciones y lugares en noticias o informes para alimentar bases de conocimiento.
- Preprocesamiento para búsqueda y recuperación: lematizar y analizar sintácticamente consultas y documentos en hebreo para mejorar la indexación y el emparejamiento.
- Normalización de texto para pipelines de NLP: segmentar y anotar texto hebreo antes de alimentar modelos posteriores de clasificación o resumen.
- Análisis de opiniones y minería de texto: obtener POS y dependencias para extraer sujetos, objetos y modificadores en reseñas o redes sociales en hebreo.
- Construcción de datasets anotados: generar anotaciones automáticas de POS, dependencias y NER que luego se revisan manualmente para entrenar otros modelos.
- Integración en aplicaciones de procesamiento documental: analizar contratos, formularios o correos en hebreo para extraer estructura y entidades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería Stanza (instalación vía Python); no se detallan opciones como vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.
- Nota: el repositorio ocupa 21,0 GB, lo que implica requisitos de almacenamiento considerables para descargar el paquete completo.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-he | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no aplica en el mismo sentido que en modelos generativos, pero los etiquetados y análisis pueden contener errores en texto ambiguo o ruidoso.
- Limitaciones de contexto o idioma: el paquete está entrenado exclusivamente para hebreo; no cubre otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; conviene revisar los términos completos.
- Caveats para producción: el tamaño del repositorio (21,0 GB) exige planificar almacenamiento y descarga; la información sobre latencia, precisión y requisitos de hardware no está disponible, por lo que debe validarse en el entorno de despliegue.
- No es un modelo generativo: no debe usarse para generación de texto ni conversación.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-he
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face: https://github.com/stanfordnlp/huggingface-models
