# Younicorn/rf-detr-small-ONNX

## Resumen

`Younicorn/rf-detr-small-ONNX` es un repositorio de grafos ONNX cuantizados del modelo de deteccion de objetos `Roboflow/rf-detr-small`, un detector basado en la arquitectura RF-DETR (Real-Time Detection Transformer) desarrollado por Roboflow. El repositorio no entrena un modelo nuevo: exporta y cuantiza el modelo base a multiples precisiones (`fp32`, `fp16`, `int16`, `int8` y `q8`) para su despliegue en ONNX Runtime en GPU, CPU, NPU, WebGPU y WASM.

La relevancia practica reside en la disponibilidad de todas las precisiones en un unico repositorio con pesos externos (`*.onnx_data`) y metricas de fidelidad frente al grafo original en `float32`, lo que facilita la eleccion de compromiso entre tamano, velocidad y calidad numerica. El grafo `fp32` ocupa 115 MB y alcanza 80,6 ejecuciones por segundo en una RTX 4070 Ti con CUDA, mientras que las variantes cuantizadas reducen el tamano hasta 31 MB (`q8`) con fidelidades coseno de entre 0,963 y 1,000 respecto a la referencia.

El modelo esta pensado para integracion directa en aplicaciones Python, C++, C# y transformers.js, con soporte de navegador mediante `onnxruntime-web` 1.30 o superior. La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector de objetos basado en transformer), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `fp32`, `fp16`, `int16` (A16W8), `int8` (W8A8 estatica), `q8` (int8 dinamica) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); tamano del repo 0,7 GB |

## Arquitectura y entrenamiento

El repositorio contiene exportaciones ONNX de `Roboflow/rf-detr-small`, un detector de objetos de la familia DETR (Detection Transformer) optimizado para inferencia en tiempo real. Cada precision se distribuye como grafo ONNX en la ruta `onnx/{component}_{precision}.onnx`, acompanado de sus pesos externos en ficheros `*.onnx_data`. Algunos componentes se publican como pareja separada de decoder o como decoder fusionado; el usuario debe cargar uno u otro, no ambos.

No se dispone de informacion en la model card sobre datos de entrenamiento, numero de tokens de imagen, composicion del dataset, uso de RLHF o DPO, ni innovaciones especificas del proceso de entrenamiento del modelo base. La model card del repositorio solo documenta el proceso de cuantizacion y exportacion, con metricas de fidelidad frente al grafo `float32` y medidas de rendimiento tomadas en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29.

## Capacidades

- Deteccion de objetos sobre imagenes, con pipeline `object-detection` en Hugging Face.
- Ejecucion multiplataforma: GPU con CUDA, CPU, NPU, WebNN, WebGPU y WASM.
- Seleccion de precision segun requisito de fidelidad o de recursos:
  - `fp32`: referencia, 115 MB, 80,6 runs/s en GPU, 491 MB de memoria.
  - `fp16`: 58 MB, fidelidad 1,000, 78,6 runs/s en GPU, 335 MB de memoria.
  - `int16` (A16W8): 37 MB, fidelidad 0,994.
  - `int8` (W8A8 estatica): 37 MB, fidelidad 0,963, 5,5 runs/s en CPU, 121 MB de memoria.
  - `q8` (int8 dinamica): 31 MB, fidelidad 0,987, 3,7 runs/s, 128 MB de memoria.
- Integracion en navegador mediante `onnxruntime-web` 1.30 o superior, con `executionProviders: ["webgpu"]` para el proveedor WebGPU actual.
- Uso en aplicaciones Python, C++, C# y transformers.js sin conversiones adicionales.

## Casos de uso

- Deteccion de objetos en servidor con GPU: cargar el grafo `fp32` o `fp16` con ONNX Runtime y CUDA para procesar imagenes a 80,6 runs/s y 78,6 runs/s respectivamente, adecuado para pipelines de analisis de video con requisitos de fidelidad maxima.
- Despliegue en CPU sin GPU: usar `int8` (5,5 runs/s, 121 MB de memoria) o `q8` (3,7 runs/s, 128 MB) en entornos con Intel i7 o similar, donde la memoria disponible es limitada y no se requiere baja latencia.
- Inferencia en navegador: integrar `fp16` o `fp32` con `onnxruntime-web/webgpu` 1.30 o superior para aplicaciones web de deteccion sin backend, o `q8` con WASM cuando WebGPU no esta disponible.
- Aplicaciones moviles y edge con NPU: emplear `int16` (A16W8) o `int8` en dispositivos con NPU o WebNN, manteniendo fidelidades de 0,994 y 0,963 respectivamente.
- Integracion en pipelines C# o C++: ONNX Runtime ofrece APIs nativas para ambos lenguajes, lo que permite incorporar el detector en aplicaciones de escritorio, sistemas de vision industrial o servicios existentes sin dependencia de Python.
- Prototipado rapido con fidelidad de referencia: usar el grafo `fp32` como punto de partida y validar contra el las variantes cuantizadas antes de desplegar en produccion.
- Control de tamano de artefacto en produccion: distribuir `q8` (31 MB) como opcion por defecto y permitir al cliente seleccionar `fp16` (58 MB) o `fp32` (115 MB) segun el hardware disponible.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, COCO mAP u otros). La unica metrica de rendimiento disponible es la tabla de fidelidad y velocidad de las precisiones cuantizadas frente al grafo `fp32`, medida en una RTX 4070 Ti y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Fidelidad coseno | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 115 MB | GPU, CPU, WebGPU, WASM | referencia | 80,6 runs/s (GPU) | 491 MB |
| `fp16` | 58 MB | GPU, CPU, WebGPU, WASM | 1,000 | 78,6 runs/s (GPU) | 335 MB |
| `int16` | 37 MB | NPU, CPU, WebNN, WASM | 0,994 | no medida | no medida |
| `int8` | 37 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,963 | 5,5 runs/s (CPU) | 121 MB |
| `q8` | 31 MB | CPU, WASM | 0,987 | 3,7 runs/s | 128 MB |

Una ejecucion ("run") se define como una llamada de todos los componentes sobre entradas grabadas. La memoria se mide con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada: `fp32` ronda los 491 MB de memoria de proceso con carga ligera; `fp16` unos 335 MB; `int8` y `q8` alrededor de 120-128 MB. Los valores corresponden a picos medidos con el pool por defecto de ONNX Runtime y pueden aumentar con lotes mayores.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la referencia medida; cualquier GPU NVIDIA con CUDA y al menos 1 GB de VRAM libre puede ejecutar `fp32` o `fp16`. No se han publicado medidas para A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, incluidas GPUs de gama media con 4-6 GB de VRAM para todas las precisiones, y en GPUs integradas o NPUs para `int16` e `int8`.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebNN, WebGPU, WASM), `onnxruntime-web` 1.30+ para navegador, TensorRT (precision `int8`), transformers.js.
- Latencia y throughput: en GPU, 80,6 runs/s (`fp32`) y 78,6 runs/s (`fp16`); en CPU, 5,5 runs/s (`int8`) y 3,7 runs/s (`q8`). No se proporcionan medidas de `int16` en condiciones propias.

## Comparativa con modelos similares

No se dispone de datos de otros detectores exportados a ONNX en la informacion proporcionada para comparar parametros, contexto, rendimiento o disponibilidad. La comparativa se limita a las precisiones dentro del propio repositorio:

| Variante | Tamano | Fidelidad | Velocidad GPU | Velocidad CPU | Memoria |
|---|---|---|---|---|---|
| `fp32` | 115 MB | referencia | 80,6 runs/s | no medida | 491 MB |
| `fp16` | 58 MB | 1,000 | 78,6 runs/s | no medida | 335 MB |
| `int16` | 37 MB | 0,994 | no medida | no medida | no medida |
| `int8` | 37 MB | 0,963 | no medida | 5,5 runs/s | 121 MB |
| `q8` | 31 MB | 0,987 | no medida | 3,7 runs/s | 128 MB |

Comparativa con modelos externos: no disponible.

## Limitaciones y advertencias

- El repositorio solo contiene grafos ONNX y no documenta sesgos del modelo base; para riesgos de sesgo y alucinacion en deteccion de objetos se debe consultar la model card de `Roboflow/rf-detr-small`.
- La fidelidad coseno de `int8` (0,963) y `q8` (0,987) implica diferencias numericas frente al grafo `fp32`; en aplicaciones sensibles a la precision de las cajas o de las puntuaciones conviene validar contra la referencia.
- El import `onnxruntime-web` sin el submodulo `/webgpu` usa un proveedor WebGPU antiguo en el que algunos grafos `fp16` producen salidas incorrectas; es obligatorio importar `onnxruntime-web/webgpu` 1.30 o superior para WebGPU.
- Los grafos con decoder fusionado y los que se publican como pareja separada no deben cargarse ambos a la vez; el usuario debe elegir uno.
- Las medidas de velocidad y memoria se tomaron en una configuracion concreta (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29); otros hardware y versiones de runtime pueden variar.
- La memoria reportada corresponde a carga ligera; lotes mayores o el pool por defecto de ONNX Runtime incrementan el consumo.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe conservar los avisos de licencia y atribucion correspondientes.
- No se dispone de informacion sobre idiomas soportados ni sobre el contexto de imagen maximo del modelo base en la informacion proporcionada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-small-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-small
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
