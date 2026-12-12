# Younicorn/rf-detr-seg-small-ONNX

## Resumen

RF-DETR Seg Small es un modelo de deteccion y segmentacion de objetos desarrollado por Roboflow, basado en la arquitectura RF-DETR (Real-Time Detection Transformer). Esta ficha describe la version ONNX publicada por el usuario Younicorn, que contiene los grafos ONNX del modelo original en multiples precisiones de cuantizacion, desde fp16 hasta variantes de 4 bits, todas ellas acompanadas de sus pesos externos en ficheros `*.onnx_data`.

El repositorio resuelve un problema practico de despliegue: permite cargar el modelo en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, NPU, TensorRT) sin necesidad de convertir manualmente los pesos. Cada variante incluye una metrica de fidelidad respecto al grafo float32 de referencia, medida como similitud coseno sobre entradas reales, lo que permite elegir el compromiso entre tamano, precision y calidad.

Con un tamano de repositorio de 0,4 GB y variantes que van desde 21 MB hasta 62 MB por grafo, el modelo esta pensado para inferencia en entornos con recursos limitados, incluyendo GPU de consumo, CPU y aceleradores NPU. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), tarea de deteccion y segmentacion |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q4f16, q8 (dinamica), q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es Roboflow/rf-detr-seg-small, un detector-segmentador basado en transformer (DETR) disenado para inferencia en tiempo real. La version publicada aqui no reentrena el modelo, sino que exporta los grafos a ONNX en distintas precisiones. Los grafos float32 de referencia no se publican; el resto de variantes se construyen a partir de ellos y se evaluan por fidelidad de salida (similitud coseno) frente a float32 sobre entradas reales.

Las variantes "Youni Dynamic" (prefijo `yd-`) aplican una cuantizacion dinamica con un numero medio de bits por peso que oscila entre 4,5 y 9,0 bits, manteniendo el computo en float16. Las variantes `int16` e `int8` estan orientadas a NPU y TensorRT, mientras que `q8` es cuantizacion dinamica para CPU y `q4f16` reduce pesos a 4 bits con computo float16 para GPU y WebGPU. No se dispone de informacion sobre el dataset de entrenamiento, numero de tokens ni proceso de RLHF, ya que la model card no los detalla.

## Capacidades

- Deteccion de objetos en imagenes con salida de cajas delimitadoras.
- Segmentacion de instancias, generando mascaras por objeto detectado.
- Inferencia en tiempo real gracias a la arquitectura DETR optimizada.
- Ejecucion en multiples backends: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, NPU, TensorRT y CPU.
- Seleccion de precision segun el hardware: fp16 para GPU, int8/int16 para NPU y TensorRT, q8 para CPU, q4f16 para GPU y WebGPU.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision.
- No dispone de modo thinking ni capacidades de audio o lenguaje.

## Casos de uso

- Deteccion de objetos en aplicaciones web: cargando la variante `q4f16` o `yd-q4sf16` mediante transformers.js y WebGPU, se puede ejecutar deteccion en el navegador sin backend, con grafos de 21 MB y fidelidad superior a 0,93 respecto a float32.
- Segmentacion en dispositivos edge con NPU: las variantes `int8` e `int16` (39 MB) estan pensadas para aceleradores NPU, lo que permite desplegar segmentacion de instancias en hardware de bajo consumo.
- Procesamiento por lotes en servidor con GPU: la variante `fp16` (62 MB) ofrece fidelidad 1.000 respecto a float32 y es adecuada para pipelines de vision en produccion con ONNX Runtime y CUDA.
- Analisis de imagenes en aplicaciones de escritorio: la variante `q8` (33 MB) permite ejecutar el modelo en CPU sin GPU dedicada, con fidelidad de 0,960.
- Integracion en pipelines de C++ o C#: al ser grafos ONNX estandar con pesos externos, se pueden cargar directamente en aplicaciones nativas sin dependencias de Python.
- Prototipado rapido en entornos con VRAM limitada: la variante `yd-q4mf16` (22 MB) cabe en GPUs de consumo con 12 GB o menos y mantiene fidelidad de 0,949, util para pruebas y demos.
- Despliegue con TensorRT: las variantes `int8` e `int16` estan indicadas para TensorRT, lo que permite optimizar la inferencia en GPUs NVIDIA con aceleracion por hardware.

## Benchmarks y rendimiento

La model card proporciona unicamente metricas de fidelidad respecto al grafo float32 (similitud coseno sobre entradas reales) y tamanos de grafo. No se publican resultados de benchmarks de deteccion o segmentacion (mAP, IoU) en la informacion disponible.

| Precision | Tamano | Fidelidad a float32 | Hardware |
|---|---|---|---|
| fp16 | 62 MB | 1.000 | GPU, WebGPU |
| int16 | 39 MB | 0.970 | NPU |
| int8 | 39 MB | 0.958 | NPU, TensorRT, CPU |
| q4f16 | 21 MB | 0.930 | GPU, WebGPU |
| q8 | 33 MB | 0.960 | CPU |
| q8f16 | 36 MB | 0.991 | GPU, wasm |
| yd-q4mf16 | 22 MB | 0.949 | GPU, CPU, wasm |
| yd-q4sf16 | 21 MB | 0.952 | GPU, CPU, wasm |
| yd-q4xf16 | 24 MB | 0.961 | GPU, CPU, wasm |
| yd-q8mf16 | 36 MB | 0.990 | GPU, CPU, wasm |
| yd-q8xf16 | 38 MB | 0.990 | GPU, CPU, wasm |

No se han publicado resultados de benchmarks de deteccion o segmentacion en la informacion disponible. Las medidas de velocidad y VRAM estan vacias en la tabla de la model card.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los grafos ocupan entre 21 MB y 62 MB, por lo que la VRAM necesaria es minima y dominada por las activaciones y el runtime.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) fue el hardware de medida segun la model card; cualquier GPU con soporte CUDA y ONNX Runtime es compatible.
- Cabe en GPU de consumo: si, practicamente cualquier GPU moderna, dado el tamano reducido de los grafos.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, NPU, TensorRT y CPU.
- Latencia y throughput: no disponibles; la model card deja vacias las columnas de velocidad y VRAM.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas. Como referencia cualitativa, el modelo base Roboflow/rf-detr-seg-small compite con otros detectores-segmentadores en tiempo real, pero no se han publicado metricas comparativas en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Younicorn/rf-detr-seg-small-ONNX | no disponible | no aplica | apache-2.0 | ONNX |
| Roboflow/rf-detr-seg-small | no disponible | no aplica | apache-2.0 | no disponible |
| Alternativas | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos del modelo base; al ser un detector de objetos, puede heredar sesgos del dataset de entrenamiento de Roboflow, no especificado.
- Riesgo de alucinacion: en deteccion de objetos se traduce en falsos positivos y detecciones espurias; no se han publicado tasas de error.
- Las variantes de menor precision (q4f16, yd-q4mf16, yd-q4sf16) pierden fidelidad respecto a float32 (0,930-0,952), lo que puede afectar a la calidad de las mascaras y cajas en produccion.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la comparacion de fidelidad de forma directa.
- No se proporcionan datos de velocidad ni de VRAM en la model card, lo que dificulta planificar el despliegue.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Roboflow/rf-detr-seg-small.
- El modelo es exclusivamente de vision; no soporta texto, tool calling ni agentes, por lo que no debe confundirse con un modelo de lenguaje.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-small-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-small
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
