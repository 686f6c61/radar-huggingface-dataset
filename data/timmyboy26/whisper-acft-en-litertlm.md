# timmyboy26/whisper-acft-en-litertlm

## Resumen

ACFT Whisper (English, 10 s window) as LiteRT-LM bundles es un paquete de tres modelos de reconocimiento automatico del habla (ASR) de Whisper, en su variante solo ingles y ajustados con la tecnica ACFT (audio-context fine-tuning) de FUTO. Los desarrolla el usuario timmyboy26 a partir de los checkpoints `futo-org/acft-whisper-{tiny,base,small}.en`, y se empaquetan en formato `.litertlm` para su uso con la tarea `AudioTranscriber` de MediaPipe (LiteRT-LM Omni) en Android. El problema que resuelven es concreto: Whisper estandar codifica siempre una ventana de 30 segundos, de modo que una grabacion de 3 segundos cuesta lo mismo que una de 30; estos checkpoints estan ajustados para funcionar con una ventana corta y los bundles usan 10 segundos.

La relevancia practica esta en el despliegue en dispositivo: los tres ficheros ocupan 60 MB (tiny), 102 MB (base) y 287 MB (small), caben en moviles y tabletas de gama media y se ejecutan en CPU sin acelerador dedicado. En pruebas sobre una Galaxy Tab S9+ (Snapdragon 8 Gen 2), el modelo tiny transcribe un clip de 3 segundos en 0,2 s y uno de 32 segundos en 2,5 a 2,8 s, con una tasa de palabras correctas del 99 al 100 %.

No son modelos de lenguaje generativo sino transcripcion de voz: la arquitectura es el encoder-decoder transformer de Whisper, empaquetado junto con su tokenizador y los metadatos de audio en un unico fichero. La licencia es Apache-2.0 y el idioma soportado, exclusivamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) con ventana de audio de 10 s |
| Parametros totales | No disponible (variantes tiny, base y small de Whisper) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Ventana de audio de 10 000 ms, 80 bins mel, 1000 frames |
| Tipos de cuantizacion | Int8 de rango dinamico (dynamic-range int8) en el grafo TFLite |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.litertlm` (bundle con grafo TFLite int8, tokenizador y metadatos) |

## Arquitectura y entrenamiento

Cada bundle contiene tres secciones construidas con `litert-lm-builder` 0.20.0 (opcion `--weights-in-model-graph`): primero, los metadatos `Speech2TextMetadata` con la configuracion de Whisper (16 kHz, ventana de 10 000 ms, 80 bins mel, 1000 frames, tokens de inicio 50257 y 50362 —`<|startoftranscript|>` y `<|notimestamps|>`— y token de parada 50256); segundo, el tokenizador de Whisper solo ingles (`tokenizer.json` de `openai/whisper-{tiny,base,small}.en`) comprimido con zlib; y tercero, el grafo int8 de rango dinamico de `litert-community/whisper-acft` (revision `f8ab0a0`).

El ajuste ACFT procede de FUTO y parte de los pesos originales de OpenAI Whisper (MIT): el fine-tuning adapta el modelo a una ventana de audio corta en lugar de los 30 segundos estandar. La unica modificacion tecnica introducida en estos bundles es la reordenacion de los indices de entrada de la subgrafo `decode`, que listaba sus entradas en un orden distinto al de la firma (mask, encoder states, tokens en lugar de encoder states, tokens, mask), lo que provocaba el error "Cannot auto-resize tensor args_2" al emparejar buffers con tensores incorrectos. No se modificaron pesos ni operaciones. No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO.

## Capacidades

- Transcripcion de voz a texto en ingles con ventana de audio de 10 segundos.
- Procesamiento de clips de distinta duracion (probado con 3, 13 y 32 segundos) mediante segmentacion en ventanas.
- Salida sin marcas de tiempo (token `<|notimestamps|>` como token de inicio).
- Ejecucion en dispositivo (on-device) en CPU, sin conexion de red.
- Integracion con la tarea `AudioTranscriber` de MediaPipe (`com.google.mediapipe:tasks-audio` 1.2.0 y 1.2.3).
- Soporte de arquitectura automatica (`ModelArchitecture.AUTO`) y seleccion de delegado (CPU).
- No soporta tool calling, function calling, agentes, vision, audio generativo ni razonamiento multi-paso: es un modelo ASR puro.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Dictado por voz en aplicaciones Android: el bundle tiny (60 MB) permite transcribir notas cortas en tiempo casi real (0,2 s para 3 segundos de audio en Snapdragon 8 Gen 2), con una latencia compatible con la escritura por voz interactiva.
- Subtitulado en directo de reuniones o clases: el modelo small (287 MB) mantiene una tasa de palabras correctas del 99 al 100 % y procesa clips de 32 segundos en 15 a 16 segundos, adecuado para transcripcion diferida de segmentos.
- Asistentes de voz sin conexion: al ejecutarse en CPU y sin red, encaja en escenarios de privacidad estricta donde el audio no puede salir del dispositivo.
- Busqueda y indexacion de audio en local: transcripcion de grabaciones de voz almacenadas en el telefono para generar indices de texto consultables.
- Accesibilidad: conversion de voz a texto para personas con dificultades auditivas o motoras en aplicaciones moviles de gama media, como Galaxy A55 (Exynos 1480), donde el tiny tarda 0,36 s en un clip de 3 segundos.
- Integracion en pipelines de agentes moviles: el texto transcrito puede alimentar a un LLM local (por ejemplo, en LLM Hub) para comandos de voz o resumenes, ya que el modelo base y el tiny caben holgadamente en memoria.
- Prototipado rapido en dispositivos de bajo coste: el modelo base (102 MB) ofrece un equilibrio entre precision (97 a 100 % de palabras correctas) y velocidad (0,37 a 0,65 s para 3 segundos en chips Dimensity 9400, Exynos 1480 y Tensor G5).

## Benchmarks y rendimiento

Resultados de transcripcion sobre Galaxy Tab S9+ (Snapdragon 8 Gen 2), CPU, clips de 3, 13 y 32 segundos (tiempo total de transcripcion y porcentaje de palabras correctas):

| Fichero | Clip 3 s | Clip 13 s | Clip 32 s | Palabras correctas |
|---|---|---|---|---|
| `whisper_acft_tiny_en_10s.litertlm` | 0,2 s | 0,8 a 0,9 s | 2,5 a 2,8 s | 99 a 100 % |
| `whisper_acft_base_en_10s.litertlm` | 0,3 a 0,4 s | 1,5 s | 17 s | 97 a 100 % |
| `whisper_acft_small_en_10s.litertlm` | 0,8 a 1,3 s | 4,1 a 4,7 s | 15 a 16 s | 99 a 100 % |

Resultados en otros chips (AWS Device Farm), clip de 3 segundos, 100 % de palabras correctas en todos los casos:

| Fichero | Galaxy Tab S11 (Dimensity 9400) | Galaxy A55 (Exynos 1480) | Pixel 10 (Tensor G5) |
|---|---|---|---|
| `whisper_acft_tiny_en_10s.litertlm` | 0,21 s | 0,36 s | 0,41 s |
| `whisper_acft_base_en_10s.litertlm` | 0,37 s | 0,65 s | 0,55 s |
| `whisper_acft_small_en_10s.litertlm` | 1,0 s | 1,9 s | 1,2 s |

Referencia comparativa: Whisper Tiny int8 estandar con ventana de 30 segundos tardo 0,49 s en un clip de 3 segundos en la Tab S9+. ACFT Tiny en un clip de 13 segundos: 0,78 s en la Tab S11 y 1,3 s en la A55, ambos con el 100 % de palabras correctas. No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K, WER sobre LibriSpeech u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica en el sentido habitual; el modelo corre en CPU en Android. Tamano en disco/memoria: 60 MB (tiny), 102 MB (base) y 287 MB (small).
- GPU recomendadas: no se requiere GPU; las pruebas se hicieron con delegado CPU (`Delegate.CPU`). No hay datos de aceleracion por GPU o NPU.
- Cabe en cualquier movil o tableta Android moderna: probado en Snapdragon 8 Gen 2, Dimensity 9400, Exynos 1480 y Google Tensor G5.
- Opciones de despliegue: MediaPipe `AudioTranscriber` (LiteRT-LM Omni) con `com.google.mediapipe:tasks-audio` 1.2.0 o 1.2.3; integracion mediante LLM Hub. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato.
- Latencia y throughput: de 0,2 s (tiny, clip de 3 s) a 17 s (base, clip de 32 s) segun modelo y dispositivo; en la Tab S9+ con bateria y throttling los tiempos podian multiplicarse varias veces.
- Nota: el modelo base mostro un comportamiento anomalo en el clip de 32 segundos (17 s frente a 15-16 s del small), lo que sugiere una escalabilidad no lineal con la duracion en esa variante.

## Comparativa con modelos similares

| Modelo | Parametros | Ventana de audio | Idiomas | Licencia | Formato / despliegue |
|---|---|---|---|---|---|
| ACFT Whisper tiny/base/small (este) | No disponible (tiny, base, small) | 10 s | Ingles | Apache-2.0 | `.litertlm`, Android on-device |
| Whisper Tiny/Base/Small estandar (OpenAI) | Tiny, base, small | 30 s | Multilingue (variantes .en solo ingles) | MIT | Safetensors, GGUF, TFLite, etc. |
| `litert-community/whisper-acft` | Tiny, base, small | 10 s | Ingles | Apache-2.0 | Grafo TFLite int8 (origen de estos bundles) |
| `futo-org/acft-whisper-{tiny,base,small}.en` | Tiny, base, small | 10 s (ajuste ACFT) | Ingles | Apache-2.0 | Pesos originales de FUTO |

La ventaja frente a Whisper estandar es la ventana corta: en un clip de 3 segundos, ACFT Tiny tardo 0,2 s frente a 0,49 s de Whisper Tiny int8 con ventana de 30 s en el mismo dispositivo. La desventaja es la perdida de multilingueismo y la dependencia del ecosistema LiteRT/MediaPipe en Android. No se dispone de datos de WER comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo ingles: no transcribe otros idiomas, a diferencia de los Whisper multilingues.
- Ventana fija de 10 segundos: los clips mas largos requieren segmentacion externa; el rendimiento en clips de 32 segundos es irregular (el base tardo 17 s frente a 15-16 s del small).
- Riesgo de alucinacion y errores en audio con ruido, acentos no nativos o vocabulario tecnico; no se han publicado tasas de error formales.
- Sesgos: no se documentan evaluaciones de sesgo por acento, genero o dialecto; el entrenamiento de FUTO no detalla la composicion del dataset.
- Dependencia de plataforma: formato `.litertlm` ligado a LiteRT-LM y MediaPipe en Android; no es portable a otros runtimes sin conversion.
- Licencia Apache-2.0 permisiva para uso comercial, pero los pesos derivan de OpenAI Whisper (MIT) y del ajuste de FUTO; conviene conservar las atribuciones indicadas en la model card.
- El bundle incluye una modificacion manual del orden de entradas del subgrafo `decode`; aunque no altera pesos ni operaciones, es un parche especifico de esta publicacion y debe verificarse si se regenera el grafo.
- Rendimiento sensible al throttling termico: en la Tab S9+ con bateria los tiempos podian multiplicarse varias veces.
- Repositorio con 62 descargas y 0 likes: ecosistema pequeno, sin validacion independiente extensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/timmyboy26/whisper-acft-en-litertlm
- Repositorio LLM Hub: https://github.com/timmyy123/LLM-Hub
- ACFT Whisper de FUTO: https://github.com/futo-org/whisper-acft
- Bundles de origen en LiteRT Community: https://huggingface.co/litert-community/whisper-acft
- Conversion TFLite (LiteRT-LM-Unity): https://github.com/Leuconoe/LiteRT-LM-Unity
- Checkpoints base en Hugging Face: https://huggingface.co/futo-org/acft-whisper-base.en
- Whisper original de OpenAI: https://github.com/openai/whisper
