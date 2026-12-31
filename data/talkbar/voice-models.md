# TalkBar/voice-models

## Resumen

TalkBar/voice-models es un repositorio de Hugging Face que funciona como alojamiento de descargas de pesos de reconocimiento automático de voz (ASR) para la aplicacion de escritorio TalkBar. No es un modelo unico, sino una coleccion de mas de veinte artefactos empaquetados que reempaquetan modelos upstream de terceros (NVIDIA Parakeet y Canary, OpenAI Whisper, GigaAM de SberDevices, SenseVoice de Alibaba, Cohere Transcribe, TinyASR de Telegram, Silero VAD y WeSpeaker) en formatos ONNX y GGML/GGUF, junto con dos exportaciones propias del autor (Cohere Transcribe 2.0 y 2.0 Nano en ONNX int8).

El repositorio ocupa 15,1 GB y sus metadatos del Hub suman 566.703.104 parametros de pesos completos; el pipeline no esta declarado y los licencias son mixtas por archivo, con predominio de MIT, CC-BY-4.0, Apache-2.0 y la NVIDIA Open Model License. Su relevancia practica radica en que ofrece un punto de descarga fijado a un commit concreto y verificacion SHA-256 por parte de la aplicacion, lo que simplifica la distribucion reproducible de cadenas ASR heterogeneas sobre CPU y GPU sin obligar al usuario final a resolver decenas de repositorios y licencias distintos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de modelos ASR/audio (encoder-decoder transformer para Whisper; RNN-T/TDT para Parakeet, Canary y GigaAM; modelos de segmentacion y verificacion de voz). El repositorio no tiene una arquitectura unica. |
| Parametros totales | 566.703.104 segun metadatos agregados del Hub (suma de los archivos de pesos; varia por bundle dentro del repo) |
| Parametros activos | No disponible (los modelos incluidos no son MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 (ONNX), GGML (sin cuantizar small), q4_1, q5_0 (Whisper) |
| Idiomas soportados | No disponible en metadatos; segun la model card, incluye paquetes multilingues y especificos como japones (Parakeet ja), GigaAM (ruso y variante multilingue), SenseVoice (zh, en, ja, ko, yue) y Whisper (multilingue) |
| Licencia | Mixta por archivo: MIT, CC-BY-4.0, Apache-2.0, NVIDIA Open Model License y FunASR Model License 1.1. En el Hub aparece como `other` / `mixed-per-file`. |
| Formato de pesos | ONNX, GGML, GGUF; bundles tar.gz con el layout de instalacion de TalkBar |

## Arquitectura y entrenamiento

El repositorio no entrena modelos propios; agrega y empaqueta artefactos ya entrenados. Los componentes incluidos abarcan varias familias: Whisper (arquitectura transformer encoder-decoder con variantes small, medium, large-v3 y large-v3-turbo, convertidas a GGML y cuantizadas en q4_1 y q5_0), Parakeet TDT/CTC 0.6B v3 de NVIDIA y sus derivados comunitarios (Parakeet Ultra, Fluid Speech Pro, version japonesa), Canary 180M Flash y 1B v2 en formato ONNX, GigaAM v3 y v4 (RNN-T, exportacion ONNX int8), SenseVoice Small, Cohere Transcribe 2.0 y 2.0 Nano, TinyASR de Telegram con detectores de idioma y voz, Silero VAD para deteccion de actividad vocal, un modelo ResNet34-LM de WeSpeaker para verificacion de voz y un diarizador streaming Sortformer de NVIDIA para cuatro hablantes.

Las unicas exportaciones propias del autor son `cohere/transcribe-2-nano-int8/` y `cohere/transcribe-2-int8/`, donde TalkBar realiza la conversion a ONNX y la cuantizacion int8 desde los pesos originales bajo Apache-2.0. El resto son copias byte a byte o reempaquetados sin modificacion de pesos, salvo las conversiones documentadas por la comunidad (TypeWhisper, Masterx, OpenVoiceOS, sherpa-onnx). La model card no detalla volumenes de datos de entrenamiento, tecnicas de RLHF ni innovaciones de entrenamiento propias, porque corresponden a cada modelo upstream. El mecanismo de verificacion de integridad se basa en descarga a commit fijado y comprobacion SHA-256 por parte de la aplicacion.

## Capacidades

- Reconocimiento automatico de voz (ASR) con varios niveles de precision y velocidad: modelos ligeros (Canary 180M Flash, GigaAM, SenseVoice Small, TinyASR), medios (Parakeet 0.6B, Whisper medium, Cohere Transcribe 2.0 Nano) y grandes (Whisper large-v3, Cohere Transcribe 2.0, Canary 1B v2, Parakeet Ultra).
- Transcripcion multilingue: Whisper y Cohere Transcribe cubren multiples idiomas; GigaAM Multilingual v2 y SenseVoice (cubriendo chino, ingles, japones, coreano y cantonés) aportan alternativas por dominio e idioma.
- Deteccion de actividad vocal (VAD) con Silero VAD para segmentar audio en tiempo real.
- Diarizacion de hablantes en streaming con Sortformer hasta 4 locutores, util para reuniones y transcripcion de conversaciones.
- Verificacion de voz y embeddings de hablante mediante WeSpeaker ResNet34-LM.
- Deteccion de idioma con los paquetes de TinyASR.
- Inferencia en CPU y GPU gracias al soporte de ONNX Runtime y GGML, con cuantizacion int8, q4_1 y q5_0.
- Carga mediante descarga fijada a commit con verificacion SHA-256.
- Etiquetado `endpoints_compatible` y `feature-extraction` en el Hub, aunque no se documenta un pipeline de servidor de inferencia ni un esquema de tool calling.

## Casos de uso

- Aplicaciones de escritorio con dictado en tiempo real: la app TalkBar puede descargar modelos pequenos (Canary 180M Flash, Whisper small, GigaAM int8) y ejecutar ASR en CPU local sin conexion, reduciendo latencia y preservando la privacidad del usuario.
- Transcripcion de reuniones con multiples hablantes: combinar Silver VAD + Sortformer diarizacion + Whisper large-v3-turbo o Parakeet para obtener actas con separacion de locutores y marcas temporales.
- Procesamiento por lotes de podcasts y videos: Whisper large-v3 en GGML q5_0 permite transcripciones multilingues de alta calidad sobre GPU consumidora y cuantizacion agresiva sobre CPU.
- Subtitulado y accesibilidad en tiempo real: los modelos streaming (GigaAM RNN-T, SenseVoice, Parakeet TDT) estan disenados para transcripcion incremental y alimentacion de subtitulos en directo.
- Sistemas de atencion al cliente con deteccion de voz: Silero VAD segmenta la llamada y Whisper o Cohere Transcribe generan el texto que alimenta un modulo de analisis posterior.
- Verificacion de identidad de locutor: WeSpeaker ResNet34-LM produce embeddings utiles para comparar hablantes y autenticar voces en flujos internos.
- Transcripcion especifica por idioma: los paquetes japones (Parakeet ja), ruso (GigaAM) y chino/cantonés (SenseVoice) ofrecen mejor rendimiento que modelos generales cuando el usuario final trabaja mayoritariamente en ese idioma.
- Pipeline de ASR como dependencia en CI/CD: la fijacion de commit y el hash SHA-256 permiten reconstruir entornos de prueba deterministicos para evaluar cambios en la aplicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no proporciona WER, CER ni metricas de latencia para los modelos incluidos, y no se debe inferir un rendimiento agregado a partir del total de parametros porque el repositorio mezcla modelos de distinta naturaleza (ASR, VAD, diarizacion, verificacion de voz).

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada. En la practica depende del archivo seleccionado: los modelos int8 de 0.6B (Parakeet, GigaAM) ocupan del orden de 0,6-1 GB; Whisper medium en q4_1 cabe en menos de 2 GB; Whisper large-v3 en q5_0 requiere aproximadamente 3-4 GB; Cohere Transcribe 2.0 y Canary 1B se situan en el rango de 1-3 GB segun cuantizacion.
- GPU recomendadas: las exportaciones ONNX int8 y GGML se ejecutan correctamente en CPU moderna; con aceleracion GPU funcionan en RTX 3060/4060 en adelante para modelos medios y grandes, y en A100/H100 cuando se requiere procesar lotes grandes o baja latencia.
- Cabe en GPU consumidora: si. Los modelos pequenos y medianos (0.18B-0.6B) caben en cualquier GPU con mas de 2 GB de VRAM; Whisper large-v3 en cuantizacion q5_0 cabe en GPUs de 4-6 GB.
- Opciones de despliegue: ONNX Runtime (para los artefactos .onnx y bundles tar.gz), llama.cpp/whisper.cpp (para los .bin GGML, incluido el flujo `ggml`), sherpa-onnx para SenseVoice, y wrappers propios de la aplicacion TalkBar. El repositorio no documenta despliegue con vLLM ni TGI porque no aloja modelos de lenguaje.
- Latencia y throughput: no disponibles. Dependen del modelo, del hardware y del tamano de la entrada.

## Comparativa con modelos similares

| Repositorio / solucion | Contenido | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TalkBar/voice-models | Coleccion de ASR ONNX/GGML empaquetada para app de escritorio | 566.703.104 en metadatos agregados | No disponible | Mixta por archivo (MIT, CC-BY-4.0, Apache-2.0, NVIDIA OML, FunASR 1.1) | Hugging Face, descarga directa |
| openai/whisper | Modelos Whisper originales en PyTorch | 39M-1.55B segun variante | Ventana de 30 s de audio | MIT | GitHub y Hugging Face |
| nvidia/parakeet-tdt-0.6b-v3 | Modelo ASR individual Parakeet TDT | 0.6B | No disponible | CC-BY-4.0 | Hugging Face |
| csukuangfj/sherpa-onnx-sense-voice-... | Exportacion ONNX de SenseVoice Small | No disponible | No disponible | FunASR Model License 1.1 | Hugging Face |

La ventaja de TalkBar/voice-models frente a estos es la integracion en un solo repositorio con layout de instalacion, pero la contrapartida es que no documenta por separado las capacidades, el contexto ni los benchmarks de cada componente. Otros hosts alternativos de ASR empaquetado (por ejemplo, distribuciones de whisper.cpp) no se han consultado en esta busqueda.

## Limitaciones y advertencias

- Es un repositorio de distribucion, no un modelo unico: las metricas y limitaciones deben evaluarse archivo por archivo contra el modelo upstream correspondiente.
- La licencia es mixta por archivo. Antes de uso comercial hay que revisar la licencia de cada componente: algunas (NVIDIA Open Model License, FunASR Model License 1.1) imponen obligaciones adicionales; no se puede asumir MIT para toda la coleccion.
- La model card indica que `cohere/` es el unico bloque cuantizado y exportado por TalkBar; el resto son reempaquetados de terceros, por lo que la calidad del artefacto final depende de las exportaciones upstream.
- No hay documentacion de sesgos, cobertura de idiomas por archivo ni tasas de error; algunos paquetes son especificos de un idioma (japones, ruso, chino).
- No se publican requisitos de hardware ni metricas de latencia o memoria en la informacion disponible.
- No se describe un esquema de tool calling, agentes ni soporte de pipeline estandar (`pipeline` no disponible); la integracion se realiza mediante la aplicacion TalkBar o runners de ONNX/GGML.
- Los datos de descargas (302) y likes (0) y la fecha de creacion en 2026 sugieren un proyecto joven; conviene fijar versiones por hash y no depender de ramas moviles.
- No hay garantia de que un bundle futuro mantenga el mismo layout; la aplicacion debe comprobar SHA-256 antes de usar los archivos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TalkBar/voice-models
- Licencias por archivo: https://huggingface.co/TalkBar/voice-models#per-file-licenses
- nvidia/parakeet-tdt-0.6b-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- OpenAI Whisper: https://github.com/openai/whisper
- GigaAM: https://github.com/salute-developers/GigaAM
- nvidia/canary-180m-flash: https://huggingface.co/nvidia/canary-180m-flash
- nvidia/canary-1b-v2: https://huggingface.co/nvidia/canary-1b-v2
- silero-vad: https://github.com/snakers4/silero-vad
- WeSpeaker: https://github.com/wenet-e2e/wespeaker
- nvidia/diar_streaming_sortformer_4spk-v2.1: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1
- ai-sage/GigaAM-v4: https://huggingface.co/ai-sage/GigaAM-v4
- TypeWhisper/gigaam-v4-onnx: https://huggingface.co/TypeWhisper/gigaam-v4-onnx
- ai-sage/GigaAM-Multilingual-v2: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- TypeWhisper/gigaam-multilingual-v2-onnx: https://huggingface.co/TypeWhisper/gigaam-multilingual-v2-onnx
- moondream/parakeet-ultra: https://huggingface.co/moondream/parakeet-ultra
- Masterx/parakeet-tdt-0.6b-ultra-onnx: https://huggingface.co/Masterx/parakeet-tdt-0.6b-ultra-onnx
- FluidVoice-Labs/fluid-speech-pro-onnx: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro-onnx
- nvidia/parakeet-tdt_ctc-0.6b-ja: https://huggingface.co/nvidia/parakeet-tdt_ctc-0.6b-ja
- OpenVoiceOS/nvidia-parakeet-tdt_ctc-0.6b-ja-onnx: https://huggingface.co/OpenVoiceOS/nvidia-parakeet-tdt_ctc-0.6b-ja-onnx
- onnx-asr: https://github.com/istupakov/onnx-asr
- FunAudioLLM/SenseVoice: https://github.com/FunAudioLLM/SenseVoice
- csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17: https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
- CohereLabs/cohere-transcribe-2.0-nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- CohereLabs/cohere-transcribe-2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- TelegramMessenger/TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
