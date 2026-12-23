# vvpreo/gigaam-v4-onnx

## Resumen

GigaAM-v4 ONNX es una conversión a formato ONNX de los modelos de reconocimiento automático de voz (ASR) GigaAM-v4 desarrollados por SberDevices, publicada por el usuario vvpreo. Su propósito es permitir la inferencia con ONNX Runtime sin dependencia de PyTorch, cubriendo tanto el reconocimiento de ficheros completos como el modo streaming con pasos de 160, 320 y 640 ms. El modelo soporta ruso e inglés y se distribuye bajo licencia MIT.

La conversión se realizó desde los checkpoints oficiales de GigaAM-v4 mediante el exportador nativo `GigaAMStreaming.to_onnx(dynamic_context=True)` del repositorio salute-developers/GigaAM (commit `323ca6982c2238f9a7dd728e769dce09e1bcb908`, torch 2.8.0). El autor verificó la equivalencia con el código PyTorch original: 480 de 480 transcripciones coincidieron (30 grabaciones, ambos familias, ambas cabezas, fichero completo y tres pasos de streaming).

El repositorio ocupa 2,4 GB e incluye dos familias de modelos (CTC y RNNT), cada una con un encoder compartido y dos cabezas de salida: `e2e` (puntuación, mayúsculas y números en cifras) y `raw` (texto sin procesar). Es relevante para despliegues ligeros en CPU o entornos sin PyTorch, con una versión int8 que reduce el uso de memoria de 1,6 GB a unos 0,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de streaming GigaAM-v4 con cabezas CTC y RNNT (familia `v4_ctc_dynamic` y `v4_rnnt_dynamic`) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (contexto dinámico por fichero completo o pasos de streaming de 160/320/640 ms) |
| Tipos de cuantizacion | fp32 (encoder de 904 MB) e int8 con cuantización dinámica (229 MB) |
| Idiomas soportados | ruso (ru), inglés (en) |
| Licencia | MIT (heredada de GigaAM, SberDevices) |
| Formato de pesos | ONNX (`.onnx`), más ficheros `.yaml`, `.streaming.json` y `tokenizer.model` |

## Arquitectura y entrenamiento

La arquitectura corresponde a GigaAM-v4 en su variante de streaming, con un encoder compartido (`_stream_step.onnx`) que admite dos modos mediante el parámetro de entrada `context_frames`: con valor `-1` procesa la grabación completa con contexto completo, y con los valores definidos en `.streaming.json` ejecuta pasos de streaming. Cada familia incorpora dos cabezas: `e2e` (puntuación, mayúsculas y números en cifras) y `raw` (texto sin procesar). La familia CTC usa `_e2e_ctc.onnx` y `_raw_ctc.onnx`; la familia RNNT usa decoder y joint separados (`_{e2e,raw}_decoder.onnx`, `_{e2e,raw}_joint.onnx`) junto con `tokenizer.model`.

La preprocesación es idéntica a la de GigaAM v3: audio a 16 kHz, 64 filtros mel, ventana de 320 muestras y salto de 160. La cuantización int8 se aplica con cuantización dinámica sobre el mismo grafo, pensada para CPU. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO, ya que la model card solo describe la conversión a ONNX de los checkpoints oficiales.

## Capacidades

- Reconocimiento automático de voz (ASR) en ruso e inglés.
- Modo de fichero completo con contexto completo (`context_frames=-1`).
- Modo streaming con pasos configurables de 160, 320 y 640 ms.
- Dos cabezas de salida por familia: `e2e` con puntuación, mayúsculas y números en cifras, y `raw` con texto sin procesar.
- Dos familias de decodificación: CTC y RNNT.
- Inferencia con ONNX Runtime sin necesidad de PyTorch.
- Ejecución en CPU (versión int8) o en CUDA (versión fp32).
- Integración con el servicio up-and-run-stt, que expone una API compatible con OpenAI.

## Casos de uso

- Transcripción de reuniones y llamadas en ruso o inglés: el modo de fichero completo con `context_frames=-1` procesa la grabación entera con contexto completo, y la cabeza `e2e` entrega texto con puntuación, mayúsculas y números en cifras listo para actas.
- Subtitulado en tiempo real: el modo streaming con pasos de 160, 320 o 640 ms permite emitir transcripciones parciales con latencia controlada, adecuado para subtítulos o monitorización en directo.
- Servicio local de STT con API compatible con OpenAI: el modelo se usa dentro de up-and-run-stt, un contenedor Docker que expone un endpoint OpenAI-compatible para sustituir servicios en la nube en entornos con requisitos de privacidad.
- Despliegue en servidores sin GPU: la variante int8 (229 MB, unos 0,7 GB de memoria) permite ejecutar ASR en CPU con un coste de error de aproximadamente 3-5 % en grabaciones completas y del 10 % en streaming.
- Procesado por lotes de archivos de audio: la familia CTC con cabezas `e2e` y `raw` permite generar transcripciones normalizadas o texto crudo según la necesidad del pipeline posterior.
- Integración en aplicaciones de escritorio o edge: al no requerir PyTorch y usar ONNX Runtime, el modelo se puede empaquetar en aplicaciones locales de dictado o asistentes de voz en ruso e inglés.
- Evaluación comparativa de decodificadores: disponer de CTC y RNNT con las mismas cabezas permite medir diferencias de precisión y latencia entre ambas familias en el mismo pipeline.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la verificación de equivalencia con el código PyTorch original: 480 de 480 transcripciones coincidieron (30 grabaciones, ambas familias, ambas cabezas, fichero completo y tres pasos de streaming). También indica que la cuantización int8 introduce aproximadamente un 3-5 % más de errores en grabaciones completas y un 10 % en streaming respecto a fp32.

## Requisitos de hardware

- VRAM/memoria para inferencia: el encoder fp32 ocupa 904 MB y requiere aproximadamente 1,6 GB de memoria; la versión int8 ocupa 229 MB y requiere aproximadamente 0,7 GB.
- GPU recomendadas: no se especifican modelos concretos; la model card indica usar fp32 en CUDA.
- CPU: la variante int8 está pensada para CPU; no se indican requisitos mínimos de núcleos.
- Opciones de despliegue: ONNX Runtime (sin PyTorch); integración con el servicio up-and-run-stt en Docker con API compatible con OpenAI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible elaborar una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| GigaAM-v4 ONNX (este) | no disponible | contexto dinámico (fichero completo o streaming 160/320/640 ms) | MIT | ONNX (fp32 e int8) | Ruso e inglés, CTC y RNNT |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ruso e inglés; no hay información sobre otros idiomas.
- La cuantización int8 incrementa los errores aproximadamente un 3-5 % en grabaciones completas y un 10 % en streaming respecto a fp32.
- En CUDA se recomienda usar fp32; la model card no garantiza el comportamiento de int8 en GPU.
- No se dispone de información sobre sesgos, riesgo de alucinación o comportamiento en audio ruidoso más allá de lo indicado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día (23 de diciembre de 2026), por lo que no hay evidencia de uso en producción.
- La licencia MIT se hereda de GigaAM (SberDevices); conviene verificar los términos originales del proyecto upstream antes de uso comercial.
- El pipeline de Hugging Face no está disponible, por lo que no se puede cargar directamente con `transformers`; requiere ONNX Runtime y la configuración incluida (`.yaml`, `.streaming.json`).

## Enlaces

- Hugging Face: https://huggingface.co/vvpreo/gigaam-v4-onnx
- Repositorio oficial GigaAM (salute-developers): https://github.com/salute-developers/GigaAM
- Script de conversión: https://github.com/vvpreo/up-and-run-stt (archivo `scripts/convert_onnx.py`)
- Servicio up-and-run-stt: https://github.com/vvpreo/up-and-run-stt
