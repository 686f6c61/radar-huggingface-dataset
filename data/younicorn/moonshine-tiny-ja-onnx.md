# Younicorn/moonshine-tiny-ja-ONNX

## Resumen

Younicorn/moonshine-tiny-ja-ONNX es una distribucion del modelo de reconocimiento automatico del habla (ASR) UsefulSensors/moonshine-tiny-ja, convertido a grafos ONNX y publicado en multiples precisiones de cuantizacion. El modelo base deriva de la familia Moonshine de Useful Sensors, disenada para transcripcion de audio con una relacion calidad/tamano orientada a dispositivos con recursos limitados. Esta version concreta esta especializada en japones (sufijo `ja`).

El repositorio no contiene pesos en formato PyTorch ni safetensors, sino grafos ONNX con pesos externos (`*.onnx_data`), lo que permite cargarlos directamente desde cualquier runtime compatible con ONNX Runtime: Python, C++, C#, o transformers.js. El objetivo del autor es ofrecer todas las precisiones en un unico repositorio, con variantes propias denominadas "Youni Dynamic" que mezclan bits por capa.

La relevancia de esta ficha es acotada: se trata de una conversión de un modelo pequeno de ASR, sin descargas ni interacciones en el momento de la consulta, y con informacion tecnica limitada a la tabla de precisiones de la model card. No se publican datos de arquitectura interna, entrenamiento ni benchmarks en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Moonshine, familia ASR de Useful Sensors) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de audio, no de texto) |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4f16, q8, q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | japones (por el sufijo `ja` del modelo base); no se detalla en la model card |
| Licencia | other (base-model-licence, heredada de UsefulSensors/moonshine-tiny-ja) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); sin safetensors ni GGUF |
| Tamano del repositorio | 0,4 GB |
| Libreria | onnx |
| Modelo base | UsefulSensors/moonshine-tiny-ja |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna del modelo en la documentacion proporcionada. El modelo base pertenece a la familia Moonshine de Useful Sensors, orientada a transcripcion de audio, pero esta ficha no puede confirmar el tipo de encoder/decoder, el numero de capas ni la dimension de los estados ocultos. Tampoco se detallan los datos de entrenamiento, el volumen de horas de audio, la composicion del corpus ni si hubo ajuste fino supervisado o preferencias.

Lo unico documentado es el proceso de conversion y cuantizacion: el autor genera grafos ONNX por componente y precision, con convencion de nombres `onnx/{component}_{precision}.onnx`, y publica pesos externos junto a cada grafo. Las variantes "Youni Dynamic" asignan distinto numero de bits por capa (4,5 a 9,0 bits de media) y se comparan contra el grafo float32 de referencia mediante similitud coseno de sus salidas en entradas reales. Los grafos float32 no se publican.

## Capacidades

- Reconocimiento automatico del habla (transcripcion de audio a texto) en japones, segun el modelo base.
- Ejecucion en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Despliegue en GPU, CPU, WebGPU, wasm y NPU segun la precision elegida.
- Cuantizacion selectiva por precision para ajustar calidad, velocidad y memoria.
- No se documentan capacidades de tool calling, agentes, vision, audio generativo ni razonamiento multi-paso; es un modelo de ASR, no un LLM conversacional.

## Casos de uso

- Transcripcion de audio en japones en aplicaciones de escritorio: cargando el grafo `q8` en ONNX Runtime sobre CPU se obtiene una transcripcion con 37 MB de pesos, adecuada para equipos sin GPU dedicada.
- Subtitulado en tiempo real en el navegador: la variante `fp16` o `q8f16` puede ejecutarse con WebGPU o wasm mediante transformers.js, sin necesidad de backend servidor.
- Procesamiento por lotes de archivos de audio en pipelines de datos: el grafo ONNX se integra en scripts de Python con ONNX Runtime y permite paralelizar por procesos.
- Integracion en aplicaciones moviles o embebidas: las variantes `yd-q4sf16` (26 MB) y `yd-q4mf16` (27 MB) reducen el peso del modelo para entornos con memoria muy limitada.
- Despliegue en NPU: la variante `int16` (A16W8) esta pensada para aceleradores neuronales que soportan operaciones de 16 bits en activaciones.
- Prototipado rapido de interfaces de voz en C# o C++: al ser grafos ONNX estandar, se pueden cargar desde aplicaciones nativas sin dependencias de Python.
- Evaluacion comparativa de precisiones: el repositorio permite medir la fidelidad de cada cuantizacion frente al float32 de referencia en un mismo conjunto de audios.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de ASR (WER, MASE ni similares) por precision. Solo incluye una metrica de fidelidad a float32 (similitud coseno de salidas) y tamanos de grafo. No se han publicado resultados de benchmarks en la informacion disponible.

| Precision | Tamano | Fidelidad a float32 | Ejecuta en |
|---|---|---|---|
| fp16 | 55 MB | 0,999 | GPU, WebGPU |
| int16 | 62 MB | 0,999 | NPU |
| q4f16 | 37 MB | 0,852 | GPU, WebGPU |
| q8 | 37 MB | 0,850 | CPU |
| q8f16 | 50 MB | 0,999 | GPU, wasm |
| yd-q4mf16 | 27 MB | 0,966 | GPU, CPU, wasm |
| yd-q4sf16 | 26 MB | 0,954 | GPU, CPU, wasm |
| yd-q4xf16 | 29 MB | 0,969 | GPU, CPU, wasm |
| yd-q8mf16 | 42 MB | 0,999 | GPU, CPU, wasm |
| yd-q8xf16 | 45 MB | 0,999 | GPU, CPU, wasm |

Las columnas de velocidad y VRAM de la tabla original estan vacias; la unica referencia de hardware es una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Por tamano de grafo, las variantes de 26 a 62 MB caben holgadamente en cualquier GPU consumer; la model card no publica cifras de VRAM.
- GPU recomendadas: la medicion de referencia se hizo en una RTX 4070 Ti (12 GB); no se documentan pruebas en A100, H100 u otras.
- GPU consumer: si, todas las variantes caben en tarjetas consumer con pocos GB de memoria; las variantes CPU-only (`q8`) no requieren GPU.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), WebGPU, wasm, transformers.js y aceleradores NPU para `int16`.
- Latencia y throughput: no disponibles; la model card deja vacias las columnas de velocidad.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Younicorn/moonshine-tiny-ja-ONNX | no disponible | no disponible | other (base-model-licence) | ONNX |
| UsefulSensors/moonshine-tiny-ja | no disponible | no disponible | other (base-model-licence) | no disponible |
| Otras variantes de Moonshine | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especializado en ASR en japones; no es un modelo de lenguaje general ni sirve para generacion de texto libre.
- No se documentan sesgos conocidos, pero al ser un modelo de reconocimiento de voz puede presentar sesgos de acento, dialecto o dominio que no se detallan.
- Riesgo de alucinacion en transcripciones: no se publican tasas de error (WER) que permitan acotarlo.
- Las variantes `q4f16` y `q8` pierden calidad de forma notable (fidelidad 0,852 y 0,850 frente a float32); para produccion conviene priorizar `fp16`, `q8f16` o las `yd-q8*`.
- La licencia es "other" con nombre `base-model-licence` y enlace al modelo base; las condiciones exactas de uso comercial deben consultarse en UsefulSensors/moonshine-tiny-ja, no en este repositorio.
- Los grafos float32 de referencia no se publican, lo que limita la reproducibilidad de las metricas de fidelidad.
- El repositorio no registra descargas ni interacciones; no hay evidencia de uso en produccion.
- El modelo base figura como UsefulSensors/moonshine-tiny-ja en la model card, mientras que el campo de modelo base del repositorio apunta a moonshine-ai/moonshine-tiny-ja; conviene verificar cual es el origen exacto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/moonshine-tiny-ja-ONNX
- Modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ja
- Licencia del modelo base: https://huggingface.co/UsefulSensors/moonshine-tiny-ja
- ONNX Runtime: https://onnxruntime.ai/
- transformers.js: https://github.com/huggingface/transformers.js
