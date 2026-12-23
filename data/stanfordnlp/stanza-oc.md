# stanfordnlp/stanza-oc

## Resumen

Stanza-oc es el paquete de modelos de procesamiento del lenguaje natural de la suite Stanza (Stanford NLP) para el idioma occitano (código ISO `oc`). No es un modelo generativo, sino un conjunto de modelos especializados de tokenización, etiquetado morfosintáctico, análisis de dependencias y reconocimiento de entidades nombradas, empaquetados bajo la librería `stanza` y publicados en Hugging Face con la etiqueta `token-classification`.

El modelo resuelve el análisis lingüístico automático de texto occitano, una lengua romance minoritaria con recursos digitales escasos. Su relevancia radica en que ofrece un pipeline completo de anotación lingüística listo para usar en una lengua de bajos recursos, con licencia Apache 2.0 y un repositorio de 1,0 GB que contiene los pesos de los distintos componentes del pipeline.

La versión publicada corresponde a Stanza 1.16.0 (etiquetada `v1.16.0` en el repositorio). La información disponible no detalla la arquitectura interna de cada componente ni el número de parámetros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline de modelos de análisis lingüístico de Stanza; la model card no detalla la arquitectura de cada componente) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Occitano (`oc`) |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible (repositorio de la librería `stanza`, tamaño 1,0 GB) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna de los componentes del pipeline (tokenizador, etiquetador de partes de la oración, lematizador, analizador de dependencias y reconocedor de entidades). Stanza es una colección de herramientas de análisis lingüístico que cubre desde texto bruto hasta análisis sintáctico y reconocimiento de entidades, pero la información disponible no especifica si los modelos subyacentes son redes neuronales recurrentes, transformers o una combinación.

Tampoco se documentan en la información disponible el volumen de datos de entrenamiento, la composición del corpus occitano utilizado, ni si se aplicaron técnicas de ajuste como RLHF o DPO. El repositorio se genera automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`, y la última actualización registrada es del 20 de diciembre de 2026.

## Capacidades

- Tokenización de texto en occitano.
- Etiquetado de partes de la oración (POS tagging) y análisis morfológico.
- Lematización.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER), según el alcance general de Stanza.
- Procesamiento de una única lengua: occitano.
- No es un modelo generativo: no produce texto, código ni razonamiento.
- No dispone de soporte documentado de tool calling, agentes ni modos de razonamiento extendido.

## Casos de uso

- Anotación lingüística de corpus occitanos: el pipeline permite procesar textos en occitano para obtener tokens, lemas, categorías gramaticales y árboles de dependencias, útil en proyectos de lingüística computacional sobre lenguas minoritarias.
- Construcción de corpus etiquetados para entrenamiento: los resultados del análisis pueden servir como datos de anotación automática para entrenar o evaluar otros modelos en occitano.
- Extracción de entidades nombradas en documentos occitanos: el componente NER permite identificar personas, lugares y organizaciones en textos históricos o administrativos.
- Normalización y búsqueda léxica: la lematización facilita la construcción de índices de búsqueda que agrupen formas flexivas bajo un mismo lema.
- Análisis sintáctico para estudios filológicos: los árboles de dependencias permiten estudiar estructuras gramaticales del occitano en corpus digitalizados.
- Integración en pipelines de humanidades digitales: la librería Stanza permite encadenar el análisis con otras herramientas de procesamiento de texto dentro de un flujo reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El repositorio ocupa 1,0 GB, por lo que el almacenamiento necesario para los pesos es de al menos ese tamaño.
- La VRAM necesaria para inferencia no está especificada en la información disponible.
- No se indican GPU recomendadas ni si el modelo cabe en GPU de consumo.
- El despliegue se realiza a través de la librería `stanza` (instalación vía pip y descarga de modelos desde Hugging Face); no se documentan opciones como vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de pipeline.
- No se dispone de datos de latencia ni de throughput.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables para el análisis lingüístico del occitano.

## Limitaciones y advertencias

- Cobertura limitada a un único idioma (occitano); no debe esperarse buen rendimiento en otras lenguas.
- Al tratarse de un modelo de análisis lingüístico, no genera texto ni responde preguntas; no debe usarse como modelo conversacional.
- La precisión en occitano depende de la disponibilidad y calidad de los datos de entrenamiento de Stanza para esta lengua, no detallados en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los componentes y dependencias de Stanza.
- El repositorio se actualiza automáticamente; fijar la versión (`v1.16.0`) para garantizar reproducibilidad en producción.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-oc
- Web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
