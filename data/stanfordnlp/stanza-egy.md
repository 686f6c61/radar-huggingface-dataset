# stanfordnlp/stanza-egy

## Resumen

Stanza-egy es el paquete de modelos lingüísticos de Stanza para el egipcio antiguo (código ISO `egy`), publicado por el grupo Stanford NLP. Stanza es una colección de herramientas para el análisis lingüístico de texto en crudo que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades, y este repositorio contiene los pesos correspondientes al pipeline de esa lengua concreta. No se trata de un modelo generativo ni de un LLM, sino de un conjunto de modelos de etiquetado (token-classification) entrenados para tareas de procesamiento del lenguaje natural sobre textos en egipcio antiguo.

La relevancia de este paquete es acotada pero específica: cubre una lengua histórica con pocos recursos digitales y permite a investigadores en egiptología y humanidades digitales aplicar un pipeline de NLP preentrenado sin tener que construir anotaciones desde cero. El repositorio se corresponde con la versión 1.16.0 de Stanza y fue generado automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, lo que implica que la model card es una plantilla estándar y no incluye detalles específicos del entrenamiento de esta lengua.

El tamaño del repositorio es de 0,3 GB, coherente con un conjunto de modelos neuronales ligeros (tokenizador, lematizador, etiquetador POS, parser de dependencias y NER) más que con un modelo de gran escala. La licencia es Apache 2.0, lo que permite uso comercial y modificación con atribución.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos neuronales de Stanza (tokenización, lematización, POS, dependencias y NER); arquitectura interna no detallada en la información disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | egipcio antiguo (`egy`) |
| Licencia | Apache 2.0 |
| Formato de pesos | pesos de Stanza (repositorio de 0,3 GB); safetensors/GGUF no disponibles |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de los componentes de este paquete. Stanza emplea habitualmente modelos neuronales basados en redes recurrentes y embeddings contextuales para sus pipelines de tokenización, etiquetado morfosintáctico, lematización, análisis de dependencias y reconocimiento de entidades. El paquete corresponde a la versión 1.16.0 del proyecto y fue generado automáticamente, por lo que la model card no incluye el número de tokens de entrenamiento, la composición del corpus ni si se aplicaron técnicas de ajuste fino supervisado o RLHF.

No se dispone de información sobre innovaciones técnicas específicas de esta lengua, como decodificación especulativa o atención lineal, ni sobre el corpus anotado utilizado para el egipcio antiguo. Cualquier dato de entrenamiento debe consultarse en la documentación general de Stanza o en las publicaciones del grupo Stanford NLP.

## Capacidades

- Análisis lingüístico de texto en egipcio antiguo: tokenización, segmentación de frases y palabras.
- Etiquetado morfosintáctico (POS tagging) sobre textos en `egy`.
- Lematización de formas léxicas.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER), si el pipeline de la lengua lo incluye.
- Integración con la librería Stanza para procesamiento por lotes y pipelines encadenados.
- No es un modelo generativo: no produce texto libre, no soporta tool calling ni razonamiento multi-paso.
- Capacidades multilingües limitadas a la lengua `egy`; no cubre otras lenguas.

## Casos de uso

- Investigación en egiptología: procesar corpus de textos jeroglíficos transliterados para obtener análisis morfológico y sintáctico automatizado, reduciendo el trabajo manual de anotación.
- Humanidades digitales: integrar el pipeline en proyectos de corpus históricos para enriquecer textos con capas de anotación lingüística reutilizables.
- Búsqueda y recuperación de información: usar la lematización y el etiquetado POS para indexar textos en egipcio antiguo y permitir búsquedas por forma léxica en lugar de por cadena exacta.
- Análisis de dependencias para estudios sintácticos: extraer árboles de dependencias de pasajes concretos para comparar construcciones gramaticales entre periodos o géneros textuales.
- Docencia y formación: emplear el pipeline como herramienta de apoyo en cursos de lengua egipcia antigua para verificar segmentaciones y etiquetas morfológicas.
- Preprocesamiento para modelos posteriores: generar anotaciones (POS, lemas) que alimenten clasificadores o sistemas de extracción de información específicos del dominio.
- Normalización de corpus: tokenizar y segmentar textos heterogéneos antes de incorporarlos a bases de datos lingüísticas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión; por el tamaño del repositorio (0,3 GB) es probable que el paquete completo quepa en GPUs de gama baja, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- ¿Cabe en GPU consumer? Muy probablemente sí, dado el tamaño del repositorio, aunque no se detalla en la información disponible.
- Opciones de despliegue: librería Stanza (Python); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Lengua | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-egy | egipcio antiguo (`egy`) | Pipeline Stanza (token-classification) | Apache 2.0 | Hugging Face |
| stanfordnlp/stanza-cop | copto (`cop`) | Pipeline Stanza | Apache 2.0 | Hugging Face |
| stanfordnlp/stanza-grc | griego antiguo (`grc`) | Pipeline Stanza | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos paquetes en la información proporcionada. Las alternativas citadas son pipelines de la misma familia para lenguas históricas, no modelos equivalentes de otros autores.

## Limitaciones y advertencias

- Model card generada automáticamente: no documenta el corpus de entrenamiento, el tamaño de los datos ni las métricas de evaluación.
- Sesgos conocidos: no documentados; al entrenarse sobre corpus históricos, puede reflejar las convenciones de transcripción y edición de las fuentes utilizadas.
- Riesgo de alucinación: bajo en el sentido generativo (no produce texto libre), pero puede generar etiquetas incorrectas en formas léxicas poco frecuentes o en textos con ortografía no estándar.
- Limitaciones de contexto e idioma: el pipeline está restringido al egipcio antiguo; no procesa otras lenguas ni variantes no cubiertas por el modelo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios; no se identifican restricciones adicionales.
- Caveat para producción: al ser un paquete de 0,3 GB generado automáticamente, conviene validar el rendimiento en el dominio concreto antes de integrarlo en flujos críticos.
- No apto para tareas generativas, razonamiento, código o matemáticas.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-egy
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
