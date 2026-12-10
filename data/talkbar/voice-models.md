# TalkBar/voice-models

## Resumen

TalkBar/voice-models no es un modelo de lenguaje generativo al uso, sino un repositorio de distribucion (download host) de pesos de reconocimiento automatico del habla (ASR) para la aplicacion de escritorio TalkBar. El autor, TalkBar, empaqueta ficheros que son copias byte-exactas de modelos upstream con licencias permisivas, ya sea en bundles tar.gz que replican la estructura de instalacion de la app o como ficheros originales del upstream. La app descarga desde un commit fijado y verifica el SHA-256 de cada fichero.

El repositorio agrupa una docena larga de artefactos heterogeneos: modelos Whisper de OpenAI en formato GGML (small, medium q4_1, large-v3-turbo, large-v3 q5_0), modelos Parakeet y Canary de NVIDIA en ONNX int8, GigaAM v3 y v4 de SberDevices/salute-developers, un detector de actividad de voz Silero, un extractor de embeddings de speaker WeSpeaker y un modelo de diarizacion streaming de NVIDIA. El dato de parametros totales reportado por safetensors (566.703.104) corresponde a un unico artefacto del conjunto, no al repositorio completo.

Su relevancia es practica: centraliza en un solo punto de descarga un conjunto curado de modelos ASR, VAD y diarizacion con licencias compatibles con redistribucion, algo util para aplicaciones que necesitan transcripcion local sin depender de servicios en la nube. No obstante, el repositorio no documenta benchmarks propios ni ofrece una API de inferencia unificada; es un espejo de artefactos, no un modelo entrenado por TalkBar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heterogenea: encoder-decoder transformer (Whisper), TDT/RNN-T (Parakeet, Canary, GigaAM), conformer de diarizacion (Sortformer), ResNet34 (WeSpeaker), VAD (Silero) |
| Parametros totales | 566.703.104 (dato de safetensors para un artefacto concreto; el repositorio contiene multiples modelos de tamanos distintos) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (depende del modelo; Whisper usa ventanas de audio de 30 s) |
| Tipos de cuantizacion | int8 (ONNX), q4_1 y q5_0 (GGML), ficheros sin cuantizar en algunos bundles |
| Idiomas soportados | no disponible de forma agregada; Whisper es multilingue, GigaAM Multilingual-v2 es multilingue, GigaAM v3/v4 orientado a ruso, Parakeet/Canary con cobertura variable |
| Licencia | mixed-per-file (CC-BY-4.0, MIT, Apache-2.0 y NVIDIA Open Model License segun el fichero) |
| Formato de pesos | ONNX, GGML, tar.gz (bundles de instalacion), ficheros auxiliares (vocab.txt) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo propio: cada artefacto conserva la arquitectura de su upstream. Whisper emplea un transformer encoder-decoder con ventanas de audio de 30 segundos; Parakeet TDT 0.6B v3 y Canary usan arquitecturas transducer (TDT y RNN-T respectivamente) orientadas a ASR de baja latencia; GigaAM v3 y v4 son modelos RNN-T de SberDevices, con una variante multilingue v2; Sortformer resuelve diarizacion de hablantes en streaming para hasta cuatro hablantes; WeSpeaker aporta un ResNet34 con pooling estadistico para embeddings de speaker; Silero VAD es un detector de actividad de voz ligero.

Las unicas transformaciones aplicadas son cuantizacion (int8 en ONNX, q4_1 y q5_0 en GGML), conversion de formato y empaquetado en archivos tar.gz. No hay modificaciones de pesos mas alla de esas operaciones, segun declara el autor. El repositorio incluye una tabla de integridad con tamano en bytes y SHA-256 de cada fichero, lo que permite verificar la procedencia y la ausencia de manipulacion. No se documentan datos de entrenamiento, numero de tokens ni procesos de RLHF/DPO, ya que corresponden a los modelos upstream y no se reproducen aqui.

## Capacidades

- Reconocimiento automatico del habla (ASR) con multiples modelos: Whisper small/medium/large-v3/large-v3-turbo, Parakeet TDT 0.6B v3, Canary 180M Flash y 1B v2, GigaAM v3 y v4, y Fluid Speech Pro.
- Deteccion de actividad de voz (VAD) mediante Silero, util para segmentar audio antes de la transcripcion.
- Diarizacion de hablantes en streaming con Sortformer para hasta cuatro hablantes.
- Extraccion de embeddings de speaker con WeSpeaker ResNet34-LM (reconocimiento de hablante, verificacion).
- Transcripcion multilingue en los modelos Whisper y en GigaAM Multilingual-v2; GigaAM v3/v4 esta orientado al ruso.
- Ejecucion local en CPU y GPU mediante formatos ONNX y GGML, sin dependencia de servicios en la nube.
- No ofrece generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente: es exclusivamente un conjunto de modelos de audio.

## Casos de uso

- Transcripcion local en aplicaciones de escritorio: la app TalkBar descarga los pesos desde este repositorio y ejecuta ASR en el dispositivo, lo que evita enviar audio a terceros y reduce costes operativos.
- Subtitulado de reuniones y clases: combinando Silero VAD para segmentar turnos de habla y Whisper large-v3-turbo para transcribir, se obtiene un pipeline de subtitulado con latencia contenida.
- Diarizacion de entrevistas y podcasts: Sortformer permite separar hasta cuatro hablantes en streaming, y WeSpeaker aporta embeddings para identificar voces recurrentes entre grabaciones.
- Asistentes de voz en tiempo real: Parakeet TDT 0.6B v3 en int8 ONNX ofrece transcripcion de baja latencia adecuada para dictado y comandos por voz.
- Verificacion de locutor en sistemas de autenticacion: los embeddings de WeSpeaker ResNet34-LM sirven para comparar la voz de un usuario con una plantilla registrada.
- Procesamiento por lotes de archivos de audio en servidores sin GPU: los formatos GGML de Whisper permiten ejecutar en CPU con cuantizaciones q4_1 y q5_0, reduciendo requisitos de memoria.
- Investigacion en ASR comparativa: al reunir varios modelos con licencias permisivas y checksums, el repositorio facilita reproducir evaluaciones entre Parakeet, Canary, Whisper y GigaAM sobre el mismo conjunto de audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del artefacto. Whisper large-v3-turbo en GGML ocupa aproximadamente 1,6 GB en disco y Whisper large-v3 q5_0 unos 1,1 GB, lo que sugiere requisitos de memoria del orden de 2-4 GB en inferencia.
- Modelos ligeros: Silero VAD (1,8 MB) y WeSpeaker ResNet34-LM (26,5 MB) caben en cualquier equipo, incluidos dispositivos de gama baja.
- GPU recomendadas: no disponibles en la informacion proporcionada; los formatos ONNX y GGML permiten ejecucion en CPU, y las variantes int8 estan pensadas para aceleracion en CPU y GPU de gama media.
- Cabe en GPU de consumo: si, los modelos individuales mas grandes del repositorio no superan los 1,6 GB en disco, por lo que caben en GPUs de consumo con 4-8 GB de VRAM.
- Opciones de despliegue: ONNX Runtime para los ficheros ONNX, llama.cpp o whisper.cpp para los GGML, y los runtimes propios de cada upstream (NeMo para Parakeet/Canary, sherpa-onnx para los exports ONNX). No se documenta integracion con vLLM ni TGI, que no aplican a modelos de audio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| TalkBar/voice-models (conjunto) | Multiples (566,7 M en un artefacto) | Depende del modelo (Whisper: 30 s) | Variable por modelo | Mixta por fichero | ONNX, GGML, tar.gz |
| OpenAI Whisper large-v3 | 1.550 M aprox. | Ventanas de 30 s | Multilingue | MIT | PyTorch, GGML, ONNX |
| NVIDIA Parakeet TDT 0.6B v3 | 600 M aprox. | no disponible | Ingles principalmente | CC-BY-4.0 | NeMo, ONNX |
| GigaAM v3 | no disponible | no disponible | Ruso | MIT | PyTorch, ONNX |

La comparativa es aproximada porque el repositorio agrega modelos de categorias distintas; frente a un unico modelo upstream, la ventaja de TalkBar es la curacion, el empaquetado y la verificacion de integridad, no un rendimiento superior.

## Limitaciones y advertencias

- No es un modelo entrenado por TalkBar: cualquier limitacion de sesgo, alucinacion o cobertura idiomatica es la del modelo upstream correspondiente y debe consultarse en su model card.
- La licencia es mixta por fichero; el uso comercial exige revisar cada artefacto por separado (CC-BY-4.0, MIT, Apache-2.0 y NVIDIA Open Model License imponen condiciones distintas).
- El repositorio no documenta idiomas soportados de forma agregada; asumir cobertura multilingue universal es un error.
- No hay benchmarks publicados en la informacion disponible, por lo que no se puede comparar el rendimiento real de los artefactos empaquetados.
- El dato de parametros de safetensors (566,7 M) no representa el conjunto completo; usarlo como tamano del repositorio induce a error.
- La ausencia de una API unificada obliga a integrar cada formato con su runtime correspondiente (ONNX Runtime, llama.cpp, NeMo, sherpa-onnx).
- Riesgo de desactualizacion: los modelos upstream pueden evolucionar y este repositorio fija commits concretos, lo que es bueno para reproducibilidad pero puede quedar rezagado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TalkBar/voice-models
- NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- OpenAI Whisper (codigo y licencia): https://github.com/openai/whisper
- GigaAM (salute-developers): https://github.com/salute-developers/GigaAM
- NVIDIA Canary 180M Flash: https://huggingface.co/nvidia/canary-180m-flash
- NVIDIA Canary 1B v2: https://huggingface.co/nvidia/canary-1b-v2
- Silero VAD: https://github.com/snakers4/silero-vad
- WeSpeaker: https://github.com/wenet-e2e/wespeaker
- NVIDIA Sortformer diarizacion: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1
- GigaAM-v4 (ai-sage): https://huggingface.co/ai-sage/GigaAM-v4
- GigaAM-Multilingual-v2: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Export ONNX de GigaAM v4 (TypeWhisper): https://huggingface.co/TypeWhisper/gigaam-v4-onnx
- Export ONNX de GigaAM Multilingual-v2 (TypeWhisper): https://huggingface.co/TypeWhisper/gigaam-multilingual-v2-onnx
- Parakeet Ultra (Moondream): https://huggingface.co/moondream/parakeet-ultra
- Export int8 ONNX de Parakeet Ultra (Masterx): https://huggingface.co/Masterx/parakeet-tdt-0.6b-ultra-onnx
- Fluid Speech Pro ONNX (FluidVoice-Labs): https://huggingface.co/FluidVoice-Labs/fluid-speech-pro-onnx
- Licencia NVIDIA Open Model: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/
