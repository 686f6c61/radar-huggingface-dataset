# TalkBar/voice-models

## Resumen

TalkBar/voice-models no es un modelo individual, sino un repositorio de distribucion (download host) de los pesos de reconocimiento automatico del habla (ASR) que utiliza la aplicacion de escritorio TalkBar. Reempaqueta, en formato byte-exacto, modelos de terceros cuyas licencias permiten la redistribucion, ya sea como bundle tar.gz con el layout de instalacion de la app o como fichero ONNX/GGML tal cual se publico upstream. La excepcion son las carpetas `cohere/`, donde TalkBar realiza la exportacion a ONNX y la cuantizacion int8 por su cuenta.

El repositorio agrupa un conjunto heterogeneo de modelos: transcripcion (NVIDIA Parakeet TDT 0.6B v3, Canary 180M Flash y 1B v2, distintos Whisper de OpenAI, GigaAM v3/v4 y Multilingual v2, SenseVoice Small, Cohere Transcribe 2.0 y 2.0 Nano), deteccion de actividad vocal (Silero VAD), diarizacion de hablantes en streaming (NVIDIA Sortformer 4spk v2.1) y reconocimiento de hablante (WeSpeaker ResNet34-LM). Es relevante porque concentra en un unico punto de descarga, con verificacion SHA-256 y commit fijado, todas las piezas necesarias para construir una pipeline local de ASR en produccion.

El repo ocupa 14,8 GB y sus metadatos del Hub suman 566.703.104 parametros de pesos, cifra que refleja la suma de los ficheros presentes y no un modelo unico. Practicamente todos los artefactos estan cuantizados a int8 (ONNX) o a q4_1/q5_0 (GGML), lo que los hace aptos para ejecucion en CPU y GPU de gama media sin salida a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heterogenea: TDT (Parakeet), encoder-decoder (Canary), seq2seq transformer (Whisper), RNN-T (GigaAM), CTC/encoder no autorregresivo (SenseVoice), modelo de diarizacion streaming Sortformer, VAD (Silero) y speaker embedding ResNet34-LM (WeSpeaker) |
| Parametros totales | 566.703.104 (suma de metadatos del Hub para el conjunto del repo; no corresponde a un unico modelo) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelos de audio con ventanas de audio variables; Whisper trabaja con ventanas de 30 s) |
| Tipos de cuantizacion | int8 (ONNX), GGML q4_1, GGML q5_0, GGML sin cuantizar (small) |
| Idiomas soportados | no disponibles como lista agregada; por fichero: Whisper (multilingue), GigaAM v3/v4 (ruso), GigaAM Multilingual v2 (multilingue), Parakeet TDT 0.6B v3 (multilingue), Parakeet TDT-CTC 0.6B Japanese (japones), SenseVoice Small (zh, en, ja, ko, yue), Cohere Transcribe 2.0 (no disponible), Canary (ingles en la variante 180m-flash; canary-1b-v2 no disponible) |
| Licencia | `other` / `mixed-per-file`: MIT (Whisper, GigaAM, Silero VAD), CC-BY-4.0 (Parakeet, Canary, Parakeet Ultra, Fluid Speech Pro), Apache-2.0 (WeSpeaker, Cohere Transcribe 2.0), NVIDIA Open Model License (Sortformer), FunASR Model License 1.1 (SenseVoice Small) |
| Formato de pesos | ONNX, GGML, bundles tar.gz con layout de instalacion |
| Tamano del repositorio | 14,8 GB |
| Descargas / likes | 222 descargas, 0 likes |
| Fecha de creacion / actualizacion | 2026-08-06 / 2026-12-24 |
| Tags | onnx, gguf, ggml, speech-recognition, asr, feature-extraction, endpoints_compatible, license:other |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: es un host de descarga. Cada fichero mantiene intacta la arquitectura y los pesos del modelo upstream (salvo las exportaciones y cuantizaciones int8 declaradas), por lo que la arquitectura varia segun el componente. Parakeet TDT 0.6B v3 usa una arquitectura Token-and-Duration Transducer, un modelo no autorregresivo que predice unidades de texto junto con su duracion, lo que reduce el numero de pasos de decodificacion frente a un transformer encoder-decoder clasico. Canary es un encoder-decoder multitarea (transcripcion y traduccion) en variantes de 180M y 1B. Whisper es un transformer encoder-decoder seq2seq con ventanas de audio de 30 s. GigaAM v4 y Multilingual v2 se exportan en variante RNN-T, mientras que GigaAM v3 se distribuye como export ONNX int8. SenseVoice Small es un encoder no autorregresivo con prediccion de eventos y emociones. Sortformer resuelve la diarizacion de hasta 4 hablantes en streaming y WeSpeaker ResNet34-LM genera embeddings de hablante.

La cuantizacion aplicada varia por fichero: int8 para ONNX (Parakeet v3, Parakeet Ultra, Parakeet japones, GigaAM v3, SenseVoice, Cohere Transcribe 2.0 y 2.0 Nano, Fluid Speech Pro), GGML q4_1 y q5_0 para Whisper medium y large-v3 respectivamente, GGML de precision completa para Whisper small y large-v3-turbo, y ONNX sin cuantizar en los exports de Canary y en el exporter de Cohere. No hay datos en la informacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO de los modelos upstream.

## Capacidades

- Transcripcion de voz a texto (ASR) en tiempo real y offline mediante modelos Parakeet, Canary, Whisper, GigaAM, SenseVoice y Cohere Transcribe 2.0.
- Multilingue segun el modelo elegido: Whisper cubre decenas de idiomas, Parakeet TDT 0.6B v3 y GigaAM Multilingual v2 son multilingues, SenseVoice cubre chino, ingles, japones, coreano y cantonés, Parakeet TDT-CTC 0.6B Japanese esta especializado en japones.
- Deteccion de actividad vocal (VAD) con Silero VAD para segmentar audio y evitar transcripciones vacias.
- Diarizacion de hablantes en streaming de hasta 4 hablantes con NVIDIA Sortformer.
- Extraccion de embeddings de hablante (verificacion de identidad) con WeSpeaker ResNet34-LM.
- Exportaciones cuantizadas int8 y GGML pensadas para inferencia en CPU, con y sin GPU.
- Verificacion de integridad mediante SHA-256 sobre un commit fijado del repositorio.
- No se mencionan capacidades de tool calling, agentes ni razonamiento multi-paso; la pipeline esta orientada exclusivamente a procesamiento de audio.

## Casos de uso

- Aplicacion de escritorio de dictado: TalkBar descarga en el primer arranque el bundle tar.gz adecuado, lo descomprime en el layout de instalacion y ejecuta Whisper small o un Parakeet int8 en local; el modelo ofrece transcripcion offline con verificacion SHA-256 del fichero.
- Transcripcion multilingue de reuniones: combinar Parakeet TDT 0.6B v3 o Whisper large-v3-turbo con Silero VAD para trocear el audio y Sortformer para etiquetar hasta 4 hablantes, generando actas con marcas de participante.
- Atencion al cliente con auditoria de calidad: procesar grabaciones post-llamada en batch con Whisper medium q4_1 o GigaAM y ejecutar diarizacion para evaluar tiempos de respuesta y turnos de palabra.
- Subtitulado de contenido audiovisual: Whisper large-v3 q5_0 produce subtitulos SRT en varios idiomas; la ventaja es que la cuantizacion reduce la huella en disco frente a los pesos de precision completa.
- Pipeline de transcripcion en servidor sin GPU: los exports int8 ONNX de SenseVoice Small o Canary 180M Flash permiten ejecutar la transcripcion por CPU en containers ligeros, evitando coste de GPU y manteniendo los datos en el entorno.
- Verificacion de identidad de hablante: extraer embeddings con WeSpeaker ResNet34-LM sobre las segmentaciones generadas por Silero VAD y Sortformer para autenticar o agrupar voces.
- Busqueda y indexacion de archivos de audio: como el repositorio exporta los ficheros con `feature-extraction` y `endpoints_compatible` en las etiquetas, se puede integrar en el Hub para lanzar la transcripcion via API y almacenar el texto indexado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta el origen de cada fichero, su licencia y el metodo de verificacion; no incluye cifras de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada. Por tamano de los modelos subyacentes, Parakeet TDT 0.6B int8 y SenseVoice Small int8 se ejecutan comodamente en CPU; Whisper medium q4_1 y Whisper large-v3 q5_0 requieren aproximadamente 1-2 GB y 4-6 GB de VRAM respectivamente en GPU, aunque la ficha no aporta medidas oficiales.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA para los modelos Whisper y Canary en precision original; para los exports ONNX int8 basta una CPU moderna o una GPU de entrada.
- Cabe en GPU de consumo: si, los modelos pequenos y cuantizados (Parakeet 0.6B int8, Canary 180M, Silero VAD, SenseVoice Small, Whisper small GGML) entran en tarjetas de 4-8 GB tipo RTX 3050 o RTX 4060; incluso en 2-4 GB para los int8 mas pequenos.
- Opciones de despliegue: ONNX Runtime (exports ONNX), llama.cpp y Ollama para los ficheros GGML de Whisper, sherpa-onnx para SenseVoice y Parakeet, vLLM y TGI no son aplicables al no tratarse de LLM; Cohere Transcribe 2.0 requiere un runner propio de Cohere Labs.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Almacenamiento: el repo completo pesa 14,8 GB, pero cada bundle individual (tar.gz) es mucho menor y se descarga a demanda.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TalkBar/voice-models (parakeet-v3-int8) | 0.6B (int8) | no disponible | no disponible | CC-BY-4.0 | Hub (ONNX int8 bundle) |
| TalkBar/voice-models (whisper-medium-q4_1) | ~764M | 30 s ventana | no disponible | MIT | Hub (GGML q4_1) |
| TalkBar/voice-models (whisper-large-v3-q5_0) | ~1.55B | 30 s ventana | no disponible | MIT | Hub (GGML q5_0) |
| nvidia/parakeet-tdt-0.6b-v3 | 0.6B | no disponible | no disponible | CC-BY-4.0 | Hub |
| openai/whisper-large-v3 | 1.55B | 30 s ventana | no disponible | MIT | Hub |

No se dispone de cifras de benchmarks comparativas en la informacion proporcionada para establecer una comparacion cuantitativa entre estos modelos.

## Limitaciones y advertencias

- No es un modelo unico: cada fichero tiene su propia licencia, y el uso comercial debe revisarse por componente (CC-BY-4.0, MIT, Apache-2.0, FunASR Model License 1.1, NVIDIA Open Model License). La licencia agregada `mixed-per-file` no permite asumir un regimen unico.
- El repo depende de commits fijados de terceros; si un upstream cambia, los bundles solo siguen siendo reproducibles si se mantiene el commit de referencia.
- Las cuantizaciones int8 y q4_1/q5_0 introducen perdida de precision frente a los pesos originales; el WER resultante no esta documentado.
- La mayoria de los modelos estan orientados a transcripcion; no hay capacidades de razonamiento, generacion ni tool calling.
- Riesgo de alucinacion tipico de Whisper en silencios o audio de baja calidad; conviene combinar con Silero VAD.
- No hay datos sobre sesgos conocidos ni sobre rendimiento por idioma en la informacion proporcionada.
- El repositorio no documenta latencia, throughput ni consumo de memoria; debe medirse en el entorno de despliegue.
- El uso en produccion del bundle de SenseVoice depende de cumplir la FunASR Model License 1.1, menos permisiva que MIT o Apache-2.0.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/TalkBar/voice-models
- Licencias por fichero: https://huggingface.co/TalkBar/voice-models#per-file-licenses
- nvidia/parakeet-tdt-0.6b-v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- nvidia/canary-180m-flash: https://huggingface.co/nvidia/canary-180m-flash
- nvidia/canary-1b-v2: https://huggingface.co/nvidia/canary-1b-v2
- OpenAI Whisper: https://github.com/openai/whisper
- GigaAM: https://github.com/salute-developers/GigaAM
- GigaAM-v4: https://huggingface.co/ai-sage/GigaAM-v4
- GigaAM-Multilingual-v2: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Export ONNX GigaAM v4: https://huggingface.co/TypeWhisper/gigaam-v4-onnx
- Export ONNX GigaAM Multilingual v2: https://huggingface.co/TypeWhisper/gigaam-multilingual-v2-onnx
- Silero VAD: https://github.com/snakers4/silero-vad
- WeSpeaker: https://github.com/wenet-e2e/wespeaker
- nvidia/diar_streaming_sortformer_4spk-v2.1: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1
- moondream/parakeet-ultra: https://huggingface.co/moondream/parakeet-ultra
- Export ONNX Parakeet Ultra: https://huggingface.co/Masterx/parakeet-tdt-0.6b-ultra-onnx
- Fluid Speech Pro ONNX: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro-onnx
- nvidia/parakeet-tdt_ctc-0.6b-ja: https://huggingface.co/nvidia/parakeet-tdt_ctc-0.6b-ja
- Export ONNX Parakeet japones: https://huggingface.co/OpenVoiceOS/nvidia-parakeet-tdt_ctc-0.6b-ja-onnx
- onnx-asr: https://github.com/istupakov/onnx-asr
- SenseVoice: https://github.com/FunAudioLLM/SenseVoice
- Export sherpa-onnx de SenseVoice: https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
- CohereLabs/cohere-transcribe-2.0: https://huggingface.co/CohereLabs/cohere-transcribe-2.0
- CohereLabs/cohere-transcribe-2.0-nano: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
