# Soothsayer-CK/voice-isolator-v1

## Resumen

Voice Isolator v1 es una cuantización en formato GGUF de 16 bits del modelo `inworld/voice-isolator`, publicado por el usuario Soothsayer-CK como copia de conveniencia para su proyecto Soothsayer Saga. Se trata de un modelo de audio-a-audio orientado a la separación de voz y eliminación de ruido de fondo en grabaciones, con una variante adicional pensada para audio en tiempo real. El modelo original es obra de Inworld AI y esta réplica no está respaldada por el autor original.

El repositorio contiene dos ficheros GGUF: uno para procesamiento de grabaciones (`voice-isolator-v1-F16.gguf`, 0,15 GB) y otro para audio en directo (`voice-isolator-v1-realtime-F16.gguf`, 0,13 GB), ambos en precisión de 16 bits. Los metadatos del Hub indican un total de 72.930.864 parámetros y un tamaño de repositorio de 0,3 GB. La licencia es Apache-2.0, heredada del modelo base.

Su relevancia es práctica: permite ejecutar un modelo de limpieza de voz de Inworld en entornos que consumen GGUF (por ejemplo, runtimes de inferencia locales), sin depender de los formatos originales del modelo base. No es un modelo de lenguaje, sino un modelo de procesamiento de audio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de audio-a-audio; no se detalla en la información proporcionada) |
| Parametros totales | 72.930.864 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16 (16 bits) en GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (dos ficheros: estándar y realtime) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo en la información proporcionada. Se trata de un modelo de audio-a-audio (`pipeline_tag: audio-to-audio`) cuyo objetivo es aislar la voz y eliminar el fondo de una señal de audio. El modelo base es `inworld/voice-isolator`, desarrollado por Inworld AI; esta versión es una conversión a GGUF en precisión de 16 bits realizada por Soothsayer-CK.

No se detallan en la información disponible los datos de entrenamiento (número de tokens, composición del dataset, técnicas de ajuste como RLHF o DPO) ni innovaciones técnicas concretas del modelo original. Tampoco se especifica qué mecanismo permite la variante "realtime" más allá de su nombre y su menor tamaño de fichero (0,13 GB frente a 0,15 GB).

## Capacidades

- Separación de voz y eliminación de ruido de fondo en audio grabado (fichero `voice-isolator-v1-F16.gguf`).
- Procesamiento de audio en tiempo real mediante la variante `voice-isolator-v1-realtime-F16.gguf`.
- Entrada y salida en formato audio (audio-a-audio).
- No es un modelo de texto: no se documentan capacidades de generación de texto, razonamiento, código, matemáticas ni visión.
- No se documenta soporte de tool calling, function calling ni comportamiento de agentes.
- Capacidades multilingües: no disponibles (los idiomas no están especificados).

## Casos de uso

- Limpieza de grabaciones de podcast: el modelo procesa el audio de entrada y elimina ruido de fondo y sonidos ambientales, dejando la voz más limpia para su publicación.
- Preprocesado para reconocimiento automático de voz (ASR): aplicar el aislador antes de pasar el audio a un sistema de transcripción reduce errores provocados por ruido de fondo.
- Videollamadas y streaming en directo: la variante realtime permite filtrar ruido ambiental en la señal de micrófono durante una llamada o emisión en vivo.
- Producción de contenido para vídeo: limpiar tomas de voz grabadas en entornos no controlados (calle, oficina, casa) antes de la edición final.
- Integración en pipelines de audio locales: al estar en GGUF, puede cargarse en runtimes que soporten este formato sin depender de los formatos originales del modelo base.
- Prototipado de aplicaciones de voz: usar el fichero de 0,15 GB para experimentar con separación de voz en un equipo de desarrollo antes de escalar a un despliegue mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF F16 ocupa 0,15 GB (variante estándar) y 0,13 GB (variante realtime); con 72,9 millones de parámetros en 16 bits, el modelo es muy pequeño y cabe holgadamente en cualquier GPU moderna, incluso en memoria compartida de CPU.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer (por ejemplo, RTX 3060 o superior) es más que suficiente. No se requieren A100 ni H100.
- Cabe en GPU consumer: sí, con amplio margen.
- Opciones de despliegue: al estar en GGUF, es compatible con runtimes que soporten este formato (por ejemplo, llama.cpp y derivados); no se documentan opciones específicas como vLLM, TGI u Ollama en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Notas |
|---|---|---|---|---|
| Soothsayer-CK/voice-isolator-v1 | 72,9 M | GGUF F16 | Apache-2.0 | Copia GGUF de inworld/voice-isolator, con variante realtime |
| inworld/voice-isolator | no disponible | no disponible | Apache-2.0 (según la copia) | Modelo base original de Inworld AI |
| Otras alternativas de separación de voz | no disponible | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con otros modelos de separación de voz (parámetros, contexto, rendimiento) más allá del propio modelo base.

## Limitaciones y advertencias

- Es una copia no oficial: el autor del repositorio indica explícitamente que el modelo es de Inworld y que Inworld no respalda esta réplica.
- No se documentan sesgos conocidos ni evaluación de calidad de la separación de voz.
- Riesgo de artefactos o degradación de la voz en condiciones de ruido extremo: no hay datos publicados que lo confirmen o descarten.
- Idiomas soportados no especificados; no se puede garantizar el comportamiento con voces en idiomas distintos del inglés.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de sus términos; el texto completo está en el fichero `LICENSE` del repositorio.
- Al ser una conversión a GGUF, el rendimiento puede diferir del modelo original en función del runtime utilizado.
- No hay información sobre el límite de duración del audio de entrada ni sobre requisitos de frecuencia de muestreo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soothsayer-CK/voice-isolator-v1
- Modelo base original: https://huggingface.co/inworld/voice-isolator
