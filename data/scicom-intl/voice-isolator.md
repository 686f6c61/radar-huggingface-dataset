# Scicom-intl/voice-isolator

## Resumen

`voice-isolator` es un modelo de extracción de hablante objetivo (target-speaker extraction) desarrollado por Scicom-intl, publicado bajo licencia Apache 2.0. Su función es aislar la voz del interlocutor principal (el "caller") en una llamada, eliminando otras voces y ruido de fondo antes de que el VAD y el sistema de speech-to-text de un agente de voz procesen el audio. Es un modelo de audio-a-audio causal y en streaming, diseñado para funcionar en un servidor con GPU a 16 kHz de entrada y salida con tramas de 10 ms.

Con 555 millones de parámetros, combina un transformer causal sobre los últimos 10 segundos de audio con una versión causal de WavLM-Large. El modelo consume 47,7 GMAC por segundo de audio, mantiene 115 MB de estado por llamada y no necesita look-ahead más allá de la ventana de 20 ms. El hablante objetivo se inscribe automáticamente a partir de la propia llamada (los 3 segundos más fuertes hasta ese momento, fijados a los 15 segundos) o desde un clip externo.

Su relevancia actual radica en que resuelve un problema práctico de los agentes de voz en producción: cuando el audio de entrada contiene múltiples voces o ruido, el reconocimiento de voz se degrada gravemente. El modelo se integra como plugin de LiveKit y ofrece variantes específicas para agentes que hablan primero y para despliegue en CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal sobre ventana de 10 s + WavLM-Large causal |
| Parametros totales | 555.229.786 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 10 s de audio (ventana causal) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Pipeline | audio-to-audio |
| Frecuencia de muestreo | 16 kHz entrada y salida |
| Tamano de trama | 10 ms |
| Coste computacional | 47,7 GMAC por segundo de audio |
| Estado por llamada | 115 MB |
| Look-ahead | ninguno más allá de la ventana de 20 ms |
| Tamano del repo | 6,8 GB |

## Arquitectura y entrenamiento

El modelo es un transformer causal que opera sobre los últimos 10 segundos de audio, acompañado de una versión causal de WavLM-Large. La naturaleza causal del diseño permite el procesamiento en streaming con tramas de 10 ms y sin look-ahead más allá de la ventana de 20 ms, lo que lo hace adecuado para llamadas en tiempo real. El coste de 47,7 GMAC por segundo de audio y un estado de 115 MB por llamada definen su perfil de recursos.

La inscripción del hablante objetivo se realiza de forma automática desde la propia llamada (los 3 segundos más fuertes hasta ese momento, fijados a los 15 segundos) o mediante un clip externo. El modelo se destila para ejecutarse en un hilo de CPU dentro del agente, con su propio modelo de agente (`Scicom-intl/voice-isolator-cpu`). No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Extracción de hablante objetivo (target-speaker extraction) en audio de llamadas.
- Aislamiento de la voz del interlocutor principal eliminando otras voces y ruido.
- Procesamiento causal y en streaming con tramas de 10 ms a 16 kHz.
- Inscripción automática del hablante desde la propia llamada o desde un clip.
- Integración con LiveKit como plugin de cancelación de ruido en la entrada de audio.
- Modo voicebot para agentes que hablan primero.
- Variantes específicas: modelo de agente (`agent`), modelo de agente pequeño (`agent-small`) y versión CPU.
- Soporte de despliegue mediante servidor WebSocket (`vi.server_mp`) y Docker.
- Capacidad de procesar múltiples llamadas concurrentes en una GPU (hasta 128 streams configurados).
- Idioma soportado: inglés.

## Casos de uso

- Atención al cliente automatizada: el modelo aísla la voz del cliente antes de que el VAD y el STT del agente procesen la llamada, reduciendo la tasa de error de palabras en entornos con ruido o múltiples voces. Los resultados muestran reducciones de WER de 42,59% a 10,18% en reuniones AMI.
- Agentes de voz en producción con LiveKit: se integra como frame processor en la entrada de audio, antes del VAD, el turn detector y el STT, con una latencia mediana de 40 ms con 32 llamadas concurrentes y 50 ms con 64.
- Centros de llamadas con múltiples hablantes: en escenarios de call-centre con otra voz presente, reduce el WER de 69,79% a 47,52%, permitiendo que el agente distinga correctamente al cliente.
- Reuniones y transcripción en entornos ruidosos: en reuniones AMI, reduce el WER de 121,79% a 16,13% en ventanas de 60 segundos, facilitando la transcripción precisa del hablante objetivo.
- Despliegue en servidores con múltiples llamadas simultáneas: el modelo de agente pequeño (`agent-small`) permite atender 6 veces más llamadas en vivo en una sola GPU que el modelo de agente estándar.
- Procesamiento en CPU dentro del agente: la versión destilada (`voice-isolator-cpu`) permite ejecutar el aislamiento en un hilo de CPU, reduciendo la dependencia de GPU en despliegues con recursos limitados.
- Integración sin LiveKit: mediante `vi.stream.Stream` en proceso o un WebSocket por llamada a `vi.server_mp` con PCM int16 bidireccional.

## Benchmarks y rendimiento

Tasa de error de palabras (WER, %), menor es mejor. En modo live, la inscripción se realiza desde la propia llamada.

| Conjunto de prueba | Sin procesar | VoxLock live | VoxLock, 3 s más fuertes * | Este modelo, live | Este modelo, 3 s más fuertes * |
|---|---:|---:|---:|---:|---:|
| Krisp VI benchmark | 23,19 | 5,63 | 5,19 | 5,74 | 5,93 |
| AMI headset, ventanas de VoxLock | 33,00 | 11,71 | 11,26 | 10,19 | 11,37 |
| AMI test meetings | 42,59 | 12,07 | 9,70 | 10,18 | 10,35 |
| AMI test, ventanas de 60 s | 121,79 | 23,66 | 19,52 | 16,13 | 16,22 |
| NOTSOFAR | 34,70 | 8,84 | 7,61 | 7,67 | 7,67 |
| AliMeeting (CER) | 29,40 | 16,28 | 17,11 | 15,69 | 15,40 |
| Call-centre, solo el caller | 0,04 | 2,92 | 3,37 | 5,58 | 5,66 |
| Call-centre + otra voz | 69,79 | 56,65 | 47,05 | 47,52 | 47,87 |
| ai-coustics test calls | 66,36 | 24,55 | 20,31 | 14,26 | 12,54 |

\* Protocolo de benchmark de VoxLock: muestra de los primeros 15 s de la llamada, por lo que no es live.

Los modelos se seleccionaron únicamente con conjuntos de desarrollo (WER medio de 10,49% para este modelo frente a 11,91% para VoxLock); los conjuntos de prueba nunca se usaron para la selección.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el modelo tiene 555M parámetros y un repo de 6,8 GB, lo que sugiere que la inferencia en fp16 requiere aproximadamente 2-3 GB de VRAM, aunque el dato no está confirmado en la información proporcionada.
- GPU recomendadas: no se especifican modelos concretos; el despliegue se realiza en un servidor con GPU mediante `vi.server_mp` con hasta 128 streams concurrentes.
- Cabe en GPU de consumo: no disponible.
- Opciones de despliegue: servidor WebSocket propio (`vi.server_mp`), Docker (`voice_isolator/Dockerfile`), plugin de LiveKit (`RemoteIsolator`, `VoiceIsolator`), integración en proceso (`vi.stream.Stream`) y versión CPU (`Scicom-intl/voice-isolator-cpu`).
- Latencia y throughput: 40 ms de mediana con 32 llamadas concurrentes y 50 ms con 64 llamadas (tramas de 50 ms, `--chunk-hops 4`). El modelo de agente pequeño permite 6 veces más llamadas en vivo en una GPU. Con una sola llamada, el límite de retardo por defecto de 40 ms deja pasar el 33% del audio sin filtrar; con `max_lag_ms=250` la salida coincide con la del servidor, 90 ms por detrás.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Rendimiento (WER medio en benchmarks) |
|---|---|---|---|---|---|
| voice-isolator (este modelo) | 555M | 10 s de audio | Apache 2.0 | Hugging Face, LiveKit plugin | 10,49% (dev) |
| VoxLock live | no disponible | no disponible | no disponible | no disponible | 11,91% (dev) |
| Inworld Voice Isolator v1 | no disponible | no disponible | no disponible | Hugging Face | no disponible |

La comparativa se limita a VoxLock, que es el principal sistema de referencia en los benchmarks del modelo, e Inworld Voice Isolator v1, mencionado en la model card. No se dispone de datos de parámetros, contexto ni licencia de los modelos alternativos en la información proporcionada.

## Limitaciones y advertencias

- Idioma: el modelo solo soporta inglés; no se ha validado para otros idiomas.
- Sesgos conocidos: no se dispone de información sobre sesgos en la model card.
- Riesgo de alucinación: no aplica directamente al ser un modelo de audio-a-audio, pero el aislamiento puede degradar la señal en escenarios con un solo hablante (el WER en call-centre con solo el caller sube de 0,04% a 5,58%).
- Limitaciones de contexto: la ventana causal es de 10 segundos; la inscripción del hablante se fija a los 15 segundos de llamada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar los términos completos.
- Caveats para producción: con una sola llamada, el límite de retardo por defecto de 40 ms del plugin deja pasar el 33% del audio sin filtrar; se recomienda ajustar `max_lag_ms=250` en servidores con pocas llamadas. El modelo requiere un servidor GPU para el despliegue estándar; la versión CPU está destilada para un solo hilo.
- El modelo se seleccionó únicamente con conjuntos de desarrollo, lo que reduce el riesgo de sobreajuste a los benchmarks, pero los resultados en producción pueden variar.

## Enlaces

- Hugging Face: https://huggingface.co/Scicom-intl/voice-isolator
- Paper: https://arxiv.org/abs/2610.35272
- Versión CPU: https://huggingface.co/Scicom-intl/voice-isolator-cpu
- Plugin de LiveKit: https://github.com/Scicom-AI-Enterprise-Organization/STT-API/tree/main/stt_api/livekit_plugin/voice_isolator
- Inworld Voice Isolator v1: https://huggingface.co/Scicom-intl/voice-isolator (enlace mencionado en la model card)
