# strangelab/Voice-Isolator-Realtime-audio.cpp-GGUF-F16

## Resumen

Voice-Isolator-Realtime-audio.cpp-GGUF-F16 es una conversión a formato GGUF (FP16) del modelo Inworld Voice Isolator Realtime, orientada a la eliminación de ruido de fondo en voz en tiempo real mediante la librería audio.cpp. Lo publica el usuario strangelab bajo licencia Apache 2.0 y está pensado para aplicaciones de streaming de micrófono, donde el audio llega por bloques y no se dispone de contexto futuro. El checkpoint pesa 117,14 MB frente a los 232,81 MB del GGUF F32 original, lo que supone una reducción del 49,7 % en descarga sin pérdida apreciable de calidad.

El modelo resuelve un problema concreto: la supresión de ruido y el aislamiento de voz en flujos continuos de audio con latencia baja. Con 58.178.056 parámetros, es un modelo pequeño que se ejecuta en Apple Silicon vía Metal con un factor de tiempo real (RTF) de 0,439 en FP16 y 0,456 en FP32, es decir, procesa más rápido de lo que se reproduce el audio. La relevancia actual radica en que permite integrar limpieza de voz en pipelines de grabación o comunicación sin depender de servicios en la nube ni de GPUs de gran tamaño.

La ficha se centra en el checkpoint de streaming; el autor publica además un checkpoint offline para ficheros completos con contexto futuro.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base inworld/voice-isolator) |
| Parametros totales | 58.178.056 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (procesamiento por bloques de 100 ms en streaming) |
| Tipos de cuantizacion | F16 y F32 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Pipeline | audio-to-audio |
| Libreria | audio.cpp |
| Tamano del repo | 0,1 GB |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna del modelo base `inworld/voice-isolator` en la documentación proporcionada. Se trata de un modelo de audio-to-audio de 58 millones de parámetros diseñado para supresión de ruido y aislamiento de voz en streaming. La model card menciona que el conjunto de entrenamiento upstream incluye VCTK, pero no se especifican el número de tokens, la composición completa del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación técnica destacable de esta conversión es el empaquetado en GGUF para audio.cpp con soporte de modo streaming por bloques de 100 ms (`voice_isolator.block_frames=10`). El autor verificó que la salida F16 reproduce la F32 con una fidelidad de 77,08 dB de SI-SDR mediana entre ambas salidas, y que no hay bloques F16 más de 20 dB por debajo de los activos en F32. También se comprobó que un flujo de 60,17 segundos enviado en incrementos de 100 ms se procesa en 60,55 segundos reproduciendo byte a byte la salida sin ritmo.

## Capacidades

- Supresión de ruido de fondo en voz en tiempo real sobre flujos continuos de audio.
- Aislamiento de voz (voice isolation) en grabaciones y streams de micrófono.
- Procesamiento por bloques de 100 ms con latencia compatible con reproducción en directo.
- Entrada de audio por tubería (stdin) en PCM s16le mono a 48 kHz.
- Salida en fichero WAV.
- Backend Metal en Apple Silicon y backend CPU (aunque el autor indica que en CPU de cuatro hilos el modelo se queda por detrás del tiempo real en el ejemplo de 14 segundos).
- No dispone de capacidades de generación de texto, razonamiento, código, visión ni tool calling: es exclusivamente un modelo de audio-to-audio.

## Casos de uso

- Limpieza de voz en llamadas y videoconferencias: el modelo procesa bloques de 100 ms con RTF de 0,439 en Metal, por lo que puede aplicarse al flujo de micrófono antes de enviarlo al codificador de audio sin introducir retardo perceptible en reproducción.
- Grabación de podcasts y locuciones: para grabaciones con ruido de fondo constante, el checkpoint de streaming permite limpiar la señal mientras se graba, evitando un paso posterior de postproducción.
- Pipelines de transcripción automática (ASR): colocar el aislador antes de un motor de reconocimiento de voz reduce el ruido de entrada y mejora la inteligibilidad objetiva (STOI de 0,961 frente a 0,949 del audio ruidoso).
- Integración en aplicaciones de escritorio en Apple Silicon: el binario audio.cpp con backend Metal y el GGUF F16 de 117 MB permiten distribuir una solución de limpieza de voz local sin depender de la nube.
- Procesamiento de audio en directo desde tuberías: la entrada por stdin en PCM s16le a 48 kHz facilita encadenar el modelo con otras herramientas de audio en scripts de shell o servicios.
- Sistemas de comunicación en entornos ruidosos: para aplicaciones de voz sobre IP o radios digitales donde el ruido ambiental degrada la señal, el modelo actúa como etapa de preprocesado.
- Evaluación comparativa de modelos de denoising: el checkpoint sirve como referencia reproducible sobre VoiceBank-DEMAND para comparar F16, F32 y alternativas como DPDFNet2.

## Benchmarks y rendimiento

Datos declarados por el autor sobre 48 mezclas de VoiceBank-DEMAND (dos streams continuos, 119,73 s totales, remuestreados a 48 kHz; audio.cpp en Metal sobre Apple M4, DPDFNet2 en CPU):

| Metrica | Valor |
|---|---|
| Tamano GGUF F16 (bytes) | 117.135.584 |
| Tamano GGUF F32 stock (bytes) | 232.808.896 |
| Reduccion de descarga (%) | 49,686 |
| Mezclas de test VoiceBank-DEMAND | 48 |
| SI-SDR mediana entrada ruidosa (dB) | 8,466 |
| STOI mediana entrada ruidosa | 0,9487 |
| SI-SDR mediana audio.cpp F32 (dB) | 17,642 |
| STOI mediana audio.cpp F32 | 0,9614 |
| SI-SDR mediana audio.cpp F16 (dB) | 17,642 |
| STOI mediana audio.cpp F16 | 0,9614 |
| SI-SDR mediana DPDFNet2 CPU (dB) | 19,027 |
| STOI mediana DPDFNet2 CPU | 0,9384 |
| Acuerdo F16 vs F32, SI-SDR mediana (dB) | 77,082 |
| Duracion total de los dos streams (s) | 119,731 |
| RTF F32 Metal | 0,456 |
| RTF F16 Metal | 0,439 |
| Bloques F16 >20 dB por debajo de F32 activo | 0 |

## Requisitos de hardware

- VRAM estimada: el checkpoint F16 ocupa 117,14 MB en disco; el F32 original 232,81 MB. No se especifica VRAM adicional para buffers de inferencia.
- GPU recomendadas: Apple Silicon con Metal (probado en Apple M4). No se han publicado pruebas en GPUs NVIDIA o AMD.
- Cabe en cualquier GPU consumer y en CPU, aunque el autor advierte que en CPU de cuatro hilos el modelo no alcanza el tiempo real en el ejemplo de 14 segundos.
- Opciones de despliegue: audio.cpp (CLI `audiocpp_cli` con `--task s2s --family voice_isolator --mode streaming`), backend Metal o CPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: RTF de 0,439 (F16) y 0,456 (F32) en Metal con bloques de 100 ms, es decir, más rápido que el tiempo real. Un flujo de 60,17 s procesado en incrementos de 100 ms tardó 60,55 s. La latencia con auriculares y la calidad con micrófono en directo no se han probado.

## Comparativa con modelos similares

| Modelo | Descarga | SI-SDR mediana (dB) | STOI mediana | RTF | Backend |
|---|---:|---:|---:|---:|---|
| Entrada ruidosa | — | 8,47 | 0,949 | — | — |
| audio.cpp F32 (este modelo, sin cuantizar) | 232,81 MB | 17,64 | 0,961 | 0,456 | Metal |
| audio.cpp F16 (este checkpoint) | 117,14 MB | 17,64 | 0,961 | 0,439 | Metal |
| DPDFNet2 | 10,49 MB | 19,03 | 0,938 | 0,124 | CPU |

DPDFNet2 es más pequeño (10,49 MB), más rápido en CPU (RTF 0,124) y obtiene mejor SI-SDR (19,03 dB frente a 17,64 dB), pero peor STOI (0,938 frente a 0,961). El autor indica que DPDFNet2 usa una API de streaming distinta. No se han publicado comparativas con otros modelos de denoising en la información disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la documentación proporcionada.
- Riesgo de alucinación: no aplica en el sentido habitual de generación de texto, pero el modelo puede introducir artefactos o distorsión en la señal de voz; el autor no documenta métricas subjetivas de calidad.
- Limitaciones de contexto o idioma: el modelo no está condicionado por idioma; se desconoce su comportamiento en lenguas distintas de las del dataset de entrenamiento (VCTK es principalmente inglés).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución y aviso de cambios.
- Caveats para producción: la latencia con auriculares y la calidad con micrófono en directo no se han probado; el rendimiento en CPU de cuatro hilos no alcanza el tiempo real en el ejemplo de 14 s; el modelo está orientado a streaming y para ficheros completos con contexto futuro el autor recomienda el checkpoint offline; el backend probado es exclusivamente Metal en Apple Silicon.
- El checkpoint es una cuantización de `inworld/voice-isolator`; la licencia del modelo base debe verificarse por separado si se redistribuye.

## Enlaces

- Hugging Face: https://huggingface.co/strangelab/Voice-Isolator-Realtime-audio.cpp-GGUF-F16
- Checkpoint offline: https://huggingface.co/strangelab/Voice-Isolator-audio.cpp-GGUF-F16
- Modelo base: https://huggingface.co/inworld/voice-isolator
- Repositorio audio.cpp: https://github.com/0xShug0/audio.cpp
- Release de audio.cpp v0.9.8-mr3-acemusic: https://github.com/0xShug0/audio.cpp/releases/tag/v0.9.8-mr3-acemusic
- Dataset VoiceBank-DEMAND-16k: https://huggingface.co/datasets/JacobLinCool/VoiceBank-DEMAND-16k
- DPDFNet2: https://huggingface.co/Ceva-IP/DPDFNet
- Repositorio inworld-ai/voice-isolator: https://github.com/inworld-ai/voice-isolator
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
