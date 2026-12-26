# stanfordnlp/corenlp-spanish

## Resumen

`stanfordnlp/corenlp-spanish` es el paquete de modelos de anotación lingüística del framework CoreNLP de Stanford NLP Project para el idioma español. No es un modelo generativo, sino un conjunto de modelos estadísticos y basados en redes neuronales que producen anotaciones lingüísticas sobre texto: segmentación de palabras y frases, etiquetado morfosintáctico (POS), reconocimiento de entidades nombradas, normalización de valores numéricos y temporales, análisis de dependencias y constituyentes, correferencia, análisis de sentimiento, atribución de citas y extracción de relaciones.

El repositorio (0,7 GB) está publicado en Hugging Face por `stanfordnlp` bajo licencia GPL-2.0 y se distribuye como complemento del paquete Java de CoreNLP, que expone una API programática para ejecutar los anotadores sobre texto en español. Su relevancia radica en que ofrece un pipeline de NLP completo, reproducible y ejecutable localmente, mantenido desde 2022 y aún actualizado, útil como referencia clásica frente a modelos neuronales generativos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (conjunto de anotadores estadísticos y neuronales del framework CoreNLP; no se detalla la arquitectura interna por componente) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Español (`es`) |
| Licencia | GPL-2.0 |
| Formato de pesos | No disponible (repositorio de modelos de CoreNLP; tamaño total 0,7 GB) |

## Arquitectura y entrenamiento

La ficha pública no documenta detalles de arquitectura ni del procedimiento de entrenamiento. CoreNLP es un framework escrito en Java que integra anotadores independientes para cada tarea lingüística; en versiones modernas combina modelos estadísticos con redes neuronales profundas (por ejemplo, para POS, NER y análisis de dependencias), aunque los componentes concretos desplegados para español no se detallan en la model card.

No se especifican datos de entrenamiento (número de tokens, composición del corpus, uso de RLHF/DPO ni técnicas de optimización). El repositorio se genera automáticamente mediante el script `hugging_corenlp.py` del proyecto `stanfordnlp/huggingface-models`, cuya última actualización figura en la fecha de 2026-12-26.

## Capacidades

- Segmentación de palabras y de frases (token y sentence boundaries).
- Etiquetado de partes de la oración (POS tagging).
- Reconocimiento de entidades nombradas (NER).
- Normalización de valores numéricos y temporales.
- Análisis de dependencias (dependency parsing) y de constituyentes (constituency parsing).
- Resolución de correferencia.
- Análisis de sentimiento.
- Atribución de citas (quote attributions) y extracción de relaciones.
- Procesamiento exclusivamente en español.
- Ejecución local en Java mediante la API de CoreNLP.

## Casos de uso

- Extracción de entidades en prensa digital: aplicar el anotador NER y la normalización de valores numéricos y temporales para construir índices de personas, organizaciones, fechas y cifras en corpus en español.
- Análisis sintáctico para estudios lingüísticos: obtener árboles de dependencias y constituyentes de oraciones para minería de patrones sintácticos en corpus académicos.
- Resolución de correferencia en resúmenes documentales: enlazar menciones de una misma entidad a lo largo de un documento antes de generar resúmenes o fichas de entidad.
- Análisis de opinión en encuestas y reseñas: usar el anotador de sentimiento sobre frases segmentadas para clasificar polaridad en textos en español.
- Atribución de citas en informes y entrevistas: identificar qué entidad emite cada declaración en documentos periodísticos y de RR. HH.
- Construcción de pipelines de NLP reproducibles en Java: integrar CoreNLP en aplicaciones backend on-premise donde se exija ejecución local y una API estable, sin dependencia de servicios en la nube.
- Extracción de relaciones en contratos y documentos administrativos: combinar POS, NER y relaciones para poblar bases de conocimiento estructuradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No se informa de VRAM específica; el repositorio ocupa 0,7 GB en disco.
- Ejecutable en CPU: CoreNLP es un framework basado en Java y los anotadores pueden ejecutarse sin GPU.
- No requiere GPU dedicada; no se detallan aceleradores compatibles.
- Opciones de despliegue: integración en Java a través del framework CoreNLP (JAR y API); el repositorio Hugging Face distribuye los modelos para cargarlos con CoreNLP.
- Latencia y throughput no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|
| `stanfordnlp/corenlp-spanish` | Suite de anotadores (POS, NER, parseo, correferencia, sentimiento) | Español | GPL-2.0 | Hugging Face / GitHub stanfordnlp |
| No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de alternativas comparables con datos verificables.

## Limitaciones y advertencias

- Licencia GPL-2.0: impone obligaciones de copyleft para uso comercial y redistribución; conviene revisar las implicaciones legales antes de integrarlo en productos propietarios.
- Modelo orientado a español únicamente; no está previsto su uso multilingüe.
- No es un modelo generativo: no se debe esperar generación de texto, diálogo ni razonamiento, solo anotaciones lingüísticas.
- Riesgo de errores de anotación en textos con ruido, dominios muy específicos o variantes dialectales; no hay métricas publicadas en la ficha para valorarlo.
- No se documentan detalles de entrenamiento, sesgos ni limitación de longitud de contexto; el comportamiento en textos muy largos depende de la configuración de cada anotador en CoreNLP.
- La ficha se genera automáticamente; su contenido puede carecer del detalle técnico necesario para una evaluación exhaustiva.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/corenlp-spanish
- Web de CoreNLP: https://stanfordnlp.github.io/CoreNLP
- Repositorio GitHub: https://github.com/stanfordnlp/CoreNLP
