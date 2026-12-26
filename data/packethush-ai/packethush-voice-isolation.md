# packethush-ai/packethush-voice-isolation

## Resumen

packethush voice isolation es un modelo comercial de aislamiento de voz orientado a llamadas telefonicas y agentes de voz. Lo desarrolla packethush-ai y su funcion es separar la voz del interlocutor principal eliminando no solo ruido ambiental (trafico, ventiladores, multitudes) sino tambien otras voces presentes en la misma sala antes de que el audio llegue al detector de actividad vocal (VAD), la deteccion de turnos y el reconocimiento automatico del habla. El procesamiento es causal, por tramas de 20 ms, y opera extremadamente rapido sobre CPU: anade 12 ms de latencia a 8 kHz y 16 ms a 16 kHz.

El modelo cubre el formato telefonico real (PCM, μ-law y A-law a 8 o 16 kHz), es multilingue sin configuracion de idioma (todas las lenguas indias y el ingles) y esta disenado para ejecutarse en servidores propios, ofreciendo SDKs en Python, Go, Rust, C y FreeSWITCH con integraciones para Pipecat y LiveKit Agents. Su relevancia actual reside en que resuelve un cuello de botella habitual en pipelines de agentes de voz: el ruido y las voces de fondo degradan gravemente el ASR, y este modelo reduce la tasa de error de palabra en llamadas con una segunda voz de forma sustancial.

Los pesos no se distribuyen en este repositorio: se trata de un producto comercial con una prueba gratuita de 30.000 minutos durante 30 dias previa solicitud de acceso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de audio-to-audio por tramas; procesa tramas causales de 20 ms) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | hindi, ingles y todas las lenguas indias (sin ajuste de idioma) |
| Licencia | packethush-commercial (licencia propietaria, `license: other`) |
| Formato de pesos | no disponible (los pesos no estan en el repositorio) |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura del modelo (tipo de red, capas, parametros) ni sobre el corpus de entrenamiento, el numero de tokens de audio o si se emplearon tecnicas de aprendizaje por refuerzo. La unica informacion tecnica disponible es de caracter operativo: el modelo es causal y procesa audio por tramas de 20 ms con un retardo anadido de 12 ms a 8 kHz y de 16 ms a 16 kHz, acepta entrada mono en PCM, μ-law o A-law a 8 o 16 kHz y devuelve el mismo formato de salida.

La validacion publicada por el autor incluye un benchmark abierto de llamadas en hindi (Open Call Benchmark, 104 interlocutores, cuatro condiciones acusticas) y una evaluacion de 1.152 llamadas en hindi a 8 kHz con una segunda voz entre 0 y 15 dB por debajo del interlocutor principal, transcritas con Deepgram nova-3.

## Capacidades

- Eliminacion de ruido ambiental: trafico, ventiladores, multitudes y ruido de fondo de sala.
- Eliminacion de otras voces: suprime a una segunda persona situada junto al interlocutor o al otro lado de la sala.
- Procesamiento telefónico: entrada y salida en PCM, μ-law y A-law a 8 kHz o 16 kHz, mono.
- Streaming causal en tiempo real por tramas de 20 ms, apto para insertarse antes del VAD, la deteccion de turnos y el ASR.
- Multiidioma sin configuracion: todas las lenguas indias y el ingles.
- Ejecucion integra en CPU, sin necesidad de GPU (Linux x86-64 y ARM64, macOS Apple silicon).
- SDKs oficiales en Python, Go, Rust, C y FreeSWITCH.
- Integraciones con frameworks de agentes de voz: Pipecat y LiveKit Agents.
- Procesamiento on-premise: el audio no sale de la red del cliente.

## Casos de uso

- Atencion al cliente telefónica en centros de llamadas: el modelo se situa en el camino de entrada del audio antes del ASR para eliminar ruido y voces de fondo, lo que permite mantener la calidad de transcripcion en entornos ruidosos con ventanas de audio largas desde un servidor de CPU economico.
- Agentes de voz automatizados (Pipecat, LiveKit): se integra como filtro de audio de entrada mediante `PacketHushFilter` o `noise_cancellation()`, mejorando la deteccion de fin de turno y la precision del ASR en conversaciones multi-turno.
- Reconocimiento automatico del habla en produccion: como preprocesador para reducir la tasa de error de palabra en llamadas con una segunda voz concurrente, donde el benchmark del autor muestra una bajada de 0,474 a 0,283.
- Telefonia VoIP y centrales FreeSWITCH: el SDK de FreeSWITCH permite insertar el aislamiento de voz como filtro en el flujo de llamadas a 8 kHz sin cambiar el formato μ-law o A-law.
- Centros de contacto multilingues para India y mercados angloparlantes: el modelo no necesita configuración de idioma y cubre todas las lenguas indias, lo que simplifica el despliegue en regiones con alta diversidad linguistica.
- Despliegue a escala en servidores propios: una sola maquina de 8 vCPU (AWS c7i.2xlarge) soporta 320 llamadas concurrentes a 8 kHz, lo que lo hace adecuado para operadores que requieren procesamiento on-premise sin GPU.
- Prototipado con prueba gratuita: el acceso incluye 30.000 minutos durante 30 dias, lo que permite evaluar el modelo en volumen antes de contratar licencia comercial.

## Benchmarks y rendimiento

Evaluacion sobre 1.152 llamadas de prueba en hindi a 8 kHz con una segunda voz entre 0 y 15 dB por debajo del interlocutor principal, transcritas con Deepgram nova-3:

| Metrica | Antes | Despues |
|---|---|---|
| Tasa de error de palabra (WER) | 0,709 | 0,488 |
| Palabras dichas por el interlocutor no presentes, por llamada | 17,9 | 6,5 |

Open Call Benchmark (hindi), 104 interlocutores, cada uno escuchado de cuatro maneras, SDK 0.6.3:

| Condicion | Antes | Despues |
|---|---|---|
| Solo interlocutor | 0,202 | 0,209 |
| Con ruido | 0,379 | 0,369 |
| Con una segunda voz | 0,474 | 0,283 |
| Con ambas | 0,482 | 0,425 |

No se han publicado resultados de benchmarks frente a otros modelos de aislamiento de voz en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo se ejecuta integramente en CPU, sin GPU.
- Capacidad: 320 llamadas concurrentes a 8 kHz en un servidor de 8 vCPU (AWS c7i.2xlarge).
- Plataformas: Linux x86-64 y ARM64, macOS sobre Apple silicon.
- Latencia anadida: 12 ms a 8 kHz y 16 ms a 16 kHz, con tramas causales de 20 ms.
- Despliegue: SDKs en Python, Go, Rust, C y FreeSWITCH; integraciones listas para Pipecat y LiveKit Agents. Las opciones de despliegue mediante servidores de inferencia genericos (vLLM, llama.cpp, Ollama, TGI) no estan disponibles.
- Throughput por nucleo y latencia extremo a extremo en produccion: no disponible.

## Comparativa con modelos similares

| Modelo | Enfoque | Funcionamiento en tiempo real | Licencia | Disponibilidad de pesos |
|---|---|---|---|---|
| packethush voice isolation | Aislamiento de voz y eliminacion de voces secundarias, telefonia 8/16 kHz | Causal, 20 ms, 12-16 ms de retardo | packethush-commercial | Propietario, acceso bajo solicitud |
| Modelos genericos de supresion de ruido (RNNoise, DeepFilterNet) | Eliminacion de ruido, no de voces concurrentes | Si, en CPU | Librerias abiertas (MIT / MIT) | Publicos gratuito |
| Modelos de separacion de fuentes (Demucs, SepFormer) | Separacion de fuentes musicales y voz | No orientados a bajas latencias ni a 8 kHz telefónico | Licencias abiertas o restrictivas segun version | Publicos |

No se dispone de comparaciones de rendimiento frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Los pesos no se publican en el repositorio; el uso requiere solicitar acceso comercial y aceptar la licencia `packethush-commercial`, ademas de una clave de licencia (`PACKETHUSH_LICENSE_KEY`) en tiempo de ejecucion.
- La prueba gratuita esta limitada a 30.000 minutos y 30 dias.
- Los benchmarks publicados se limitan a llamadas en hindi a 8 kHz con una segunda voz entre 0 y 15 dB por debajo del interlocutor; el rendimiento en ingles o en otros idiomas y en escenarios con multiples voces simultaneas no esta documentado.
- El modelo esta disenado como etapa de preprocesado de audio; no genera ni transcribe texto, por lo que debe combinarse con un ASR externo.
- Riesgo de deterioro en la senal del propio interlocutor: en el benchmark, la WER en la condicion "solo interlocutor" empeora ligeramente (0,202 a 0,209), lo que sugiere fuga o distorsion residual en senales limpias.
- La informacion disponible no detalla sesgos conocidos ni comportamiento con acentos no indios, ni el tratamiento de situaciones con mas de dos voces.
- El despliegue esta restringido a CPU y a las plataformas soportadas por el SDK; no se documenta soporte en GPU ni en sistemas embebidos.

## Enlaces

- Hugging Face: https://huggingface.co/packethush-ai/packethush-voice-isolation
- Web del proyecto: https://packethush.ai
- Demo de escucha: https://packethush.ai/hear
- Prueba directa: https://packethush.ai/#try
- Benchmarks: https://packethush.ai/benchmarks
- Precios: https://packethush.ai/pricing
- Solicitud de modelo y SDK: https://packethush.ai/access
- Guia de integracion FreeSWITCH, LiveKit y Pipecat: https://packethush.ai/integrations/freeswitch-livekit-pipecat
- Open Call Benchmark (hindi): https://huggingface.co/datasets/packethush-ai/open-call-hindi-v1
- SDK Pipecat: https://github.com/packethush-ai/pipecat-packethush
- SDK LiveKit: https://github.com/packethush-ai/livekit-plugins-packethush
