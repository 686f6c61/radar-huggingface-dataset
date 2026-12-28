# strangelab/Voice-Isolator-Realtime-audio.cpp-GGUF-F16

## Resumen

Voice-Isolator-Realtime-audio.cpp-GGUF-F16 es una conversión al formato GGUF del modelo Inworld Voice Isolator Realtime, empaquetada por el usuario strangelab para su uso con la librería audio.cpp. Se trata de un modelo de audio-a-audio especializado en aislamiento de voz y supresión de ruido en tiempo real, pensado para eliminar ruido de fondo de una señal de voz mientras se graba o se transmite en streaming de audio de micrófono.

El modelo base es inworld/voice-isolator, un modelo de Inworld AI con 58.178.056 parámetros de pesos completos, distribuido aquí en precisión F16. El checkpoint ocupa 117.135.584 bytes (unas 111,7 MiB, repo de 0,1 GB), aproximadamente un 49,7 % menos que el archivo GGUF F32 de referencia (232.808.896 bytes), sin pérdida apreciable de calidad: el SI-SDR mediano frente a la referencia limpia es prácticamente idéntico (17,642120 dB en F16 frente a 17,642228 dB en F32) y el STOI mediano coincide (0,961415).

Su relevancia actual es práctica: demuestra que un modelo de aislamiento de voz en streaming puede ejecutarse en hardware de consumo (Apple M4 con Metal) a una velocidad más rápida que el tiempo real (RTF de 0,439 en F16) usando bloques de 100 ms, lo que habilita aplicaciones de denoising de microfono en tiempo real sin depender de GPU de servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base inworld/voice-isolator; tarea audio-to-audio) |
| Parametros totales | 58.178.056 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio en streaming; procesa bloques de 100 ms) |
| Tipos de cuantizacion | F16 (checkpoint publicado); F32 disponible en el archivo stock de audio.cpp |
| Idiomas soportados | No disponible (procesamiento de voz independiente del idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (audio.cpp) |

Otras especificaciones relevantes:

| Parametro | Valor |
|---|---|
| Tamano del repo | 0,1 GB |
| Tamano del archivo F16 | 117.135.584 bytes (111,7 MiB) |
| Tamano del archivo F32 stock | 232.808.896 bytes (222,0 MiB) |
| Frecuencia de entrada de ejemplo | 48 kHz mono, PCM s16le |
| Bloques de streaming de ejemplo | 100 ms (`voice_isolator.block_frames=10`) |
| Modelo base | inworld/voice-isolator |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base. Se conoce que es un modelo de tarea audio-to-audio para aislamiento de voz, con 58.178.056 parametros, y que el paquete publicado es una cuantizacion F16 del modelo original convertida al formato GGUF para audio.cpp. No se especifica en la informacion proporcionada si se trata de un transformer, una red convolucional o un modelo híbrido, ni el numero de tokens ni la composicion del dataset de entrenamiento.

Sobre los datos de entrenamiento, la model card indica que en el aviso de entrenamiento upstream aparece VCTK. La evaluacion del paquete se realizo sobre el split de test de VoiceBank-DEMAND (48 mezclas ruidosas), remuestreadas de 16 a 48 kHz. No se informa de procesos de RLHF, DPO ni de innovaciones tecnicas como decodificacion especulativa. La innovacion practica del paquete es la conversión a F16 sin perdida medible de calidad y la integración en el modo streaming de audio.cpp, que permite procesar audio en bloques de 100 ms y emitir salida de forma continua.

## Capacidades

- Aislamiento de voz: separa la voz hablada del ruido de fondo en una señal de audio.
- Supresion de ruido y mejora del habla: reduce distorsion y ruido en grabaciones o en streams.
- Procesamiento en streaming: modo `streaming` con bloques de 100 ms, adecuado para audio de micrófono continuo.
- Procesamiento de audio a 48 kHz: entrada de ejemplo en 48 kHz mono PCM s16le (16 bits little-endian).
- Entrada desde pipe: acepta audio PCM s16le por entrada estándar (`--audio -`).
- Salida a fichero WAV.
- Aceleracion por Metal (backend `metal`) en Apple Silicon; opcion de CPU con hilos.
- No incluye generacion de texto, codigo, vision, tool calling ni capacidades de agentes: es exclusivamente un modelo de audio-a-audio.

## Casos de uso

- Limpieza de grabaciones de voz en entornos ruidosos: el modelo procesa un fichero WAV grabado con ruido de fondo y devuelve un WAV con la voz aislada; en la prueba con 48 clip de VoiceBank-DEMAND se obtiene un SI-SDR mediano de 17,64 dB frente a los 8,47 dB de la entrada ruidosa.
- Aplicaciones de toma de notas y transcripcion en tiempo real: al ejecutarse en streaming con bloques de 100 ms y RTF por debajo de 1 en Metal (0,439 en F16), puede colocarse delante de un sistema ASR para mejorar la inteligibilidad del habla antes de transcribir.
- Llamadas y videoconferencias: el modelo puede integrarse en un pipeline de audio de cliente que denoisa el microfono antes de enviar la señal, reduciendo ruido de fondo ambiental para los interlocutores.
- Grabacion de podcast o locucion desde ubicaciones no aisladas: el modo streaming permite limpiar la voz mientras se graba, evitando post-procesado posterior.
- Sistemas de atencion al cliente con audio entrante ruidoso: al procesar streams PCM s16le por standard input, puede insertarse en pipelines de telefonia o VoIP para mejorar la calidad de la señal antes del reconocimiento de voz.
- Prototipado y despliegue en dispositivos Apple Silicon: el paquete F16 se ejecuta en Metal con el CLI de audio.cpp, lo que permite integrar denoising de voz en aplicaciones de escritorio macOS ARM64 sin GPU dedicada ni servidor.
- Comparacion/evaluacion de modelos de aislamiento de voz: el paquete incluye resultados reproducibles sobre VoiceBank-DEMAND, util como referencia para comparar con alternativas como DPDFNet2.

## Benchmarks y rendimiento

Resultados declarados por el autor del modelo (no verificados) sobre el split de test de VoiceBank-DEMAND (48 mezclas, dos streams continuos de 119,73 s, remuestreados a 48 kHz; audio.cpp sobre Metal en Apple M4; DPDFNet2 en CPU):

| Modelo | Descarga | SI-SDR mediano (dB) | STOI mediano | Tiempo / duracion de audio (RTF) |
|---|---:|---:|---:|---:|
| Entrada ruidosa | — | 8,466105 | 0,948706 | — |
| audio.cpp F32 (stock) en Metal | 232.808.896 B | 17,642228 | 0,961415 | 0,45627 |
| audio.cpp F16 en Metal | 117.135.584 B | 17,642069 | 0,961415 | 0,43889 |
| DPDFNet2 en CPU | 10,49 MB | 19,027261 | 0,938355 | 0,124 |

Otras metricas declaradas:

| Metrica | Valor |
|---|---|
| Reduccion de descarga F16 frente a F32 | 49,686 % |
| Acuerdo F16 frente a F32 (SI-SDR mediano de salida) | 77,08183 dB |
| Duracion total de los dos streams grabados | 119,73137 s |
| Bloques F16 con mas de 20 dB de diferencia frente a F32 activo | 0 |
| Pares de test VoiceBank-DEMAND | 48 |

No hay datos de MMLU, HumanEval, GSM8K ni benchmarks de texto, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM/almacenamiento: el checkpoint F16 ocupa unos 112 MiB en disco; el F32 stock ocupa unos 222 MiB. Son tamanos muy pequenos para memoria de GPU (inferiores a 1 GB).
- GPU probada: Apple M4 con backend Metal, sin GPU dedicada, con throughput faster-than-realtime (RTF 0,439 en F16 con bloques de 100 ms).
- CPU: el autor indica que la prueba en CPU con cuatro hilos se quedo por detras del tiempo real en el ejemplo de 14 segundos; la model card sugiere DPDFNet2 si el despliegue es en CPU.
- Consumer GPU: no se dan datos de NVIDIA/AMD en la informacion disponible, pero el tamano del modelo sugiere que cabe en cualquier GPU de consumo; no hay resultados confirmados.
- Despliegue: CLI de audio.cpp (version release v0.9.8-mr3-acemusic, binario macOS ARM64 con Metal). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a audio.cpp.
- Latencia: headphone latency y calidad con microfono en vivo no probadas segun el autor. Se probo un envio de grabacion de 60,17 s en incrementos de 100 ms que termino en 60,55 s y reproduje la salida byte a byte (ello mide throughput, no latencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (VoiceBank-DEMAND) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Voice-Isolator-Realtime F16 (este modelo) | 58,18 M | Streaming, bloques de 100 ms | SI-SDR 17,64 dB / STOI 0,961 / RTF 0,439 (Metal) | Apache-2.0 | GGUF audio.cpp, Hugging Face |
| Voice-Isolator (stock F32) | 58,18 M | Streaming, bloques de 100 ms | SI-SDR 17,64 dB / STOI 0,961 / RTF 0,456 (Metal) | Apache-2.0 (según base) | GGUF audio.cpp, 232,81 MB |
| DPDFNet2 | No disponible | Streaming (API separada) | SI-SDR 19,03 dB / STOI 0,938 / RTF 0,124 (CPU) | No disponible | 10,49 MB, repo `Ceva-IP/DPDFNet` |
| Voice-Isolator offline (`strangelab/Voice-Isolator-audio.cpp-GGUF-F16`) | No disponible | Archivo completo con contexto futuro | No disponible | Apache-2.0 | GGUF audio.cpp |

Nota: la comparativa se limita a los modelos citados en la model card; no se dispone de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de audio-a-audio: no soporta texto, codigo, razonamiento ni tool calling; su unico proposito es el aislamiento de voz.
- Calidad en CPU: la prueba con cuatro hilos en CPU fue mas lenta que el tiempo real en el ejemplo de 14 s; no es adecuado para despliegue en CPU con esos parametros frente al streaming.
- Latencia en vivo no verificada: headphone latency y calidad con microfono en vivo quedan sin probar segun el autor.
- Escala de evaluacion limitada: los resultados se basan en 48 mezclas de VoiceBank-DEMAND y no estan verificados (`verified: false`); no hay evaluacion perceptual ni en dominios fuera de VoiceBank-DEMAND.
- Fuente de audio: el test usa remuestreo de 16 kHz a 48 kHz, por lo que el comportamiento real con microfonos a 48 kHz no se ha validado de forma directa fuera del ejemplo de 14,04 s.
- Sesgos: no se dispone de analisis de sesgos por genero, acento o idioma; el aviso de entrenamiento upstream cita VCTK, un corpus predominantemente de habla en ingles.
- Licencia: Apache-2.0 permite uso comercial, pero conviene revisar la licencia del modelo base inworld/voice-isolator de forma independiente.
- El paquete F16 es una conversion de terceros (strangelab), no oficial del autor original del modelo.
