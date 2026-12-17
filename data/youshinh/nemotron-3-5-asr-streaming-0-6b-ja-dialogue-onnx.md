# youshinh/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-onnx

## Resumen

`youshinh/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-onnx` es una exportación a ONNX con cuantización INT8 del modelo de reconocimiento automático del habla (ASR) en streaming `dena-ai/nemotron-3.5-asr-streaming-0.6b-ja-dialogue`, desarrollado originalmente por DeNA AI. El modelo está especializado en japonés hablado de tipo conversacional (spoken dialogue) y está pensado para reconocimiento de voz local de baja latencia, con un tamaño de parámetros de 0,6 B y una ventana de procesamiento en chunks de 560 ms.

La relevancia de esta variante reside en el formato de despliegue: los pesos se distribuyen como tres ficheros ONNX cuantizados a INT8 (`encoder.int8.onnx`, `decoder.int8.onnx` y `joiner.int8.onnx`) junto con `tokens.txt`, empaquetados en un ZIP de 438,13 MiB, listos para usarse con `sherpa-onnx`. Esto permite ejecutar ASR en streaming sobre CPU sin GPU, algo crítico para aplicaciones de escritorio, asistentes de voz y entornos con recursos limitados.

La exportación fue realizada por el usuario `youshinh` mediante el script `scripts/nemo/nemotron-3.5-asr-streaming-0.6b/export_onnx.py` del repositorio `k2-fsa/sherpa-onnx` con `--chunk-size-ms 560`. La licencia es OpenMDW 1.1, la misma que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder-decoder con joiner (familia NeMo / Nemotron ASR streaming) |
| Parametros totales | 0,6 B (aproximadamente, segun el nombre del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de audio en streaming; chunk de 560 ms) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | Japones (ja) |
| Licencia | OpenMDW 1.1 (license_name: openmdw-1.1) |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx) + tokens.txt |
| Tamano del repositorio | 0,5 GB (ZIP de 438,13 MiB) |
| Entrada de audio | PCM mono a 16 kHz |
| Tamano de chunk | 560 ms |
| Libreria | sherpa-onnx |
| Pipeline | automatic-speech-recognition |

## Arquitectura y entrenamiento

El modelo base `dena-ai/nemotron-3.5-asr-streaming-0.6b-ja-dialogue` pertenece a la familia de modelos ASR streaming de NeMo/Nemotron. La estructura de ficheros exportados (encoder, decoder y joiner) indica una arquitectura del tipo transducer (RNN-T o variante similar), en la que el encoder procesa los frames de audio, el decoder modela el contexto textual y el joiner combina ambas representaciones para emitir tokens de forma incremental. Esta topología es la habitual en ASR en streaming porque permite emitir transcripciones parciales conforme llega el audio, con latencia acotada por el tamaño de chunk.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones concretas más allá de la propia arquitectura streaming. La variante aquí descrita es una cuantización INT8 del modelo base, orientada a reducir el tamaño y acelerar la inferencia en CPU a costa de una pequeña pérdida de precisión respecto al modelo en precisión completa. El chunk de 560 ms se eligió para priorizar latencia de streaming en tiempo real sobre la precisión máxima de transcripción offline.

## Capacidades

- Reconocimiento automático del habla en japonés en modo streaming, con emisión incremental de transcripciones.
- Especialización en japonés de tipo conversacional (spoken dialogue), orientado a habla natural de diálogos.
- Procesamiento de audio PCM mono a 16 kHz con chunks de 560 ms.
- Ejecución local en CPU mediante `sherpa-onnx`, sin requerir GPU.
- Integración con la aplicación de escritorio `syki` para entrada de voz (preset incluido en Settings → Voice Input).
- No soporta otros idiomas distintos del japonés.
- No está diseñado para transcripción offline de alta precisión ni para audio de larga duración sin streaming.
- No dispone de capacidades de visión, audio generativo, tool calling ni razonamiento multi-paso, al ser un modelo puramente ASR.

## Casos de uso

- Dictado por voz en aplicaciones de escritorio: el modelo permite transcribir en tiempo real lo que el usuario habla en japonés mientras escribe o dicta, con latencia acotada por el chunk de 560 ms y ejecución en CPU local.
- Asistentes de voz y comandos hablados: al ser streaming y de baja latencia, es adecuado para detectar comandos o consultas en japonés conforme se pronuncian, sin esperar a que termine la frase.
- Subtitulado en directo de conversaciones en japonés: la emisión incremental de tokens permite mostrar subtítulos parciales actualizados cada 560 ms en videollamadas o retransmisiones.
- Transcripción de diálogos en entornos sin GPU: al estar cuantizado a INT8 y empaquetado para `sherpa-onnx`, puede desplegarse en equipos de escritorio, portátiles o dispositivos embebidos con CPU convencional.
- Integración en aplicaciones de atención al cliente en japonés: el modelo está especializado en habla conversacional, lo que encaja con diálogos de soporte o atención telefónica transcritos en tiempo real.
- Prototipado y pruebas de pipelines ASR: al ser un ZIP pequeño (438,13 MiB) con ficheros ONNX listos para cargar, resulta práctico para validar integraciones con `sherpa-onnx` antes de pasar a modelos de mayor tamaño.
- Aplicaciones de accesibilidad: transcripción en vivo de conversaciones para personas con dificultades auditivas en entornos donde no se dispone de GPU ni de conexión a servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el caso de uso previsto (ejecución en CPU con `sherpa-onnx`); el modelo cuantizado a INT8 ocupa 438,13 MiB en disco.
- GPU recomendadas: no se documentan GPU específicas; el modelo está orientado a inferencia en CPU.
- Cabe en GPU de consumo: sí, por tamaño (0,6 B en INT8), aunque el formato ONNX y la librería `sherpa-onnx` están pensados principalmente para CPU.
- Opciones de despliegue: `sherpa-onnx` (streaming recognizer con `encoder.int8.onnx`, `decoder.int8.onnx`, `joiner.int8.onnx` y `tokens.txt`), y la aplicación `syki` (Windows x64) con preset de descarga en un clic.
- Latencia y throughput estimados: no disponibles; la latencia está acotada por el tamaño de chunk de 560 ms, pero no se publican cifras concretas de throughput ni de tiempo real factor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| youshinh/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-onnx | 0,6 B | Streaming, chunk 560 ms | Japones | OpenMDW 1.1 | ONNX INT8 (sherpa-onnx) | Hugging Face |
| dena-ai/nemotron-3.5-asr-streaming-0.6b-ja-dialogue | 0,6 B | Streaming | Japones | OpenMDW 1.1 | Pesos originales (NeMo) | Hugging Face |
| Whisper (modelos grandes, offline) | Variable (hasta ~1,5 B en large) | Offline, ventana de 30 s | Multilingue | MIT / Apache | Varios (incl. ONNX) | Amplia |

La comparativa con modelos concretos de la misma categoría (ASR streaming en japonés de 0,6 B) no está disponible en la información proporcionada. La diferencia principal frente al modelo base es el formato: esta variante ofrece pesos ONNX INT8 listos para `sherpa-onnx`, mientras que el modelo original requiere el stack de NeMo. Frente a Whisper, el modelo está especializado en japonés conversacional y en streaming de baja latencia, mientras que Whisper está orientado a transcripción offline multilingüe de mayor precisión.

## Limitaciones y advertencias

- Solo soporta japonés; no está destinado a otros idiomas.
- No es adecuado para transcripción offline de alta precisión ni para audio de larga duración sin streaming; en esos casos el autor recomienda modelos Whisper no streaming de mayor tamaño.
- La cuantización INT8 y el chunk de 560 ms priorizan la latencia de streaming en CPU sobre la precisión máxima de transcripción, por lo que puede haber pérdida de exactitud respecto al modelo base.
- Riesgo de alucinación y errores en habla con ruido, acentos marcados o solapamiento de voces no está documentado, pero es inherente a los modelos ASR de este tamaño.
- La licencia OpenMDW 1.1 debe revisarse antes de uso comercial; no se detallan aquí sus restricciones concretas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado en fechas de 2026; se trata de una exportación reciente y poco validada por la comunidad.
- No se publican benchmarks ni métricas de precisión (WER/CER) para esta variante cuantizada.
- La integración con `syki` está documentada para Windows x64; el uso en otras plataformas requiere `sherpa-onnx` directamente.

## Enlaces

- Hugging Face: https://huggingface.co/youshinh/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-onnx
- Modelo base: https://huggingface.co/dena-ai/nemotron-3.5-asr-streaming-0.6b-ja-dialogue
- Descarga del bundle INT8: https://huggingface.co/youshinh/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-onnx/resolve/main/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-560ms-int8.zip
- Ficheros del repositorio: https://huggingface.co/youshinh/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-onnx/tree/main
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Repositorio sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Aplicacion syki (releases): https://github.com/youshinh/syki/releases/latest
