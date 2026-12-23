# stanfordnlp/stanza-lzh

## Resumen

Stanza-lzh es el paquete de modelos de análisis lingüístico de Stanza para chino clásico (código de idioma `lzh`), desarrollado por el Stanford NLP Group. No es un modelo generativo, sino un conjunto de modelos de etiquetado de tokens y análisis sintáctico que cubren el pipeline completo de procesamiento del lenguaje: segmentación, etiquetado morfosintáctico, lematización, análisis de dependencias y reconocimiento de entidades nombradas.

El repositorio corresponde a la versión 1.16.0 de Stanza y se publica bajo licencia Apache 2.0. Su relevancia radica en que el chino clásico es un idioma con recursos escasos y una morfología y sintaxis muy particulares (ausencia de separadores de palabra, partículas funcionales, estructuras de tópico-comentario), por lo que disponer de un pipeline entrenado específicamente para `lzh` permite procesar corpus históricos y literarios sin adaptaciones manuales.

El tamaño del repositorio es de 3,3 GB, lo que refleja que agrupa varios modelos (tokenizador, tagger, lematizador, parser y NER) más sus recursos auxiliares, no un único modelo de parámetros masivos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (pipeline de modelos neuronales de Stanza: tokenización, POS, lematización, dependencias y NER) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Chino clásico (`lzh`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Pesos de Stanza (repositorio de 3,3 GB; no se indica safetensors ni GGUF) |

## Arquitectura y entrenamiento

Stanza es una colección de herramientas de análisis lingüístico que encadena varios modelos neuronales sobre texto crudo: segmentación de frases y palabras, etiquetado de partes de la oración, lematización, análisis de dependencias sintácticas y reconocimiento de entidades nombradas. La model card no detalla la arquitectura interna de cada componente (tipo de red, capas, dimensiones) ni los datos de entrenamiento empleados para el modelo `lzh`.

La información disponible indica únicamente que se trata de la versión 1.16.0 del paquete, etiquetada como `v1.16.0` en el repositorio, y que la tarjeta y el repositorio se generaron automáticamente mediante el script `hugging_stanza.py` del repositorio `stanfordnlp/huggingface-models`. No se documentan detalles sobre número de tokens de entrenamiento, composición del corpus, ni técnicas de ajuste como RLHF o DPO.

## Capacidades

- Segmentación de texto en frases y palabras para chino clásico, idioma sin separadores explícitos entre palabras.
- Etiquetado morfosintáctico (POS tagging) de tokens.
- Lematización.
- Análisis de dependencias sintácticas.
- Reconocimiento de entidades nombradas (NER).
- Procesamiento de texto crudo de extremo a extremo mediante la librería Stanza.
- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- No dispone de modo de razonamiento ni capacidades multimodales (visión, audio).

## Casos de uso

- Procesamiento de corpus de chino clásico para investigación filológica: el pipeline permite segmentar y anotar textos históricos (por ejemplo, clásicos confucianos o textos budistas) sin necesidad de preprocesado manual, gracias a que el modelo está entrenado específicamente para `lzh`.
- Construcción de corpus anotados para entrenamiento de modelos posteriores: el etiquetado POS, lematización y dependencias generado por Stanza puede servir como anotación automática de referencia en proyectos de PLN histórico.
- Análisis sintáctico de textos literarios para estudios cuantitativos: la salida de dependencias permite extraer estadísticas de estructuras oracionales, frecuencia de partículas funcionales y patrones de tópico-comentario.
- Reconocimiento de entidades nombradas en textos históricos: identificación de nombres propios de personajes, lugares y dinastías en corpus clásicos para indexación y búsqueda.
- Integración en herramientas de búsqueda y recuperación sobre archivos digitales de chino clásico: la lematización y el etiquetado POS mejoran la coincidencia de consultas frente a búsqueda literal.
- Pipeline de preprocesado en proyectos de humanidades digitales: uso de la librería Stanza para normalizar y anotar colecciones de textos antes de aplicar análisis estadísticos o de aprendizaje automático.
- Análisis de dependencias para traducción asistida o estudios comparativos entre chino clásico y chino moderno: la salida estructurada facilita la alineación sintáctica entre variedades.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 3,3 GB en disco, pero no se desglosa el tamaño de cada componente ni su huella en memoria.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; al tratarse de modelos de análisis lingüístico de tamaño moderado, es habitual que funcionen en CPU, pero no se confirma en la información disponible.
- Opciones de despliegue: la librería Stanza (instalación vía pip) es el mecanismo de uso documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de pipeline.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Idioma | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| stanfordnlp/stanza-lzh | Chino clásico (`lzh`) | Pipeline lingüístico completo (tokenización, POS, lematización, dependencias, NER) | Apache 2.0 | Hugging Face, librería Stanza |
| Otros paquetes de Stanza por idioma | Distintos idiomas | Mismo pipeline | Apache 2.0 | Hugging Face, librería Stanza |
| Modelos de PLN histórico para chino clásico | `lzh` | Anotación lingüística | No disponible | No disponible en la información proporcionada |

No se dispone de datos comparativos de rendimiento frente a alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo está restringido al chino clásico (`lzh`); no debe esperarse un rendimiento adecuado en chino moderno ni en otros idiomas.
- Al ser un pipeline de etiquetado y no un modelo generativo, no puede emplearse para generación de texto, razonamiento ni tareas conversacionales.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible; en tareas de anotación lingüística el riesgo principal es el error de etiquetado, no la alucinación.
- No se especifican limitaciones de longitud de contexto ni de tamaño de entrada.
- La licencia Apache 2.0 permite uso comercial con atribución y sin restricciones copyleft, pero conviene revisar las condiciones de los recursos auxiliares incluidos en el repositorio.
- La tarjeta se genera automáticamente, por lo que carece de documentación detallada sobre entrenamiento, evaluación y caveats específicos del modelo `lzh`.
- El repositorio tiene un tamaño de 3,3 GB, lo que puede ser relevante en entornos con espacio limitado.

## Enlaces

- Hugging Face: https://huggingface.co/stanfordnlp/stanza-lzh
- Sitio web de Stanza: https://stanfordnlp.github.io/stanza
- Repositorio GitHub de Stanza: https://github.com/stanfordnlp/stanza
- Repositorio de modelos de Hugging Face de Stanza: https://github.com/stanfordnlp/huggingface-models
