# Younicorn/yolo26n-seg-ONNX

## Resumen

`yolo26n-seg-ONNX` es un repositorio de grafos ONNX derivados del modelo de segmentacion de instancias `yolo26n-seg.pt` de Ultralytics, publicado por el usuario Younicorn. No es un modelo de lenguaje ni un modelo fundacional: es un artefacto de despliegue que empaqueta en un unico repositorio las conversiones a ONNX en distintas precisiones (`onnx/{component}_{precision}.onnx`, con pesos externos en `*.onnx_data`), pensadas para cargarse directamente desde cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js).

La relevancia practica del repositorio esta en que ofrece variantes ya validadas numericamente frente al grafo de referencia en float32, con metricas de fidelidad (similitud coseno), velocidad y memoria medidas en un entorno concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29). Solo se conservan las precisiones que no pierden calidad ni aportan ganancia, lo que simplifica la eleccion en produccion.

El modelo subyacente es una red de segmentacion de instancias de la familia YOLO (variante `n`, la mas pequena de la gama), orientada a inferencia de baja latencia en GPU, CPU y navegador (WebGPU/WASM). La licencia es AGPL-3.0, heredada del artefacto original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional tipo YOLO para segmentacion de instancias (variante `n`); grafo exportado a ONNX |
| Parametros totales | no disponible (el tamano del grafo fp32 es de 11 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 (las variantes con perdida de calidad o sin ganancia fueron eliminadas) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Pipeline | image-segmentation |
| Libreria | onnx |
| Tamano del repo | 0.0 GB (segun metadatos de Hugging Face) |
| Descargas / likes | 93 descargas, 1 like |
| Fecha de creacion / actualizacion | 2026-12-12 / 2026-12-15 |

Precisiones publicadas segun la model card:

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 11 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 38.0 imagenes/s (GPU) | 307 MB |
| `fp16` | 6 MB | GPU, CPU, WebGPU, WASM | vision coco-seg: fidelidad 91.73 % | 33.6 imagenes/s (GPU) | 329 MB |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo original ni su proceso de entrenamiento; solo indica que los grafos ONNX se generan a partir de `yolo26n-seg.pt`, el artefacto publicado en las releases de assets de Ultralytics. Por la nomenclatura de la familia YOLO y la tarea declarada (`image-segmentation`), se trata de un detector-segmentador de instancias de una sola etapa, con la variante `n` (nano) como la de menor coste computacional de la gama.

El trabajo tecnico del repositorio es la exportacion y validacion de los grafos: cada precision se evalua midiendo la similitud coseno de sus salidas frente al grafo float32 sobre entradas reales (1 = identico). Para `fp16` se reporta una fidelidad del 91.73 % en la metrica `vision coco-seg`. Las variantes que perdian calidad o no aportaban ganancia fueron descartadas y no se listan. No se dispone de datos sobre numero de tokens, composicion del dataset, ni tecnicas de ajuste (RLHF/DPO no aplican a un modelo de vision de este tipo).

## Capacidades

- Segmentacion de instancias en imagenes: genera mascaras por objeto ademas de las detecciones, segun el pipeline declarado (`image-segmentation`).
- Inferencia en multiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecucion en navegador: WebGPU y WASM con `onnxruntime-web` 1.30 o posterior.
- Ejecucion en GPU con CUDA y en CPU.
- Dos precisiones disponibles: `fp32` (referencia de fidelidad) y `fp16` (menor tamano, 6 MB).
- Soporte de pesos externos (`*.onnx_data`) junto al grafo.
- No se declaran capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes, multilingue, vision-lenguaje, audio ni modo de pensamiento.

## Casos de uso

- Segmentacion de objetos en tiempo real en aplicaciones de vision por computador: el grafo `fp32` alcanza 38.0 imagenes/s en una RTX 4070 Ti, adecuado para pipelines de video con requisitos de baja latencia.
- Despliegue en navegador sin servidor: mediante `onnxruntime-web` con `executionProviders: ["webgpu"]` (version 1.30 o posterior) o WASM, se puede ejecutar la segmentacion en el cliente, evitando enviar imagenes a un backend.
- Integracion en aplicaciones de escritorio o moviles en C++/C#: los grafos ONNX con pesos externos se cargan directamente en ONNX Runtime sin dependencias de Python.
- Prototipado rapido de pipelines de segmentacion: el repositorio incluye el grafo de referencia `fp32` y una variante `fp16` mas ligera (6 MB), lo que permite comparar fidelidad y rendimiento antes de fijar una precision en produccion.
- Sistemas de conteo y analisis de escenas: la segmentacion de instancias permite contar objetos y medir areas de mascara en imagenes de camaras o satelite.
- Inferencia en CPU para entornos sin GPU: la model card indica que ambas precisiones se ejecutan en CPU (medidas con un Intel i7-8700K), util para despliegues de borde o servidores sin acelerador.
- Automatizacion de anotacion: uso del modelo para pre-etiquetar mascaras y acelerar la creacion de datasets.

## Benchmarks y rendimiento

Datos de rendimiento publicados en la model card (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Velocidad (GPU) | Memoria del proceso | Fidelidad frente a fp32 |
|---|---|---|---|
| `fp32` | 38.0 imagenes/s | 307 MB | referencia |
| `fp16` | 33.6 imagenes/s | 329 MB | 91.73 % (vision coco-seg) |

No se han publicado resultados de benchmarks estandar (mAP, mask mAP, MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La memoria indicada corresponde a una carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada para inferencia: no se reporta VRAM dedicada; la memoria del proceso medida es de 307 MB (`fp32`) y 329 MB (`fp16`) en carga ligera.
- GPU recomendadas: los datos publicados se midieron en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se especifican otras GPU.
- Cabe en GPU de consumo: si, con un consumo de memoria de proceso en torno a 300 MB, muy por debajo de cualquier GPU de consumo actual; no se detallan modelos concretos probados aparte de la RTX 4070 Ti.
- CPU: ambas precisiones se ejecutan en CPU (medido con Intel i7-8700K); no se publican cifras de velocidad en CPU.
- Navegador: WebGPU y WASM con `onnxruntime-web` 1.30 o posterior; con el import `onnxruntime-web` antiguo, algunos grafos `fp16` dan salidas incorrectas.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; `onnxruntime-web` para navegador.
- Latencia y throughput: 38.0 imagenes/s (`fp32`) y 33.6 imagenes/s (`fp16`) en GPU segun la model card.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada (ni variantes de la misma familia YOLO, ni otros exportadores ONNX de segmentacion). Por tanto, la comparativa se limita a las dos precisiones del propio repositorio:

| Variante | Tamano | Velocidad (GPU) | Memoria | Fidelidad |
|---|---|---|---|---|
| `fp32` | 11 MB | 38.0 imagenes/s | 307 MB | referencia |
| `fp16` | 6 MB | 33.6 imagenes/s | 329 MB | 91.73 % |

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el software derivado; para uso comercial en productos propietarios es necesario revisar el cumplimiento o contactar con el titular de los derechos (Ultralytics).
- El repositorio es un artefacto de exportacion, no un modelo entrenado por el autor; la calidad final depende del modelo original `yolo26n-seg.pt` de Ultralytics, cuyos datos de entrenamiento y evaluacion no se detallan aqui.
- La fidelidad de `fp16` frente a `fp32` es del 91.73 % en `vision coco-seg`; no es identica al grafo de referencia, por lo que en aplicaciones sensibles a la precision conviene validar con datos propios.
- Algunos grafos `fp16` dan salidas incorrectas con el import antiguo `onnxruntime-web`; es necesario usar `onnxruntime-web/webgpu` 1.30 o posterior.
- La memoria indicada corresponde a carga ligera; lotes grandes o la configuracion por defecto del pool de memoria de ONNX Runtime incrementan el consumo.
- No se declaran sesgos, idiomas ni limitaciones de contexto porque no aplican a un modelo de vision de este tipo; no hay informacion sobre sesgos en los datos de entrenamiento del modelo original.
- El tamano del repositorio figura como 0.0 GB en los metadatos de Hugging Face, lo que puede no reflejar el peso real de los archivos.
- No se publican benchmarks estandar (mAP de mascara, mAP de caja) en la informacion disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo26n-seg-ONNX
- Modelo original (assets de Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26n-seg.pt
