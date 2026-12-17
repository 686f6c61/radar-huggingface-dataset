# Scicom-intl/voice-isolator-cpu

## Resumen

voice-isolator-cpu es un modelo de aislamiento de voz y extraccion de hablante objetivo desarrollado por Scicom-intl, disenado para ejecutarse integramente en CPU dentro de un agente de voz. Su funcion es conservar la voz del llamante y eliminar otras voces y ruido antes de que el detector de actividad vocal (VAD) y el sistema de reconocimiento de voz (STT) del agente procesen la llamada. Se distribuye en formato ONNX y opera a 16 kHz con tramas de 10 ms y una latencia de 10 ms, usando unicamente onnxruntime y numpy, sin PyTorch ni GPU.

El modelo tiene 22 millones de parametros y emplea una arquitectura compuesta por 8 capas de anchura 384 sobre los ultimos 10 segundos de audio, una LSTM de trama y LSTM por bandas de frecuencia. Es la version destilada del modelo GPU del mismo autor (Scicom-intl/voice-isolator) y esta pensado para despliegues en produccion donde no hay acelerador disponible, como agentes LiveKit que atienden llamadas telefonicas o reuniones.

Su relevancia actual radica en que resuelve un problema concreto de los agentes de voz: la contaminacion del audio de entrada por voces de terceros y ruido ambiental, que provoca falsas activaciones del VAD, interrupciones erroneas y errores en la transcripcion. El modelo se publica bajo licencia Apache 2.0 y solo soporta ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal con 8 capas de anchura 384 sobre ventana de 10 s, LSTM de trama y LSTM por bandas |
| Parametros totales | 22 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana de audio de 10 segundos |
| Tipos de cuantizacion | exportacion de 8 bits disponible (`quantized=True`) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo sigue un diseno hibrido orientado al procesamiento de audio en streaming: 8 capas de anchura 384 que operan sobre los ultimos 10 segundos de audio, combinadas con una LSTM de trama (frame LSTM) y LSTM por bandas de frecuencia. Esta configuracion permite procesar el audio en tramas de 10 ms con una latencia de 10 ms, manteniendo el estado necesario para aislar la voz del llamante de forma continua.

Es una destilacion del modelo GPU del mismo autor (Scicom-intl/voice-isolator), reentrenado con el mismo diseno para reducir el coste computacional y permitir la ejecucion en un unico hilo de CPU. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF o DPO. El modelo se selecciono unicamente con conjuntos de desarrollo, obteniendo un WER medio de 10,66% frente al 13,51% de VoxLock live y el 10,49% del modelo GPU. Existe una variante "agent" orientada a agentes que hablan primero, con una compuerta de presencia destilada del modelo GPU, y versiones de 10 millones de parametros con un tercio menos de CPU por llamada.

## Capacidades

- Aislamiento de voz del llamante y extraccion del hablante objetivo en audio de llamadas y reuniones.
- Eliminacion de ruido ambiental y de voces de terceros antes del VAD y del STT.
- Procesamiento en streaming con tramas de 10 ms, 16 kHz de entrada y salida, y 10 ms de latencia.
- Ejecucion en un unico hilo de CPU con onnxruntime y numpy, sin dependencias de PyTorch ni GPU.
- Integracion como plugin de LiveKit (STT-API `voice_isolator`) como procesador de tramas en la entrada de audio.
- Modo voicebot (`voicebot=True`) para agentes que saludan primero al llamante.
- Modo sin LiveKit mediante `voice_isolator.OnnxStream(model_dir).push(chunk)`.
- Soporte de cuantizacion de 8 bits para reducir el consumo de CPU.
- Capacidades multilingues: solo ingles.

## Casos de uso

- Atencion al cliente telefonica automatizada: el modelo aisla la voz del cliente de ruido de fondo y de voces de acompanantes antes de que el VAD y el STT del agente procesen la llamada, reduciendo falsas activaciones y errores de transcripcion en entornos ruidosos.
- Agentes de voz en LiveKit: se integra como procesador de tramas en la entrada de audio (`room_io.AudioInputOptions`) con `VoiceIsolator(backend=LocalIsolator("Scicom-intl/voice-isolator-cpu"))`, por lo que funciona dentro de agentes ya desplegados sin cambios de infraestructura.
- Reuniones y conferencias transcritas: en conjuntos como AMI, el modelo reduce el WER de 42,59% sin procesar a 10,29% en llamadas en vivo, lo que lo hace adecuado para transcripcion de reuniones con multiples hablantes.
- Reduccion de interrupciones falsas en agentes conversacionales: con la variante agent en modo voicebot y 8 bits, las interrupciones falsas por minuto de habla del agente bajan de 2,77 (sin filtro) a 0,26, lo que mejora la fluidez de la conversacion.
- Despliegue en entornos sin GPU: al ejecutarse en un hilo de CPU con 0,5 GB de repositorio, es adecuado para servidores modestos, contenedores o dispositivos edge donde no hay acelerador disponible.
- Pipelines de audio-to-audio en produccion: permite limpiar el audio de entrada en tiempo real antes de cualquier etapa posterior (VAD, deteccion de turno, STT), con una latencia de 10 ms compatible con conversacion natural.
- Prototipado rapido de agentes de voz: la API `OnnxStream` y el script `example.py` permiten aislar un fichero de audio sin montar un agente completo, util para pruebas y evaluacion.

## Benchmarks y rendimiento

Tasa de error de palabras (WER en %, menor es mejor). En vivo: enrolado a partir de la propia llamada.

| Conjunto de prueba | Sin procesar | VoxLock live (CPU) | Este modelo, live (CPU) | Modelo GPU, live |
|---|---:|---:|---:|---:|
| Krisp VI benchmark | 23,19 | 5,63 | 5,66 | 5,74 |
| AMI headset, ventanas de VoxLock | 33,00 | 11,71 | 11,23 | 10,19 |
| AMI test meetings | 42,59 | 12,07 | 10,29 | 10,18 |
| AMI test, ventanas de 60 s | 121,79 | 23,66 | 15,55 | 16,13 |
| NOTSOFAR | 34,70 | 8,84 | 7,58 | 7,67 |
| AliMeeting (CER) | 29,40 | 16,28 | 15,82 | 15,69 |
| Call-centre, solo llamante | 0,04 | 2,92 | 5,32 | 5,58 |
| Call-centre + otra voz | 69,79 | 56,65 | 49,90 | 47,52 |
| ai-coustics test calls | 66,36 | 24,55 | 18,03 | 14,26 |

VAD de LiveKit (Silero VAD con la regla de LiveKit, 120 llamadas de prueba con otra voz):

| | Habla oida en pausas del llamante | Arranques falsos / min | Fin de turno p90 (s) | Habla del llamante perdida |
|---|---:|---:|---:|---:|
| Sin procesar | 47,9% | 3,33 | 2,43 | 0,1% |
| GTCRN (solo ruido) | 48,3% | 3,58 | 2,40 | 0,3% |
| VoxLock live | 27,5% | 2,28 | 1,51 | 11,0% |
| Este modelo, live | 26,2% | 2,27 | 1,34 | 6,7% |
| Modelo GPU, live | 22,8% | 1,94 | 1,00 | 8,4% |

Interrupciones falsas (816 llamadas retenidas, simulacion de llamantes telefonicos):

| | Interrupciones falsas / min | Turnos del llamante perdidos |
|---|---:|---:|
| Sin filtro | 2,77 | 0,4% |
| GTCRN (solo ruido) | 5,33 | 0,1% |
| VoxLock live | 1,18 | 6,8% |
| NVIDIA Real-time RE-USE (GPU, licencia de investigacion) | 0,95 | 2,6% |
| Inworld Voice Isolator v1, tiempo real | 4,52 | 0,0% |
| Este modelo, 8 bits | 1,36 | 0,3% |
| Modelo agent, 8 bits | 0,48 | 2,4% |
| Modelo agent, modo voicebot, 8 bits | 0,26 | 1,7% |

## Requisitos de hardware

- VRAM estimada: 0 GB (ejecucion en CPU con onnxruntime y numpy).
- GPU recomendadas: no aplica; el modelo esta disenado para CPU. Existe una version GPU separada (Scicom-intl/voice-isolator).
- Cabe en cualquier CPU: se ejecuta en un unico hilo de CPU, por lo que funciona en portatiles, servidores modestos y dispositivos edge.
- Tamano del repositorio: 0,5 GB.
- Opciones de despliegue: onnxruntime con Python (numpy), plugin de LiveKit (`stt_api.livekit_plugin.voice_isolator`), API `OnnxStream` sin LiveKit, y script `example.py` para ficheros de audio.
- Latencia: 10 ms por trama de 10 ms, con 16 kHz de entrada y salida.
- Throughput: no disponible de forma explicita; la variante de 10 millones de parametros consume un tercio menos de CPU por llamada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / ventana | WER medio (9 conjuntos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| voice-isolator-cpu (este modelo) | 22M | 10 s | 15,49% | Apache 2.0 | ONNX, CPU |
| voice-isolator (GPU) | no disponible | 10 s | 10,49% (dev) | Apache 2.0 | GPU |
| VoxLock live (CPU) | no disponible | no disponible | 13,51% (dev) | no disponible | CPU |
| Inworld Voice Isolator v1 | no disponible | no disponible | 38,81% | no disponible | no disponible |
| NVIDIA Real-time RE-USE | no disponible | no disponible | no disponible | licencia de investigacion | GPU |

Segun la model card, Inworld Voice Isolator v1 elimina ruido pero conserva todas las voces, con un WER medio de 38,81% frente al 15,49% de este modelo; en Krisp, 64 palabras por minuto de otras personas siguen llegando al reconocedor. Es el mas suave con un llamante limpio y solo (2,07%). NVIDIA Real-time RE-USE obtiene 0,95 interrupciones falsas por minuto pero con licencia de investigacion y requiere GPU.

## Limitaciones y advertencias

- Solo soporta ingles: no hay capacidades multilingues declaradas.
- En llamadas de centro de atencion con el llamante solo, el WER empeora respecto a sin procesar (5,32% frente a 0,04%), por lo que puede degradar audio ya limpio.
- Riesgo de perder habla del llamante: en la prueba de VAD se pierde un 6,7% del habla del llamante, frente al 0,1% sin procesar.
- En el conjunto Call-centre + otra voz el WER sigue siendo alto (49,90%), aunque mejor que sin procesar (69,79%).
- El modelo se selecciono solo con conjuntos de desarrollo; los resultados en dominios muy distintos pueden variar.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las dependencias del plugin de LiveKit y de onnxruntime.
- La model card no detalla sesgos, composicion del dataset de entrenamiento ni riesgo de alucinacion (es un modelo de audio, no generativo de texto).
- El modelo esta pensado para audio de 16 kHz; audio con otras frecuencias de muestreo requiere remuestreo previo.
- La variante agent en modo voicebot reduce interrupciones falsas pero pierde un 1,7% de turnos del llamante.

## Enlaces

- Hugging Face: https://huggingface.co/Scicom-intl/voice-isolator-cpu
- Paper: https://arxiv.org/abs/2610.35272
- Version GPU: https://huggingface.co/Scicom-intl/voice-isolator
- Plugin LiveKit (STT-API): https://github.com/Scicom-AI-Enterprise-Organization/STT-API/tree/main/stt_api/livekit_plugin/voice_isolator
- Inworld Voice Isolator v1: https://huggingface.co/inworld/voice-isolator
