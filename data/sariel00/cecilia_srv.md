# Sariel00/Cecilia_srv

## Resumen

Cecilia es un sistema de inferencia local orientado a placas RK3588 (SoC Rockchip con NPU integrada) que empaqueta varios modelos pequeños bajo una única pasarela HTTP compatible con la API de OpenAI. El autor, Sariel00, lo publica como repositorio de pesos y utilidades de despliegue en Hugging Face. El objetivo no es un modelo de lenguaje aislado, sino un stack multimodal de borde: conversación de texto, comprensión de audio, reconocimiento de voz, clonación de voz y síntesis, más un parser de líneas de tiempo de animación.

El sistema se apoya en tres modelos base: Ling-3.0-tiny (texto), Ming-3.0-audio-tiny (audio) y M5-TTS-50M-VoiceClone (síntesis y clonación). Los workers nativos están escritos en C++ y usan RKNPU y CPU a través de DRM, sin PyTorch en el dispositivo. La pasarela en Python expone endpoints estilo OpenAI (`/v1/chat/completions`, `/v1/audio/transcriptions`, `/v1/audio/speech`) y soporta SSE para streaming.

Es relevante porque demuestra un patrón de despliegue completo en hardware de bajo consumo: inferencia local sin conexión, carga y descarga de modelos bajo demanda mediante CLI y systemd, control de peticiones en vuelo (pausa, reanudación, cancelación) y caché de codificaciones de audio para consultas repetidas. La licencia es específica por componente, no unificada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (stack de varios modelos: transformer de texto, modelo de audio y TTS; workers C++ sobre RKNPU/CPU) |
| Parametros totales | No disponible (repo de 13,9 GB; M5-TTS base de 50M segun el nombre del modelo base) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 y W8A8 en el cabezal de idioma de Hojo TTS; M5 con variantes Lite de tres capas y opcion de cinco capas; cuantizacion del resto no disponible |
| Idiomas soportados | Chino (zh) e ingles (en) |
| Licencia | Component-specific (otra, con enlace a `models/README.md`); no es una licencia unica para todo el repo |
| Formato de pesos | Formato personalizado (custom-format), ONNX; pesos servidos via Git LFS; no safetensors ni GGUF |
| Modelos base | inclusionAI/Ling-3.0-tiny, inclusionAI/Ming-3.0-audio-tiny, ASLP-lab/M5-TTS-50M-VoiceClone |
| Hardware objetivo | Rockchip RK3588 (RKNPU + CPU), AArch64 Linux |
| Pipeline declarado | text-generation |

## Arquitectura y entrenamiento

No hay informacion sobre el entrenamiento de los modelos base en la documentacion proporcionada. Cecilia en si no es un modelo entrenado, sino un sistema de despliegue que integra y cuantiza modelos existentes. La arquitectura de ejecucion es la relevante: un proceso nativo en C++ por modelo (Ling, Ming, SBF, Hojo, M5) que habla con la pasarela Python mediante sockets Unix y un protocolo IPC documentado. La pasarela se encarga de HTTP, JSON y SSE; los workers hacen la inferencia con backend DRM/RKNPU y CPU, y se compilan con CMake 3.20 o superior, C++20, FP16 de ARMv8.2 y OpenMP.

Las innovaciones destacables son de ingenieria de sistema mas que de modelado: carga y liberacion de modelos bajo demanda por CLI y systemd, prefijo de prompt reutilizable en Ling, pre-codificacion de audio en Ming con cache de vectores float32 (64 MiB por defecto, con desalojo LRU y codigos 413/404), streaming con control de peticiones mediante `X-Request-Id` (pausa, reanudacion y parada), y sintesis TTS en PCM16LE mono a 24 kHz con eventos SSE `speech.audio.delta` y `speech.audio.done`. No se documentan detalles de RLHF, DPO ni composicion del dataset.

## Capacidades

- Generacion de texto conversacional con el worker `cecilia-ling3-tiny`, con streaming incremental y reutilizacion de prefijos de prompt.
- Comprension de audio con `cecilia-ming3-audio-tiny`: preguntas sobre grabaciones, ya sea con audio en linea o mediante identificadores de audio pre-codificado.
- Reconocimiento automatico de voz con `cecilia-sbf-asr`: transcripcion de WAV completo o envio incremental de bloques PCM en sesion en tiempo real, con resultado normal o detallado.
- Sintesis de voz y clonacion de voz con `cecilia-hojo-tts` y `cecilia-m5-tts`: registro de voces de referencia en modo manual (audio mas transcripcion) o automatico (VAD y transcripcion via SBF).
- Salida de audio en streaming PCM16LE mono a 24 kHz, con eventos SSE para reproduccion progresiva.
- Parser de lineas de tiempo de animacion con `cecilia-Ardy`, que normaliza la linea de tiempo a una tabla de fotogramas para un servicio externo de animacion de esqueletos.
- Control de peticiones en vuelo: pausa, reanudacion desde la peticion original y cancelacion, en Ling, Ming, Hojo y M5 (en TTS offline solo parada).
- Interfaz compatible con OpenAI para chat, transcripcion y sintesis, lo que facilita clientes existentes.
- Capacidades multilingues limitadas a chino e ingles.

## Casos de uso

- Terminal de voz de escritorio sin conexion: el microfono captura una pregunta, Ming la responde en texto y Hojo o M5 la locuta con una voz registrada; todo el flujo, incluida la referencia de voz, permanece en la placa.
- Transcripcion de reuniones o notas de voz en local: SBF acepta WAV o PCM en streaming y devuelve JSON normal o detallado, util para subtitulado en equipos sin salida a internet.
- Asistente de consulta sobre grabaciones: subir un WAV a Ming, obtener un `id` de audio y reutilizarlo en varias preguntas, con cache LRU de 64 MiB que evita recodificar el mismo audio.
- Clonacion de voz para locuciones: registrar una voz de referencia con `./cecilia voice register` y generar respuestas habladas con esa identidad en aplicaciones de accesibilidad o avisos pregrabados.
- Pasarela compartida en red local: arrancar la pasarela con `--host` en la IP de la placa para que varios clientes de una LAN confiable consuman chat, ASR y TTS desde un unico dispositivo.
- Integracion en pipelines de animacion: enviar una linea de tiempo Ardy al worker correspondiente y obtener la tabla de fotogramas normalizada que alimenta el servicio de animacion de esqueletos.
- Prototipado de interfaces conversacionales con interrupcion: usar `X-Request-Id` para pausar una respuesta en curso, reanudarla o cancelarla, replicando el comportamiento de asistentes comerciales en hardware de borde.

## Benchmarks y rendimiento

La model card enlaza a `benchmark.md` con mediciones de placa (latencia al primer paquete y velocidad de generacion sostenida por tipo de placa y configuracion de modelo), pero los valores no estan incluidos en la informacion proporcionada. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Placa objetivo: Rockchip RK3588 con Linux AArch64; el flujo documentado usa una NanoPi M6, con rutas de assets y script de despliegue propios.
- VRAM: no aplica; se usa memoria unificada del SoC. El repo de pesos ocupa 13,9 GB, por lo que el almacenamiento debe cubrir esa cifra mas el SDK nativo y los assets por worker.
- NPU: acceso al dispositivo DRM de RKNPU por parte del usuario que ejecuta los workers.
- Compilacion: CMake 3.20 o superior, compilador con C++20, FP16 de ARMv8.2 y OpenMP, librerias ICU; Python 3 para la pasarela.
- Dependencias por worker: Ming requiere libsndfile, FFTW3f y OpenBLAS en tiempo de construccion y los pesos de Thinker y del codificador de audio en tiempo de ejecucion; Hojo requiere paquete de calibracion, tokenizador y runtime nativo; M5 requiere motor nativo, Depth, Codec y assets de codificacion de voz de referencia.
- GPU de escritorio: no aplica; no se documenta soporte CUDA ni ejecucion en A100, H100 o RTX 4090.
- Opciones de despliegue: workers nativos con `cmake -DCECILIA_WITH_NPU=ON` y flags por modulo (`CECILIA_WITH_MING`, `CECILIA_WITH_SBF`, `CECILIA_WITH_HOJO`, `CECILIA_WITH_M5`), systemd de usuario y pasarela `gateway/server.py`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: las cifras estan en `benchmark.md`, no incluidas en la informacion disponible.

## Comparativa con modelos similares

No disponible. Cecilia no es un modelo unico sino un stack de despliegue sobre RK3588 que integra Ling-3.0-tiny, Ming-3.0-audio-tiny y M5-TTS-50M-VoiceClone; no se proporcionan datos de rendimiento de esos modelos base ni de alternativas equivalentes de borde en la informacion disponible.

## Limitaciones y advertencias

- Idiomas limitados a chino e ingles; no se declara soporte de castellano.
- La licencia es especifica por componente y remite a `models/README.md`; es imprescindible revisar la licencia de cada worker y de cada modelo base antes de un uso comercial.
- La pasarela escucha por defecto en la direccion de loopback y no tiene autenticacion; exponerla en una LAN requiere confiar en la red y controlar el acceso por otros medios.
- El backend de inferencia depende de RKNPU y DRM; no hay ruta documentada para GPU de escritorio ni para CPU generica, lo que ata el despliegue al hardware Rockchip.
- Los pesos usan formato personalizado y ONNX, no safetensors ni GGUF, lo que limita la reutilizacion con herramientas estandar del ecosistema.
- El registro automatico de voces depende de SBF para VAD y transcripcion; un fallo en esa cadena afecta a la calidad de la clonacion.
- Los identificadores de audio pre-codificado se invalidan al reiniciar el worker o cambiar parametros con `model set`, y los envios que superan el limite de cache devuelven 413.
- Riesgo de alucinacion y sesgos de los modelos base: no se documentan evaluaciones de sesgo ni tasas de alucinacion en la informacion disponible.
- El repositorio no declara resultados de benchmarks propios; las decisiones de produccion deberian basarse en las mediciones de placa enlazadas, no incluidas aqui.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Sariel00/Cecilia_srv
- Licencia por componente: https://huggingface.co/Sariel00/Cecilia_srv/blob/main/models/README.md
- Modelos y paquete de despliegue: https://huggingface.co/Sariel00/Cecilia_srv (ruta `models/README.md`)
- Benchmarks de placa: `benchmark.md` en el repositorio
- Protocolo de linea de tiempo Ardy: `docs/ARDY_OFFLINE.md`
- Protocolo IPC: `docs/IPC_PROTOCOL.md`
- Worker SBF (ASR): `docs/SBF_WORKER.md`
- Worker Hojo (TTS y registro de voz): `docs/HOJO_WORKER.md`
- Worker M5 (TTS y assets): `docs/M5_WORKER.md`
- Script de despliegue M6: `deploy/m6.sh`
- Modelo base de texto: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Modelo base de audio: https://huggingface.co/inclusionAI/Ming-3.0-audio-tiny
- Modelo base de TTS: https://huggingface.co/ASLP-lab/M5-TTS-50M-VoiceClone
