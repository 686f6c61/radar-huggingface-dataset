# SciTools/gpt-oss

## Resumen

SciTools/gpt-oss es una redistribución en formato GGUF del modelo openai/gpt-oss-20b, publicado por OpenAI bajo licencia Apache 2.0. El repositorio lo mantiene SciTools, empresa desarrolladora del IDE de análisis de código Understand, y su finalidad es servir el modelo dentro de su herramienta local de IA a través de su servidor propio, ullama, construido sobre llama.cpp. No se trata de un modelo nuevo ni de un ajuste fino: el archivo GGUF se copia sin modificaciones desde el repositorio unsloth/gpt-oss-20b-GGUF.

El modelo subyacente es un transformer de 20.914.757.184 parámetros (unos 20,9 mil millones), con arquitectura de mezcla de expertos (MoE) según la familia gpt-oss de OpenAI. Su relevancia práctica radica en que permite ejecutar un modelo de razonamiento de tamaño medio en hardware local mediante cuantización Q4_K_M, dentro de un flujo de trabajo de análisis de código y asistencia al desarrollo.

La ficha técnica completa del modelo original (arquitectura detallada, datos de entrenamiento, benchmarks y capacidades) no está incluida en la información disponible de este repositorio, que se limita a la distribución de pesos cuantizados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), según la familia gpt-oss de OpenAI; detalle completo no disponible en la información proporcionada |
| Parametros totales | 20.914.757.184 (≈20,9 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (único archivo publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0, sujeta a la gpt-oss usage policy de OpenAI |
| Formato de pesos | GGUF (gpt-oss-20b-Q4_K_M.gguf); el modelo base usa safetensors |

## Arquitectura y entrenamiento

El modelo subyacente, openai/gpt-oss-20b, emplea una arquitectura de mezcla de expertos (MoE) dentro de la familia gpt-oss de OpenAI, según se desprende de la información del repositorio y del tamaño de parámetros declarado. Los detalles concretos de la arquitectura (número de expertos, dimensión de las capas, mecanismo de atención) no están disponibles en la información proporcionada.

Tampoco se dispone de datos sobre el corpus de entrenamiento, el número de tokens procesados, la composición del dataset ni las técnicas de alineación empleadas (RLHF, DPO u otras). La model card de este repositorio es una página de distribución: documenta únicamente el archivo GGUF, su procedencia (unsloth/gpt-oss-20b-GGUF) y su uso previsto dentro de Understand. Cualquier innovación técnica del modelo original debe consultarse en la model card oficial de openai/gpt-oss-20b.

## Capacidades

- Generación de texto conversacional: el repositorio incluye el tag `conversational`, lo que indica soporte para diálogo multi-turno.
- Razonamiento con esfuerzo configurable: la model card menciona niveles de esfuerzo de razonamiento (bajo, medio, alto); SciTools recomienda configurar el nivel bajo para tareas de generación de resúmenes de código, ya que con el nivel medio el modelo agota el presupuesto de tokens razonando.
- Asistencia a la programación: uso previsto en el IDE Understand para generar resúmenes y descripciones de código.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere interoperabilidad con APIs de inferencia estándar.
- Capacidades adicionales del modelo original (tool calling, agentes, visión, audio, multilingüismo): no disponibles en la información proporcionada.

## Casos de uso

- Análisis y documentación de código en IDE: integrado en Understand mediante ullama, el modelo genera resúmenes y descripciones de funciones y módulos; conviene fijar el esfuerzo de razonamiento en bajo para evitar que consuma todo el presupuesto de tokens pensando.
- Asistencia local sin conexión: al ejecutarse sobre llama.cpp con pesos GGUF, permite desplegar un asistente de código en máquinas sin acceso a APIs en la nube, útil en entornos con requisitos de confidencialidad.
- Revisión de código en pipelines internos: sirve como motor de generación de comentarios y explicaciones sobre diffs o fragmentos de código dentro de herramientas de desarrollo.
- Prototipado de asistentes conversacionales: el tag conversacional y su tamaño medio lo hacen adecuado para construir demos de chat sobre endpoints compatibles.
- Evaluación de modelos gpt-oss en local: este repositorio facilita probar la variante de 20B en formato Q4_K_M antes de adoptar el modelo en producción, con un único archivo de 11,6 GB de repositorio.
- Base para despliegues con llama.cpp u Ollama: el archivo GGUF puede servirse con cualquier runtime compatible, aunque la model card advierte de configurar el esfuerzo de razonamiento bajo en esos casos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el archivo Q4_K_M y el tamaño del repositorio (11,6 GB) dan una referencia del orden de magnitud del peso en disco, pero no se confirma el consumo en memoria durante la inferencia.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada; al ser un MoE de ~20,9 mil millones de parámetros cuantizado a Q4_K_M, es plausible en GPUs de consumo de gama alta, pero no hay datos en la fuente.
- Opciones de despliegue: llama.cpp (a través de ullama, el servidor incluido en Understand) y, según la model card, otros runtimes compatibles con GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| SciTools/gpt-oss (este) | 20,9 mil millones | no disponible | Apache 2.0 | GGUF Q4_K_M en Hugging Face | Redistribución de openai/gpt-oss-20b |
| openai/gpt-oss-20b | 20,9 mil millones | no disponible | Apache 2.0 | Pesos originales en Hugging Face | Modelo base; incluye usage policy |
| unsloth/gpt-oss-20b-GGUF | 20,9 mil millones | no disponible | Apache 2.0 | Varias cuantizaciones GGUF | Origen del archivo redistribuido |
| openai/gpt-oss-120b | no disponible | no disponible | Apache 2.0 | Pesos originales; también en SciTools/OnBoard | Variante mayor de la familia |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- Este repositorio no es un modelo original: redistribuye archivos sin modificar y no está avalado por OpenAI, según declara la propia model card.
- El uso está sujeto a la gpt-oss usage policy de OpenAI además de la licencia Apache 2.0; conviene revisarla antes de un despliegue comercial.
- Con esfuerzo de razonamiento medio (el valor por defecto), el modelo tiende a consumir todo el presupuesto de tokens razonando en tareas de generación de resúmenes de código; se recomienda el nivel bajo.
- Solo se publica una cuantización (Q4_K_M), lo que limita el ajuste fino entre calidad y requisitos de memoria.
- No hay información sobre sesgos, tasas de alucinación, cobertura de idiomas ni limitaciones de contexto en la fuente disponible.
- No se han publicado benchmarks en este repositorio; cualquier evaluación de calidad debe remitirse a la documentación del modelo original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SciTools/gpt-oss
- Modelo base: https://huggingface.co/openai/gpt-oss-20b
- Política de uso de gpt-oss: https://huggingface.co/openai/gpt-oss-20b/blob/main/USAGE_POLICY
- Origen del archivo GGUF: https://huggingface.co/unsloth/gpt-oss-20b-GGUF
- Variante de 120B en SciTools: https://huggingface.co/SciTools/OnBoard
- Guía de selección de modelos de Understand: https://docs.scitools.com/help/ai/choose-a-local-llm.html
