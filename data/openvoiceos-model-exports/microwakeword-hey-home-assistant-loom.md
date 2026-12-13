# OpenVoiceOS-Model-Exports/microwakeword-hey-home-assistant-loom

## Resumen

El modelo `microwakeword-hey-home-assistant-loom` es una exportación del detector de palabra de activación (wake word) `hey_home_assistant` de microWakeWord, desarrollado originalmente por Michael Hansen y publicado en el repositorio `esphome/micro-wake-word-models`. Esta versión concreta la mantiene el usuario `OpenVoiceOS-Model-Exports` y consiste en un grafo GGUF empaquetado para el runtime `loom-py-rt`, de modo que integra en un único fichero tanto el frontend de extracción de características como el clasificador con pesos ya dequantizados.

Se trata de un modelo de clasificación de audio de tamaño muy reducido (343.791 parámetros según los safetensors del repositorio), pensado para ejecutarse en dispositivos de borde y microcontroladores con recursos limitados. Su tarea es binaria: dado un ventana fija de muestras de audio a 16 kHz, devuelve una puntuación de dos clases (`not-wake` frente a `wake`) mediante la operación `m.speech2class.infer`.

La relevancia actual radica en su formato: al ser un GGUF autónomo con el frontend incluido, elimina la dependencia del intérprete de TFLite Micro y facilita el despliegue en asistentes de voz domésticos como Home Assistant. La precisión declarada por el autor es equivalente al modelo TFLite int8 original dentro del ruido de cuantización, aunque con diferencias esperables en ventanas aisladas por el arranque en frío del reductor de ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de clasificación de audio (detector de wake word); grafo GGUF con frontend de características y clasificador |
| Parametros totales | 343.791 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana fija de muestras a 16 kHz; longitud concreta no especificada) |
| Tipos de cuantizacion | Pesos dequantizados en el grafo; el modelo de referencia es int8 TFLite. Otras cuantizaciones: no disponible |
| Idiomas soportados | no disponible (modelo de detección de una frase concreta, no multilingüe) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`hey_home_assistant.gguf`); incluye `source_meta.json` y `parity.json` |

## Arquitectura y entrenamiento

El modelo es un detector de wake word de tipo microWakeWord. El grafo GGUF contiene dos componentes: un frontend de extracción de características, descrito por el autor como una versión en coma flotante del frontend de TensorFlow Micro, y un clasificador con los pesos dequantizados que produce una salida de dos clases (`not-wake`, `wake`). La entrada es una ventana fija de muestras de audio a 16 kHz en formato float.

No se dispone de información sobre el número de tokens de audio, la composición del dataset de entrenamiento, ni sobre si hubo etapas de ajuste fino o técnicas de regularización específicas. El autor indica que el clasificador reproduce el modelo TFLite int8 original dentro del ruido de cuantización, y que el frontend arranca cada ventana con un estado de reducción de ruido en frío, lo que puede provocar diferencias en ventanas aisladas respecto al modelo de streaming. El fichero `parity.json` documenta la media y el máximo de las diferencias de puntuación y el acuerdo de detección.

## Capacidades

- Detección de la frase de activación "Hey Home Assistant" sobre ventanas de audio a 16 kHz.
- Clasificación binaria: salida `not-wake` o `wake` mediante `m.speech2class.infer`.
- Frontend de características integrado en el mismo grafo GGUF, sin dependencia de TFLite Micro.
- Ejecución en dispositivos de borde gracias a su tamaño reducido (343.791 parámetros).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, visión, audio general ni generación de texto.
- Capacidades multilingües: no disponibles; el modelo está entrenado para una frase concreta en un idioma no especificado.

## Casos de uso

- Activación por voz en Home Assistant: el modelo detecta la frase "Hey Home Assistant" en el flujo de audio del micrófono y despierta el asistente para procesar la orden siguiente, con un coste computacional mínimo en el dispositivo.
- Dispositivos de borde con ESP32 y microcontroladores: al ser un GGUF de 343.791 parámetros, puede ejecutarse en hardware con memoria muy limitada, sustituyendo al intérprete de TFLite Micro por el runtime loom.
- Asistentes de voz domésticos autoalojados: se integra en pipelines de OpenVoiceOS o Home Assistant para la etapa de detección de palabra clave antes del reconocimiento de voz completo.
- Reducción de consumo en sistemas siempre encendidos: al mantener el detector local y ligero, el sistema evita enviar audio continuo a la nube y solo activa el ASR tras una detección positiva.
- Prototipado de wake words personalizadas: el formato GGUF y la inclusión del frontend facilitan la experimentación con distintos runtimes loom sin reimplementar el preprocesado.
- Evaluación de paridad entre implementaciones: el fichero `parity.json` permite comparar las puntuaciones del grafo GGUF con las del modelo TFLite int8 original en tareas de validación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor únicamente reporta que el clasificador coincide con el modelo TFLite int8 dentro del ruido de cuantización, y remite a `parity.json` para los valores concretos de diferencia media y máxima de puntuación y del acuerdo de detección, sin cifras en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño (343.791 parámetros) es del orden de unos pocos megabytes en memoria, apto para dispositivos embebidos.
- GPU recomendadas: no aplica; el modelo está orientado a CPU y microcontroladores.
- Cabe en GPU de consumo: sí, aunque su destino habitual es hardware de borde, no GPU.
- Opciones de despliegue: runtime `loom-py-rt` con el fichero `hey_home_assistant.gguf`; el modelo original de referencia se ejecuta con TFLite Micro.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microwakeword-hey-home-assistant-loom | 343.791 | ventana fija de audio a 16 kHz (longitud no especificada) | paridad con TFLite int8 dentro del ruido de cuantización | Apache-2.0 | Hugging Face (OpenVoiceOS-Model-Exports) |
| microWakeWord `hey_home_assistant` original (esphome/micro-wake-word-models) | no disponible | ventana fija de audio a 16 kHz | referencia int8 TFLite | Apache-2.0 | repositorio esphome/micro-wake-word-models |
| Otros detectores de wake word de microWakeWord | no disponible | no disponible | no disponible | Apache-2.0 (según repositorio de origen) | repositorio esphome/micro-wake-word-models |

## Limitaciones y advertencias

- Modelo de una única frase de activación ("Hey Home Assistant"); no detecta otras palabras clave ni admite configuración por prompt.
- El frontend arranca cada ventana con un estado de reducción de ruido en frío, por lo que ventanas aisladas pueden diferir del modelo TFLite en streaming; la paridad solo se garantiza en media.
- No es un modelo de lenguaje: no genera texto, no razona y no soporta tool calling ni agentes.
- Idiomas soportados no documentados; el rendimiento fuera del dominio de entrenamiento (ruido, acentos, micrófonos distintos) no está cuantificado en la información disponible.
- Riesgo de falsos positivos y falsos negativos inherente a los detectores de wake word; no se han publicado tasas de error en la información disponible.
- Licencia Apache-2.0, que permite uso comercial, pero conviene verificar las condiciones del modelo de origen en `esphome/micro-wake-word-models`.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; es una exportación reciente (creada el 2026-12-13) sin validación comunitaria documentada.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/microwakeword-hey-home-assistant-loom
- Repositorio de origen de los modelos microWakeWord: https://github.com/esphome/micro-wake-word-models
- Proyecto microWakeWord: https://github.com/kahrendt/microWakeWord
- Home Assistant: https://www.home-assistant.io/
- OpenVoiceOS: https://github.com/OpenVoiceOS
