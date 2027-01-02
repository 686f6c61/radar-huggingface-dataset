# Tryll/tinyasr-hi-mr-ur-sherpa-onnx-int8

## Resumen

TinyASR hi-mr-ur sherpa-onnx int8 es una exportación a ONNX del checkpoint multilingüe hi-mr-ur de TinyASR, un modelo de reconocimiento automático de voz (ASR) de la familia TelegramMessenger/TinyASR. La conversión la ha realizado Tryll y no se trata de una release oficial de TinyASR, tal como indica la propia model card. El modelo cubre tres idiomas: hindi (hi), maratí (mr) y urdu (ur).

El paquete está pensado para su uso con sherpa-onnx (build posterior a 2.0.4) y el modo de decodificación `greedy_search`. La cuantización se ha hecho con cuantización dinámica int8 de ONNX Runtime, manteniendo el decodificador recurrente en float32, y los pesos se almacenan una sola vez en ficheros `*.weights` compartidos entre los grafos por idioma. El repositorio ocupa aproximadamente 0,1 GB.

Su relevancia radica en que permite desplegar un ASR multilingüe para hindi, maratí y urdu en entornos con recursos limitados mediante sherpa-onnx, sin necesidad de GPU ni de frameworks de deep learning completos. La licencia Apache-2.0 facilita su integración en productos y pipelines comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR de tipo Zipformer/TinyASR con decodificador recurrente y joiner (estructura encoder-decoder-joiner de sherpa-onnx) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamico (ONNX Runtime); decodificador recurrente en float32 |
| Idiomas soportados | hi (hindi), mr (marati), ur (urdu) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (con datos externos en ficheros `*.weights`) |

## Arquitectura y entrenamiento

El modelo es una conversión ONNX cuantizada del checkpoint hi-mr-ur de TinyASR, identificado en la model card con la revisión `044d057f3a5b9145c0ffd9a4db7f9353ddf376b7` y hash SHA-256 `2f3c4b5885386a377d421587c90b092e04ffafe73b671742b04de5ee9bc6c2ef`. La exportación se realizó con el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, modificado para leer el número de salidas de duración desde los pesos y aceptar los formatos TZF4 y Zipformer TZF7.

La cuantización emplea cuantización dinámica int8 de ONNX Runtime, con la particularidad de que el decodificador recurrente se mantiene en float32. Los pesos se almacenan una única vez en ficheros `*.weights` (datos externos de ONNX) y se comparten entre un grafo pequeño por idioma (`encoder.hi.onnx`, `decoder.hi.onnx`, `joiner.hi.onnx`, y equivalentes para `mr` y `ur`). No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo ajuste con RLHF o DPO.

## Capacidades

- Reconocimiento automático de voz offline para hindi, maratí y urdu.
- Decodificación greedy (`greedy_search`) mediante el runtime sherpa-onnx.
- Soporte multilingüe con grafos separados por idioma que comparten los mismos pesos.
- Ejecución en CPU sin dependencias de frameworks de deep learning pesados.
- Salidas con marcas de tiempo por segmento, según el formato estándar de sherpa-onnx (no detallado en la model card).
- No se documentan capacidades de traducción, identificación de idioma automática, diarización ni tool calling.

## Casos de uso

- Subtitulado offline de audio en hindi, maratí o urdu: el modelo puede transcribir ficheros WAV mediante `sherpa-onnx-offline` sin conexión a red, lo que resulta adecuado para archivos de audio de plataformas de mensajería o medios de comunicación.
- Transcripción en aplicaciones de mensajería (contexto del modelo base TelegramMessenger/TinyASR): integrable en clientes de mensajería para convertir notas de voz en texto en dispositivos de gama media.
- Sistemas de atención al ciudadano en la India: permite transcribir llamadas o mensajes en hindi, maratí y urdu para su posterior indexación o búsqueda, con un coste de cómputo bajo al correr en CPU.
- Procesamiento por lotes en servidores sin GPU: el formato int8 reduce el uso de memoria y permite transcribir grandes volúmenes de audio en CPU con sherpa-onnx.
- Integración en dispositivos embebidos o Raspberry Pi: al ocupar el repositorio unos 0,1 GB y no requerir GPU, puede desplegarse en hardware con recursos limitados para dictado o control por voz.
- Generación de conjuntos de datos etiquetados: servir como primer paso de transcripción automática para construir corpus de habla en hindi, maratí y urdu que después se revisen manualmente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se requiere GPU; el modelo está cuantizado a int8 y pensado para ejecución en CPU. El repositorio ocupa aproximadamente 0,1 GB en disco.
- GPU recomendadas: no aplica; cualquier CPU moderna es suficiente según el diseño de sherpa-onnx.
- Compatibilidad con GPU de consumo: no es necesaria; puede ejecutarse en CPU de portátiles, Raspberry Pi y dispositivos embebidos.
- Opciones de despliegue: sherpa-onnx (build posterior a 2.0.4) con `sherpa-onnx-offline` y `greedy_search`. No se documentan otras opciones (vLLM, llama.cpp, TGI no aplican a este formato).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| TinyASR hi-mr-ur sherpa-onnx int8 (este) | no disponible | no disponible | hi, mr, ur | Apache-2.0 | ONNX int8 con datos externos |
| TelegramMessenger/TinyASR (hi-mr-ur, float32) | no disponible | no disponible | hi, mr, ur | Apache-2.0 (según la model card) | safetensors |
| Otros ASR multilingües para lenguas de la India (p. ej. Whisper, IndicWhisper) | no disponible en esta ficha | no disponible | múltiples | variable | variable |

La comparativa con alternativas externas no se puede completar con datos verificados en la información proporcionada; los datos de Whisper o IndicWhisper no aparecen en la búsqueda.

## Limitaciones y advertencias

- Es una conversión no oficial de Tryll; no está respaldada por el equipo de TinyASR ni de TelegramMessenger.
- La cuantización int8 puede degradar la precisión respecto al checkpoint float32 original; no se han publicado métricas comparativas.
- Solo cubre hindi, maratí y urdu; no se documenta detección automática de idioma, por lo que el usuario debe seleccionar el grafo correspondiente.
- Requiere una build de sherpa-onnx posterior a la 2.0.4 con soporte de TinyASR; versiones anteriores no cargarán los grafos.
- Todos los ficheros (`*.onnx`, `*.weights`, `tokens.txt`) deben mantenerse en la misma carpeta para que los datos externos de ONNX se resuelvan correctamente.
- No se dispone de datos sobre sesgos, tasa de alucinación o rendimiento en audio con ruido o acentos específicos.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el fichero LICENSE del repositorio y las condiciones del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia pública de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Tryll/tinyasr-hi-mr-ur-sherpa-onnx-int8
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint de referencia: https://huggingface.co/TelegramMessenger/TinyASR/blob/044d057f3a5b9145c0ffd9a4db7f9353ddf376b7/checkpoints/float32/hi-mr-ur/model.dequantized.safetensors
- sherpa-onnx (repositorio y scripts de exportación): https://github.com/k2-fsa/sherpa-onnx
