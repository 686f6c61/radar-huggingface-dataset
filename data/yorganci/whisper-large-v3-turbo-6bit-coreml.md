# yorganci/whisper-large-v3-turbo-6bit-coreml

## Resumen

whisper-large-v3-turbo-6bit-coreml es una conversión a Core ML del modelo de reconocimiento automático del habla (ASR) openai/whisper-large-v3-turbo, publicada por el desarrollador yorganci dentro del proyecto transcribe. El paquete compila los pesos originales de Whisper en cuatro submodelos Core ML (frontend, encoder, decoder y prompt) y los ejecuta mayoritariamente sobre la Neural Engine de los chips Apple Silicon, con el encoder y el decoder cuantizados a 6 bits mediante paletas k-means por tensor.

El modelo resuelve el problema de desplegar Whisper large-v3-turbo de forma local y eficiente en Macs con macOS 15.0 o superior, sin depender de frameworks de inferencia genéricos como PyTorch o llama.cpp. El paquete ocupa 697 MiB en 21 ficheros, frente a los aproximadamente 1,6 GB de los pesos originales en float16, gracias a la compresión de pesos del encoder, decoder y prompt.

Es relevante para desarrolladores que quieran integrar transcripción multilingüe en aplicaciones nativas de Apple con latencia baja y consumo controlado, usando el crate de Rust transcribe-model-darwin. La licencia es MIT, heredada de OpenAI Whisper, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper large-v3-turbo), empaquetado como Core ML |
| Parametros totales | no disponible (el modelo base large-v3-turbo tiene 809 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos por ventana de audio (ventanas multiples con marcas de tiempo en modo long-form) |
| Tipos de cuantizacion | 6 bits con paletas k-means por tensor (encoder, decoder, prompt); frontend sin comprimir en float32 |
| Idiomas soportados | 100 idiomas, incluidos es, en, de, fr, ja, zh, ar, hi, ru, pt, entre otros |
| Licencia | MIT |
| Formato de pesos | Core ML (paquete de modelos compilados con manifest.json y SHA-256 por fichero) |

Otros datos: tamano del repo 0,8 GB (697 MiB en 21 ficheros), requiere macOS 15.0 en Apple Silicon, construido con transcribe-models 0.0.1 (commit ff6f176) y coremltools 9.0.

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer encoder-decoder de Whisper large-v3-turbo de OpenAI, una variante destilada de large-v3 con 4 capas de decoder en lugar de 32, lo que reduce la latencia de decodificacion manteniendo la calidad del encoder. El paquete Core ML divide el modelo en cuatro submodelos: frontend (procesamiento de audio en CPU, con constantes en float32), encoder (CPU y Neural Engine, 6 bits), decoder (CPU y Neural Engine, 6 bits) y prompt (CPU y Neural Engine, 6 bits). El encoder expone tres funciones segun la longitud de audio (160.000, 320.000 y 480.000 muestras).

No se ha realizado entrenamiento adicional: es una conversion de los pesos originales publicados por OpenAI (large-v3-turbo.pt). La innovacion tecnica principal es la compresion de pesos mediante paletas k-means de 6 bits por tensor, que reduce el tamano del paquete a 697 MiB y permite ejecutar la mayor parte del calculo en la Neural Engine. La primera carga compila los modelos para la Neural Engine (de segundos a un par de minutos) y las cargas posteriores son rapidas.

## Capacidades

- Transcripcion de voz a texto en 100 idiomas, con deteccion automatica de idioma.
- Procesamiento de audio en ventanas de 30 segundos y modo long-form con marcas de tiempo para clips mas largos.
- Salida con marcas de tiempo a nivel de segmento en modo long-form.
- Ejecucion local en Apple Silicon, mayoritariamente en la Neural Engine, con fallback a CPU.
- Integracion via el crate de Rust transcribe-model-darwin (AnyModel::load) y la API transcribe_core.
- Verificacion de integridad de ficheros mediante manifest.json con tamanos y SHA-256.
- No soporta tool calling, agentes ni generacion de texto general: es exclusivamente un modelo ASR.

## Casos de uso

- Transcripcion de reuniones en local: una app de macOS puede cargar el paquete y transcribir grabaciones de audio con marcas de tiempo, sin enviar datos a la nube, aprovechando la Neural Engine para reducir consumo.
- Subtitulado de video en aplicaciones de edicion: el modo long-form con marcas de tiempo permite generar subtitulos sincronizados para clips de varios minutos en 100 idiomas.
- Dictado por voz en apps nativas: la latencia baja de la Neural Engine y el decoder reducido de large-v3-turbo lo hacen adecuado para dictado en tiempo casi real en un Mac.
- Notas de voz y podcasts: transcripcion por lotes de ficheros de audio largos en un pipeline local, con verificacion de integridad de los modelos mediante SHA-256.
- Accesibilidad: conversion de audio a texto para personas con discapacidad auditiva en aplicaciones de escritorio, con soporte multilingue amplio.
- Investigacion en ASR: banco de pruebas para evaluar el rendimiento de Whisper cuantizado a 6 bits en Neural Engine frente a otras plataformas (CUDA, CPU), usando transcribe-eval.
- Herramientas CLI y servicios locales: integracion en utilidades de linea de comandos o demonios de macOS escritos en Rust que necesiten transcripcion sin dependencias de Python.

## Benchmarks y rendimiento

Resultados publicados por el autor con transcribe-eval en un Apple M4 (tasa de error: caracteres para japones, palabras para el resto):

| Conjunto | Tasa de error | Sustituciones | Deleciones | Inserciones | Unidades de referencia |
|---|---|---|---|---|---|
| LibriSpeech test-clean, 20 utterances | 1,20 % | 3 | 1 | 2 | 500 |
| LibriSpeech test-clean, clip de 62 s, long-form con marcas de tiempo | 1,41 % | 2 | 0 | 0 | 142 |
| FLEURS de, 10 utterances | 3,79 % | 4 | 1 | 3 | 211 |
| FLEURS fr, 10 utterances | 10,32 % | 5 | 2 | 19 | 252 |
| FLEURS es, 10 utterances | 5,08 % | 7 | 3 | 3 | 256 |
| FLEURS ja, 10 utterances | 3,46 % | 12 | 3 | 1 | 462 |

No se han publicado comparaciones directas con el modelo original en float16 ni con otras conversiones en la informacion disponible.

## Requisitos de hardware

- Plataforma: exclusivamente Apple Silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra) con macOS 15.0 o superior.
- VRAM: no aplica; usa memoria unificada del SoC. El paquete ocupa 697 MiB en disco y la carga en memoria es del mismo orden.
- GPU/NPU: Neural Engine para encoder, decoder y prompt; CPU para el frontend.
- No es compatible con GPUs NVIDIA, AMD ni con CPU x86.
- Despliegue: crate de Rust transcribe-model-darwin y transcribe_core; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia: no se publican cifras de throughput; la primera carga compila los modelos para la Neural Engine (de segundos a un par de minutos).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Plataforma |
|---|---|---|---|---|---|
| whisper-large-v3-turbo-6bit-coreml | 809 M (base) | 30 s por ventana | 100 | MIT | Apple Silicon (Core ML) |
| openai/whisper-large-v3-turbo | 809 M | 30 s por ventana | 100 | MIT | Multiplataforma (PyTorch) |
| openai/whisper-large-v3 | 1.550 M | 30 s por ventana | 100 | MIT | Multiplataforma (PyTorch) |
| whisper-large-v3-turbo (otras conversiones GGUF/MLX) | 809 M | 30 s por ventana | 100 | MIT | CPU/GPU generica o Apple Silicon (MLX) |

La ventaja principal de esta conversion es el despliegue nativo en Neural Engine con un paquete compacto de 697 MiB; su limitacion es la dependencia exclusiva de macOS 15.0 en Apple Silicon.

## Limitaciones y advertencias

- Solo funciona en Apple Silicon con macOS 15.0 o superior; no hay version para otras plataformas.
- La cuantizacion a 6 bits puede degradar ligeramente la precision frente a los pesos originales en float16; el autor no publica una comparacion directa con el modelo base.
- Los errores en FLEURS fr (10,32 %) y FLEURS es (5,08 %) son relativamente altos, aunque la muestra es pequena (10 utterances por idioma).
- Riesgo de alucinacion tipico de Whisper en audio con ruido, silencios largos o habla no nativa.
- Ventana de contexto de 30 segundos: los audios largos requieren el modo long-form con marcas de tiempo, que puede introducir errores en las fronteras de segmento.
- El rendimiento varia segun el idioma y el acento; los datos de evaluacion solo cubren en, de, fr, es y ja.
- La primera carga compila los modelos y puede tardar hasta un par de minutos.
- Licencia MIT heredada de OpenAI Whisper: permite uso comercial, pero conviene conservar el aviso de licencia y el NOTICE del paquete.
- Depende del crate transcribe-model-darwin, en version 0.0.1, por lo que la API puede cambiar.

## Enlaces

- Hugging Face: https://huggingface.co/yorganci/whisper-large-v3-turbo-6bit-coreml
- Modelo base: https://huggingface.co/openai/whisper-large-v3-turbo
- Repositorio transcribe: https://github.com/atahanyorganci/transcribe
- Repositorio OpenAI Whisper: https://github.com/openai/whisper
- Pesos originales: https://openaipublic.azureedge.net/main/whisper/models/aff26ae408abcba5fbf8813c21e62b0941638c5f6eebfb145be0c9839262a19a/large-v3-turbo.pt
