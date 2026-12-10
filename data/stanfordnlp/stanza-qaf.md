# stanfordnlp/stanza-qaf

## Resumen

Stanza-qaf es el paquete de modelos lingüísticos de Stanza (Stanford NLP) para el árabe magrebí con influencia francesa, identificado con el código de idioma `qaf`. Stanza es una colección de herramientas de análisis lingüístico que cubre desde la tokenización hasta el análisis sintáctico y el reconocimiento de entidades nombradas, y este repositorio contiene los pesos concretos para ese idioma dentro de la versión 1.16.0 del proyecto.

El modelo se publica como un pipeline de `token-classification` dentro de la librería Stanza y está pensado para su uso a través de la propia librería, no como un modelo de lenguaje generativo autónomo. No se trata de un LLM: es un conjunto de modelos supervisados (etiquetado y análisis) entrenados específicamente para el procesamiento del árabe magrebí.

Su relevancia es acotada pero concreta: cubre un dialecto y una variedad lingüística poco representada en las herramientas estándar de PLN, con licencia Apache 2.0 y un tamaño de repositorio de 1,5 GB que incluye todos los componentes del pipeline para ese idioma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de modelos Stanza (tokenización, etiquetado y análisis; arquitectura neuronal no detallada en la información disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | qaf (árabe magrebí con influencia francesa) |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (pesos de Stanza; el repo ocupa 1,5 GB) |

## Arquitectura y entrenamiento

No se detalla en la información proporcionada la arquitectura interna concreta (tipo de red, capas, dimensión de embeddings) ni los datos de entrenamiento empleados para este paquete de idioma. Stanza, como proyecto, agrupa modelos neuronales para tokenización, lematización, etiquetado morfosintáctico, análisis de dependencias y reconocimiento de entidades, y este repositorio corresponde a la versión 1.16.0 etiquetada como `v1.16.0`.

La model card indica que el repositorio y la ficha se generaron automáticamente mediante `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, por lo que no se incluye información sobre composición del dataset, número de tokens de entrenamiento ni procesos de ajuste fino (RLHF/DPO). Tampoco se documentan innovaciones técnicas específicas para esta variante.

## Capacidades

- Análisis lingüístico del árabe magrebí (`qaf`) dentro del ecosistema Stanza.
- Tokenización y segmentación de texto en ese idioma.
- Etiquetado morfosintáctico y análisis de dependencias (según los componentes estándar de Stanza para el idioma).
- Reconocimiento de entidades nombradas, si el paquete incluye el componente correspondiente (no confirmado en la información disponible).
- Integración con la librería Stanza mediante su API de pipelines.
- No es un modelo generativo: no produce texto libre ni mantiene conversaciones.
- No se documenta soporte de tool calling, agentes ni modos de razonamiento extendido.

## Casos de uso

- Preprocesamiento lingüístico de corpus en árabe magrebí: tokenizar y etiquetar textos antes de alimentar otros sistemas de PLN o de recuperación de información.
- Análisis sintáctico para investigación lingüística: obtener dependencias y etiquetas gramaticales sobre textos dialectales poco cubiertos por herramientas estándar.
- Extracción de entidades en documentos: si se dispone del componente NER, identificar nombres propios y entidades en textos magrebíes.
- Construcción de pipelines multilingües con Stanza: incorporar `qaf` junto a otros idiomas soportados por la librería para procesar corpus mixtos.
- Normalización y segmentación de datos para entrenamiento: preparar texto dialectal para modelos posteriores o para anotación manual asistida.
- Análisis de contenido en redes sociales o foros: procesar texto informal en árabe magrebí con influencia francesa para tareas de clasificación o monitorización.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 1,5 GB, por lo que requiere espacio en disco suficiente para descargar todos los componentes del pipeline.
- VRAM estimada: no disponible; al no ser un LLM de gran tamaño, la inferencia de los modelos Stanza suele caber en GPU de consumo, pero no se confirma en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: probable para los componentes individuales de Stanza, sin datos concretos.
- Opciones de despliegue: librería Stanza (Python); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Idioma | Tipo | Licencia | Contexto | Disponibilidad |
|---|---|---|---|---|---|
| stanfordnlp/stanza-qaf | qaf (árabe magrebí) | Pipeline Stanza | Apache 2.0 | no disponible | Hugging Face |
| Otros paquetes Stanza por idioma | Varios | Pipeline Stanza | Apache 2.0 | no disponible | Hugging Face |
| Modelos NER/PLN específicos para árabe | Árabe estándar / dialectos | Variable | Variable | no disponible | Variable |

No se dispone de datos de rendimiento comparativo en la información proporcionada para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Cobertura restringida a un único idioma (`qaf`); no es un modelo multilingüe general.
- No es un modelo generativo: no sirve para tareas de generación de texto, resumen o diálogo.
- No se documentan datos sobre sesgos, calidad por dominio ni tasas de error; la evaluación debe hacerse por cuenta del usuario.
- Riesgo de degradación en textos fuera del dominio de entrenamiento (variantes dialectales, ortografía informal, mezcla de código árabe-francés).
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los datos de entrenamiento subyacentes, no detalladas.
- El repositorio y la ficha se generan automáticamente; la documentación es mínima y puede no reflejar cambios recientes.
- No se especifican requisitos de versión de Stanza más allá de la versión 1.16.0 del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stanfordnlp/stanza-qaf
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
