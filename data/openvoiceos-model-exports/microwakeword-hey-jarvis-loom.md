# OpenVoiceOS-Model-Exports/microwakeword-hey-jarvis-loom

## Resumen

`microwakeword-hey-jarvis-loom` es una exportación del modelo de detección de palabra de activación (wake word) `hey_jarvis` de microWakeWord, creado originalmente por Kevin Ahrendt y distribuido en el repositorio `esphome/micro-wake-word-models`. Esta versión, publicada por OpenVoiceOS-Model-Exports, convierte el modelo a un grafo GGUF compatible con el runtime `loom-py-rt`, empaquetando en un único fichero tanto el frontend de extracción de características (una versión en coma flotante del frontend de TensorFlow Micro) como el clasificador con los pesos dequantizados.

No se trata de un modelo de lenguaje, sino de un clasificador binario de audio de muy pequeño tamano (302.945 parámetros) que recibe una ventana fija de muestras a 16 kHz y devuelve dos puntuaciones: `not-wake` y `wake`. Su relevancia radica en que permite ejecutar la detección de la frase "Hey Jarvis" en entornos de voz locales (asistentes domésticos, dispositivos embebidos) sin depender de servicios en la nube, con un coste computacional mínimo.

La ficha describe un artefacto de inferencia especializado: no genera texto, no razona y no soporta tool calling. Cualquier evaluación debe hacerse en términos de precisión de detección y latencia, no de benchmarks de LLM.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Clasificador de audio (frontend de características + clasificador, exportado como grafo GGUF para loom) |
| Parámetros totales | 302.945 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; ventana fija de muestras a 16 kHz (longitud exacta no disponible) |
| Tipos de cuantización | pesos dequantizados en el grafo; el modelo original es int8 TFLite (no disponible el detalle de cuantizaciones ofrecidas en el repo) |
| Idiomas soportados | no disponible (la frase de activación es "Hey Jarvis", en inglés) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`hey_jarvis.gguf`); incluye `source_meta.json` y `parity.json` |

## Arquitectura y entrenamiento

El modelo es un detector de palabra de activación de tipo microWakeWord. El grafo GGUF integra dos componentes: un frontend de extracción de características de audio (versión en coma flotante del frontend de TensorFlow Micro) y un clasificador que opera sobre esas características y produce una distribución de dos clases (`not-wake`, `wake`). La salida se obtiene mediante `m.speech2class.infer` sobre una ventana fija de muestras a 16 kHz en coma flotante.

No se dispone de información sobre el dataset de entrenamiento, el número de horas de audio, la composición de negativos ni si hubo aumentación de datos o ajuste fino. El modelo original es un TFLite int8; esta exportación dequantiza los pesos del clasificador y mantiene el frontend en coma flotante. La model card indica que el clasificador coincide con el modelo int8 TFLite dentro del ruido de cuantización, y que el frontend arranca cada ventana con un estado de reducción de ruido en frío, por lo que ventanas individuales pueden diferir del modelo TFLite en streaming. El fichero `parity.json` recoge las diferencias medias y máximas de puntuación y el acuerdo de detección.

## Capacidades

- Detección de la frase de activación "Hey Jarvis" en audio a 16 kHz.
- Clasificación binaria por ventana: salida `[not-wake, wake]`.
- Ejecución local mediante el runtime `loom-py-rt`, sin dependencia de red.
- Modelo de muy bajo coste computacional (302.945 parámetros), apto para dispositivos con recursos limitados.
- No soporta generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- No dispone de capacidades multilingües documentadas.
- No dispone de modo thinking, visión ni audio generativo.

## Casos de uso

- Asistentes de voz domésticos: el modelo actúa como etapa de activación previa a un ASR o a un LLM, detectando "Hey Jarvis" en audio de micrófono a 16 kHz para despertar el pipeline solo cuando corresponde, reduciendo consumo y falsos positivos.
- Dispositivos embebidos y de bajo consumo: con menos de 310.000 parámetros y un grafo GGUF ligero, puede integrarse en placas tipo ESP32 o Raspberry Pi que ejecuten el runtime loom para activación por voz sin conexión.
- Automatización del hogar: activación por voz de rutinas locales (luces, termostatos) en un hub doméstico que procese el audio en el propio dispositivo.
- Kioscos y paneles interactivos: detección de la frase de activación para iniciar una sesión de interacción sin pulsar botones, manteniendo el audio en local por privacidad.
- Evaluación y sustitución de TFLite: gracias a `parity.json`, permite validar la migración de un pipeline basado en TFLite int8 a loom comparando diferencias de puntuación y acuerdo de detección.
- Investigación en wake words: sirve como referencia para medir el impacto de la dequantización y del estado en frío del frontend en la precisión de detección frente al modelo en streaming.
- Filtrado previo en grabaciones: procesar ventanas de audio de 16 kHz para marcar segmentos con la frase de activación antes de un análisis posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo aporta una comparación de paridad con el modelo int8 TFLite (diferencias medias y máximas de puntuación y acuerdo de detección en `parity.json`), sin cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada: inferior a 1 MB para los pesos (302.945 parámetros); el modelo cabe holgadamente en cualquier GPU, CPU o microcontrolador con memoria suficiente para el runtime.
- GPU recomendadas: no requiere GPU; puede ejecutarse en CPU. Cualquier GPU consumer (por ejemplo, RTX 4090) es sobredimensionada para este modelo.
- Cabe en GPU consumer: sí, en todas; también en dispositivos embebidos sin GPU.
- Opciones de despliegue: runtime `loom-py-rt` con el fichero `hey_jarvis.gguf`; no se documentan otras vías de despliegue (vLLM, llama.cpp, Ollama o TGI no aplican a este artefacto).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| microwakeword-hey-jarvis-loom | 302.945 | ventana fija a 16 kHz | GGUF (loom) | Apache-2.0 | Hugging Face |
| microWakeWord `hey_jarvis` original (esphome/micro-wake-word-models) | no disponible | ventana fija a 16 kHz | TFLite int8 | Apache-2.0 | Repositorio esphome |
| Otros wake words de microWakeWord | no disponible | ventana fija a 16 kHz | TFLite int8 | Apache-2.0 | Repositorio esphome |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Solo detecta la frase "Hey Jarvis"; no es un modelo de propósito general.
- El frontend arranca cada ventana con un estado de reducción de ruido en frío, por lo que ventanas individuales pueden diferir del modelo TFLite en streaming; no es equivalente a un detector continuo sin gestión de estado.
- Las diferencias frente al modelo int8 TFLite están acotadas al ruido de cuantización, pero no se detallan cifras concretas de precisión, falsos positivos o falsos negativos.
- No hay información sobre sesgos, condiciones acústicas de entrenamiento ni robustez ante ruido, acentos o habla no nativa.
- El idioma de la frase de activación es inglés; no se documentan otras lenguas.
- Licencia Apache-2.0: permite uso comercial, pero conviene conservar los avisos de atribución del modelo original de Kevin Ahrendt y de esphome/micro-wake-word-models.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo día (2026-12-13); no hay evidencia de uso en producción ni validación comunitaria.
- Depende del runtime `loom-py-rt`; la portabilidad a otros motores de inferencia no está documentada.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVoiceOS-Model-Exports/microwakeword-hey-jarvis-loom
- Repositorio de modelos originales: https://github.com/esphome/micro-wake-word-models
- Proyecto microWakeWord (Kevin Ahrendt): no disponible en la información proporcionada
- Runtime loom / `loom-py-rt`: no disponible en la información proporcionada
