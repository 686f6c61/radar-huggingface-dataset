# Tryll/tinyasr-ja-sherpa-onnx-int8

## Resumen

Tryll/tinyasr-ja-sherpa-onnx-int8 es una exportación a ONNX en cuantización int8 del checkpoint en japonés de TinyASR, un modelo de reconocimiento automático del habla (ASR) publicado por TelegramMessenger en el repositorio TinyASR. La conversión la ha realizado el usuario Tryll y no constituye una versión oficial de TinyASR, tal como indica la propia model card.

El objetivo del modelo es ofrecer inferencia ASR en japonés de forma ligera y portable mediante sherpa-onnx, un runtime de inferencia de código abierto orientado a despliegue local. Al estar exportado a ONNX con cuantización dinámica int8 de ONNX Runtime, el paquete completo ocupa aproximadamente 0,1 GB, lo que lo hace adecuado para entornos con recursos limitados (dispositivos embebidos, móviles o CPU sin GPU).

Su relevancia radica en que facilita integrar el reconocimiento de voz en japonés en aplicaciones offline sin depender de servicios en la nube, a costa de asumir las limitaciones de una conversión de terceros con cuantización agresiva y de un ecosistema de ejecución muy específico (sherpa-onnx posterior a la versión 2.0.4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base TinyASR; la model card menciona un decoder recurrente y formatos Zipformer TZF) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamico (ONNX Runtime); el decoder recurrente permanece en float32 |
| Idiomas soportados | japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (datos externos en `*.weights` compartidos entre grafos por idioma) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura completa del modelo base TinyASR ni su proceso de entrenamiento (número de tokens, composición del dataset, técnicas de alineamiento o refinamiento). Lo que sí se indica es que el checkpoint original en float32 (revisión `044d057f3a5b9145c0ffd9a4db7f9353ddf376b7`, SHA-256 `7b9be41eb965c671307c74a477389b986192d01b4b35a2bf525268e3bc014121`) se exportó con el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, modificado por Tryll para leer el número de salidas de duración desde los pesos y aceptar los formatos TZF4 y Zipformer TZF7. Esto sugiere una arquitectura tipo transducer con encoder y joiner basados en Zipformer y un decoder recurrente.

Posteriormente se aplicó cuantización dinámica int8 de ONNX Runtime, dejando el decoder recurrente en float32. Los pesos se almacenan una sola vez en archivos `*.weights` (datos externos de ONNX) y se comparten entre los grafos pequeños de encoder, decoder y joiner de cada idioma. En este repositorio solo se incluye el idioma `ja`. No hay información sobre innovaciones de entrenamiento ni sobre el dataset utilizado.

## Capacidades

- Reconocimiento automático del habla en japonés en modo offline (pipeline `automatic-speech-recognition`).
- Decodificación con `greedy_search`, según la model card.
- Ejecución sobre sherpa-onnx (requiere una build con soporte de TinyASR posterior a 2.0.4).
- Formato ONNX con cuantización int8 para despliegue en CPU y entornos ligeros.
- No se documentan capacidades de traducción, diarización, puntuación, tool calling, agentes ni multilingüismo más allá del japonés.

## Casos de uso

- Transcripción offline en dispositivos embebidos: el paquete de ~0,1 GB en ONNX int8 puede ejecutarse en placas como Raspberry Pi o dispositivos Android mediante sherpa-onnx, sin conexión a internet ni servicios externos.
- Subtitulado local de audio en japonés: se puede integrar en aplicaciones de escritorio que transcriban grabaciones o vídeos en japonés usando el pipeline `sherpa-onnx-offline` con los ficheros `encoder.ja.onnx`, `decoder.ja.onnx` y `joiner.ja.onnx`.
- Asistentes de voz para aplicaciones japonesas: al ser un modelo ligero y de ejecución local, sirve como capa de reconocimiento en asistentes de voz con requisitos de privacidad (datos que no salen del dispositivo).
- Prototipado rápido de pipelines ASR: para desarrolladores que quieran evaluar TinyASR en japonés sin entrenar ni convertir pesos, este repositorio ofrece un punto de partida listo para sherpa-onnx.
- Investigación en ASR de bajo consumo: permite medir latencia y precisión de un modelo cuantizado en int8 frente al checkpoint float32 original en tareas de reconocimiento en japonés.
- Integración en sistemas de transcripción de atención al cliente en japonés: el modelo puede procesar grabaciones almacenadas por lotes en servidores CPU, evitando costes de GPU y de APIs de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el tamaño del repositorio (0,1 GB) sugiere que puede ejecutarse en CPU y en GPUs de gama baja, aunque no se detallan cifras de memoria.
- GPU recomendadas: no disponible. Al ser un modelo ONNX int8 orientado a sherpa-onnx, el caso de uso previsto es CPU; no se mencionan GPUs concretas como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: previsiblemente sí, dado el tamaño reducido, aunque la model card no lo confirma.
- Opciones de despliegue: sherpa-onnx (posterior a 2.0.4) con `greedy_search`, mediante la CLI `sherpa-onnx-offline`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota operativa: los pesos están en archivos `*.weights` externos, por lo que todos los ficheros deben mantenerse en la misma carpeta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Tryll/tinyasr-ja-sherpa-onnx-int8 | no disponible | no disponible | ja | Apache-2.0 | ONNX (int8) | Exportacion no oficial de TinyASR para sherpa-onnx |
| TelegramMessenger/TinyASR (checkpoint ja, float32) | no disponible | no disponible | ja (entre otros) | Apache-2.0 | safetensors | Modelo base oficial en float32 |
| Otros modelos ASR compactos para sherpa-onnx | no disponible | no disponible | — | — | ONNX | No se dispone de datos comparativos en la información proporcionada |

No se dispone de otros modelos comparables con datos verificados en la información disponible, por lo que no se ofrecen cifras de rendimiento comparadas.

## Limitaciones y advertencias

- No es una versión oficial de TinyASR: fue convertida por Tryll, por lo que la precisión puede diferir del checkpoint float32 original.
- La cuantización int8 dinámica puede introducir degradaciones en la precisión del reconocimiento; la model card no reporta métricas (WER) para cuantificar el impacto.
- Solo cubre el idioma japonés; no se documenta soporte para otros idiomas.
- Requiere una versión específica de sherpa-onnx (posterior a 2.0.4) con soporte de TinyASR y decodificación `greedy_search`; no es compatible con otros runtimes.
- Los ficheros `*.weights` deben permanecer junto a los grafos ONNX; mover o renombrar ficheros puede romper la carga.
- No se han publicado benchmarks, por lo que el rendimiento real en producción no está validado.
- Licencia Apache-2.0 heredada del repositorio TinyASR en la revisión indicada; se recomienda revisar el fichero `LICENSE` incluido.
- Sin datos sobre sesgos, robustez ante ruido, acentos o solapamiento de hablantes.

## Enlaces

- Hugging Face: https://huggingface.co/Tryll/tinyasr-ja-sherpa-onnx-int8
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint float32 en japonés: https://huggingface.co/TelegramMessenger/TinyASR/blob/044d057f3a5b9145c0ffd9a4db7f9353ddf376b7/checkpoints/float32/ja/model.dequantized.safetensors
