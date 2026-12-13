# OpenVoiceOS-Model-Exports/microwakeword-okay-nabu-loom

## Resumen

`microwakeword-okay-nabu-loom` es un modelo de detección de palabra de activación (wake word) para la frase "Okay Nabu", exportado al formato GGUF para su uso con el runtime `loom-py-rt` (librería `loom`). No es un modelo de lenguaje: es un clasificador binario de audio que recibe una ventana fija de muestras a 16 kHz en coma flotante y devuelve una puntuación `[not-wake, wake]` mediante la operación `m.speech2class.infer`. El modelo original es `okay_nabu`, creado por Kevin Ahrendt dentro del proyecto esphome/micro-wake-word-models, y esta exportación la mantiene el repositorio OpenVoiceOS-Model-Exports.

El interés de esta ficha es acotado: se trata de una conversión de formato que empaqueta en un único grafo GGUF tanto el front-end de extracción de características (una versión en coma flotante del front-end de TensorFlow Micro) como el clasificador con pesos desquantizados. El objetivo es permitir la inferencia del detector de wake word fuera del ecosistema TFLite, dentro de la cadena de herramientas de OpenVoiceOS.

El modelo es muy pequeño (318.437 parámetros según los metadatos del repositorio) y está pensado para ejecutarse en dispositivos de recursos limitados, típicamente asistentes de voz domésticos. La licencia es Apache-2.0, heredada del modelo fuente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal para clasificación de audio (microWakeWord); grafo GGUF con front-end de características + clasificador |
| Parametros totales | 318.437 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (ventana fija de muestras de audio a 16 kHz) |
| Tipos de cuantizacion | pesos desquantizados en el grafo; el modelo fuente es int8 TFLite |
| Idiomas soportados | no disponible (detección de una frase concreta en inglés: "Okay Nabu") |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`okay_nabu.gguf`) |

## Arquitectura y entrenamiento

El modelo es un detector de palabra de activación de tipo microWakeWord. La arquitectura combina un front-end de extracción de características de audio (una versión en coma flotante del front-end de TensorFlow Micro) y un clasificador que opera sobre esas características. En esta exportación ambos componentes se integran en un único grafo GGUF ejecutable por `loom-py-rt`, con los pesos del clasificador desquantizados respecto al modelo int8 original.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste (RLHF, DPO u otras), ya que la model card no los detalla. El modelo fuente procede de esphome/micro-wake-word-models y fue desarrollado por Kevin Ahrendt. La innovación relevante de esta exportación es la portabilidad: permite ejecutar el detector completo (front-end más clasificador) en un runtime distinto de TFLite, con un fichero `source_meta.json` que conserva el manifiesto original y un `parity.json` que documenta las diferencias de puntuación frente al modelo TFLite.

## Capacidades

- Detección de la palabra de activación "Okay Nabu" en audio a 16 kHz.
- Clasificación binaria: salida `[not-wake, wake]` mediante `m.speech2class.infer`.
- Procesamiento de ventanas fijas de muestras en coma flotante.
- Inclusión del front-end de características en el propio grafo, sin dependencia de TFLite.
- No soporta generación de texto, razonamiento, código, matemáticas ni visión.
- No dispone de tool calling, function calling ni capacidades de agente.
- No es multilingüe: está entrenado para una frase concreta en inglés.
- No dispone de modo de razonamiento ni de otras capacidades especiales.

## Casos de uso

- Activación por voz en asistentes domésticos: el modelo detecta la frase "Okay Nabu" en flujos de audio continuo a 16 kHz, lo que permite despertar un asistente sin enviar audio a la nube y con un coste computacional mínimo.
- Integración en dispositivos embebidos: al tener 318.437 parámetros y ejecutarse mediante un grafo GGUF ligero, puede desplegarse en hardware con recursos restringidos, como placas de bajo consumo con micrófono.
- Sustitución de TFLite en pipelines de OpenVoiceOS: el grafo incluye el front-end y el clasificador, de modo que un sistema basado en `loom-py-rt` puede ejecutar la detección sin depender del runtime de TensorFlow.
- Puerta de activación previa a un modelo mayor: se usa como primer filtro para decidir cuándo un modelo de reconocimiento de voz o un LLM debe procesar el audio, reduciendo el consumo y la latencia del sistema completo.
- Validación de paridad en migraciones: el fichero `parity.json` permite comparar las puntuaciones del grafo GGUF con las del modelo int8 TFLite y verificar que la migración de runtime no degrada la detección.
- Prototipado de wake words personalizadas: sirve como referencia de estructura (front-end más clasificador en GGUF) para quien quiera exportar otros detectores de microWakeWord al mismo runtime.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que el clasificador coincide con el modelo int8 TFLite dentro del ruido de cuantización, y que el front-end arranca cada ventana con un estado de reducción de ruido en frío, por lo que ventanas aisladas pueden diferir del modelo TFLite en streaming. El fichero `parity.json` recoge la diferencia media y máxima de puntuaciones y el acuerdo de detección, pero sus valores no se incluyen en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: mínima; con 318.437 parámetros el modelo ocupa del orden de unos pocos MB en memoria, apto para ejecución en CPU.
- GPU recomendadas: no requiere GPU; está diseñado para ejecutarse en CPU y en dispositivos embebidos.
- Cabe en cualquier GPU consumer e incluso en microcontroladores con memoria suficiente, dado el reducido tamaño del grafo.
- Opciones de despliegue: runtime `loom-py-rt` (librería `loom`), que carga el fichero `okay_nabu.gguf`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microwakeword-okay-nabu-loom | 318.437 | ventana fija de audio a 16 kHz | GGUF (loom) | Apache-2.0 | Hugging Face (OpenVoiceOS-Model-Exports) |
| okay_nabu (microWakeWord original) | no disponible | ventana fija de audio a 16 kHz | TFLite int8 | Apache-2.0 | esphome/micro-wake-word-models |
| Otros detectores microWakeWord | no disponible | ventana fija de audio a 16 kHz | TFLite | Apache-2.0 | esphome/micro-wake-word-models |

La diferencia principal frente al modelo original es el formato y el runtime: esta exportación integra front-end y clasificador en un grafo GGUF para `loom-py-rt`, mientras que el original es un modelo TFLite int8 orientado a streaming. No se dispone de datos de rendimiento comparativo más allá de la paridad declarada con el modelo int8.

## Limitaciones y advertencias

- Modelo de propósito muy específico: solo detecta la frase "Okay Nabu"; no sirve para otras tareas de audio o lenguaje.
- No es multilingüe ni configurable para otras frases sin reentrenamiento.
- El front-end arranca cada ventana con estado de reducción de ruido en frío, por lo que las puntuaciones de ventanas aisladas pueden diferir del modelo TFLite en streaming; en producción conviene revisar `parity.json`.
- Riesgo de falsos positivos y falsos negativos inherente a cualquier detector de wake word; no se documentan tasas de error en la información disponible.
- Sesgos conocidos: no disponibles.
- Licencia Apache-2.0, que permite uso comercial con atribución y conservación del aviso de licencia; conviene verificar las condiciones del modelo fuente en esphome/micro-wake-word-models.
- Dependencia del runtime `loom-py-rt`; no es directamente utilizable en frameworks convencionales como PyTorch, ONNX o llama.cpp.
- Repositorio sin descargas ni likes en el momento de la consulta, lo que sugiere poca validación por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/microwakeword-okay-nabu-loom
- Modelo fuente microWakeWord: esphome/micro-wake-word-models (repositorio de GitHub, sin URL completa en la información disponible)
- Runtime loom: no disponible en la información proporcionada
