# OpenVoiceOS-Model-Exports/microwakeword-hey-jarvis-v1-loom

## Resumen

El modelo `microwakeword-hey-jarvis-v1-loom` es un export del clasificador de palabra de activación (wake word) `hey_jarvis_v1` de microWakeWord, originalmente desarrollado por Kevin Ahrendt y distribuido a través del repositorio esphome/micro-wake-word-models. Se trata de un modelo de detección de la frase "Hey Jarvis" diseñado para ejecutarse en dispositivos de borde (edge), y este export concreto lo empaqueta como grafo GGUF para el runtime `loom-py-rt` del proyecto OpenVoiceOS.

El modelo resuelve un problema muy específico: la detección local, de baja latencia y bajo consumo, de una palabra de activación en audio de 16 kHz, sin depender de servicios en la nube. Con solo 390.893 parámetros, es un modelo minúsculo pensado para ejecutarse en microcontroladores y dispositivos embebidos, no para generación de texto ni tareas de lenguaje general.

Este export es relevante para quienes integran asistentes de voz open source en hardware con recursos limitados y quieren usar el formato GGUF con el runtime de OpenVoiceOS en lugar de TFLite. La licencia Apache-2.0 del modelo original facilita su uso comercial. El repositorio es de diciembre de 2026, tiene 0 descargas y 0 likes, y su tamaño es prácticamente nulo (0.0 GB), lo que confirma que se trata de un artefacto de pesos de muy pequeño tamaño.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Clasificador de audio (frontend de características tipo TF micro frontend + clasificador) empaquetado como grafo GGUF para loom |
| Parametros totales | 390.893 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de muestras de audio a 16 kHz |
| Tipos de cuantizacion | Pesos dequantizados en el grafo; el modelo original es int8 TFLite (referencia de paridad) |
| Idiomas soportados | no disponible (detección de la frase "Hey Jarvis" en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`hey_jarvis_v1.gguf`) |

## Arquitectura y entrenamiento

El modelo original `hey_jarvis_v1` es un clasificador de wake word de microWakeWord, una familia de modelos diseñados para detección de palabras de activación en dispositivos con recursos muy limitados. La arquitectura combina un frontend de extracción de características de audio (una versión en coma flotante del frontend de TensorFlow Micro) con un clasificador que produce dos clases: `not-wake` y `wake`. El export para loom incluye tanto el frontend como el clasificador con pesos dequantizados, de modo que el grafo es autocontenido.

La entrada es una ventana fija de muestras de audio a 16 kHz en coma flotante, y la salida se obtiene mediante `m.speech2class.infer`. Según la model card, el clasificador coincide con el modelo int8 TFLite dentro del ruido de cuantización, aunque el frontend arranca cada ventana con un estado de reducción de ruido en frío, por lo que ventanas individuales pueden diferir del modelo TFLite en streaming. No se dispone de información sobre el dataset de entrenamiento, el número de tokens (no aplica) ni si hubo ajuste fino con RLHF/DPO; estos datos no están disponibles en la información proporcionada.

## Capacidades

- Detección de la palabra de activación "Hey Jarvis" en audio de 16 kHz.
- Clasificación binaria: `not-wake` frente a `wake`.
- Procesamiento de ventanas fijas de audio en coma flotante.
- Integración con el runtime `loom-py-rt` mediante el grafo GGUF.
- Ejecución local en dispositivos de borde, sin dependencia de red.
- No soporta tool calling, function calling, agentes, generación de texto, visión ni audio más allá de la clasificación de wake word.
- Capacidades multilingües: no disponible; la frase objetivo está en inglés.

## Casos de uso

- Asistentes de voz embebidos: integración en dispositivos con OpenVoiceOS para activar el asistente al detectar "Hey Jarvis", usando el grafo GGUF con `loom-py-rt` y evitando la dependencia de TFLite.
- Domótica y ESPHome: despliegue en microcontroladores o placas con recursos limitados para activación por voz local, aprovechando el reducido tamaño del modelo (390.893 parámetros).
- Kioscos y paneles interactivos: detección de la palabra de activación en primer plano para despertar interfaces de voz en entornos con conectividad intermitente.
- Privacidad por diseño: procesamiento de audio completamente local en aplicaciones donde no se quiere enviar audio a la nube, ya que el modelo clasifica la ventana de audio sin servicios externos.
- Prototipado de pipelines de wake word: uso del export GGUF para validar la paridad con el modelo int8 TFLite original mediante `parity.json` antes de migrar a producción.
- Wearables y dispositivos portátiles: activación por voz de bajo consumo en hardware con memoria y cómputo restringidos, donde un modelo de menos de 400.000 parámetros es viable.
- Investigación en detección de wake word: comparación de la variante loom frente a la implementación TFLite en streaming para estudiar diferencias por el estado en frío del frontend.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica únicamente que el clasificador coincide con el modelo int8 TFLite dentro del ruido de cuantización, y que `parity.json` recoge las diferencias medias y máximas de puntuación y el acuerdo de detección, pero no se proporcionan cifras concretas en la información facilitada.

## Requisitos de hardware

- VRAM estimada para inferencia: mínima; con 390.893 parámetros, el modelo ocupa del orden de megabytes, apto para memoria de dispositivos embebidos.
- GPU recomendadas: no requiere GPU; está pensado para CPU y microcontroladores.
- Cabe en GPU de consumo: sí, en cualquier GPU, aunque su uso típico es en CPU o hardware embebido.
- Opciones de despliegue: runtime `loom-py-rt` de OpenVoiceOS con el grafo GGUF; el modelo original se ejecuta con TFLite en microWakeWord/ESPHome.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Formato |
|---|---|---|---|---|---|
| microwakeword-hey-jarvis-v1-loom | 390.893 | ventana fija de audio 16 kHz | Detección de wake word "Hey Jarvis" | apache-2.0 | GGUF (loom) |
| hey_jarvis_v1 (microWakeWord original) | no disponible | ventana fija de audio 16 kHz | Detección de wake word "Hey Jarvis" | apache-2.0 | TFLite int8 |
| Otros modelos microWakeWord de esphome/micro-wake-word-models | no disponible | ventana fija de audio 16 kHz | Detección de otras wake words | apache-2.0 | TFLite |

La comparativa se limita a variantes del mismo modelo original, ya que no se dispone de datos de benchmarks ni de especificaciones detalladas de alternativas en la información proporcionada.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en la detección de la frase "Hey Jarvis"; no es un modelo de lenguaje ni sirve para generación de texto.
- El frontend arranca cada ventana con un estado de reducción de ruido en frío, por lo que ventanas individuales pueden diferir del modelo TFLite en streaming; la paridad es estadística, no exacta.
- Sensible al ruido de cuantización respecto al modelo int8 TFLite de referencia.
- No hay información sobre sesgos, idiomas soportados ni robustez ante acentos o ruido ambiental.
- La licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo original de microWakeWord y de las dependencias del runtime loom.
- Repositorio con 0 descargas y 0 likes; no hay evidencia de uso en producción ni de mantenimiento continuado.
- No se han publicado benchmarks ni métricas de latencia o tasa de falsos positivos en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/microwakeword-hey-jarvis-v1-loom
- Repositorio de modelos originales microWakeWord: https://github.com/esphome/micro-wake-word-models
- Proyecto microWakeWord (Kevin Ahrendt): no disponible en la información proporcionada
- Runtime loom / OpenVoiceOS: no disponible en la información proporcionada
