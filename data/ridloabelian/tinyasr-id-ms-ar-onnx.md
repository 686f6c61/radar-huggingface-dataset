# ridloabelian/TinyASR-id-ms-ar-ONNX

## Resumen

TinyASR-id-ms-ar-ONNX es un paquete de exportaciones ONNX del modelo de reconocimiento automático del habla (ASR) TinyASR, desarrollado originalmente por Telegram Messenger y redistribuido por el usuario ridloabelian. Cubre dos paquetes de idiomas que los bundles ONNX comunitarios existentes omitían: indonesio/malayo (`id-ms`) y árabe (`ar`), sobre la base de los checkpoints Zipformer TDT + LSTM de TinyASR.

Cada paquete incluye grafos ONNX desacoplados de encoder, decoder y joiner (TDT de 5 duraciones) en FP32 y en cuantización dinámica INT8 (`QUInt8`), junto con los tokenizadores SentencePiece originales, `tokens.json`, `config.json` y `benchmark_parity.json`. El objetivo es el despliegue en edge AI y entornos CPU sin necesidad de PyTorch.

Su relevancia radica en el rendimiento medido: con INT8, el paquete completo ocupa 61,56 MB (3,67 veces menos que FP32) y mantiene entre 119x y 130x tiempo real de codificación en CPU Apple M4 Pro con 4 hilos, con cosenos de paridad frente a la referencia PyTorch FP32 superiores a 0,999 en todas las métricas del joiner.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zipformer TDT (token-and-duration transducer) con decoder LSTM |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio; benchmark sobre utterance de 5,19 s / 519 frames) |
| Tipos de cuantizacion | FP32 y Dynamic INT8 (QUInt8) |
| Idiomas soportados | indonesio (id), malayo (ms), arabe (ar) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (encoder, decoder y joiner desacoplados) + SentencePiece |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Zipformer TDT de TinyASR: un encoder Zipformer que procesa características log-mel de 80 bins (`(N, T, 80)`), un decoder LSTM y un joiner TDT que predice simultáneamente el token (`(1, 1056)`) y la duración (`(1, 5)`). Los grafos se exportan por separado para cada idioma y aceptan un índice `lang_id` (0 para indonesio, 1 para malayo en el paquete `id-ms`).

Esta distribución no ha entrenado ningún modelo: son exportaciones clean-room Apache-2.0 de los checkpoints upstream de TelegramMessenger/TinyASR. El checkpoint `ar` upstream (`model.dequantized.safetensors`, formato TZF7) fue reconstruido por Telegram a partir de pesos INT4, mientras que `id-ms` (`model.safetensors`, formato TZF4) es float32 nativo. No se dispone de datos sobre volumen de tokens de entrenamiento, composición del dataset ni uso de RLHF/DPO.

## Capacidades

- Reconocimiento automático del habla en indonesio, malayo y árabe.
- Paquetes de idioma separados (`id-ms/` y `ar/`) con encoder, decoder y joiner independientes.
- Salida de tokens y duraciones mediante cabecera TDT de 5 duraciones.
- Ejecución en CPU con ONNX Runtime (`CPUExecutionProvider`).
- Cuantización dinámica INT8 para despliegue con huella reducida.
- Tokenizadores SentencePiece incluidos para pre/postprocesado.
- No se documentan capacidades de tool calling, agentes, visión, audio bidireccional ni modo de razonamiento.

## Casos de uso

- Transcripción en tiempo real en dispositivos edge: con 119x-130x tiempo real en CPU M4 Pro y 61,56 MB en INT8, el modelo puede transcribir audio en streaming en portátiles, móviles o Raspberry Pi sin GPU dedicada.
- Subtitulado y notas de reuniones en indonesio o malayo: el paquete `id-ms` con `lang_id` permite gestionar transcripciones de hablantes de ambas lenguas en un mismo despliegue.
- Atención al cliente en árabe: el paquete `ar` ofrece ASR local con baja huella, adecuado para centros con requisitos de privacidad o despliegues on-premise.
- Dictado por voz en aplicaciones ofimáticas: la latencia del encoder (28,85-29,14 ms en FP32, 39,79-43,52 ms en INT8 sobre 5,19 s de audio) es compatible con dictado interactivo.
- Pipelines de extracción de audio en lote: ONNX Runtime permite procesar horas de grabaciones en CPU con 4 hilos a velocidades superiores a 100x tiempo real.
- Integración en sistemas embebidos con ONNX: el formato estándar permite desplegar en runtimes ONNX en dispositivos con recursos limitados.
- Evaluación y sustitución de checkpoints PyTorch: la paridad medida (coseno > 0,999) permite usar estos grafos donde no sea viable cargar PyTorch.

## Benchmarks y rendimiento

Medido sobre una utterance de 5,19 segundos (519 frames, log-mel de 80 bins) contra la referencia PyTorch 2.16.0 FP32, en Apple M4 Pro CPU con 4 hilos y ORT 1.32.0:

| Paquete | Precision | Tamano total (Enc+Dec+Jnr) | Latencia encoder (5,19 s) | Velocidad vs tiempo real | Joiner token cosine | Joiner duration cosine |
|---|---|---|---|---|---|---|
| id-ms | FP32 | 226,10 MB | 28,85 ms | 179,9x RT | 0,999735 | 0,999414 |
| id-ms | INT8 | 61,56 MB | 43,52 ms | 119,2x RT | 0,999538 | 0,999330 |
| ar | FP32 | 226,10 MB | 29,14 ms | 178,1x RT | 0,999933 | 0,999945 |
| ar | INT8 | 61,56 MB | 39,79 ms | 130,4x RT | 0,999901 | 0,999936 |

No se han publicado resultados de WER ni de benchmarks estándar (MLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: no aplica para inferencia en CPU; el modelo se ejecuta con ONNX Runtime en `CPUExecutionProvider`. Tamaño en disco de 61,56 MB (INT8) o 226,10 MB (FP32) por paquete.
- GPU recomendadas: no se documentan; el paquete está orientado a CPU y edge AI. No se aportan datos de rendimiento en CUDA, TensorRT ni DirectML.
- Cabe en GPU consumer: sí en términos de memoria (61,56-226,10 MB por paquete), aunque no se han publicado medidas de rendimiento en GPUs consumer concretas.
- Opciones de despliegue: ONNX Runtime (probado con ORT 1.32.0 sobre Apple M4 Pro, 4 hilos). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, por ser un modelo ASR y no un LLM.
- Latencia y throughput estimados: 28,85 ms (id-ms FP32), 43,52 ms (id-ms INT8), 29,14 ms (ar FP32) y 39,79 ms (ar INT8) para 5,19 s de audio; equivalen a 118x-180x tiempo real en las condiciones descritas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Tamano | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| TinyASR-id-ms-ar-ONNX | Zipformer TDT + LSTM | 61,56 MB (INT8) / 226,10 MB (FP32) por paquete | id, ms, ar | Apache-2.0 | ONNX | Hugging Face |
| TelegramMessenger/TinyASR (upstream) | Zipformer TDT + LSTM | no disponible | no disponible en la información | Apache-2.0 | safetensors (TZF4/TZF7) | Hugging Face |
| Otros bundles ONNX comunitarios de TinyASR | Zipformer TDT | no disponible | sin id-ms ni ar | no disponible | ONNX | no disponible |

No se dispone de datos de benchmarks comparativos frente a modelos como Whisper de OpenAI u otros ASR multilingües en la información proporcionada.

## Limitaciones y advertencias

- Sin métricas de WER publicadas: no hay evaluación de precisión de transcripción en condiciones reales; las cifras disponibles solo miden latencia y paridad numérica frente a la referencia.
- El checkpoint `ar` upstream fue reconstruido a partir de pesos INT4, por lo que su precisión intrínseca puede diferir de un entrenamiento FP32 original.
- Solo tres idiomas: indonesio, malayo y árabe; no hay soporte documentado para code-switching entre otros idiomas.
- No se documentan sesgos, riesgos de alucinación lingüística, limitaciones de ruido/acústica ni comportamiento en audio largo.
- La cuantización INT8 reduce el tamaño (3,67x) pero reduce la paridad del joiner (aun así > 0,999) y puede afectar el WER; no se cuantifica ese impacto.
- Licencia Apache-2.0 heredada: permite uso comercial, pero conviene verificar los términos del modelo upstream.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en producción ni mantenimiento activo.
- Sin documentación de soporte para aceleradores GPU ni de integración con frameworks de serving de LLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ridloabelian/TinyASR-id-ms-ar-ONNX
- Modelo base (TelegramMessenger/TinyASR): https://huggingface.co/TelegramMessenger/TinyASR
