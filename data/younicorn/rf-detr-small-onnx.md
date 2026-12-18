# Younicorn/rf-detr-small-ONNX

## Resumen

`Younicorn/rf-detr-small-ONNX` es un repositorio de grafos ONNX cuantizados del modelo de deteccion de objetos `Roboflow/rf-detr-small`, un detector basado en la arquitectura RF-DETR (Real-time Detection Transformer) desarrollada por Roboflow. El autor, Younicorn, empaqueta en un unico repositorio todas las precisiones del modelo (`fp32`, `fp16`, `int16`, `int8` y `q8`) para que cualquier programa de ONNX Runtime pueda cargarlas directamente en Python, C++, C#, transformers.js o en el navegador via WebGPU y WASM.

El valor principal de este repositorio es la portabilidad y la eficiencia: ofrece variantes desde 115 MB (`fp32`) hasta 31 MB (`q8`), con fidelidad medida frente al grafo float32 de referencia (cosine similarity de 0.994 para `int16`, 0.951 para `int8` y 0.987 para `q8`). Esto permite desplegar deteccion de objetos en entornos con recursos limitados, desde CPUs sin GPU hasta navegadores web, manteniendo una calidad controlada y documentada.

El modelo base es `Roboflow/rf-detr-small`, un detector de objetos de proposito general con licencia Apache 2.0. El repositorio tiene un tamano de 0.7 GB e incluye pesos externos (`*.onnx_data`) junto a cada grafo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-time Detection Transformer), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estatico (W8A8), q8 dinamico |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repo | 0.7 GB |
| Tamano por variante | fp32: 115 MB; fp16: 58 MB; int16: 37 MB; int8: 37 MB; q8: 31 MB |
| Libreria | onnx |
| Pipeline | object-detection |
| Modelo base | Roboflow/rf-detr-small |

## Arquitectura y entrenamiento

El modelo base `Roboflow/rf-detr-small` emplea la arquitectura RF-DETR, un detector de objetos basado en transformer (DETR, Detection Transformer) disenado para deteccion en tiempo real. La informacion proporcionada no detalla el numero de parametros, la composicion del dataset de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la model card del repositorio cuantizado.

La innovacion tecnica destacable de este repositorio es el proceso de exportacion y cuantizacion a ONNX. Cada componente del modelo se exporta como un grafo ONNX independiente (`{component}_{precision}.onnx`) acompanado de sus pesos externos. El autor documenta que las variantes que perdian calidad o no aportaban ganancias fueron eliminadas, y que el grafo float32 se publica como referencia. Las precisiones disponibles cubren distintos backends: `fp32` y `fp16` para GPU, CPU, WebGPU y WASM; `int16` para NPU, CPU, WebNN y WASM; `int8` para NPU, TensorRT, CPU, WebNN y WASM; y `q8` para CPU y WASM.

## Capacidades

- Deteccion de objetos en imagenes mediante el pipeline `object-detection`.
- Inferencia en multiples backends: GPU (CUDA), CPU, NPU, TensorRT, WebGPU, WebNN y WASM.
- Ejecucion en navegador mediante `onnxruntime-web` 1.30 o superior (WebGPU y WASM).
- Carga directa desde cualquier programa de ONNX Runtime en Python, C++, C# y transformers.js.
- Multiples niveles de precision con fidelidad documentada frente al grafo float32.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues, al ser un modelo de vision especializado en deteccion.

## Casos de uso

- Deteccion de objetos en el navegador: las variantes `fp16`, `int8` y `q8` pueden ejecutarse via WebGPU o WASM con `onnxruntime-web` 1.30+, permitiendo aplicaciones web de deteccion sin backend servidor. La variante `q8` (31 MB) es adecuada para cargas rapidas en cliente.
- Despliegue en dispositivos edge con NPU: la variante `int16` (A16W8, 37 MB) esta pensada para NPU, CPU, WebNN y WASM, lo que facilita la inferencia en hardware de bajo consumo.
- Servicio de deteccion en produccion con GPU: la variante `fp16` (58 MB) alcanza 78.6 runs/s en una RTX 4070 Ti con fidelidad 1.000 respecto a float32, adecuada para pipelines de vision en tiempo real.
- Procesamiento en CPU sin GPU: la variante `int8` (37 MB) ofrece 5.5 runs/s en CPU con fidelidad 0.951, util para servidores sin acelerador o entornos contenedorizados ligeros.
- Integracion en aplicaciones de escritorio en C++ o C#: los grafos ONNX con pesos externos se cargan directamente desde ONNX Runtime, sin necesidad de frameworks de deep learning completos.
- Prototipado y validacion de precisiones: el repositorio incluye el grafo `fp32` de referencia junto a las variantes cuantizadas, lo que permite comparar fidelidad y rendimiento antes de elegir una precision para produccion.
- Pipelines de analisis de imagen en tiempo real con requisitos de memoria ajustados: la variante `int8` consume 121 MB de memoria en carga ligera y `q8` 128 MB, frente a los 491 MB de `fp32`.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la cosine similarity de las salidas frente al grafo float32 sobre entradas reales (1 = identico). La velocidad corresponde a una ejecucion de todos los componentes sobre entradas grabadas.

| Precision | Tamano | Backends | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 115 MB | GPU, CPU, WebGPU, WASM | referencia | 80.6 runs/s (GPU) | 491 MB |
| fp16 | 58 MB | GPU, CPU, WebGPU, WASM | 1.000 | 78.6 runs/s (GPU) | 335 MB |
| int16 | 37 MB | NPU, CPU, WebNN, WASM | 0.994 | no disponible | no disponible |
| int8 | 37 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.951 | 5.5 runs/s (CPU) | 121 MB |
| q8 | 31 MB | CPU, WASM | 0.987 | 3.7 runs/s | 128 MB |

No se han publicado resultados de benchmarks del modelo base (mAP, latencia en datasets estandar) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la memoria de proceso medida en carga ligera es de 491 MB (`fp32`), 335 MB (`fp16`), 121 MB (`int8`) y 128 MB (`q8`).
- GPU recomendadas: el autor midio con una NVIDIA RTX 4070 Ti (12 GB); las variantes `fp32` y `fp16` soportan CUDA. La variante `int8` soporta TensorRT.
- Cabe en GPU de consumo: si, las variantes `fp16` (58 MB) e `int8` (37 MB) son ligeras y caben en cualquier GPU de consumo con CUDA; el autor uso una RTX 4070 Ti.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ (WebGPU y WASM), TensorRT (para `int8`), WebNN y NPU.
- Latencia y throughput: 80.6 runs/s en GPU para `fp32`, 78.6 runs/s en GPU para `fp16`, 5.5 runs/s en CPU para `int8` y 3.7 runs/s para `q8`. No se proporcionan latencias en milisegundos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa con alternativas. La comparativa interna entre precisiones del propio repositorio se recoge en la seccion de benchmarks.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos ni tasas de alucinacion del modelo base; al ser un detector de objetos, el riesgo principal es la deteccion erronea o la omision de objetos, no la alucinacion textual.
- La fidelidad de las variantes cuantizadas es inferior a float32: `int8` cae a 0.951 y `q8` a 0.987, lo que puede degradar la precision de deteccion en escenarios exigentes.
- La variante `fp16` en WebGPU requiere `onnxruntime-web` 1.30 o superior con el proveedor WebGPU; la importacion plana de `onnxruntime-web` mantiene un proveedor WebGPU antiguo que puede producir salidas incorrectas en algunos grafos `fp16`.
- Las variantes `int16`, `int8` y `q8` no soportan todos los backends: `int16` no incluye GPU CUDA, `q8` se limita a CPU y WASM, e `int8` no incluye WebGPU.
- La memoria indicada corresponde a una carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base `Roboflow/rf-detr-small`; conviene verificar las condiciones del modelo base.
- No se dispone de informacion sobre el dataset de entrenamiento ni sobre el dominio de aplicacion previsto, lo que limita evaluar su robustez fuera de los datos de prueba.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-small-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-small
