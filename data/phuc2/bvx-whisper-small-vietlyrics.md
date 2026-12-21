# Phuc2/bvx-whisper-small-vietlyrics

## Resumen

BVX Whisper Small VietLyrics es una conversion de formato del modelo `kelvinbksoh/whisper-small-vietnamese-lyrics-transcription`, desarrollada por el usuario Phuc2 para su uso en BVX Studio mediante Transformers.js. Se trata de un modelo Whisper Small ajustado para transcripcion automatica de voz (ASR) orientado especificamente a letras de canciones en vietnamita, exportado a ONNX cuantizado (QUInt8) y a GGML en formatos Q4_K y Q5_1.

El modelo no ha sido reentrenado: los pesos son identicos a los del modelo base, y el trabajo del autor consiste en la exportacion y cuantizacion para inferencia offline en dispositivos. Su relevancia radica en que permite ejecutar transcripcion de letras en vietnamita en navegador (via Transformers.js) o en CPU (via GGML), con tamanos reducidos (repo de 0,6 GB) y licencia Apache-2.0 permisiva.

La arquitectura subyacente es Whisper Small, un transformer encoder-decoder de aproximadamente 244 millones de parametros, con una ventana de contexto de audio de 30 segundos por segmento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper Small (transformer encoder-decoder) |
| Parametros totales | ~244 M (correspondiente a Whisper Small; no confirmado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 30 segundos de audio por segmento (estandar Whisper) |
| Tipos de cuantizacion | ONNX QUInt8 (MatMul + Gather dinamica), GGML Q4_K, GGML Q5_1 |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder_model_quantized.onnx, decoder_model_merged_quantized.onnx), GGML (.bin), tokenizer.json |

## Arquitectura y entrenamiento

El modelo base es Whisper Small, un transformer encoder-decoder disenado para reconocimiento automatico del habla, ajustado por Soh, Cheng y Nguyen para transcripcion de letras de canciones en vietnamita. La model card de esta conversion no detalla el dataset de ajuste fino, el numero de tokens de entrenamiento ni si se aplico RLHF o DPO; esos datos corresponden al modelo base y no estan disponibles en la informacion proporcionada.

La innovacion tecnica de esta version es exclusivamente de despliegue: exportacion de los pesos PyTorch (`model.safetensors`) a ONNX con salidas de atencion cruzada del decoder y cuantizacion dinamica QUInt8, generacion de un `tokenizer.json` rapido para inferencia offline en Transformers.js, y conversion directa de los pesos F16 a GGML Q4_K (cuantizado desde F16 limpio, no re-cuantizado desde Q5_1) para habilitar kernels SIMD de repack en CPU x86_64 AVX2 y Android arm64-v8a dotprod. Se conserva tambien una version Q5_1 para builds antiguas de BVX Studio.

## Capacidades

- Transcripcion automatica de voz (ASR) en vietnamita, orientada a letras de canciones.
- Inferencia offline en navegador mediante Transformers.js (ONNX cuantizado).
- Inferencia en CPU mediante GGML (Q4_K y Q5_1), con soporte de kernels SIMD en x86_64 AVX2 y Android arm64-v8a.
- Procesamiento de segmentos de audio de hasta 30 segundos por pasada (limitacion estandar de Whisper).
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni modo de razonamiento extendido.

## Casos de uso

- Transcripcion de letras en aplicaciones moviles offline: el formato GGML Q4_K con kernels SIMD para Android arm64-v8a permite ejecutar ASR en dispositivo sin conexion, adecuado para apps de karaoke o identificacion de canciones.
- Procesamiento en navegador sin backend: la exportacion ONNX QUInt8 con Transformers.js permite transcribir audio directamente en el cliente, reduciendo costes de servidor y mejorando la privacidad.
- Generacion de subtitulos para contenido musical en vietnamita: el ajuste especifico a letras mejora la precision frente a Whisper generico en voces cantadas.
- Archivado y busqueda de catalogo musical: transcripcion masiva de pistas para indexar letras y habilitar busqueda por texto.
- Herramientas de accesibilidad para contenido en vietnamita: subtitulado automatico de videos y podcasts musicales.
- Pipelines de analisis de audio en CPU: el formato GGML Q4_K permite desplegar en servidores sin GPU con requisitos de memoria reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el repo completo ocupa 0,6 GB; el modelo ONNX QUInt8 y los GGML Q4_K/Q5_1 son aptos para ejecucion en CPU con menos de 1 GB de RAM disponible.
- GPU: no requiere GPU; puede ejecutarse en CPU. No se documentan requisitos de GPU especificos.
- Compatibilidad con GPU de consumo: si, aunque el objetivo declarado es inferencia en CPU y navegador.
- Opciones de despliegue: Transformers.js (ONNX), runtime GGML (via BVX Studio u otros clientes compatibles con GGML Whisper).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Phuc2/bvx-whisper-small-vietlyrics | ~244 M (Whisper Small) | 30 s/segmento | vietnamita | Apache-2.0 | ONNX, GGML |
| kelvinbksoh/whisper-small-vietnamese-lyrics-transcription | ~244 M (Whisper Small) | 30 s/segmento | vietnamita | Apache-2.0 (segun model card) | PyTorch safetensors |
| openai/whisper-small | ~244 M | 30 s/segmento | multilingue | MIT | PyTorch, ONNX, GGML |

La diferencia principal frente al modelo base es el formato de despliegue (ONNX/GGML cuantizado) y frente a Whisper Small original, el ajuste especifico a letras en vietnamita.

## Limitaciones y advertencias

- Modelo especializado en vietnamita; no se garantiza un rendimiento adecuado en otros idiomas.
- Orientado a letras de canciones; el rendimiento en habla conversacional generica no esta documentado.
- La cuantizacion QUInt8 y Q4_K puede introducir perdida de precision frente a los pesos originales en F16/FP32.
- Riesgo de alucinacion tipico de Whisper en segmentos de audio con silencio, ruido o musica instrumental.
- No se documentan sesgos especificos del ajuste fino.
- Licencia Apache-2.0 permite uso comercial con atribucion; debe conservarse el aviso de licencia y la atribucion al modelo base.
- La model card indica que no se realizo reentrenamiento; cualquier mejora o degradacion respecto al modelo base se debe exclusivamente a la cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phuc2/bvx-whisper-small-vietlyrics
- Modelo base: https://huggingface.co/kelvinbksoh/whisper-small-vietnamese-lyrics-transcription
- Commit del modelo base referenciado: `a8dd6a34bc2fe69b1f3658919c4750297cf2b0f5`
- Transformers.js: https://github.com/huggingface/transformers.js
