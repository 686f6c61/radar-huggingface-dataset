# Younicorn/rf-detr-small-ONNX

## Resumen

`Younicorn/rf-detr-small-ONNX` es un repositorio de grafos ONNX del modelo de deteccion de objetos `Roboflow/rf-detr-small`, publicado por el usuario Younicorn. No es un modelo entrenado desde cero, sino una conversion y cuantizacion del modelo base de Roboflow a formato ONNX en cinco precisiones distintas (`fp32`, `fp16`, `int16`, `int8` y `q8`), con pesos externos en ficheros `*.onnx_data` adyacentes.

El valor principal del repositorio es la portabilidad: al estar en ONNX, cualquier runtime compatible (ONNX Runtime en Python, C++, C#, o transformers.js en navegador) puede cargar los grafos directamente, sin depender de PyTorch. Ademas, incluye variantes cuantizadas pensadas para CPU, NPU y WebNN/WASM, con tamanos que van de 31 MB a 115 MB por programa.

Es relevante para desarrolladores que necesitan desplegar deteccion de objetos en entornos sin GPU dedicada, en el navegador o en hardware de borde, y que quieren elegir el compromiso entre fidelidad numerica, velocidad y memoria. El repo ocupa 0.7 GB y tiene 41 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (transformer de deteccion de objetos), exportado a grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estatico (W8A8), q8 dinamico (int8 en pesos y activaciones) |
| Idiomas soportados | no disponibles (modelo de vision) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); precisiones: `fp16` 58 MB, `fp32` 115 MB, `int16` 37 MB, `int8` 37 MB, `q8` 31 MB |

## Arquitectura y entrenamiento

El modelo base es `Roboflow/rf-detr-small`, un detector de objetos basado en arquitectura RF-DETR (Real-time Detection Transformer). Este repositorio no incluye informacion sobre el entrenamiento del modelo base: no se detallan el numero de tokens, la composicion del dataset, ni si hubo tecnicas de ajuste como RLHF o DPO. Tampoco se especifican los hiperparametros de la conversion a ONNX ni el proceso de cuantizacion.

La innovacion tecnica del repositorio es la publicacion conjunta de todas las precisiones en un mismo espacio de nombres (`onnx/{component}_{precision}.onnx`), lo que permite comparar fidelidad, velocidad y memoria entre variantes. Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas, y el grafo float32 de referencia se publica tambien.

## Capacidades

- Deteccion de objetos en imagenes mediante grafos ONNX del modelo RF-DETR.
- Ejecucion en multiples backends: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN, TensorRT y NPU.
- Seleccion de precision segun el hardware: `fp16` y `fp32` para GPU/CPU/WebGPU/WASM; `int16` para NPU/CPU/WebNN/WASM; `int8` para NPU/TensorRT/CPU/WebNN/WASM; `q8` para CPU/WASM.
- No se mencionan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues, al tratarse de un modelo de vision.
- No se menciona soporte de vision generativa, audio ni modo de razonamiento.

## Casos de uso

- Deteccion de objetos en navegador: los grafos `fp16` y `fp32` corren en WebGPU y WASM, lo que permite inferencia en cliente sin servidor y sin enviar imagenes fuera del dispositivo.
- Despliegue en CPU sin GPU: las variantes `q8` (31 MB, 3.7 runs/s, 128 MB de memoria) e `int8` (37 MB, 5.5 runs/s, 121 MB) estan pensadas para CPU y WASM, adecuadas para entornos con recursos limitados.
- Inferencia en GPU de consumo: `fp16` alcanza 78.6 runs/s y `fp32` 80.6 runs/s en una RTX 4070 Ti con 335 MB y 491 MB de memoria respectivamente, util para pipelines de vision en tiempo real en estaciones de trabajo.
- Hardware de borde con NPU: la variante `int16` (A16W8, 37 MB) esta orientada a NPU, WebNN y WASM, con fidelidad 0.994 respecto a float32.
- Integracion en aplicaciones C++ o C#: al ser ONNX, los grafos se cargan directamente en runtimes nativos sin dependencia de PyTorch, lo que simplifica el empaquetado de aplicaciones de escritorio.
- Optimizacion con TensorRT: la variante `int8` estatica (W8A8) esta indicada para TensorRT, con fidelidad 0.951 y 5.5 runs/s en las condiciones medidas.
- Comparacion de compromisos de cuantizacion: al publicarse todas las precisiones juntas, permite evaluar en un mismo pipeline la relacion entre fidelidad (1.000, 0.994, 0.987, 0.951), velocidad y memoria antes de elegir una variante para produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de deteccion (mAP, COCO, etc.) en la informacion disponible. La model card solo aporta metricas de fidelidad, velocidad y memoria de las variantes ONNX respecto al grafo float32:

| Precision | Tamano | Ejecuta en | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 58 MB | GPU, CPU, WebGPU, WASM | 1.000 | 78.6 runs/s (GPU) | 335 MB |
| fp32 | 115 MB | GPU, CPU, WebGPU, WASM | referencia | 80.6 runs/s (GPU) | 491 MB |
| int16 | 37 MB | NPU, CPU, WebNN, WASM | 0.994 | no disponible | no disponible |
| int8 | 37 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.951 | 5.5 runs/s | 121 MB |
| q8 | 31 MB | CPU, WASM | 0.987 | 3.7 runs/s | 128 MB |

Las mediciones se hicieron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Una ejecucion ("run") corresponde a una llamada de todos los componentes sobre entradas grabadas. La memoria indicada es la del proceso bajo carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM/memoria estimada en inferencia: 335 MB (`fp16`), 491 MB (`fp32`), 121 MB (`int8`), 128 MB (`q8`); `int16` no disponible.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB) es la GPU usada en las mediciones; no se detallan otras GPU recomendadas.
- Cabe en GPU de consumo: si, segun las mediciones en RTX 4070 Ti; no se especifican otras GPU de consumo concretas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), transformers.js, WebGPU, WASM, WebNN, TensorRT y NPU.
- Latencia y throughput estimados: 78.6 runs/s (`fp16`, GPU), 80.6 runs/s (`fp32`, GPU), 5.5 runs/s (`int8`), 3.7 runs/s (`q8`); `int16` no disponible. La velocidad de `int8` y `q8` se midio en las condiciones propias de cada precision (CPU), no en GPU.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de deteccion ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa con alternativas de la misma categoria se considera no disponible. Como referencia interna del propio repositorio, la comparativa entre precisiones es la siguiente:

| Variante | Tamano | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|
| fp32 | 115 MB | referencia | 80.6 runs/s (GPU) | 491 MB |
| fp16 | 58 MB | 1.000 | 78.6 runs/s (GPU) | 335 MB |
| int16 | 37 MB | 0.994 | no disponible | no disponible |
| q8 | 31 MB | 0.987 | 3.7 runs/s | 128 MB |
| int8 | 37 MB | 0.951 | 5.5 runs/s | 121 MB |

## Limitaciones y advertencias

- No se han publicado resultados de benchmarks de deteccion (mAP u otras metricas de calidad del detector) en la informacion disponible; solo hay metricas de fidelidad numerica frente al grafo float32.
- La fidelidad coseno no equivale a calidad de deteccion: una variante con fidelidad 0.951 (`int8`) puede degradar la precision del detector en casos concretos no medidos aqui.
- Las mediciones de velocidad y memoria corresponden a un unico entorno (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y a carga ligera; lotes mayores o pools de memoria por defecto consumen mas.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de idioma, al tratarse de un modelo de vision sin informacion al respecto.
- La licencia es apache-2.0, heredada de `Roboflow/rf-detr-small`; no se indican restricciones adicionales para uso comercial en la informacion disponible.
- El repositorio tiene 0 likes y 41 descargas, y fue creado y actualizado en diciembre de 2026; no hay evidencia de mantenimiento continuado ni de soporte del autor.
- No se especifican los componentes internos del grafo ONNX ni el contrato de entradas/salidas, por lo que la integracion requiere inspeccionar los ficheros del repositorio.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-small-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-small
