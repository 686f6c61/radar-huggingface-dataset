# Younicorn/nemotron-3.5-asr-streaming-0.6b-ONNX

## Resumen

Younicorn/nemotron-3.5-asr-streaming-0.6b-ONNX es una distribucion en formato ONNX del modelo de reconocimiento automatico del habla (ASR) en streaming nvidia/nemotron-3.5-asr-streaming-0.6b, publicado por el usuario Younicorn. No se trata de un modelo nuevo entrenado desde cero, sino de una conversion y cuantizacion del modelo base de NVIDIA a grafos ONNX en multiples precisiones, empaquetados todos en un unico repositorio. El objetivo es permitir la inferencia del modelo ASR en entornos ONNX Runtime (Python, C++, C#, transformers.js) sin depender del stack original de NVIDIA.

El modelo base tiene aproximadamente 0,6 mil millones de parametros y esta disenado para transcripcion de voz en tiempo real (streaming), lo que lo hace adecuado para aplicaciones de baja latencia como subtitulado en directo, asistentes de voz o transcripcion de reuniones. La relevancia de esta distribucion radica en que ofrece siete variantes de precision (desde fp16 hasta cuantizaciones dinamicas de ~4,5 bits) con metricas de calidad, velocidad y VRAM medidas en una RTX 4070 Ti, lo que facilita la eleccion segun el hardware objetivo.

El repositorio ocupa 5,4 GB e incluye pesos externos junto a cada grafo (`*.onnx_data`). La licencia es la del modelo base de NVIDIA (etiquetada como "other", base-model-licence), por lo que las restricciones de uso comercial heredan las del modelo original. No se dispone de informacion sobre el pipeline declarado ni sobre los idiomas soportados mas alla de los datos de evaluacion en ingles y frances.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base ASR streaming de NVIDIA; arquitectura concreta no especificada en la informacion) |
| Parametros totales | ~0,6 mil millones (segun nombre del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo ASR en streaming; ventana de audio no especificada) |
| Tipos de cuantizacion | fp16, int16 (A16W8), q8f16, yd-q4mf16 (~4,85 bits), yd-q4sf16 (~4,5 bits), yd-q4xf16 (~5,3 bits), yd-q8xf16 (~9,0 bits) |
| Idiomas soportados | no disponible (evaluado en ingles y frances en la model card) |
| Licencia | other (base-model-licence, heredada de nvidia/nemotron-3.5-asr-streaming-0.6b) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de encoder/decoder, atencion, mecanismo de streaming). Se sabe que es un modelo ASR orientado a streaming, con aproximadamente 0,6 mil millones de parametros, y que el trabajo de Younicorn consiste en la conversion a ONNX y la cuantizacion en varias precisiones, no en un reentrenamiento. No se proporcionan datos sobre el numero de tokens de audio, composicion del dataset de entrenamiento ni si hubo tecnicas de alineacion como RLHF o DPO.

La innovacion tecnica destacable de esta distribucion es el esquema de cuantizacion "Youni Dynamic", que ofrece variantes de 4,5 a 9,0 bits con distintas fidelidades respecto al grafo float32 de referencia (similitud coseno de 0,952 a 0,999). Ademas, se incluye una variante int16 con activaciones int16 y pesos int8 (A16W8) pensada para NPU, y se documentan explicitamente las precisiones descartadas por perdida de calidad. Los grafos float32 de referencia no se publican.

## Capacidades

- Transcripcion de voz a texto en modo streaming (reconocimiento continuo de audio).
- Evaluacion documentada en transcripcion en ingles (fleurs-en) y frances (fleurs-fr), incluyendo audio largo en frances (long-fr).
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js.
- Soporte de GPU (CUDA, WebGPU), CPU, wasm y NPU (variante int16).
- Multiples precisiones para equilibrar calidad, velocidad y consumo de VRAM.
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla del ASR.

## Casos de uso

- Subtitulado en directo: el modelo ASR en streaming permite transcribir audio continuo con baja latencia; la variante fp16 alcanza 3,0x tiempo real en una RTX 4070 Ti, adecuada para subtitulos en emisiones o videollamadas.
- Transcripcion de reuniones: con la variante q8f16 (772 MB, 2,3x tiempo real, 1.827 MB de VRAM) se puede desplegar en equipos con GPU modesta para generar actas a partir de audio largo.
- Asistentes de voz embebidos: las variantes yd-q4 (508-562 MB) caben en CPU y wasm, lo que permite integrar ASR en navegador o dispositivos de borde sin GPU dedicada.
- Procesamiento por lotes en servidor: la variante int16 (A16W8) esta pensada para NPU, util en infraestructura con aceleradores de inferencia de bajo consumo.
- Aplicaciones web sin backend: gracias a la compatibilidad con wasm y transformers.js, se puede ejecutar la transcripcion directamente en el navegador del usuario.
- Pipelines de accesibilidad: transcripcion en tiempo real de contenido audiovisual para generar subtitulos automaticos en ingles o frances, segun los idiomas evaluados.

## Benchmarks y rendimiento

Datos medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA (salvo precisiones solo CPU). La calidad se mide con WER (menor es mejor); la fidelidad es la similitud coseno respecto al grafo float32.

| Precision | Tamano | Calidad | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 1.277 MB | fleurs-en WER 12,57 % · fleurs-fr WER 8,34 % · long-fr WER 13,09 % | 3,0x tiempo real | 2.505 MB |
| int16 | 915 MB | fleurs-en WER 12,66 % · fleurs-fr WER 8,46 % · long-fr WER 13,25 % | no disponible | no disponible |
| q8f16 | 772 MB | fleurs-en WER 12,48 % · fleurs-fr WER 8,46 % · long-fr WER 13,24 % | 2,3x tiempo real | 1.827 MB |
| yd-q4mf16 | 532 MB | fidelidad a float32 0,954 | no disponible | no disponible |
| yd-q4sf16 | 508 MB | fidelidad a float32 0,958 | no disponible | no disponible |
| yd-q4xf16 | 562 MB | fidelidad a float32 0,952 | no disponible | no disponible |
| yd-q8xf16 | 810 MB | fidelidad a float32 0,999 | no disponible | no disponible |

No se han publicado resultados de benchmarks comparativos con otros modelos ASR en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en inferencia: 2.505 MB para fp16 y 1.827 MB para q8f16 (medidos en RTX 4070 Ti); las variantes yd-q4 y yd-q8 no reportan VRAM medida.
- GPU recomendadas: cualquier GPU con al menos ~3 GB de VRAM para fp16; la RTX 4070 Ti (12 GB) es la referencia de medida. Para NPU, la variante int16.
- Cabe en GPU de consumo: si, las variantes q8f16 y yd-q4 (508-810 MB de pesos) son aptas para GPUs de gama baja y media; las yd-q4 tambien corren en CPU y wasm.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU para navegador, wasm para ejecucion en web, NPU para int16.
- Latencia y throughput: 3,0x tiempo real (fp16) y 2,3x tiempo real (q8f16) medidos; el resto de precisiones no reportan velocidad.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni especificaciones de modelos alternativos en la informacion proporcionada. Como referencia, el propio modelo base nvidia/nemotron-3.5-asr-streaming-0.6b seria el comparable directo (misma arquitectura y pesos, en formato original de NVIDIA), pero no se aportan sus metricas para contrastar.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Younicorn/nemotron-3.5-asr-streaming-0.6b-ONNX | ~0,6 B | no disponible | other (base-model-licence) | ONNX |
| nvidia/nemotron-3.5-asr-streaming-0.6b | ~0,6 B | no disponible | other (base-model-licence) | no disponible |

## Limitaciones y advertencias

- La licencia es "other" y hereda la del modelo base de NVIDIA; es imprescindible revisar los terminos de nvidia/nemotron-3.5-asr-streaming-0.6b antes de cualquier uso comercial.
- Solo se documentan evaluaciones en ingles y frances; el rendimiento en otros idiomas es desconocido.
- Las variantes yd-q4 no reportan velocidad ni VRAM medidas, solo fidelidad respecto a float32, por lo que su rendimiento real en produccion no esta cuantificado.
- La variante int16 esta orientada a NPU y no incluye medidas de velocidad ni VRAM.
- Los grafos float32 de referencia no se publican, lo que dificulta reproducir las metricas de fidelidad.
- El repositorio tiene 0 descargas y 0 likes, sin senales de validacion por parte de la comunidad.
- No se detalla la arquitectura interna ni el dataset de entrenamiento, lo que limita la evaluacion de sesgos y alucinaciones en transcripcion.
- Al ser una conversion de terceros, no hay garantia de soporte ni mantenimiento por parte de NVIDIA.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/nemotron-3.5-asr-streaming-0.6b-ONNX
- Modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
- Licencia del modelo base: https://huggingface.co/nvidia/nemotron-3.5-asr-streaming-0.6b
