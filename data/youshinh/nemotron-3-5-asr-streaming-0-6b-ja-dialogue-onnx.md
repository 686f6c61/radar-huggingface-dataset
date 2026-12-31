# youshinh/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-onnx

## Resumen

`youshinh/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-onnx` es una exportación a ONNX con cuantización INT8 del modelo de reconocimiento automático del habla (ASR) en japonés `dena-ai/nemotron-3.5-asr-streaming-0.6b-ja-dialogue`, publicada por el usuario youshinh. El modelo original, de 0,6B parámetros y diseñado por dena-ai, está especializado en reconocimiento de habla espontánea (diálogo hablado) en japonés con capacidad de transcripción en streaming.

Esta versión empaqueta el modelo en formato ONNX cuantizado a INT8 con un tamaño de chunk de 560 ms, lista para su uso con la librería `sherpa-onnx`. El objetivo es proporcionar ASR japonés de baja latencia ejecutable localmente sobre CPU, orientado a aplicaciones de entrada de voz y transcripción en tiempo real. La cuantización y el chunking priorizan la latencia sobre la precisión máxima de transcripción offline.

Es relevante porque ofrece una alternativa ligera (<500 MiB) y ejecutable sin GPU para ASR japonés en streaming, con una licencia permisiva (OpenMDW 1.1) y compatibilidad con herramientas de código abierto como `sherpa-onnx` y la aplicación `syki`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ASR en streaming tipo transducer (ficheros encoder, decoder y joiner, patrón NeMo) |
| Parametros totales | 0,6B (según el nombre del modelo y el modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (chunk de streaming de 560 ms) |
| Tipos de cuantizacion | INT8 |
| Idiomas soportados | japonés (ja) |
| Licencia | OpenMDW License 1.1 |
| Formato de pesos | ONNX (encoder.int8.onnx, decoder.int8.onnx, joiner.int8.onnx, tokens.txt) |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transducer (encoder, decoder y joiner) típica de los modelos ASR de NeMo, exportada a ONNX en tres grafos separados y cuantizada a INT8. El chunk de procesamiento es de 560 ms, lo que define la granularidad de la decodificación en streaming. Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO o técnicas de regularización) no están disponibles en la información proporcionada.

La innovación destacable de esta ficha concreta es la exportación reproducible mediante `k2-fsa/sherpa-onnx` (`scripts/nemo/nemotron-3.5-asr-streaming-0.6b/export_onnx.py --chunk-size-ms 560`) y la cuantización INT8, que reduce el tamaño a 438,13 MiB y permite inferencia en CPU sin GPU. La entrada esperada es audio PCM mono a 16 kHz.

## Capacidades

- Reconocimiento automático del habla en japonés con decodificación en streaming.
- Especialización en diálogo hablado (japonés coloquial y conversacional).
- Inferencia de baja latencia con chunk de 560 ms.
- Ejecución local sobre CPU mediante `sherpa-onnx` (INT8).
- Integración con la aplicación `syki` (preset de entrada de voz con descarga en un clic).
- Entrada de audio: PCM mono a 16 kHz.
- No soporta otros idiomas distintos del japonés.
- No orientado a transcripción offline por lotes de alta precisión.

## Casos de uso

- Entrada de voz en escritorio: integrar el modelo en aplicaciones tipo dictado o asistentes locales para transcribir voz en tiempo real en japonés, aprovechando el chunk de 560 ms y la ejecución en CPU sin GPU.
- Atención al cliente en japonés: transcripción en vivo de llamadas o chats de voz para generar subtítulos o registros, gracias a que está entrenado sobre diálogo hablado.
- Subtitulado en directo de vídeo o streaming: generación de subtítulos en japonés con baja latencia mediante `sherpa-onnx`, adecuado para contenido en directo donde no se puede esperar a un modelo offline.
- Asistentes de voz embebidos: despliegue en dispositivos con CPU como Raspberry Pi o mini-PC, ya que el bundle INT8 ocupa menos de 500 MiB y no requiere GPU.
- Transcripción de reuniones en tiempo real: captura de conversación en japonés con actualizaciones incrementales cada 560 ms para paneles de notas en vivo.
- Integración en aplicaciones `syki`: activación del preset de reconocimiento en streaming desde la configuración de entrada de voz para dictado local sin servicios en la nube.
- Prototipado de pipelines ASR con `sherpa-onnx`: uso como modelo de referencia japonés en pruebas de latencia y evaluación comparativa frente a modelos offline tipo Whisper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se requiere GPU; el bundle INT8 (438,13 MiB) está pensado para ejecución en CPU.
- GPU recomendadas: no aplica (optimizado para CPU); no se indican requisitos de GPU.
- Cabe en consumer GPU: no aplica; el modelo está orientado a CPU, por lo que puede ejecutarse en equipos sin GPU dedicada.
- Opciones de despliegue: `sherpa-onnx` (streaming recognizer con encoder/decoder/joiner ONNX y tokens.txt) y la aplicación de escritorio `syki` (Windows x64, configuración en Settings → Voice Input).
- Latencia y throughput estimados: no disponibles; la latencia de streaming viene determinada por el chunk de 560 ms.
- Audio de entrada requerido: 16 kHz mono PCM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / chunk | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| `youshinh/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-onnx` | 0,6B | chunk de 560 ms | japonés | OpenMDW 1.1 | ONNX INT8 |
| `dena-ai/nemotron-3.5-asr-streaming-0.6b-ja-dialogue` (base) | 0,6B | no disponible | japonés | OpenMDW 1.1 | no disponible (modelo NeMo) |
| Modelos ASR japonés offline tipo Whisper | no disponible | no aplica (offline) | multilingüe | no disponible | no disponible |
| Otros modelos ASR en streaming de la familia Nemotron 3.5 | no disponible | no disponible | no disponible | no disponible | no disponible |

No hay datos de benchmarks ni de modelos comparables adicionales en la información disponible.

## Limitaciones y advertencias

- Solo soporta japonés; el uso en otros idiomas queda fuera de alcance.
- El modelo está pensado para diálogo hablado; el rendimiento en otros dominios (lectura de noticias, textos técnicos) no está documentado.
- La cuantización INT8 y el chunking de 560 ms sacrifican precisión frente a modelos offline de mayor tamaño para privilegiar la latencia en streaming en CPU.
- No es adecuado para transcripción offline por lotes de máxima precisión (la propia model card recomienda modelos Whisper grandes no streaming para ese caso).
- Riesgo de alucinación y errores de reconocimiento en audio ruidoso o con voces superpuestas: no se han publicado métricas (WER) en la información disponible.
- La licencia OpenMDW 1.1 es personalizada ("other"); hay que revisar sus condiciones antes de uso comercial.
- Los ficheros se distribuyen en un ZIP (438,13 MiB) fuera de la estructura estándar de pesos; es necesario descomprimir y apuntar `sherpa-onnx` a los cuatro ficheros.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; se trata de una exportación de terceros sobre el modelo base de dena-ai.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/youshinh/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-onnx
- Modelo base: https://huggingface.co/dena-ai/nemotron-3.5-asr-streaming-0.6b-ja-dialogue
- Descarga del bundle INT8: https://huggingface.co/youshinh/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-onnx/resolve/main/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-560ms-int8.zip
- Repositorio de ficheros: https://huggingface.co/youshinh/nemotron-3.5-asr-streaming-0.6b-ja-dialogue-onnx/tree/main
- Licencia OpenMDW 1.1: https://openmdw.ai/license/1-1/
- Aplicación syki (releases): https://github.com/youshinh/syki/releases/latest
