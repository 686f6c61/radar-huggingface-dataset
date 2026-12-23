# stanfordnlp/stanza-myv

## Resumen

Stanza-myv es el paquete de modelos lingüísticos de Stanza para el erzya (código ISO 639-3 `myv`), una lengua urálica hablada en Mordovia (Rusia). Lo desarrolla el Stanford NLP Group dentro del proyecto Stanza, una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades. El repositorio se publica en Hugging Face con la librería `stanza` y la etiqueta `token-classification`, y corresponde a la versión 1.16.0 del pipeline.

El valor principal de este repositorio no es un modelo generativo, sino un conjunto de modelos supervisados de etiquetado de tokens y análisis morfosintáctico entrenados específicamente para erzya. Permite procesar texto en erzya y obtener segmentación de oraciones, tokenización, lematización, etiquetado POS, rasgos morfológicos y análisis de dependencias, tareas para las que los modelos multilingües genéricos rinden peor en lenguas de bajos recursos.

Es relevante para investigadores en lingüística computacional de lenguas urálicas y para proyectos de preservación digital de lenguas minoritarias, ya que ofrece un pipeline listo para usar con licencia Apache 2.0 y sin necesidad de entrenamiento propio. El tamaño del repositorio (2,9 GB) refleja que agrupa varios componentes del pipeline, no un único modelo de parámetros masivos.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline Stanza de modelos neuronales de etiquetado de tokens y análisis de dependencias; la model card no detalla la arquitectura interna) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible (procesa texto a nivel de oración; la ventana depende del componente) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Erzya (`myv`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos del pipeline Stanza (no se especifica safetensors ni GGUF; el repo ocupa 2,9 GB) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, el número de parámetros ni los datos de entrenamiento. Stanza es un pipeline modular: cada tarea (tokenización, lematización, POS, morfología, dependencias, NER) se resuelve con un componente neuronal independiente, y este repositorio agrupa los componentes correspondientes al erzya en la versión 1.16.0.

No se documentan en la información disponible el volumen de tokens de entrenamiento, la composición del corpus, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se describen innovaciones técnicas específicas para este idioma.

## Capacidades

- Análisis lingüístico de texto en erzya: segmentación en oraciones, tokenización, lematización y etiquetado de partes de la oración.
- Etiquetado de rasgos morfológicos y análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER), según la descripción general de Stanza.
- Procesamiento por lotes de corpus en erzya mediante la librería `stanza`.
- Integración con el ecosistema Stanza (Python) y con el resto de pipelines por idioma del proyecto.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Capacidades multilingües: limitadas al erzya en este repositorio.

## Casos de uso

- Análisis morfosintáctico de corpus en erzya: investigadores pueden procesar textos y obtener lemas, POS y árboles de dependencias para estudios lingüísticos o comparativos dentro de la familia urálica.
- Construcción de treebanks y recursos anotados: el pipeline genera anotaciones automáticas que después pueden revisarse manualmente para crear o ampliar corpus anotados de erzya.
- Preservación digital de lenguas minoritarias: digitalización y estructuración de textos en erzya con anotación lingüística automática para archivos y bibliotecas digitales.
- Búsqueda y recuperación de información en erzya: la lematización y el etiquetado POS permiten indexar documentos por lema y categoría gramatical, mejorando la búsqueda frente a coincidencia exacta de cadenas.
- Extracción de entidades en textos en erzya: detección de nombres propios, lugares y organizaciones en noticias o documentos históricos para bases de datos estructuradas.
- Preprocesamiento para otros modelos: servir como etapa previa de tokenización y normalización antes de alimentar modelos de traducción automática o clasificación entrenados para erzya.
- Docencia y aprendizaje de la lengua: generar análisis gramaticales de oraciones que ayuden a estudiantes a identificar casos, lemas y estructuras sintácticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 2,9 GB en disco; el espacio necesario para ejecutar el pipeline es del mismo orden.
- VRAM estimada para inferencia: no disponible en la información proporcionada; al tratarse de modelos de etiquetado de tokens de tamaño moderado, es previsible que quepa en GPU de consumo, aunque no hay cifras confirmadas.
- GPU recomendadas: no disponible.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: librería `stanza` de Python (instalación vía pip) y carga directa desde Hugging Face; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanza-myv (este modelo) | Erzya (`myv`) | Pipeline Stanza de etiquetado de tokens y análisis lingüístico | Apache 2.0 | Hugging Face, librería `stanza` |
| Otros pipelines Stanza por idioma | Distintos idiomas | Misma familia de herramientas | Apache 2.0 | Hugging Face, librería `stanza` |
| Modelos multilingües genéricos de NLP | Varios | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de resultados comparativos de rendimiento frente a alternativas para erzya.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni evaluación de sesgos para erzya.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí existe riesgo de errores de etiquetado en textos fuera del dominio de entrenamiento.
- Limitaciones de idioma: el pipeline está entrenado únicamente para erzya; no debe esperarse buen rendimiento en ruso, moksha ni otras lenguas urálicas.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y cumplimiento de las condiciones de la licencia.
- Para producción: al no haber benchmarks publicados en la información disponible, conviene validar la precisión del pipeline sobre el dominio concreto antes de desplegarlo.
- El repositorio se actualiza automáticamente (última actualización 2026-12-20); fijar la versión (v1.16.0) para reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-myv
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de preparación de modelos en Hugging Face: https://github.com/stanfordnlp/huggingface-models
