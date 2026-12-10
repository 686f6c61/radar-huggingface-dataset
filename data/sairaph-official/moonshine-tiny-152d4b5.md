# sairaph-official/moonshine-tiny-152d4b5

## Resumen

Moonshine-tiny es un modelo de reconocimiento automatico del habla (ASR) de tipo encoder-decoder con 27 millones de parametros, desarrollado originalmente por Moonshine AI (antes Useful Sensors) y presentado en el paper "Moonshine: Speech Recognition for Live Transcription and Voice Commands" (arXiv:2410.15608). Esta ficha concreta corresponde a una copia sin modificar del paquete publicado por `litert-community`, reempaquetado por `sairaph-official` para su uso en la aplicacion ASR Server.

El modelo esta empaquetado como un bundle autocontenido `.litertlm` de 29,7 MB para LiteRT-LM Omni, el runtime de inferencia on-device de Google que funciona en Android, iOS, macOS, Linux y C++. Incluye el encoder-decoder cuantizado a INT8, el front-end convolucional de audio en grafo, el tokenizador BPE de 32.768 tokens y los metadatos `Speech2TextMetadata`, sin necesidad de Python ni de red en tiempo de ejecucion.

Su relevancia radica en el despliegue: es el modelo de speech-to-text mas pequeno del ecosistema LiteRT-LM Omni, con soporte para streaming mediante ventanas deslizantes de 5 segundos y variantes AOT compiladas para NPU de Qualcomm Snapdragon y MediaTek Dimensity. Esta orientado exclusivamente al ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder con front-end convolucional de audio en grafo |
| Parametros totales | 27 M (aprox.) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventanas de audio de 5 s (entrada `[1, 80000]` float32 a 16 kHz) |
| Tipos de cuantizacion | INT8 (encoder-decoder), FP32 (variante sin cuantizar), dynamic-range INT8 (decoder en `.tflite`) |
| Idiomas soportados | ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | `.litertlm`, `.tflite` (FP32, INT8 y variantes NPU AOT por SoC) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer encoder-decoder con 27 M de parametros. Una innovacion destacable es que el front-end de audio esta integrado directamente en el grafo TFLite `encode`: acepta la forma de onda cruda a 16 kHz (`[1, 80000]` float32 por ventana de 5 s) y realiza internamente la conversion, de modo que no se necesita calcular STFT ni mel-espectrogramas de forma externa. El bundle incluye un tokenizador BPE de Hugging Face de 32.768 tokens.

Para audio de longitud arbitraria, el modelo emplea ventanas deslizantes de 5 segundos con solapamiento configurable (`overlap_ratio` entre 0,4 y 0,75) y alineacion de costuras entre ventanas. El paquete `.litertlm` agrega el grafo `.tflite`, el tokenizador comprimido y el protobuf `Speech2TextMetadata` en un unico archivo. No se dispone en la informacion proporcionada de detalles sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO.

## Capacidades

- Transcripcion de voz a texto en ingles con puntuacion y capitalizacion automaticas.
- Entrada de forma de onda cruda a 16 kHz, sin preprocesado externo de mel-espectrogramas.
- Streaming de audio de duracion arbitraria mediante ventanas de 5 s con solapamiento configurable y alineacion entre ventanas.
- Emision de segmentos de transcripcion confirmados y no confirmados en tiempo real.
- Ejecucion totalmente on-device, sin Python ni conexion de red.
- Despliegue en Android, iOS, macOS, Linux y C++ mediante LiteRT-LM Omni (`OmniEngine` / `omni_runner`).
- Aceleracion en NPU mediante variantes AOT compiladas para SoC Qualcomm Snapdragon y MediaTek Dimensity.
- No soporta vision, audio generativo, tool calling ni razonamiento multi-paso: es un modelo ASR puro.

## Casos de uso

- Transcripcion en vivo en aplicaciones moviles: el modelo procesa audio en ventanas de 5 s con solapamiento y emite segmentos confirmados y no confirmados, lo que permite mostrar subtitulos en tiempo real en Android o iOS sin conexion.
- Comandos de voz on-device: con solo 29,7 MB, puede integrarse en asistentes embebidos que necesitan reconocer frases cortas en ingles sin enviar audio a la nube, reduciendo latencia y preservando la privacidad.
- Subtitulado de reuniones o grabaciones: la alineacion de costuras entre ventanas permite transcribir audio de duracion arbitraria con puntuacion y capitalizacion automaticas.
- Aplicaciones de accesibilidad: transcripcion local para personas con dificultades auditivas en dispositivos de gama media, gracias a las variantes NPU compiladas para Snapdragon y Dimensity.
- Procesamiento por lotes en servidores Linux: mediante `omni_runner` y WAV de cualquier frecuencia de muestreo (remuestreado automatico a 16 kHz mono), se pueden transcribir archivos con salida a stdout o `--output_path`.
- Integracion en pipelines C++ nativos: el bundle `.litertlm` y el runtime LiteRT-LM permiten incorporar ASR en aplicaciones de escritorio o sistemas embebidos sin dependencias de Python.
- Prototipado rapido: el runner descarga automaticamente `moonshine_tiny_5s_i8.litertlm` si se pasa `--model_name=moonshine-tiny`, lo que simplifica la evaluacion inicial.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el bundle INT8 `.litertlm` ocupa 29,7 MB; la variante `.tflite` INT8 51,9 MB; FP32 109 MB; variantes NPU AOT entre 77 y 102 MB.
- GPU recomendadas: el bundle `.litertlm` se ejecuta en CPU/GPU con `--backend=cpu` recomendado; las variantes FP32 `.tflite` admiten CPU/GPU.
- Cabe en cualquier dispositivo consumer: moviles Android/iOS, macOS, Linux y sistemas C++; no requiere GPU dedicada.
- Aceleracion NPU: variantes AOT para Qualcomm Snapdragon (`SM8450`, `SM8550`, `SM8650`, `SM8750`, `SM8850`, `SA8255`, `SA8295`) y MediaTek Dimensity (`MT6877`, `MT6878`, `MT6879`, `MT6897`, `MT6983`, `MT6985`, `MT6989`, `MT6991`, `MT6993`, `MT8171`, `MT8188`, `MT8189`).
- Opciones de despliegue: LiteRT-LM Omni (`OmniEngine` / `omni_runner`) y LiteRT standalone (`.tflite` con Python). El runner se compila con Bazel (`//omni:omni_runner`), con configuracion `--config=android_arm64` para Android (requiere `ANDROID_NDK_HOME`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/ventana | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Moonshine-tiny (esta ficha) | 27 M | ventanas de 5 s | en | MIT | `.litertlm`, `.tflite` |
| Moonshine-tiny original (`UsefulSensors`) | 27 M | ventanas de 5 s | en | MIT | pesos originales (no disponible el detalle) |
| Whisper tiny | no disponible en la informacion | no disponible | multilingue | MIT | no disponible |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles (`en`); no es multilingue.
- Es un modelo ASR puro: no genera texto libre, no razona y no soporta tool calling.
- Ventana de audio fija de 5 s por inferencia; el audio largo depende de la logica de ventanas deslizantes y alineacion de costuras del runtime.
- Riesgo de errores de transcripcion en audio con ruido, acentos no estandar o vocabulario tecnico, inherente a un modelo de 27 M de parametros.
- No se han publicado datos de sesgo ni evaluaciones de robustez en la informacion disponible.
- La licencia MIT permite uso comercial, pero se debe mantener la atribucion a los autores originales (Moonshine AI / Useful Sensors) y a `litert-community`.
- Esta copia es byte-identica al original `litert-community/moonshine-tiny` en el commit `152d4b5`; solo se anadio una nota en el README. Cualquier problema de integridad debe verificarse contra el repositorio original.
- El bundle `.litertlm` requiere LiteRT-LM Omni; el `.tflite` standalone requiere cargar `tokenizer.json` desde el repositorio upstream.

## Enlaces

- Hugging Face (esta copia): https://huggingface.co/sairaph-official/moonshine-tiny-152d4b5
- Repositorio original empaquetado: https://huggingface.co/litert-community/moonshine-tiny/tree/152d4b5527c532b79cf264a6cf414b7a07978c0b
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny
- Paper: https://arxiv.org/abs/2410.15608
- LiteRT-LM Omni: https://github.com/google-ai-edge/LiteRT-LM/tree/main/omni
- LiteRT: https://github.com/google-ai-edge/LiteRT
- Guia de compilacion LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/blob/main/docs/getting-started/build-and-run.md
- LiteRT en Google AI Edge: https://ai.google.dev/edge/litert
