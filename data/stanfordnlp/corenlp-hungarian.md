# stanfordnlp/corenlp-hungarian

## Resumen

Este repositorio contiene los modelos lingüísticos de CoreNLP para húngaro (`hu`), el conjunto de herramientas de procesamiento del lenguaje natural en Java desarrollado por el Stanford NLP Group. No se trata de un modelo generativo sino de un paquete de anotadores estadísticos y basados en reglas que producen anotaciones lingüísticas estructuradas sobre texto en húngaro: segmentación de tokens y frases, etiquetado morfosintáctico (POS), reconocimiento de entidades nombradas, normalización de valores numéricos y temporales, análisis de dependencias y constituyentes, correferencia, análisis de sentimiento, atribución de citas y extracción de relaciones.

El repositorio se publica como artefacto de modelos para la integración de CoreNLP con Hugging Face, generado automáticamente mediante el script `hugging_corenlp.py` del proyecto `stanfordnlp/huggingface-models`. Ocupa 0,3 GB y se distribuye bajo licencia GPL-2.0, lo que condiciona su uso en productos propietarios.

Su relevancia actual es de nicho pero estable: CoreNLP sigue siendo una referencia para pipelines de PLN en Java con anotaciones lingüísticas completas y deterministas, y este paquete permite procesar húngaro, un idioma de morfología aglutinante y orden de palabras flexible que suele quedar fuera de los pipelines multilingües más comunes. No hay información pública en la model card sobre arquitectura interna, número de parámetros ni cifras de rendimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conjunto de modelos estadísticos y reglas de CoreNLP; no se especifica en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no aplica: no se publican pesos en formatos de cuantización para LLM) |
| Idiomas soportados | Húngaro (`hu`) |
| Licencia | GPL-2.0 |
| Formato de pesos | no disponible (artefacto de CoreNLP empaquetado para Hugging Face; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna de los anotadores para húngaro. CoreNLP, según la documentación del proyecto, combina modelos estadísticos (secuencias y clasificadores entrenados sobre corpus anotados) con reglas y gazetteers para las distintas tareas de anotación. El repositorio se limita a indicar que se trata del modelo de CoreNLP para húngaro y que el artefacto se generó automáticamente con `hugging_corenlp.py` del repositorio `stanfordnlp/huggingface-models`, con última actualización el 26 de diciembre de 2026.

No se dispone de datos sobre volumen de tokens de entrenamiento, composición de los corpus, uso de optimización por preferencias (RLHF/DPO) ni innovaciones técnicas específicas para esta variante. Tampoco hay información sobre qué anotadores concretos están efectivamente entrenados para húngaro frente a los que dependen de los modelos multilingües por defecto de CoreNLP.

## Capacidades

- Segmentación de tokens y de fronteras de frase.
- Etiquetado de partes de la oración (POS) para húngaro.
- Reconocimiento de entidades nombradas (NER).
- Normalización de valores numéricos y temporales (por ejemplo, fechas y cantidades).
- Análisis sintáctico de dependencias y de constituyentes.
- Resolución de correferencia.
- Análisis de sentimiento a nivel de frase.
- Atribución de citas (quote attribution) y extracción de relaciones, según las capacidades generales declaradas por CoreNLP.
- Procesamiento por lotes en Java mediante la API de CoreNLP.
- No dispone de generación de texto, tool calling, modo de razonamiento ni capacidades multimodales: no es un LLM.

## Casos de uso

- Extracción de entidades en corpus húngaros: para construir índices de personas, organizaciones y lugares en archivos documentales en húngaro usando el anotador NER dentro de un pipeline Java.
- Análisis sintáctico para investigación lingüística: obtener árboles de dependencias y constituyentes sobre corpus húngaros para estudios de sintaxis o para construir recursos anotados.
- Normalización de expresiones temporales y numéricas: convertir menciones como fechas en texto en valores estructurados en aplicaciones de agenda o búsqueda documental.
- Preprocesamiento para pipelines de PLN: usar la tokenización y el POS como primera etapa de sistemas propios de clasificación o búsqueda sobre texto en húngaro.
- Resolución de correferencia en documentos largos: agrupar menciones de una misma entidad en informes o noticias en húngaro.
- Análisis de sentimiento a nivel de frase en reseñas o comentarios en húngaro, como señal auxiliar en un sistema de monitorización.
- Anotación de atribución de citas en prensa: detectar qué entidad se atribuye una declaración dentro de un artículo, combinando NER y análisis de dependencias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El paquete ocupa 0,3 GB en disco; no se publican requisitos de VRAM porque no es un modelo generativo desplegable con cuantización.
- Ejecución en CPU: CoreNLP está diseñado para ejecutarse en la JVM y no requiere GPU.
- Memoria RAM estimada: no disponible de forma oficial; dependerá de los anotadores activados y del tamaño del lote procesado.
- Opciones de despliegue: API de Java de CoreNLP y servidor HTTP incluido en CoreNLP; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo / herramienta | Tipo | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|
| CoreNLP húngaro (`stanfordnlp/corenlp-hungarian`) | Suite de PLN en Java con anotadores estadísticos y reglas | Húngaro | GPL-2.0 | Hugging Face y repositorio CoreNLP |
| CoreNLP multilingüe (otros idiomas publicados por `stanfordnlp`) | Suite de PLN en Java | Diversos idiomas por paquete | GPL-2.0 | Hugging Face |
| Herramientas de PLN específicas para húngaro fuera de CoreNLP | No disponible en la información proporcionada | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de parámetros, contexto ni rendimiento frente a alternativas concretas.

## Limitaciones y advertencias

- Licencia GPL-2.0: impone obligaciones de código abierto compatibles con GPL, lo que puede impedir su integración en productos propietarios cerrados; conviene revisar el cumplimiento antes de usar en producción.
- Es un paquete de anotadores, no un modelo generativo: no puede usarse para generación de texto, chat ni razonamiento abierto.
- No se documenta qué anotadores específicos están entrenados para húngaro; algunas tareas pueden recurrir a modelos por defecto y ofrecer calidad inferior.
- Riesgo de alucinación no aplica en el sentido de un LLM, pero sí hay riesgo de errores de anotación (etiquetas POS, entidades o relaciones incorrectas) propios de modelos estadísticos.
- El repositorio registra 0 descargas y 1 like, señal de adopción muy baja; no hay evidencia comunitaria de validación en producción.
- La model card es mínima y generada automáticamente; no aporta métricas de calidad, cobertura de anotadores ni versiones de corpus.
- Sin información sobre sesgos ni sobre el dominio de entrenamiento del húngaro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/corenlp-hungarian
- Web de CoreNLP: https://stanfordnlp.github.io/CoreNLP
- Repositorio GitHub de CoreNLP: https://github.com/stanfordnlp/CoreNLP
- Repositorio de modelos para Hugging Face: https://github.com/stanfordnlp/huggingface-models
