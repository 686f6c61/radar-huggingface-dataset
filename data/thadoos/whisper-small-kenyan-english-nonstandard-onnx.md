# thadoos/whisper-small-kenyan-english-nonstandard-ONNX

## Resumen

El modelo `thadoos/whisper-small-kenyan-english-nonstandard-ONNX` es una conversion a formato ONNX de `cdli/whisper-small_finetuned_kenyan_english_nonstandard_speech_v1.0`, un Whisper small ajustado para reconocimiento automatico del habla (ASR) en ingles de Kenia con habla no estandar. Lo publica el usuario `thadoos` como una conversion no oficial, pensada para ejecutarse en navegador o Node.js mediante Transformers.js.

El modelo original fue desarrollado por el Centre for Digital Language Inclusion (CDLI) de la UCL, financiado por UK International Development a traves del programa AT2030 con apoyo de Google.org, y entrenado con el dataset `cdli/kenyan_english_nonstandard_speech_v1.0`. Su proposito es mejorar la transcripcion de variantes del ingles de Kenia que se alejan del ingles estandar, un nicho habitualmente mal cubierto por los modelos ASR genericos.

La relevancia de esta version ONNX radica en que permite ejecutar el modelo en entornos sin necesidad de GPU o framework de Python, por ejemplo aplicaciones web cliente o pipelines ligeros en Node.js. El repo ocupa 0,8 GB e incluye variantes fp32, int8 y 4 bits del encoder y del decoder.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Whisper small (encoder-decoder transformer, ASR) convertido a ONNX |
| Parametros totales | ~244 M (Whisper small; no indicado en la informacion proporcionada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (Whisper opera sobre ventanas de audio de 30 s) |
| Tipos de cuantizacion | fp32, 8-bit y 4-bit (q4) en decoder |
| Idiomas soportados | en |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | ONNX (`encoder_model.onnx`, `encoder_model_quantized.onnx`, `decoder_model_merged_q4.onnx`, `decoder_model_merged_quantized.onnx`) |

## Arquitectura y entrenamiento

Se trata de un Whisper small, arquitectura encoder-decoder de Transformer orientada a reconocimiento automatico del habla, convertido a ONNX sin reentrenamiento adicional. La conversion parte de la revision `2c165a5ecb6723db02e9510c2056a81eb27a839f` del modelo original de CDLI y se mantiene identica en comportamiento salvo por los efectos de la cuantizacion.

El modelo original fue ajustado (fine-tuning) sobre el dataset `cdli/kenyan_english_nonstandard_speech_v1.0` para mejorar la transcripcion de habla en ingles de Kenia no estandar. No se dispone en la informacion proporcionada de datos sobre numero de tokens, horas de audio, composicion del dataset, uso de RLHF/DPO ni innovaciones tecnicas adicionales. Las versiones cuantizadas (8-bit y 4-bit) se generaron a posteriori y, segun la propia model card, pueden alterar algunas transcripciones.

## Capacidades

- Reconocimiento automatico del habla (transcripcion) en ingles.
- Especializacion en habla en ingles de Kenia no estandar.
- Inferencia en navegador y Node.js via Transformers.js (pipeline `automatic-speech-recognition`).
- Entrada de audio como `Float32Array` de muestras mono a 16 kHz.
- No se documentan capacidades de traduccion, tool calling, agentes, vision, audio generativo ni modo de razonamiento (thinking).

## Casos de uso

- Transcripcion de entrevistas y encuestas de campo en Kenia: el ajuste sobre habla no estandar permite manejar acentos y variantes locales que los Whisper genericos transcriben con mas errores.
- Aplicaciones web de accesibilidad: al ser ONNX y ejecutarse con Transformers.js en el navegador, se puede transcribir audio en cliente sin enviar datos a servidores.
- Subtitulado ligero en Node.js: integrable en pipelines backend sin Python, con encoder en fp32 y decoder en q4 para reducir huella de memoria.
- Archivo y documentacion de audio de ONG y proyectos de desarrollo: encaja con el origen del dataset (AT2030, UK International Development) para digitalizar grabaciones en comunidades kenianas.
- Prototipado de asistentes de voz en ingles de Kenia: util como componente ASR en demos de agentes conversacionales locales.
- Investigacion en inclusion linguistica: sirve como baseline reproducible en formato ONNX para comparar frente a Whisper small estandar en habla no estandar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que las medidas del modelo original fueron realizadas sobre ese modelo y no sobre esta conversion cuantizada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con ~244 M de parametros, en fp32 el modelo ronda ~1 GB de pesos y en int8/q4 se reduce sustancialmente (el repo completo ocupa 0,8 GB).
- GPU recomendadas: no se especifican; al ser un Whisper small, es ejecutable en CPU y en GPUs consumer.
- Cabida en GPU consumer: si, por tamano; no se indican modelos concretos (RTX 4090, etc.) en la informacion proporcionada.
- Opciones de despliegue: Transformers.js (navegador y Node.js), y al ser ONNX tambien otros runtimes ONNX Runtime; no se documentan vLLM, TGI ni Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto audio | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| thadoos/whisper-small-kenyan-english-nonstandard-ONNX | ~244 M (Whisper small) | ventanas de 30 s | ASR ingles de Kenia no estandar, ONNX | CC BY-SA 4.0 | Hugging Face (ONNX, Transformers.js) |
| cdli/whisper-small_finetuned_kenyan_english_nonstandard_speech_v1.0 | ~244 M (Whisper small) | ventanas de 30 s | modelo original fine-tuned | no disponible | Hugging Face |
| Whisper small estandar (openai/whisper-small) | ~244 M | ventanas de 30 s | ASR multilingue generico | no disponible en la informacion proporcionada | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- Es una conversion no oficial: el autor de la model card advierte que CDLI no produjo ni reviso estos archivos.
- Las variantes cuantizadas (8-bit y 4-bit) pueden modificar algunas transcripciones respecto al modelo original.
- Licencia CC BY-SA 4.0: el uso comercial es posible, pero con obligacion de atribucion y de compartir derivados bajo la misma licencia.
- El modelo esta orientado a ingles; el alcance en otras lenguas no esta documentado.
- Riesgo de alucinacion propio de los modelos Whisper en audio ruidoso o con silencios largos (no cuantificado en la informacion disponible).
- Descargas y likes son 0 en el momento de la ficha; se trata de un modelo recien publicado y sin validacion comunitaria.
- No se detallan sesgos conocidos ni evaluaciones especificas sobre el habla no estandar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thadoos/whisper-small-kenyan-english-nonstandard-ONNX
- Modelo base original: https://huggingface.co/cdli/whisper-small_finetuned_kenyan_english_nonstandard_speech_v1.0
- Dataset: https://huggingface.co/datasets/cdli/kenyan_english_nonstandard_speech_v1.0
- Transformers.js: https://github.com/huggingface/transformers.js
- Licencia CC BY-SA 4.0: https://creativecommons.org/licenses/by-sa/4.0/
- Organizacion CDLI: https://huggingface.co/cdli
