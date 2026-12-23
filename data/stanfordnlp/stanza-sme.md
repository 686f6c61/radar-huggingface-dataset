# stanfordnlp/stanza-sme

## Resumen

Stanza-sme es el paquete de modelos de procesamiento lingüístico de Stanza (Stanford NLP) para el idioma sami septentrional (North Sami, código ISO 639-3 `sme`), una lengua urálica hablada en el norte de Escandinavia. Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, con modelos entrenados específicamente para cada idioma.

Este repositorio contiene la versión 1.16.0 del modelo para sami septentrional, empaquetado para su uso con la librería Stanza. La pipeline declarada en Hugging Face es `token-classification`, aunque el paquete Stanza completo para un idioma suele incluir tokenización, lematización, etiquetado POS, análisis de dependencias y NER. El repositorio ocupa 2,7 GB, lo que refleja el conjunto completo de pesos y recursos lingüísticos del paquete.

Su relevancia radica en que el sami septentrional es un idioma de bajos recursos con muy pocas herramientas NLP disponibles; Stanza ofrece una pipeline lingüística completa y mantenida activamente (última actualización en diciembre de 2026) bajo licencia Apache 2.0, lo que facilita su uso tanto en investigación como en aplicaciones comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de Stanza (tokenización, POS, lematización, dependencias y NER); arquitectura interna no detallada en la información disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (procesa a nivel de oración/frase) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Sami septentrional (`sme`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de Stanza (repositorio de 2,7 GB); formatos concretos no disponibles |

## Arquitectura y entrenamiento

Stanza es un conjunto de herramientas de análisis lingüístico desarrollado por el Stanford NLP Group. Para cada idioma, Stanza entrena modelos neuronales específicos que cubren las etapas de la pipeline: segmentación de oraciones y palabras, etiquetado de partes de la oración, lematización, análisis de dependencias sintácticas y reconocimiento de entidades nombradas. La información proporcionada no detalla la arquitectura interna concreta (tipo de red, capas, dimensiones) ni los datos de entrenamiento empleados para el modelo de sami septentrional.

El repositorio se genera automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y la versión corresponde a la tag `v1.16.0`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de ajuste como RLHF o DPO, que en cualquier caso no son habituales en modelos de análisis lingüístico de este tipo.

## Capacidades

- Tokenización y segmentación de oraciones en sami septentrional.
- Etiquetado de partes de la oración (POS tagging).
- Lematización.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER), según la pipeline declarada `token-classification`.
- Procesamiento de texto en sami septentrional (`sme`).
- Integración con la librería Stanza y su ecosistema de pipelines multi-idioma.
- No se dispone de información sobre soporte de tool calling, agentes, modo de razonamiento, visión o audio; estas capacidades no forman parte del propósito de un paquete de análisis lingüístico.

## Casos de uso

- Análisis lingüístico de corpus en sami septentrional: investigadores pueden procesar textos en `sme` para obtener POS, lemas y árboles de dependencias, algo especialmente valioso dado el escaso soporte NLP para lenguas urálicas de bajos recursos.
- Construcción de corpus anotados: el modelo permite generar anotaciones automáticas (POS, dependencias, NER) que luego se revisan manualmente para crear recursos lingüísticos para el sami septentrional.
- Búsqueda y recuperación de información en textos sami: la lematización y el etiquetado POS facilitan la indexación y búsqueda normalizada en documentos en esta lengua.
- Extracción de entidades en documentos administrativos o periodísticos: la etapa NER permite identificar nombres de personas, lugares y organizaciones en textos en sami septentrional.
- Enseñanza y aprendizaje de la lengua: las herramientas de análisis morfosintáctico pueden apoyar aplicaciones educativas que expliquen la estructura gramatical de oraciones en sami septentrional.
- Preservación digital de lenguas minoritarias: instituciones culturales pueden usar Stanza para procesar y estructurar archivos históricos y contemporáneos en sami septentrional.
- Integración en pipelines multilingües: al formar parte del ecosistema Stanza, el modelo puede combinarse con otros idiomas en aplicaciones que procesen contenido multilingüe donde aparezca el sami septentrional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 2,7 GB, por lo que se requiere espacio en disco suficiente para descargar los pesos completos.
- VRAM estimada para inferencia: no disponible; los modelos de Stanza suelen ejecutarse en CPU, aunque no se especifica en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: la librería Stanza (Python) es el método principal; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de paquete.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-sme | Sami septentrional (`sme`) | Pipeline lingüística completa (tokenización, POS, lemas, dependencias, NER) | Apache 2.0 | Hugging Face / Stanza |
| Otros paquetes Stanza por idioma | Distintos idiomas | Misma arquitectura y pipeline | Apache 2.0 | Hugging Face / Stanza |
| Modelos NER específicos para lenguas urálicas | Variable | Token classification | Variable | No disponible |

No se dispone en la información proporcionada de modelos comparables específicos para sami septentrional con los que establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente para sami septentrional (`sme`); no debe esperarse buen rendimiento en otros idiomas.
- Al tratarse de un idioma de bajos recursos, la cobertura y calidad de las anotaciones puede ser inferior a la de idiomas con más datos, aunque no se dispone de métricas concretas.
- Riesgo de errores en la tokenización, el etiquetado y el NER en textos con ortografía no estándar, dialectos o dominios alejados de los datos de entrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los recursos lingüísticos subyacentes si se redistribuyen los pesos.
- El repositorio se actualiza automáticamente; conviene fijar la versión (`v1.16.0`) para reproducibilidad en producción.
- No se dispone de información sobre sesgos específicos ni sobre el comportamiento del modelo en dominios concretos.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-sme
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
