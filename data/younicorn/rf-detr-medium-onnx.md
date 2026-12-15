# Younicorn/rf-detr-medium-ONNX

## Resumen

`Younicorn/rf-detr-medium-ONNX` es un repositorio de grafos ONNX derivados del modelo de deteccion de objetos `Roboflow/rf-detr-medium` (RF-DETR, una familia de detectores basados en transformer). El autor, Younicorn, publica en un unico repositorio todas las precisiones disponibles (`fp16`, `fp32`, `int16`, `int8` y `q8`) junto con sus pesos externos (`*.onnx_data`), de modo que cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT o NPU) puede cargar el modelo directamente sin conversion previa.

El valor practico del repositorio es que ofrece graficos optimizados para distintos destinos de despliegue: desde `fp32` (121 MB, referencia de calidad) hasta `q8` (33 MB, 2,8 ejecuciones por segundo en CPU), pasando por `fp16` (61 MB, 74,3 ejecuciones por segundo en GPU). El modelo base es un detector de objetos, no un modelo de lenguaje: no genera texto ni soporta contexto conversacional, y la informacion disponible no incluye parametros totales, longitud de contexto ni idiomas.

La licencia Apache 2.0 heredada del modelo base permite uso comercial. El repositorio tiene 43 descargas y 0 likes en el momento de la consulta, y esta etiquetado con `onnx`, `rf_detr`, `quantized` y `younicorn`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector de objetos basado en transformer); grafo ONNX exportado |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 (W8A8 estatico), q8 (int8 dinamico) |
| Idiomas soportados | no disponibles (modelo de vision, sin capacidades linguisticas) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es `Roboflow/rf-detr-medium`, un detector de objetos de la familia RF-DETR. La informacion proporcionada no detalla la arquitectura interna del transformer, el numero de parametros ni el esquema de entrenamiento (datos, tokens, RLHF/DPO no aplican a este tipo de modelo). Lo que si se documenta es el proceso de exportacion y cuantizacion a ONNX: cada componente se publica como `onnx/{component}_{precision}.onnx` con pesos externos adyacentes, y se incluye el grafo `fp32` como referencia a partir del cual se construyen las demas precisiones.

Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas del repositorio, no listadas. La fidelidad de cada precision se mide como similitud coseno de las salidas frente al grafo `fp32` sobre entradas reales (1 = identico). Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29: GPU con CUDA y CPU para las precisiones disenadas para ella.

## Capacidades

- Deteccion de objetos sobre imagenes: el modelo base RF-DETR es un detector, no un generador de texto.
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, TensorRT y NPU (segun precision).
- Cuantizacion seleccionable por destino: `fp16`/`fp32` para GPU, CPU, WebGPU y WASM; `int16` para NPU, CPU, WebNN y WASM; `int8` para NPU, TensorRT, CPU, WebNN y WASM; `q8` para CPU y WASM.
- Pesos externos (`*.onnx_data`) que permiten cargar el grafo sin fusionar componentes.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision multimodal generativa ni capacidades de audio.

## Casos de uso

- Deteccion de objetos en produccion web: cargando la variante `fp16` (61 MB) con transformers.js o WebGPU, se puede ejecutar inferencia en el navegador del cliente sin servidor, con 74,3 ejecuciones por segundo en GPU.
- Despliegue en dispositivos con NPU: la variante `int16` (39 MB, A16W8) esta disenada para NPU, CPU, WebNN y WASM, adecuada para edge computing y dispositivos embebidos con acelerador neuronal.
- Servicio de inferencia en servidor con TensorRT: la variante `int8` (39 MB, W8A8 estatico) esta pensada para TensorRT, NPU, CPU, WebNN y WASM, con un consumo de memoria de 143 MB y 3,9 ejecuciones por segundo en CPU.
- Procesamiento por lotes en CPU: la variante `q8` (33 MB, int8 dinamico) reduce el tamano y la memoria (161 MB) a costa de velocidad (2,8 ejecuciones por segundo), util para pipelines offline donde prima el ahorro de recursos.
- Integracion en aplicaciones de escritorio o movil en C++/C#: los grafos ONNX con pesos externos se cargan directamente desde cualquier programa ONNX Runtime, sin dependencias de Python ni de frameworks de deep learning.
- Referencia y validacion de calidad: el grafo `fp32` (121 MB, similitud coseno = referencia) sirve para comparar la fidelidad de las precisiones cuantizadas antes de fijar una en produccion.
- Vision por computador en pipelines de analisis de imagenes: al ser un detector de objetos, encaja en tareas de localizacion y conteo (deteccion de objetos en escenas, inventario visual, etc.), siempre que el usuario aporte las imagenes de entrada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de deteccion (mAP, COCO, etc.) en la informacion disponible. La model card solo reporta metricas de fidelidad y rendimiento de las precisiones ONNX frente al grafo `fp32`:

| Precision | Tamano | Ejecuta en | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 61 MB | GPU, CPU, WebGPU, WASM | 0,973 | 74,3 runs/s (GPU) | 373 MB |
| `fp32` | 121 MB | GPU, CPU, WebGPU, WASM | referencia | 71,8 runs/s (GPU) | 563 MB |
| `int16` | 39 MB | NPU, CPU, WebNN, WASM | 0,970 | no medida | no medida |
| `int8` | 39 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,914 | 3,9 runs/s | 143 MB |
| `q8` | 33 MB | CPU, WASM | 0,965 | 2,8 runs/s | 161 MB |

Notas de la model card: una ejecucion es una llamada a cada componente sobre entradas grabadas; la memoria es la que toma el proceso con carga ligera (lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas); el tamano es lo que carga un programa (un decoder fusionado o su par dividido, no ambos); una celda vacia indica que no se midio en las condiciones de esa precision.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra de VRAM; la model card reporta memoria de proceso de 143 MB (`int8`), 161 MB (`q8`), 373 MB (`fp16`) y 563 MB (`fp32`) con carga ligera.
- GPU recomendadas: las mediciones se hicieron en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; `fp16` y `fp32` son las variantes para GPU. No se especifican otras GPU.
- Cabe en GPU de consumo: si; el modelo base es un detector de objetos y las variantes ONNX ocupan entre 33 MB y 121 MB de pesos, por lo que cabe en GPU de consumo como la RTX 4070 Ti usada en las mediciones.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN, TensorRT y NPU, segun la precision elegida.
- Latencia y throughput: 74,3 runs/s (`fp16`, GPU) y 71,8 runs/s (`fp32`, GPU); 3,9 runs/s (`int8`) y 2,8 runs/s (`q8`) en CPU (i7-8700K). No se reportan latencias en milisegundos.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (no hay cifras de parametros, contexto ni benchmarks de RF-DETR medium frente a otras variantes de RF-DETR ni a otros detectores). La unica comparacion interna disponible es entre las precisiones del propio repositorio, recogida en la tabla de benchmarks.

## Limitaciones y advertencias

- Es un detector de objetos, no un modelo de lenguaje: no genera texto, no mantiene contexto conversacional y no soporta tool calling ni agentes.
- La fidelidad de las cuantizaciones es inferior a la del grafo `fp32`: `int8` cae a 0,914 de similitud coseno, `q8` a 0,965, `int16` a 0,970 y `fp16` a 0,973. Para tareas sensibles a la precision conviene validar con datos propios.
- La velocidad en CPU es mucho menor que en GPU (2,8-3,9 runs/s frente a 71,8-74,3 runs/s); las variantes `int16`, `int8` y `q8` estan orientadas a CPU, NPU, WASM o TensorRT, no a GPU CUDA.
- La memoria reportada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se publican datos de sesgos, alucinacion ni limitaciones de idioma porque el modelo no es linguistico; no hay informacion sobre el rendimiento de deteccion (mAP) en la model card.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base `Roboflow/rf-detr-medium`; conviene revisar las condiciones del modelo original.
- El repositorio tiene un uso muy bajo (43 descargas, 0 likes) y no consta pipeline declarado en Hugging Face.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-medium-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
