# Tryll/tinyasr-zh-sherpa-onnx-int8

## Resumen

TinyASR zh para sherpa-onnx (int8) es una conversion a ONNX con cuantizacion dinamica int8 del checkpoint en chino simplificado de TinyASR, un modelo de reconocimiento automatico del habla (ASR) publicado por TelegramMessenger. La conversion la ha realizado el usuario Tryll y no constituye una release oficial del proyecto TinyASR.

El modelo resuelve la necesidad de ejecutar ASR en chino en entornos con recursos limitados mediante el runtime sherpa-onnx, que permite inferencia offline en CPU. Al estar cuantizado a int8 y almacenar los pesos en formato ONNX con datos externos compartidos entre grafos por idioma, el repositorio ocupa aproximadamente 0,1 GB, lo que facilita su despliegue en dispositivos de borde.

Su relevancia radica en que amplia el ecosistema sherpa-onnx con soporte para la arquitectura TinyASR (requiere una build posterior a la 2.0.4) y ofrece un punto de partida listo para usar en aplicaciones de transcripcion en chino simplificado con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | TinyASR (familia TZF4 / Zipformer TZF7 segun el script de exportacion); encoder-decoder con joiner estilo transducer |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 dinamico (ONNX Runtime); decoder recurrente en float32 |
| Idiomas soportados | chino simplificado (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (grafos encoder/decoder/joiner por idioma) con datos externos en `*.weights` |

## Arquitectura y entrenamiento

El modelo es una conversion del checkpoint en chino de TinyASR (revision `044d057f3a5b9145c0ffd9a4db7f9353ddf376b7`, SHA-256 `f875fb6aae8cde09a5df1f503e88560db878f52d5c324ba59590c3938f0bdb15`). La arquitectura subyacente es TinyASR, un modelo de reconocimiento del habla de tipo transducer con encoder, decoder y joiner, exportado mediante el script `scripts/tiny_asr/export_onnx.py` de sherpa-onnx, modificado para leer el numero de salidas de duracion desde los pesos y aceptar los formatos TZF4 y Zipformer TZF7.

La cuantizacion se ha realizado con cuantizacion dinamica int8 de ONNX Runtime, manteniendo el decoder recurrente en float32. Los pesos se almacenan una sola vez en archivos `*.weights` (datos externos de ONNX) y se comparten entre los grafos pequenos de cada idioma, por lo que todos los archivos deben mantenerse en la misma carpeta. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion de los datos ni el uso de tecnicas como RLHF o DPO.

## Capacidades

- Reconocimiento automatico del habla en chino simplificado (zh) en modo offline.
- Inferencia mediante decoder greedy (`greedy_search`) en sherpa-onnx.
- Ejecucion en CPU gracias a la cuantizacion int8 y al runtime sherpa-onnx.
- Integracion con el CLI `sherpa-onnx-offline` y, por extension, con las APIs de sherpa-onnx.
- No se documentan capacidades de tool calling, agentes, vision, audio adicional ni modo de razonamiento.

## Casos de uso

- Transcripcion de reuniones en chino: el modelo puede procesar grabaciones de audio en chino simplificado de forma offline con `sherpa-onnx-offline`, sin depender de servicios en la nube.
- Subtitulado local de video: al ejecutarse en CPU con un repositorio de 0,1 GB, es adecuado para generar subtitulos en chino en equipos sin GPU.
- Asistentes de voz en dispositivos de borde: su tamano reducido y su formato ONNX permiten integrarlo en aplicaciones de escritorio o embebidas que necesiten reconocimiento de voz en chino.
- Transcripcion de notas de voz en mensajeria: encaja en escenarios donde se requiere procesar audio corto en local con baja huella de memoria.
- Pipelines de archivado y busqueda de audio: permite convertir grandes volumenes de audio en chino a texto para indexacion posterior.
- Prototipado de aplicaciones ASR: sirve como punto de partida para desarrolladores que quieran evaluar TinyASR en chino dentro del ecosistema sherpa-onnx antes de invertir en infraestructura mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el modelo esta pensado para ejecucion en CPU mediante sherpa-onnx.
- GPU recomendadas: no disponible; no se documenta uso de GPU.
- Cabe en consumer GPU: no disponible; el despliegue documentado es en CPU.
- Opciones de despliegue: sherpa-onnx (build posterior a 2.0.4) con `sherpa-onnx-offline` y `greedy_search`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TinyASR zh sherpa-onnx int8 (este) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (conversion no oficial) |
| TinyASR (TelegramMessenger) checkpoint zh float32 | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face (oficial) |
| Alternativas ASR en chino para sherpa-onnx | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es una conversion no oficial realizada por Tryll; no cuenta con el respaldo del equipo de TinyASR.
- Solo soporta chino simplificado (zh); no se documentan otros idiomas en este repositorio.
- Requiere una build de sherpa-onnx posterior a la 2.0.4 con soporte para TinyASR; versiones anteriores no podran cargar el modelo.
- Todos los archivos (grafos por idioma y `*.weights`) deben mantenerse en la misma carpeta para que los datos externos de ONNX se resuelvan correctamente.
- La cuantizacion int8 dinamica puede introducir degradacion en la precision de transcripcion respecto al checkpoint float32 original; no se han publicado mediciones al respecto.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni calidad en condiciones de ruido.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar el archivo `LICENSE` del repositorio y los terminos del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/Tryll/tinyasr-zh-sherpa-onnx-int8
- Modelo base TinyASR: https://huggingface.co/TelegramMessenger/TinyASR
- Checkpoint zh float32: https://huggingface.co/TelegramMessenger/TinyASR/blob/044d057f3a5b9145c0ffd9a4db7f9353ddf376b7/checkpoints/float32/zh/model.dequantized.safetensors
