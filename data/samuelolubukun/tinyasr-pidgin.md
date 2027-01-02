# samuelolubukun/tinyasr-pidgin

## Resumen

TinyASR Nigerian Pidgin es un modelo de reconocimiento automático del habla (ASR) para pidgin nigeriano (`pcm`), desarrollado por el usuario `samuelolubukun` y ajustado a partir de `TelegramMessenger/TinyASR`. Se distribuye como artefacto INT4 de 34,08 MiB para el runtime TinyASR, con una arquitectura Zapformer v10 (`c6`) de transductor TDT y 62,86 millones de parámetros. Está pensado para ejecución en dispositivo, por lo que su relevancia reside en la relación entre tamaño reducido y precisión en una lengua africana poco cubierta por los grandes sistemas ASR.

El modelo se evalúa en dos conjuntos de test no vistos y obtiene 13,37 % de WER normalizado y 6,88 % de CER normalizado en `EYEDOL/nigerian-pidgin-audio-text` (`dev_test`, 1.000 clips), además de 35,51 % de WER bruto en `asr-nigerian-pidgin/nigerian-pidgin-1.0` (`test`, 890 clips). La model card destaca que rivaliza con Whisper-Medium y Whisper-Large-v3 pese a ser entre 12 y 25 veces menor en número de parámetros, aunque los resultados completos muestran que en el segundo conjunto el modelo grande sigue ganando en WER normalizado.

La ficha describe un sistema de ASR, no un modelo de lenguaje generativo, y analiza sus métricas, licencia y requisitos de despliegue tal como aparecen en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zapformer v10 (`c6`, transductor TDT) |
| Parametros totales | ~62,86 millones (62,86M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo ASR sin ventana de contexto textual) |
| Tipos de cuantizacion | INT4 (artefacto TZF7 `.tzf.gz`) |
| Idiomas soportados | pidgin nigeriano (`pcm`) |
| Licencia | pesos: CC BY 4.0; codigo y arquitectura base: Apache 2.0 |
| Formato de pesos | `.tzf.gz` (TZF7 INT4, 34,08 MiB) para runtime TinyASR; checkpoint base float32 en safetensors (`checkpoints/float32/am/model.safetensors`) |
| Tokenizer | SentencePiece, 1.024 tokens, entrenado para pidgin nigeriano |
| Pipeline | automatic-speech-recognition |
| Libreria | tinyasr |
| Tamaño del repositorio | 0,0 GB (informado por Hugging Face) |
| Modelo base | TelegramMessenger/TinyASR |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Zapformer v10 en su variante `c6` de transductor TDT (Token-and-Duration Transducer), diseñada por Telegram para el runtime TinyASR. Se parte del checkpoint base `TelegramMessenger/TinyASR` en float32 (`--smart-init`, warm-start) y se ajusta sobre la adaptación a pidgin nigeriano con un tokenizer SentencePiece específico de 1.024 tokens. El resultado se cuantiza a INT4 en el formato TZF7 (`pcm.tzf.gz`), que reduce el artefacto a 34,08 MiB para despliegue en dispositivo.

El entrenamiento se realizó sobre el conjunto `EYEDOL/nigerian-pidgin-audio-text`. La model card no detalla el número de horas de audio, la composición del dataset, el esquema de optimización ni si hubo etapas de RLHF o DPO; toda esa información debe considerarse no disponible. El paquete incluye un `benchmarks.json` con el JSON bruto de las evaluaciones y un directorio `samples/` con audios de ejemplo (`eyedol_1.wav`, `eyedol_2.wav`, `eyedol_3.wav`, `asrng_1.wav`) junto a las predicciones de los modelos comparados.

## Capacidades

- Reconocimiento automático del habla en pidgin nigeriano (`pcm`) a partir de audio, con salida de transcripcion de texto.
- Decodificacion mediante transductor TDT, adecuada para reconocimiento en tiempo real con factor de tiempo real (RTF) en torno a 0,027.
- Modelo compacto INT4 de 34,08 MiB pensado para inferencia en dispositivo (on-device) o entornos con recursos muy limitados.
- Soporte multilingue: limitado al pidgin nigeriano; no se declaran otros idiomas.
- No se declaran capacidades de tool calling, function calling, generacion de texto, razonamiento, vision, audio generativo ni modo thinking.
- No se declaran capacidades de agentes ni razonamiento multi-paso.

## Casos de uso

- **Asistencia por voz en dispositivo para hablantes de pidgin:** transcribir comandos o dictado localmente con un artefacto de 34 MiB, sin depender de la nube, usando el runtime TinyASR en telefonos o hardware embebido.
- **Subtitulado de contenido en pidgin nigeriano:** generar subtitulos para videos, podcast o radio comunitaria en pidgin, aprovechando el bajo coste de inferencia (RTF ~0,027) y la licencia CC BY 4.0.
- **Atencion al cliente y call centers locales:** alimentar primeras transcripciones en pidgin para enrutar llamadas o crear registros basicos, aunque conviene revisar los errores por WER antes de usarlo como salida de cara al cliente.
- **Investigacion y cobertura de lenguas africanas:** servir como referencia de ASR open source en pidgin y como punto de partida para fine-tuning por comunidades con pocos recursos, dado que los pesos son CC BY 4.0 y la arquitectura base Apache 2.0.
- **Procesamiento de encuestas o entrevistas de campo:** transcribir grabaciones de campo en pidgin en dispositivos portatiles sin conexion, reduciendo el coste frente a Whisper-Medium o Whisper-Large.
- **Pipelines de accesibilidad en aplicaciones moviles:** integrar transcripcion local de notas de voz o mensajes para aplicaciones de mensajeria o salud comunitaria con conectividad intermitente.

## Benchmarks y rendimiento

Los datos siguientes proceden de la model card y corresponden a las mismas condiciones de evaluacion para todos los modelos.

**EYEDOL/nigerian-pidgin-audio-text, dev_test (1.000 clips no vistos)**

| Modelo | Tamaño / parámetros | WER_norm | CER_norm | WER_raw | RTF |
|---|---|---|---|---|---|
| TinyASR Pidgin (INT4) | 34,1 MiB (~63M) | 13,37 % | 6,88 % | 15,50 % | 0,0272 |
| Mansa-Labs/obum-medium | ~769M (Whisper-M) | 22,15 % | 10,78 % | 24,66 % | 0,0251 |
| Sunbird/SunflowerASR | ~1,55B (Whisper-L3) | 11,87 % | 5,91 % | 21,40 % | 0,0238 |

**asr-nigerian-pidgin/nigerian-pidgin-1.0, test (890 clips no vistos)**

| Modelo | Tamaño / parámetros | WER_norm | CER_norm | WER_raw | RTF |
|---|---|---|---|---|---|
| TinyASR Pidgin (INT4) | 34,1 MiB (~63M) | 33,59 % | 18,37 % | 35,51 % | 0,0266 |
| Mansa-Labs/obum-medium | ~769M (Whisper-M) | 20,09 % | 9,79 % | 20,25 % | 0,0266 |
| Sunbird/SunflowerASR | ~1,55B (Whisper-L3) | 26,17 % | 13,31 % | 38,73 % | 0,0267 |

La comparativa de la model card destaca que TinyASR Pidgin supera a Mansa-Labs en 8,78 puntos de WER normalizado y 9,16 puntos de WER bruto en `EYEDOL dev_test`, y a Sunbird en 5,90 puntos de WER bruto. En el segundo conjunto, en cambio, Mansa-Labs obtiene mejor WER normalizado (20,09 % frente a 33,59 %) y solo TinyASR supera a Sunbird en WER bruto (35,51 % frente a 38,73 %). No se han publicado en la informacion disponible otros benchmarks (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia: el artefacto INT4 ocupa 34,08 MiB, por lo que puede ejecutarse en memoria muy limitada. No se indica un requisito de VRAM concreto en la informacion disponible.
- GPU recomendadas: no disponible de forma explicita. Por tamaño, el modelo cabe en cualquier GPU consumer actual e incluso en CPU o plataformas embebidas; con la arquitectura Zapformer y el runtime TinyASR el objetivo declarado es on-device.
- GPU consumer: cabe en GTX, RTX y Apple Silicon; no se indican cifras de rendimiento por tarjeta.
- Opciones de despliegue: runtime TinyASR de Telegram con el artefacto `.tzf.gz` TZF7 INT4. No se documentan vLLM, llama.cpp, Ollama ni TGI para este modelo.
- Latencia y throughput: RTF declarado en los benchmarks de 0,0272 (EYEDOL dev_test), 0,0266 (asr-nigerian-pidgin/nigerian-pidgin-1.0) y 0,0266 en el comparativo; es decir, aproximadamente 37 veces mas rapido que tiempo real. No se reportan cifras absolutas de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / tamaño | Licencia | WER_norm EYEDOL | WER_raw EYEDOL | WER_norm asr-ng | WER_raw asr-ng |
|---|---|---|---|---|---|---|---|
| TinyASR Pidgin (INT4) | ~62,86M | TZF7 INT4, 34,08 MiB | CC BY 4.0 (pesos) / Apache 2.0 (arquitectura) | 13,37 % | 15,50 % | 33,59 % | 35,51 % |
| Mansa-Labs/obum-whisper-medium-nigerian-pidgin | ~769M (Whisper-Medium) | no disponible | no disponible | 22,15 % | 24,66 % | 20,09 % | 20,25 % |
| Sunbird/SunflowerASR-51-african-languages | ~1,55B (Whisper-Large-v3 GRPO) | no disponible | no disponible | 11,87 % | 21,40 % | 26,17 % | 38,73 % |

TinyASR Pidgin es entre 12 y 25 veces mas pequeno en parametros que los dos modelos de referencia y gana en WER bruto en ambos conjuntos, ademas de ganar en WER normalizado en `EYEDOL dev_test`. Sin embargo, en `asr-nigerian-pidgin` los dos Whisper tienen mejor WER y CER normalizados, lo que conviene tener en cuenta al elegir el modelo.

## Limitaciones y advertencias

- Riesgo de alucinacion y sustituciones en palabras funcionales del pidgin: los ejemplos muestran confusiones como `di`/`the`, `dia`/`their`, `peson`/`person` o el truncado de `shey you sabi for hospital dem`, lo que aparece reflejado en el CER.
- Rendimiento desigual por conjunto: el WER normalizado en `asr-nigerian-pidgin` (33,59 %) es mas del doble que en `EYEDOL` (13,37 %), lo que sugiere sensibilidad al dominio y al estilo del audio.
- Limitado al pidgin nigeriano (`pcm`): no se declara soporte para otros idiomas, variedades de pidgin ni code-switching con ingles o yoruba.
- Licencia: los pesos son CC BY 4.0 (requieren atribucion incluso en uso comercial); el codigo y la arquitectura base son Apache 2.0. Verificar las condiciones del dataset `EYEDOL/nigerian-pidgin-audio-text` antes de reentrenar o redistribuir.
- No se proporciona informacion sobre sesgos de genero, acento o dialecto, ni sobre el origen de los datos de entrenamiento.
- Despliegue restringido al runtime TinyASR: no hay formatos ONNX, GGUF ni safetensors listos para otros motores (salvo el checkpoint float32 base del que parte el ajuste).
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, sin historial de mantenimiento; conviene evaluar la reproducibilidad antes de llevarlo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/samuelolubukun/tinyasr-pidgin
- Modelo base: https://huggingface.co/TelegramMessenger/TinyASR
- Dataset de entrenamiento/evaluacion: https://huggingface.co/datasets/EYEDOL/nigerian-pidgin-audio-text
- Dataset de evaluacion adicional: `asr-nigerian-pidgin/nigerian-pidgin-1.0` (referenciado en la model card; no se incluye URL en la informacion disponible)
- Benchmarks brutos: `benchmarks.json` en el repositorio del modelo
- Muestras de audio: `samples/eyedol_1.wav`, `samples/eyedol_2.wav`, `samples/eyedol_3.wav`, `samples/asrng_1.wav` en el repositorio del modelo
- Modelos comparados: https://huggingface.co/Mansa-Labs/obum-whisper-medium-nigerian-pidgin (referenciado como `Mansa-Labs/obum-medium`) y https://huggingface.co/Sunbird/SunflowerASR-51-african-languages (referenciado como `Sunbird/SunflowerASR`)
