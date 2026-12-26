# RAWfuture/whisper-cz-max-rawcorder

## Resumen

RAWfuture/whisper-cz-max-rawcorder es un repositorio de conversiones cuantizadas del modelo checo Whisper Large v3 CZ MAX (desarrollado por Libor Kovář, twobe3), un fine-tune de OpenAI Whisper large-v3 especializado en reconocimiento automático de voz en checo. RAWfuture (RAW Future s.r.o.) publica estas conversiones en formatos ejecutables en dispositivo para su aplicación gratuita de dictado Rawcorder, sin reentrenar los pesos originales.

El repositorio ofrece dos variantes: un archivo ggml cuantizado en q5_0 (1.081.140.203 bytes) para whisper.cpp en Android, y un paquete CoreML con palettizacion mixta de 4 bits (888.743.000 bytes) para WhisperKit en iPhone con Neural Engine. Ambas derivan del `model.safetensors` FP32 de la revision `139785bc50151e143287a9963bee7274109ca3d1` del modelo base.

Su relevancia radica en que demuestra que un fine-tune especializado en checo supera de forma consistente al Whisper large-v3 original y a la variante turbo en la tarea de transcripcion checa (WER de 7,08 % frente a 10,67 % en FLEURS cs_cz con whisper.cpp q5_0), manteniendo un tamano viable para inferencia local en movil.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper) |
| Parametros totales | no disponible (derivado de Whisper large-v3) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 30 segundos por ventana (posiciones decodificadas hasta 224 con prompt) |
| Tipos de cuantizacion | ggml q5_0; CoreML mixed-bit palettization de 4 bits (con una capa en 6 bits) |
| Idiomas soportados | cs (checo) |
| Licencia | whisper-cz-max-1.0 (licencia personalizada, no comercial sin permiso para producto de pago) |
| Formato de pesos | ggml (.bin) y CoreML (paquete de modelos) |

## Arquitectura y entrenamiento

El modelo subyacente es un fine-tune de OpenAI Whisper large-v3 para checo, con arquitectura transformer encoder-decoder estandar de Whisper. Este repositorio no reentrena los pesos: aplica unicamente conversiones de formato y cuantizacion.

Para la variante ggml q5_0: conversion de pesos FP32 safetensors a ggml f16 segun el script `convert-h5-to-ggml.py` de whisper.cpp 1.9.5 (pesos bidimensionales en f16; tensores unidimensionales, biases de convolucion y embeddings posicionales permanecen en FP32), seguida de cuantizacion con `whisper-quantize` de whisper.cpp 1.9.1. Los filtros mel y la tabla de tokens proceden del archivo ggml oficial de large-v3, coincidiendo con el tokenizer de CZ MAX (verificado, 50.257 tokens).

Para la variante CoreML: conversion con whisperkittools 0.4.2 (coremltools 9.0, torch 2.5.0) usando `whisperkit-generate-model --generate-quantized-variants --allowed-nbits 4 --allowed-nbits 6 --allowed-nbits 8`, con palettizacion mixta por sensibilidad de capa: encoder completo en 4 bits (194 capas), decoder en 4 bits (319 capas) salvo `layers.16.encoder_attn.o_proj` en 6 bits, con computo en float16. Los `config.json` y `generation_config.json` se heredan sin cambios del repositorio original.

## Capacidades

- Reconocimiento automatico de voz (ASR) en checo, optimizado para dictado y transcripcion.
- Transcripcion con marcas de tiempo (aunque el modelo se entreno sin ellas; ver limitaciones).
- Ejecucion en dispositivo: Android via whisper.cpp (ggml) e iPhone via WhisperKit con Neural Engine.
- Deteccion automatica de idioma limitada al checo (modelo monolingue).
- Decodificacion greedy en los ajustes de la aplicacion Rawcorder.
- Sin vision, audio mas alla de ASR ni tool calling (tarea unicamente de transcripcion).

## Casos de uso

- Dictado en aplicaciones moviles: integracion en apps de escritura por voz (Rawcorder es el caso real), aprovechando el formato CoreML para iPhone y ggml para Android con latencia local.
- Transcripcion de notas de voz en Android: el archivo ggml q5_0 se ejecuta con whisper.cpp en dispositivos con recursos moderados sin conexion.
- Subtitulado o transcripcion de reuniones en checo: WER de 7,08 % en FLEURS con whisper.cpp, con segmentacion en bloques de hasta 30 segundos.
- Procesamiento de audio archivistico en checo: transcripcion por lotes en servidor con whisper.cpp, dividiendo grabaciones largas en pausas.
- Inteligencia de reuniones offline: combinacion de WhisperKit en Mac (M2 Max) con Neural Engine y postprocesado ligero para corregir espaciados.
- Asistencia a personas con discapacidad en Windows/Android/iOS: aplicacion gratuita (la licencia permite uso gratuito en apps publicas) sin envio de audio a la nube.

## Benchmarks y rendimiento

Resultados en la suite Google FLEURS cs_cz (723 grabaciones), whisper.cpp 1.9.1, todos en q5_0, greedy, idioma cs, marcas de tiempo activas. WER en minusculas y sin puntuacion:

| Modelo (ggml q5_0) | WER | CER |
|---|---:|---:|
| whisper large-v3-turbo | 11,93 % | 3,28 % |
| whisper large-v3 | 10,67 % | 3,16 % |
| CZ MAX (este conversion) | 7,08 % | 2,54 % |

Resultados con WhisperKit 1.1.1 en Neural Engine (Mac M2 Max), mismos parametros:

| Modelo (WhisperKit) | WER | CER |
|---|---:|---:|
| openai_whisper-large-v3-v20240930_626MB (turbo) | 13,54 % | 4,13 % |
| CZ MAX 888 MB (este conversion), sin marcas de tiempo, por bloques | 9,42 % | 3,31 % |

Grabaciones largas (12 archivos de ~3 minutos con 338 frases FLEURS):

| Modelo | WER |
|---|---:|
| whisper.cpp turbo q5_0, segmentos hasta 28 s | 12,2 % |
| whisper.cpp CZ MAX q5_0, segmentos hasta 28 s | 8,9 % |
| WhisperKit turbo 626 MB | 13,7 % |
| WhisperKit CZ MAX 888 MB, sin marcas de tiempo, por bloques | 11,0 % |

## Requisitos de hardware

- ggml q5_0 (1.081 MB): ejecutable en CPU/GPU movil con whisper.cpp; sin necesidad de GPU dedicada.
- CoreML 4 bits (888 MB): pensado para Neural Engine de iPhone y Apple Silicon (medido en Mac M2 Max).
- Cabida en GPU de consumo: si, por el tamano reducido tras cuantizacion; no hay datos de VRAM minima publicados.
- Despliegue: whisper.cpp (Android/servidor), WhisperKit (iOS/macOS). No aplica vLLM ni TGI (es un modelo ASR, no LLM).
- Latencia y throughput: no disponibles numericamente; la ejecucion es local con decodificacion greedy.

## Comparativa con modelos similares

| Modelo | Contexto | WER checo (FLEURS, q5_0) | Licencia | Disponibilidad |
|---|---|---|---|---|
| whisper-large-v3-turbo | 30 s | 11,93 % | MIT | OpenAI / Hugging Face |
| whisper-large-v3 | 30 s | 10,67 % | MIT | OpenAI / Hugging Face |
| CZ MAX (este conversion) | 30 s | 7,08 % | whisper-cz-max-1.0 | RAWfuture / Hugging Face |
| WhisperKit turbo 626 MB | 30 s | 13,54 % (WhisperKit) | MIT | argmaxinc / Hugging Face |

## Limitaciones y advertencias

- El conjunto de entrenamiento de CZ MAX incluye la particion de entrenamiento de FLEURS; las grabaciones de prueba son distintas, pero del mismo tipo, por lo que la mejora en otros dominios acusticos puede ser menor.
- El modelo se entreno sin marcas de tiempo: en whisper.cpp, con segmentos de mas de 30 s, se omiten partes del texto; en WhisperKit, con marcas de tiempo puede cortar palabras (7 de 723 frases), por lo que se recomienda `withoutTimestamps: true`.
- En WhisperKit sin marcas de tiempo cada ventana decodifica hasta 224 posiciones incluyendo prompt; conviene segmentar en bloques de ~(218 - tokens de prompt) / 8 segundos (unos 27 s sin prompt) y desactivar `firstTokenLogProbThreshold` (`nil`).
- El modelo ocasionalmente genera inicios de frase sin espacio ("pais.Durante"); corregible en postprocesado.
- Licencia whisper-cz-max-1.0: uso, modificacion y distribucion gratuitos permitidos, incluso en apps publicas gratuitas; requiere permiso previo por escrito del autor original para producto de pago donde la transcripcion sea el valor principal (RAW Future no puede conceder esa excepcion).
- Modelo monolingue (solo checo); no es adecuado para otros idiomas.
- Este repositorio no es una publicacion del autor original del modelo ni de OpenAI, y no ha sido aprobado por ellos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RAWfuture/whisper-cz-max-rawcorder
- Modelo base: https://huggingface.co/twobe3/whisper-large-v3-czech-cz-max
- Revision de fuente de pesos: https://huggingface.co/twobe3/whisper-large-v3-czech-cz-max/tree/139785bc50151e143287a9963bee7274109ca3d1
- Discusiones del modelo base (contacto para exenciones de licencia): https://huggingface.co/twobe3/whisper-large-v3-czech-cz-max/discussions
- whisper.cpp: https://github.com/ggml-org/whisper.cpp
- WhisperKit: https://github.com/argmaxinc/WhisperKit
- whisperkittools: https://github.com/argmaxinc/whisperkittools
