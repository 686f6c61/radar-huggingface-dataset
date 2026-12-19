# subtitleking/ivrit-whisper-large-v3-turbo-onnx

## Resumen

`subtitleking/ivrit-whisper-large-v3-turbo-onnx` es una conversión a ONNX del checkpoint `ivrit-ai/whisper-large-v3-turbo`, un modelo de reconocimiento automático del habla (ASR) basado en la arquitectura Whisper large-v3-turbo y ajustado específicamente para hebreo por ivrit.ai. El repositorio no entrena ni modifica los pesos: solo cambia el formato para permitir inferencia en el navegador mediante Transformers.js y WebGPU.

La relevancia de esta ficha radica en que es un ejemplo de despliegue edge de un modelo ASR grande: el encoder se exporta en fp16 y el decoder (fusionado con past key values) se cuantiza a 4 bits con bloques de 32 y cuantización simétrica, reduciendo el repositorio a 1,6 GB. Está pensado para aplicaciones de subtitulado que procesan audio localmente sin enviar vídeo a servidores, como Wolfcaps.

El modelo cubre exclusivamente hebreo (`he`) y la licencia es Apache-2.0, heredada del checkpoint base. Al estar orientado a Transformers.js, su uso principal es client-side, no en servidores de producción con vLLM o TGI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper large-v3-turbo (encoder-decoder transformer) exportado a ONNX |
| Parametros totales | no disponible (checkpoint base Whisper large-v3-turbo; cifra exacta no publicada en la informacion disponible) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio de 30 s propia de Whisper; no se detalla en la model card) |
| Tipos de cuantizacion | Encoder fp16 con I/O fp32; decoder fusionado en 4-bit MatMul (bloque 32, simetrico) |
| Idiomas soportados | hebreo (`he`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/encoder_model_fp16.onnx`, `onnx/decoder_model_merged_q4.onnx`), tokenizer y configs del checkpoint base |

## Arquitectura y entrenamiento

El modelo subyacente es Whisper large-v3-turbo, un transformer encoder-decoder de reconocimiento del habla. El checkpoint `ivrit-ai/whisper-large-v3-turbo` fue ajustado por ivrit.ai para hebreo partiendo de Whisper large-v3-turbo. No se dispone en la información proporcionada de detalles sobre el dataset de ajuste, el número de tokens de entrenamiento ni si se aplicaron técnicas de RLHF o DPO.

La conversión realizada por subtitleking usa la exportación ONNX de Optimum con la tarea `automatic-speech-recognition-with-past`. El encoder se mantiene en fp16 con entradas y salidas en fp32; el decoder se fusiona con los past key values y se cuantiza con MatMul de 4 bits, bloques de 32 y cuantización simétrica. El proceso es reproducible con el directorio `tools/convert-whisper/` del repositorio SubtitleKing.

## Capacidades

- Reconocimiento automático del habla en hebreo.
- Generación de transcripciones y subtítulos a partir de audio.
- Inferencia en el navegador mediante Transformers.js y WebGPU, sin enviar el audio a un servidor.
- Ejecución local en el dispositivo del usuario (privacidad por diseño).
- No se documenta soporte de tool calling, function calling ni agentes.
- No se documenta modo de razonamiento (thinking) ni capacidades de visión o audio más allá de ASR.
- Capacidad multilingüe limitada al hebreo según el campo `language: he`.

## Casos de uso

- Subtitulado de vídeo en el navegador: el modelo transcribe audio hebreo localmente con Transformers.js y WebGPU, de modo que el vídeo nunca sale del dispositivo, como en Wolfcaps.
- Generación de subtítulos para creadores de contenido en hebreo: integrable en una web app que procese archivos de audio o vídeo del usuario sin backend de inferencia.
- Herramientas de accesibilidad en tiempo casi real: transcripción de grabaciones hebreas para personas con discapacidad auditiva en aplicaciones web que priorizan privacidad.
- Transcripción de reuniones o entrevistas en hebreo en entornos con requisitos de confidencialidad, donde no se permite subir audio a la nube.
- Indexación y búsqueda de archivos de audio hebreos en aplicaciones de escritorio o web basadas en Electron/navegador, generando transcripciones locales.
- Prototipado rápido de pipelines ASR en hebreo sin infraestructura GPU en servidor, usando el modelo cuantizado de 4 bits en el decoder para reducir el tamaño de descarga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Tamaño del repositorio: 1,6 GB (encoder fp16 + decoder 4-bit + tokenizer y configs).
- VRAM estimada para inferencia: no disponible de forma explícita; el diseño fp16/4-bit sugiere un consumo muy inferior al del checkpoint original en fp16, apto para GPUs integradas o dedicadas de gama media con WebGPU.
- GPU recomendadas: no se especifican en la model card; el destino declarado es WebGPU en navegador, por lo que se espera compatibilidad con GPUs de consumidor con soporte WebGPU.
- Cabe en GPU de consumidor: sí, es el objetivo del formato cuantizado, aunque no se detallan modelos concretos.
- Opciones de despliegue: Transformers.js con WebGPU (principal); al ser ONNX, también podría ejecutarse con runtime ONNX, aunque no se documenta en la ficha.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| subtitleking/ivrit-whisper-large-v3-turbo-onnx | no disponible (base Whisper large-v3-turbo) | 30 s (Whisper) | he | Apache-2.0 | Hugging Face, ONNX |
| ivrit-ai/whisper-large-v3-turbo | no disponible | 30 s (Whisper) | he | Apache-2.0 | Hugging Face (checkpoint base) |
| openai/whisper-large-v3-turbo | no disponible | 30 s (Whisper) | multilingüe | MIT (según el modelo original) | Hugging Face |

La diferencia clave frente al checkpoint base de ivrit.ai es el formato (ONNX cuantizado para navegador) y no el rendimiento del modelo. Frente a Whisper large-v3-turbo original, este está especializado en hebreo mediante el ajuste de ivrit.ai.

## Limitaciones y advertencias

- El modelo solo cubre hebreo (`he`); no está pensado para otros idiomas.
- No se han publicado métricas de calidad (WER, benchmarks) en la información disponible, por lo que el rendimiento real en hebreo debe validarse en el caso de uso concreto.
- La cuantización 4-bit del decoder puede introducir una degradación de calidad frente al checkpoint original en fp16; no se documenta la magnitud de esa pérdida.
- El repositorio solo cambia el formato; cualquier sesgo o limitación del checkpoint `ivrit-ai/whisper-large-v3-turbo` se hereda.
- Licencia Apache-2.0: permite uso comercial con atribución y cumplimiento de sus términos; conviene citar a ivrit.ai como pide la model card.
- La inferencia en navegador depende de WebGPU y del soporte de Transformers.js; no se garantiza funcionamiento en todos los navegadores o dispositivos.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no debe asumirse que las tenga.

## Enlaces

- Hugging Face: https://huggingface.co/subtitleking/ivrit-whisper-large-v3-turbo-onnx
- Checkpoint base: https://huggingface.co/ivrit-ai/whisper-large-v3-turbo
- ivrit.ai: https://www.ivrit.ai
- Transformers.js: https://github.com/huggingface/transformers.js
- Demo/aplicación: https://wolfcaps.com
- Página de transcripción hebrea: https://wolfcaps.com/hebrew-transcription
