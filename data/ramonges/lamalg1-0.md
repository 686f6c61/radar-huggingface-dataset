# ramonges/Lamalg1.0

## Resumen

Lamalg1.0 es un modelo de reconocimiento automático del habla (ASR) en streaming, desarrollado por el usuario ramonges como un fine-tuning de `csukuangfj/sherpa-onnx-streaming-zipformer-en-2023-06-21`. Está diseñado para transcribir presentaciones, discursos y webcasts en inglés, ejecutándose localmente sobre CPU mediante el runtime de sherpa-onnx en formato ONNX.

El modelo emplea la arquitectura Zipformer en modo streaming, lo que permite emitir transcripciones parciales a medida que llega el audio, con una salida normalizada en minúsculas y sin puntuación. Su repo ocupa aproximadamente 0,4 GB, lo que facilita el despliegue en entornos sin GPU.

Su relevancia actual radica en que ofrece una alternativa ligera y de código abierto (licencia Apache 2.0 para pesos y vocabulario, MIT para el código de inferencia) para pipelines de transcripción en tiempo real en local, sin depender de servicios en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Zipformer (streaming ASR, modelo base sherpa-onnx) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio en streaming, no especificada) |
| Tipos de cuantización | no disponible (pesos distribuidos en formato ONNX; cuantización concreta no indicada) |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 (pesos y vocabulario); MIT (código de inferencia) |
| Formato de pesos | ONNX (ejecutado con onnxruntime / sherpa-onnx) |

Datos adicionales: tamaño del repo 0,4 GB; pipeline declarado `automatic-speech-recognition`; librería `onnxruntime`; entrada esperada WAV 16 kHz mono 16-bit PCM.

## Arquitectura y entrenamiento

Lamalg1.0 es un fine-tuning del modelo `csukuangfj/sherpa-onnx-streaming-zipformer-en-2023-06-21`. La arquitectura Zipformer es una variante de transformer orientada a ASR en streaming que procesa el audio de forma incremental, permitiendo la decodificación parcial mientras se reproduce o captura el audio. El modelo está exportado a ONNX y se ejecuta mediante sherpa-onnx sobre onnxruntime en CPU.

La model card no proporciona detalles sobre el volumen de datos de entrenamiento, la composición del dataset de fine-tuning, ni si se emplearon técnicas de ajuste como RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas añadidas en este fine-tuning respecto al modelo base. La salida del modelo es texto en minúsculas y sin puntuación.

## Capacidades

- Reconocimiento automático del habla en inglés sobre audio de 16 kHz mono, 16-bit PCM.
- Transcripción en streaming con resultados parciales (modo `--stream`), donde las palabras parciales pueden cambiar.
- Ejecución local en CPU mediante onnxruntime / sherpa-onnx, sin requerir GPU ni conexión a la nube.
- Salida de texto normalizado en minúsculas y sin puntuación.
- No se documenta soporte de tool calling, razonamiento multi-paso, agentes, visión, audio bidireccional ni capacidades multilingües más allá del inglés.

## Casos de uso

- Transcripción de presentaciones y discursos: el modelo procesa archivos WAV de 16 kHz y devuelve la transcripción en minúsculas, adecuado para generar actas o subtítulos aproximados de charlas grabadas.
- Webcasts y podcasts en local: al ejecutarse en CPU sin dependencias de red, permite transcribir contenido de audio sin enviar datos a servicios externos.
- Subtitulado en streaming: el modo `--stream` emite resultados parciales a velocidad de reproducción, útil para mostrar texto en tiempo real durante una emisión.
- Pipelines de archivado de audio: con solo 0,4 GB de repo y runtime ONNX, se puede integrar en servidores modestos para indexar grabaciones en inglés.
- Prototipado de aplicaciones de voz: sirve como base para experimentar con ASR embebido antes de escalar a modelos mayores.
- Transcripción de reuniones internas en inglés: siempre que la calidad del audio sea buena (sin voces solapadas ni ruido de fondo), puede alimentar búsquedas sobre el texto generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 0 GB (diseñado para CPU; no requiere GPU).
- GPU recomendadas: no aplica; el modelo está pensado para CPU con onnxruntime.
- Cabe en consumer GPU: sí, aunque su uso previsto es en CPU; no se documentan requisitos de VRAM para GPU.
- Opciones de despliegue: onnxruntime / sherpa-onnx; scripts incluidos `transcribe.py` (con opción `--stream`); descarga vía `huggingface_hub` con el comando `hf download`.
- Latencia y throughput estimados: no disponibles; el modo streaming emite resultados parciales a velocidad de reproducción.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Licencia | Formato | Streaming |
|---|---|---|---|---|---|
| Lamalg1.0 | Zipformer ASR (fine-tune) | inglés | Apache 2.0 / MIT | ONNX | sí |
| csukuangfj/sherpa-onnx-streaming-zipformer-en-2023-06-21 (modelo base) | Zipformer ASR | inglés | no disponible en la información | ONNX | sí |
| Whisper (variantes) | Transformer ASR | multilingüe | MIT (según variante) | no disponible en la información | no nativo en la información disponible |

Nota: los datos de comparación con modelos alternativos distintos del modelo base no están disponibles en la información proporcionada; la fila de Whisper es una referencia general de categoría y no se ha verificado en esta búsqueda.

## Limitaciones y advertencias

- Solo soporta inglés (`en`); no se documenta multilingüismo.
- Produce texto en minúsculas y sin puntuación, lo que puede requerir post-procesado si se necesita formato legible.
- Voces solapadas, ruido de fondo y acentos poco habituales pueden reducir la precisión.
- Riesgo de errores en nombres propios, cifras y términos financieros: la model card recomienda verificar estos elementos contra el audio.
- En modo streaming, las palabras parciales pueden cambiar respecto al resultado final.
- Licencia: Apache 2.0 para pesos y vocabulario, MIT para el código de inferencia; se debe revisar el archivo NOTICE para atribución.
- No se han publicado benchmarks, por lo que el rendimiento comparativo no está cuantificado.
- El autor declara `inference: false` en los metadatos, aunque el uso se realiza mediante los scripts incluidos en el repo.

## Enlaces

- Hugging Face: https://huggingface.co/ramonges/Lamalg1.0
- Archivos del modelo: https://huggingface.co/ramonges/Lamalg1.0/tree/main/Lamalg1.0
- Licencia (Apache 2.0): https://huggingface.co/ramonges/Lamalg1.0/blob/main/Lamalg1.0/LICENSE
- Licencia de código (MIT): https://huggingface.co/ramonges/Lamalg1.0/blob/main/Lamalg1.0/LICENSE-MIT
- Atribución: https://huggingface.co/ramonges/Lamalg1.0/blob/main/Lamalg1.0/NOTICE
- Modelo base: https://huggingface.co/csukuangfj/sherpa-onnx-streaming-zipformer-en-2023-06-21
