# TalkBar/voice-models

## Resumen

TalkBar/voice-models no es un modelo de lenguaje propiamente dicho, sino un repositorio de distribucion (download host) que empaqueta y sirve los pesos de reconocimiento automatico del habla (ASR) que utiliza la aplicacion de escritorio TalkBar. Cada archivo del repositorio es un reempaquetado byte-exacto de un modelo upstream cuya licencia permite redistribucion, ya sea como bundle tar.gz con la disposicion de instalacion de la app o como el archivo original sin modificar. El repositorio incluye 566.703.104 parametros en safetensors segun los metadatos de Hugging Face, aunque el contenido real es un conjunto heterogeneo de exportaciones ONNX, conversiones GGML y cuantizaciones de modelos de distintos autores.

El catalogo cubre las principales familias de ASR open source: NVIDIA Parakeet TDT 0.6B v3 y sus variantes (japones, Ultra, Fluid Speech Pro), NVIDIA Canary 180M Flash y Canary 1B v2, OpenAI Whisper en versiones small, medium, large-v3 y large-v3-turbo, GigaAM v3 y v4 de SberDevices, SenseVoice Small de Alibaba, ademas de componentes auxiliares como Silero VAD para deteccion de actividad de voz, WeSpeaker ResNet34-LM para embeddings de hablante y el diarizador streaming Sortformer 4spk v2.1 de NVIDIA.

Su relevancia es practica: ofrece un punto unico de descarga con verificacion SHA-256 y commit fijado para integrar ASR, VAD y diarizacion en aplicaciones de escritorio sin tener que rastrear decenas de repositorios upstream. La licencia es mixta por archivo (mixed-per-file), por lo que cada componente conserva la licencia de su modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Conjunto heterogeneo: TDT (Parakeet), RNN-T (GigaAM v4), CTC/attention encoder-decoder (Canary), transformer encoder-decoder (Whisper), SenseVoice, Sortformer (diarizacion), ResNet34 (embeddings de hablante), VAD (Silero) |
| Parametros totales | 566.703.104 (safetensors declarados); el repo contiene multiples modelos de distintos tamanos |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelos de audio; ventanas tipicas de 30 s en Whisper, no especificado para el resto) |
| Tipos de cuantizacion | int8 (ONNX), q4_1 y q5_0 (GGML), float sin cuantizar en algunos componentes |
| Idiomas soportados | no disponible de forma agregada; por componente: Parakeet v3 multilingue europeo, Parakeet ja para japones, SenseVoice zh/en/ja/ko/yue, GigaAM Multilingual v2, Whisper multilingue |
| Licencia | mixed-per-file (CC-BY-4.0, MIT, Apache-2.0, NVIDIA Open Model License, FunASR Model License 1.1) |
| Formato de pesos | ONNX, GGML, tar.gz (bundles ONNX), safetensors (metadatos) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: agrega artefactos ya entrenados por terceros. La diversidad arquitectonica es amplia. Parakeet TDT 0.6B v3 emplea Token-and-Duration Transducer, una variante de transducer que predice conjuntamente tokens y duraciones, lo que acelera la decodificacion. GigaAM v4 usa RNN-T exportado a ONNX. Canary combina encoder FastConformer con decoder transformer y soporta traduccion y transcripcion. Whisper es un transformer encoder-decoder entrenado con 680.000 horas de audio supervisado debilmente. SenseVoice Small es un modelo no autorregresivo de FunASR optimizado para baja latencia. Sortformer resuelve diarizacion de hablantes en streaming para hasta cuatro hablantes. Silero VAD y WeSpeaker ResNet34-LM cubren deteccion de voz y embeddings de hablante respectivamente.

No hay informacion en la model card sobre volumen de datos de entrenamiento, composicion del dataset ni procesos de RLHF o DPO, ya que el autor del repositorio solo redistribuye pesos. Las unicas transformaciones aplicadas son cuantizacion, conversion de formato y empaquetado en archivo; no se modifican pesos. La integridad se garantiza mediante SHA-256 y descarga en un commit fijado.

## Capacidades

- Transcripcion de voz a texto (ASR) en multiples idiomas segun el componente elegido.
- Deteccion de actividad de voz (VAD) con Silero para segmentar audio antes de transcribir.
- Diarizacion de hablantes en streaming para hasta cuatro hablantes con Sortformer.
- Extraccion de embeddings de hablante para verificacion o identificacion con WeSpeaker ResNet34-LM.
- Soporte multilingue parcial: japones (Parakeet ja), chino/ingles/japones/coreano/cantonés (SenseVoice), multilingue europeo (Parakeet v3), multilingue general (Whisper, GigaAM Multilingual v2).
- Ejecucion en CPU y GPU mediante ONNX Runtime o llama.cpp/whisper.cpp segun el formato.
- No incluye generacion de texto, razonamiento, codigo, vision ni tool calling: es exclusivamente un conjunto de modelos de audio.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: integrar Whisper large-v3-turbo en GGML con whisper.cpp para transcripcion local en tiempo casi real sin enviar audio a la nube.
- Subtitulado automatico de reuniones: combinar Silero VAD para segmentar, Parakeet TDT 0.6B v3 para transcribir y Sortformer para atribuir cada intervencion a un hablante.
- Transcripcion de contenido en japones: usar parakeet/ja-int8 con ONNX Runtime para audio en japones con latencia baja gracias a la decodificacion TDT.
- Analisis de llamadas de atencion al cliente en castellano y otros idiomas europeos: GigaAM Multilingual v2 o Whisper medium cuantizado a q4_1 para procesar lotes en CPU.
- Verificacion de identidad por voz: extraer embeddings con WeSpeaker ResNet34-LM y comparar con una base de referencia para autenticacion ligera.
- Transcripcion multilingue de contenido audiovisual (zh/en/ja/ko/yue): SenseVoice Small int8 con sherpa-onnx para pipelines de bajo coste en CPU.
- Prototipado rapido de pipelines ASR: descargar bundles ONNX ya empaquetados y verificar SHA-256 para garantizar reproducibilidad en CI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta integridad (bytes y SHA-256) y licencias por archivo, no metricas de WER, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada: no disponible de forma agregada; depende del componente. Whisper large-v3-turbo en GGML ronda 1,6 GB en disco; Whisper medium q4_1 unos 492 MB; Parakeet v3 int8 unos 479 MB; Canary 180M Flash es el mas ligero.
- GPU recomendadas: cualquier GPU con soporte CUDA para ONNX Runtime o whisper.cpp; para los modelos int8 pequenos basta CPU moderna.
- Cabe en GPU consumer: si, practicamente todos los componentes caben en GPUs de 4-8 GB; los modelos int8 y GGML q4/q5 estan pensados para ejecucion en CPU.
- Opciones de despliegue: ONNX Runtime, sherpa-onnx, whisper.cpp/llama.cpp (para GGML), y cualquier runtime compatible con los formatos incluidos.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TalkBar/voice-models (agregado) | 566 M (declarados) | variable por componente | multiple | mixed-per-file | Hugging Face |
| openai/whisper-large-v3 | 1.550 M | 30 s por ventana | multilingue | MIT | Hugging Face, GitHub |
| nvidia/parakeet-tdt-0.6b-v3 | 600 M | no disponible | multilingue europeo | CC-BY-4.0 | Hugging Face |
| FunAudioLLM/SenseVoiceSmall | no disponible | no disponible | zh/en/ja/ko/yue | FunASR Model License 1.1 | GitHub, Hugging Face |

La comparativa es aproximada porque el repositorio agrega varios modelos de categorias distintas; no existe un unico modelo "TalkBar" con el que comparar de forma directa.

## Limitaciones y advertencias

- No es un modelo entrenado por TalkBar: cualquier limitacion de sesgo, alucinacion o idioma proviene de los modelos upstream y debe consultarse en sus model cards originales.
- La licencia es mixta por archivo; el uso comercial requiere revisar cada componente (CC-BY-4.0 exige atribucion, FunASR Model License 1.1 tiene condiciones propias, NVIDIA Open Model License aplica a Sortformer).
- El repositorio no documenta idiomas soportados de forma agregada ni metricas de calidad; es responsabilidad del integrador validar cada componente.
- Los modelos ASR pueden alucinar texto en segmentos de silencio o ruido, especialmente Whisper.
- La cuantizacion int8 y q4/q5 puede degradar ligeramente la precision respecto a los pesos originales.
- El tamano del repo (11,6 GB) implica descargas voluminosas; conviene seleccionar solo los archivos necesarios.
- No hay garantia de soporte a largo plazo por parte del autor; la app fija commits concretos, pero el repositorio podria cambiar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TalkBar/voice-models
- NVIDIA Parakeet TDT 0.6B v3: https://huggingface.co/nvidia/parakeet-tdt-0.6b-v3
- OpenAI Whisper: https://github.com/openai/whisper
- GigaAM (salute-developers): https://github.com/salute-developers/GigaAM
- NVIDIA Canary 180M Flash: https://huggingface.co/nvidia/canary-180m-flash
- NVIDIA Canary 1B v2: https://huggingface.co/nvidia/canary-1b-v2
- Silero VAD: https://github.com/snakers4/silero-vad
- WeSpeaker: https://github.com/wenet-e2e/wespeaker
- NVIDIA Sortformer 4spk v2.1: https://huggingface.co/nvidia/diar_streaming_sortformer_4spk-v2.1
- GigaAM v4: https://huggingface.co/ai-sage/GigaAM-v4
- GigaAM Multilingual v2: https://huggingface.co/ai-sage/GigaAM-Multilingual-v2
- Parakeet Ultra (Moondream): https://huggingface.co/moondream/parakeet-ultra
- Fluid Speech Pro ONNX: https://huggingface.co/FluidVoice-Labs/fluid-speech-pro-onnx
- Parakeet TDT-CTC 0.6B japones: https://huggingface.co/nvidia/parakeet-tdt_ctc-0.6b-ja
- SenseVoice: https://github.com/FunAudioLLM/SenseVoice
- sherpa-onnx SenseVoice export: https://huggingface.co/csukuangfj/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17
- onnx-asr: https://github.com/istupakov/onnx-asr
