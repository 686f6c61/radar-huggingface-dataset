# Younicorn/rf-detr-seg-nano-ONNX

## Resumen

`Younicorn/rf-detr-seg-nano-ONNX` es un repositorio de grafos ONNX cuantizados del modelo `Roboflow/rf-detr-seg-nano`, un detector/segmentador de instancias de la familia RF-DETR (Real-Time Detection Transformer) desarrollada por Roboflow. El repositorio no entrena ni modifica el modelo base: exporta y cuantiza sus pesos a varias precisiones (fp32, fp16, int16, int8 y q8) para su despliegue en entornos sin PyTorch, como ONNX Runtime en Python, C++, C# o el navegador mediante onnxruntime-web (WebGPU y WASM).

La relevancia de esta ficha radica en que agrupa todas las variantes de precision en un solo repositorio con nomenclatura uniforme (`onnx/{componente}_{precision}.onnx`), lo que facilita la integracion en pipelines de inferencia ligeros. El modelo base es un transformer de deteccion y segmentacion de instancias de tamano "nano", pensado para aplicaciones de vision en tiempo real. El repositorio ocupa 0,7 GB y se publica bajo licencia Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion y segmentacion de instancias (RF-DETR, familia DETR) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estatico (W8A8), q8 dinamico |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Roboflow/rf-detr-seg-nano` pertenece a la familia RF-DETR de Roboflow, una arquitectura de tipo transformer para deteccion de objetos y segmentacion de instancias derivada de la linea DETR (Detection Transformer). El repositorio de Younicorn no contiene informacion sobre el entrenamiento del modelo base: no se detallan el numero de tokens, la composicion del dataset ni el uso de tecnicas como RLHF o DPO, que por otra parte no aplican a un modelo de vision.

La innovacion tecnica de este repositorio es la exportacion y cuantizacion sistematica a ONNX Runtime. La model card documenta el proceso de cuantizacion y las variantes que se descartaron por perder calidad o no aportar ganancias. Las precisiones disponibles y sus caracteristicas son: `fp32` (pesos y computo en float32, 123 MB), `fp16` (pesos y computo en float16, 62 MB), `int16` (activaciones int16 y pesos int8, A16W8, 38 MB), `int8` (cuantizacion estatica W8A8, 38 MB) y `q8` (cuantizacion dinamica int8 en pesos y activaciones, 33 MB).

## Capacidades

- Deteccion de objetos y segmentacion de instancias en imagenes (pipeline `image-segmentation`).
- Inferencia en GPU, CPU, NPU, WebGPU y WASM segun la precision elegida.
- Ejecucion en el navegador mediante onnxruntime-web 1.30 o posterior (WebGPU y WASM).
- Carga directa desde programas ONNX Runtime en Python, C++, C# y transformers.js.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues, al ser un modelo exclusivamente de vision.

## Casos de uso

- Segmentacion de instancias en produccion sin dependencia de PyTorch: el grafo ONNX puede cargarse directamente con ONNX Runtime en un servicio C++ o C#, reduciendo el tamano del contenedor y las dependencias frente a un despliegue con el modelo original.
- Inferencia en el navegador: las variantes `fp16` y `q8` permiten ejecutar la segmentacion del lado del cliente con onnxruntime-web (WebGPU para `fp16`, WASM para `q8`), evitando enviar imagenes a un servidor.
- Procesamiento en dispositivos de borde con NPU: las variantes `int16` e `int8` estan pensadas para NPU, WebNN y TensorRT, lo que permite desplegar el modelo en hardware de bajo consumo.
- Analisis de imagenes en tiempo real en GPU de consumo: la variante `fp32` alcanza 65,6 ejecuciones por segundo en una RTX 4070 Ti y `fp16` 72,5 ejecuciones por segundo, adecuadas para flujos de video o camaras.
- Pipelines de vision en CPU con recursos limitados: la variante `int8` ocupa 105 MB de memoria y ejecuta 6,2 veces por segundo en CPU (Intel i7-8700K), suficiente para tareas de segmentacion por lotes no criticas en latencia.
- Integracion en aplicaciones web ligeras con WASM: la variante `q8` (33 MB, 98 MB de memoria) es la opcion mas compacta para entornos donde no hay GPU disponible.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad, velocidad y memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico).

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 123 MB | GPU, CPU, WebGPU, WASM | referencia | 65,6 runs/s (GPU) | 425 MB |
| fp16 | 62 MB | GPU, CPU, WebGPU, WASM | 0,991 | 72,5 runs/s (GPU) | 303 MB |
| int16 | 38 MB | NPU, CPU, WebNN, WASM | 0,959 | no disponible | no disponible |
| int8 | 38 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,914 | 6,2 runs/s (CPU) | 105 MB |
| q8 | 33 MB | CPU, WASM | 0,948 | 3,1 runs/s | 98 MB |

No se han publicado resultados de benchmarks de precision de tareas (por ejemplo, mAP o IoU) en la informacion disponible; las metricas anteriores son de fidelidad numerica y rendimiento de ejecucion.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la memoria del proceso a carga ligera es de 425 MB (`fp32`), 303 MB (`fp16`), 105 MB (`int8`) y 98 MB (`q8`), segun mediciones en RTX 4070 Ti y i7-8700K.
- GPU recomendadas: la model card solo documenta mediciones en una NVIDIA RTX 4070 Ti (12 GB); no se especifican otras GPU.
- Cabe en GPU de consumo: si, las variantes `fp32` y `fp16` se midieron en una RTX 4070 Ti; las variantes `int16`, `int8` y `q8` estan orientadas a CPU, NPU y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30 o posterior (WebGPU y WASM), TensorRT (para `int8`), WebNN (para `int16` e `int8`).
- Latencia y throughput: 65,6 runs/s (`fp32`, GPU), 72,5 runs/s (`fp16`, GPU), 6,2 runs/s (`int8`, CPU) y 3,1 runs/s (`q8`, CPU). Una ejecucion equivale a una llamada de todos los componentes sobre entradas grabadas.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. El modelo base `Roboflow/rf-detr-seg-nano` es el unico punto de referencia documentado, y el repositorio incluye su propia variante `fp32` como linea base de fidelidad.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/rf-detr-seg-nano-ONNX | no disponible | no disponible | 65,6-72,5 runs/s (GPU), 3,1-6,2 runs/s (CPU) | Apache 2.0 | Hugging Face (ONNX) |
| Roboflow/rf-detr-seg-nano | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas de segmentacion de instancias | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El repositorio no aporta informacion sobre sesgos del modelo base ni sobre su comportamiento en dominios concretos.
- La cuantizacion introduce perdida de fidelidad respecto a `fp32`: 0,991 en `fp16`, 0,959 en `int16`, 0,948 en `q8` y 0,914 en `int8`. En aplicaciones sensibles a la precision de las mascaras conviene validar la variante elegida.
- En el navegador, la importacion simple de `onnxruntime-web` mantiene el proveedor WebGPU antiguo, con el que algunos grafos `fp16` producen salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` (version 1.30 o posterior) y crear la sesion con `executionProviders: ["webgpu"]`.
- La memoria medida corresponde a carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se documentan limitaciones de idioma porque el modelo no procesa texto.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base y conviene verificar los terminos de `Roboflow/rf-detr-seg-nano`.
- El repositorio tiene 93 descargas y 0 likes en el momento de la consulta, por lo que la validacion comunitaria es escasa.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-nano-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-nano
