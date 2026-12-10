# sairaph-official/Qwen3-ASR-0.6B-5028edc

## Resumen

Qwen3-ASR-0.6B es un modelo de reconocimiento automatico del habla (ASR) de 600 millones de parametros construido sobre la arquitectura Qwen3-Omni y publicado originalmente por el equipo Qwen de Alibaba. Convierte audio en texto con identificacion automatica de idioma, puntuacion y capitalizacion en 30 idiomas y 22 dialectos chinos dentro de un unico modelo. El repositorio aqui descrito es una copia empaquetada para LiteRT-LM, el runtime de inferencia on-device de Google, distribuida por el usuario sairaph-official para su aplicacion ASR Server.

La relevancia de esta variante concreta radica en su formato: un unico fichero `.litertlm` de 960 MB que contiene el encoder de audio INT8, el decoder autoregresivo Qwen3 de 28 capas con cache KV con estado, la tabla de embeddings, el tokenizador BPE y los metadatos de ejecucion. Esto permite transcripcion completamente offline en Android, iOS, macOS, Linux y C++, sin Python ni conexion de red, con soporte de streaming mediante ventanas deslizantes de 5 segundos.

Los ficheros del modelo son byte a byte identicos al original de `litert-community/Qwen3-ASR-0.6B` en el commit `5028edc`; solo se ha anadido una nota en el README. La licencia es Apache 2.0 y el modelo base es `Qwen/Qwen3-ASR-0.6B`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Audio-language model: front-end log-mel Slaney de 128 bins estilo Whisper + encoder de audio + decoder LM autoregresivo Qwen3 de 28 capas con cache KV con estado |
| Parametros totales | 600 millones (0.6B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (streaming por ventanas deslizantes de 5 s con solapamiento configurable de 0.4 a 0.75) |
| Tipos de cuantizacion | INT8 de rango dinamico (variante `_i8`); FP32 sin cuantizar (variante `_f32`); variantes AOT compiladas para NPU |
| Idiomas soportados | 30 idiomas y 22 dialectos chinos: zh, en, yue, ar, de, fr, es, pt, id, it, ko, ru, th, vi, ja, tr, hi, ms, nl, sv, da, fi, pl, cs, fil, fa, el, hu, mk, ro |
| Licencia | Apache 2.0 |
| Formato de pesos | `.litertlm` (bundle todo-en-uno), `.tflite` (grafo standalone), variantes NPU AOT `.tflite` por SoC |

## Arquitectura y entrenamiento

El modelo sigue un diseno audio-language de dos etapas. La primera es un front-end log-mel estilo Whisper con 128 bins (escala Slaney) que alimenta un encoder de audio (`tf_lite_audio_encoder_hw`). La segunda es un decoder de lenguaje autoregresivo Qwen3 de 28 capas (`tf_lite_prefill_decode` + `tf_lite_embedder`) con cache KV con estado (`LmDecoder`), que genera el texto transcrito token a token. El bundle `.litertlm` integra encoder, decoder, embedder, tokenizador BPE de Qwen3 y metadatos (`LlmMetadata` / `ExecutorMetadata`) en un unico archivo autocontenido.

El modelo base es Qwen3-Omni, del que hereda la capacidad de procesar audio y texto. La informacion proporcionada no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica mas destacable de esta variante es el empaquetado para LiteRT-LM Omni: la cuantizacion INT8 de rango dinamico reduce el modelo de 3.13 GB (FP32) a 960 MB, un factor de 3.3x, y acelera la inferencia en CPU ARM64 y GPU moviles. Ademas, se ofrecen variantes AOT compiladas para aceleradores NPU de Qualcomm Snapdragon y MediaTek Dimensity mediante los compiladores NeuroPilot y QNN.

## Capacidades

- Transcripcion de voz a texto (speech-to-text) en 30 idiomas y 22 dialectos chinos.
- Identificacion automatica de idioma sin especificarlo previamente.
- Puntuacion y capitalizacion automaticas en la salida.
- Procesamiento de audio de longitud arbitraria mediante streaming con ventanas deslizantes de 5 segundos, solapamiento configurable (`overlap_ratio` de 0.4 a 0.75), emision temprana del primer fragmento y alineacion de costuras entre ventanas.
- Acepta WAV mono o multicanal a cualquier frecuencia de muestreo (remuestreo automatico a 16 kHz mono).
- Emision de segmentos confirmados y no confirmados en tiempo real a stdout o fichero.
- Ejecucion completamente on-device sin Python ni red.
- Soporte de backend CPU y GPU en LiteRT-LM Omni; aceleracion NPU en SoC compatibles.
- No se documentan capacidades de tool calling, agentes, vision ni audio generativo.

## Casos de uso

- Transcripcion offline en aplicaciones moviles: el bundle de 960 MB cabe en el almacenamiento de un telefono y permite dictado o subtitulado sin conexion, usando el backend CPU o GPU de LiteRT-LM Omni en Android e iOS.
- Subtitulado en tiempo real de reuniones y videollamadas: el streaming por ventanas de 5 s con emision temprana y segmentos confirmados/no confirmados permite mostrar subtitulos incrementales con baja latencia percibida.
- Asistentes de voz embebidos: la identificacion automatica de idioma y el soporte de 30 idiomas permiten desplegar un unico modelo en dispositivos de distintos mercados sin seleccion manual de idioma.
- Transcripcion de contenido multimedia en servidores Linux o macOS: la variante `.litertlm` se ejecuta en C++ y Linux, adecuada para pipelines batch de transcripcion de podcasts, entrevistas o archivos de audio de cualquier duracion.
- Aplicaciones de accesibilidad: conversion de voz a texto en tiempo real en dispositivos sin conectividad, con puntuacion y capitalizacion automaticas que mejoran la legibilidad.
- Procesamiento en el borde con aceleracion NPU: en dispositivos con Snapdragon 8 Gen 1 o superior o MediaTek Dimensity compatibles, las variantes AOT `.tflite` delegan el encoder en la NPU para reducir consumo energetico y latencia.
- Integracion en aplicaciones nativas C++: el fichero `.tflite` standalone (794 MB INT8) permite integrar el grafo directamente con el SDK de LiteRT sin el runtime LiteRT-LM, aportando el preprocesado mel y la detokenizacion desde la app anfitriona.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el bundle INT8 ocupa 960 MB en disco; el `.tflite` INT8 standalone 794 MB; la variante FP32 3.13 GB; las variantes NPU AOT entre 1.88 y 2.19 GB. La memoria en ejecucion depende del backend y del buffer de audio en streaming; no se proporcionan cifras exactas de RAM.
- GPU recomendadas: no se especifican modelos de GPU de escritorio. El diseno esta orientado a CPU ARM64 y GPU integradas de moviles.
- Cabe en GPU de consumo: no hay datos especificos para RTX 4090, A100 o H100 en la informacion proporcionada; el objetivo declarado es la inferencia on-device en telefonos y dispositivos embebidos.
- Opciones de despliegue: LiteRT-LM Omni (`OmniEngine` / `omni_runner`) en Android, iOS, macOS, Linux y C++; SDK de LiteRT con ficheros `.tflite` standalone; pipelines NPU AOT con compiladores NeuroPilot (MediaTek) y QNN (Qualcomm).
- SoC NPU compatibles: Qualcomm Snapdragon SM8450, SM8550, SM8650, SM8750, SM8850, SA8255, SA8295; MediaTek Dimensity MT6877, MT6878, MT6879, MT6897, MT6983, MT6985, MT6989, MT6991, MT6993, MT8171, MT8188, MT8189.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Formato on-device | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-ASR-0.6B (esta variante LiteRT-LM) | 0.6B | 30 idiomas + 22 dialectos zh | `.litertlm`, `.tflite`, NPU AOT | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-ASR-0.6B (original) | 0.6B | 30 idiomas + 22 dialectos zh | pesos originales (no empaquetados para LiteRT) | Apache 2.0 | Hugging Face |
| Whisper (variantes pequenas) | 39M–244M (tiny/base/small) | ~99 idiomas | requiere conversion a otros runtimes | MIT | OpenAI / Hugging Face |

La informacion proporcionada no incluye datos de rendimiento comparativo entre estos modelos, por lo que la comparacion se limita a parametros, idiomas, formato y licencia.

## Limitaciones y advertencias

- El repositorio es una copia no modificada de `litert-community/Qwen3-ASR-0.6B`; la atribucion y los terminos de licencia corresponden al modelo original y a sus autores.
- No se documentan sesgos conocidos del modelo en la informacion disponible.
- Riesgo de alucinacion: no cuantificado en la informacion proporcionada; en modelos ASR es habitual que aparezcan errores en audio con ruido, acentos no cubiertos o solapamiento de hablantes.
- La cobertura linguistica se limita a los 30 idiomas y 22 dialectos chinos listados; idiomas fuera de esa lista no estan soportados.
- El streaming por ventanas de 5 s puede introducir errores en las costuras entre ventanas si el solapamiento configurado es insuficiente.
- Las variantes NPU AOT estan compiladas para SoC concretos; no son portables entre familias de chips.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse la atribucion al modelo original y a sus autores.
- El rendimiento en produccion depende del backend (CPU, GPU o NPU) y del dispositivo; no se publican cifras de latencia ni throughput que permitan dimensionar despliegues.
- El tamano del repo (41.1 GB) incluye todas las variantes; descargar solo el fichero necesario para evitar consumo excesivo de almacenamiento.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sairaph-official/Qwen3-ASR-0.6B-5028edc
- Modelo original empaquetado: https://huggingface.co/litert-community/Qwen3-ASR-0.6B/tree/5028edc410addd0f9cf0b35a58a38aeb8bea4604
- Modelo base Qwen3-ASR-0.6B: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- LiteRT-LM Omni: https://github.com/google-ai-edge/LiteRT-LM/tree/main/omni
- LiteRT: https://github.com/google-ai-edge/LiteRT
- Guia de compilacion de LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM/blob/main/docs/getting-started/build-and-run.md
- Ejemplo ASR del SDK de LiteRT: https://github.com/google-ai-edge/LiteRT/tree/main/litert/samples/asr
