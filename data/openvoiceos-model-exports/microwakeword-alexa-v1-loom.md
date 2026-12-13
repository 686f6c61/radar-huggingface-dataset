# OpenVoiceOS-Model-Exports/microwakeword-alexa-v1-loom

## Resumen

`microwakeword-alexa-v1-loom` es una exportación del modelo de detección de palabra de activación (wake word) `alexa_v1` de microWakeWord, creado originalmente por Kevin Ahrendt y distribuido en el repositorio esphome/micro-wake-word-models. Esta versión concreta, publicada por OpenVoiceOS-Model-Exports, empaqueta el modelo como un grafo GGUF para el runtime `loom-py-rt`, de modo que pueda ejecutarse fuera del ecosistema TFLite Micro habitual.

No se trata de un modelo de lenguaje: es un clasificador binario de audio que recibe una ventana fija de muestras a 16 kHz y devuelve dos puntuaciones, `not-wake` y `wake`, a través de la operación `m.speech2class.infer`. El grafo incluye tanto el frontend de extracción de características (una versión en coma flotante del frontend de TF Micro) como el clasificador con los pesos desquantizados.

Su relevancia es de nicho: sirve para integrar detección de wake word en aplicaciones que ya usan loom como runtime, evitando depender de TensorFlow Lite Micro. El modelo es extremadamente pequeño (390.893 parámetros según los safetensors del repo) y está pensado para ejecución en dispositivos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de audio tipo microWakeWord (frontend de características + red neuronal pequeña), exportado como grafo GGUF para loom |
| Parametros totales | 390.893 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de muestras a 16 kHz (tamaño exacto no disponible) |
| Tipos de cuantizacion | pesos desquantizados en el grafo GGUF; el modelo original es int8 TFLite |
| Idiomas soportados | no disponible (detección de la palabra "Alexa", independiente del idioma del habla) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`alexa_v1.gguf`) |

## Arquitectura y entrenamiento

El modelo original es un detector de wake word de microWakeWord, una familia diseñada para ejecutarse en microcontroladores. La arquitectura combina un frontend de extracción de características (versión en coma flotante del frontend de TensorFlow Micro) con un clasificador ligero que produce una decisión binaria wake/no-wake sobre ventanas de audio de 16 kHz.

Esta exportación no aporta información sobre el dataset de entrenamiento, el número de tokens o muestras, ni sobre procesos de ajuste como RLHF. La model card solo indica que el clasificador coincide con el modelo int8 TFLite dentro del ruido de cuantización, y que el frontend arranca cada ventana con un estado de reducción de ruido en frío, por lo que ventanas individuales pueden diferir del modelo TFLite en streaming. El fichero `parity.json` recoge las diferencias medias y máximas de puntuación y la concordancia de detección.

## Capacidades

- Detección de la palabra de activación "Alexa" en audio a 16 kHz.
- Clasificación binaria: salida `[not-wake, wake]` mediante `m.speech2class.infer`.
- Procesamiento de ventanas fijas de muestras en coma flotante.
- Inclusión del frontend de características dentro del propio grafo GGUF.
- Ejecución en el runtime `loom-py-rt`.
- No soporta generación de texto, razonamiento, código, visión, tool calling ni agentes.
- No dispone de capacidades multilingües en el sentido de modelos de lenguaje; detecta una palabra concreta.

## Casos de uso

- Activación por voz en asistentes domésticos: el modelo detecta "Alexa" en flujo de audio de 16 kHz y dispara el pipeline de reconocimiento de voz posterior, con un coste computacional mínimo.
- Integración en dispositivos embebidos con loom: permite incorporar detección de wake word en firmware que ya usa `loom-py-rt`, sin añadir TFLite Micro como dependencia.
- Sustitución de TFLite en proyectos OpenVoiceOS: al mantener paridad con el modelo int8 original, sirve como alternativa en despliegues que han migrado a loom.
- Prototipado de pipelines de voz: útil para validar cadenas de activación en local antes de pasar a producción con el modelo TFLite en streaming.
- Evaluación comparativa de runtimes: el fichero `parity.json` facilita medir la degradación de precisión al ejecutar el mismo clasificador en loom frente a TFLite.
- Filtrado previo en grabaciones: procesar ventanas de audio pregrabado para localizar segmentos con la palabra "Alexa" antes de un análisis más costoso.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente indica que el clasificador coincide con el modelo int8 TFLite dentro del ruido de cuantización y remite a `parity.json` para las diferencias medias y máximas de puntuación y la concordancia de detección.

## Requisitos de hardware

- VRAM estimada: inferior a 10 MB para los pesos (390.893 parámetros); el grafo completo en GGUF ocupa una fracción muy pequeña de memoria.
- GPU recomendadas: no requiere GPU; está diseñado para CPU y microcontroladores.
- Cabe en cualquier GPU consumer y en hardware embebido; el tamaño del repo es de 0.0 GB.
- Opciones de despliegue: runtime `loom-py-rt` con el fichero `alexa_v1.gguf`; el modelo original se ejecuta con TFLite Micro.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Formato | Licencia | Runtime |
|---|---|---|---|---|---|
| microwakeword-alexa-v1-loom | 390.893 | Ventana de audio 16 kHz | GGUF | Apache-2.0 | loom-py-rt |
| microWakeWord `alexa_v1` (original) | no disponible | Ventana de audio 16 kHz | TFLite int8 | Apache-2.0 | TFLite Micro |
| Otros wake words de microWakeWord (p. ej. hey jarvis) | no disponible | Ventana de audio 16 kHz | TFLite | Apache-2.0 | TFLite Micro |

## Limitaciones y advertencias

- Solo detecta la palabra "Alexa"; no es un modelo de propósito general.
- El frontend arranca cada ventana con estado de reducción de ruido en frío, por lo que ventanas aisladas pueden diferir del modelo TFLite en streaming.
- No hay datos publicados sobre sesgos, tasas de falsos positivos o robustez ante ruido y acentos.
- Riesgo de activaciones falsas inherente a cualquier detector de wake word; conviene validar con `parity.json` antes de producción.
- La licencia Apache-2.0 permite uso comercial, pero debe conservarse la atribución al modelo original de Kevin Ahrendt y a esphome/micro-wake-word-models.
- Depende del runtime loom; fuera de él no es directamente utilizable.
- El repositorio no incluye información sobre idiomas ni sobre el tamaño exacto de la ventana de entrada.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/microwakeword-alexa-v1-loom
- Repositorio de modelos originales: https://github.com/esphome/micro-wake-word-models
- Proyecto microWakeWord: https://github.com/kahrendt/microWakeWord
