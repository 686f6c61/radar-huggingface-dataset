# Younicorn/rf-detr-nano-ONNX

## Resumen

`Younicorn/rf-detr-nano-ONNX` es la conversion a ONNX de `Roboflow/rf-detr-nano`, un detector de objetos de la familia RF-DETR en su variante mas pequena. El repositorio no contiene un modelo nuevo: empaqueta los grafos ONNX del modelo base en cinco precisiones (`fp32`, `fp16`, `int16`, `int8` y `q8`) junto con los pesos externos (`*.onnx_data`), de modo que cualquier runtime compatible con ONNX (Python, C++, C#, onnxruntime-web) puede cargarlos directamente.

La utilidad practica de esta publicacion es el desglose de tamano, fidelidad y velocidad por precision, medido sobre una NVIDIA RTX 4070 Ti (12 GB), un Intel i7-8700K y ONNX Runtime 1.29. Los grafos cuantizados reducen el peso cargado de 108 MB (`fp32`) a 29-35 MB, lo que permite desplegar el detector en CPU, NPU y navegador (WebGPU/WASM) sin reentrenar.

Es relevante ahora porque cubre el tramo de despliegue en borde y en cliente web: ofrece variantes que el modelo original en PyTorch no proporciona de serie, con niveles de fidelidad respecto al grafo `fp32` medidos (coseno de similitud de salidas sobre entradas reales) desde 1.000 en `fp16` hasta 0.952 en `int8`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base RF-DETR, transformer de deteccion de objetos; detalles de arquitectura no publicados en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision, deteccion de objetos) |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16, pesos int8; A16W8), int8 estatico (W8A8), q8 dinamico |
| Idiomas soportados | no disponible (modelo de vision; no depende de idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio no incluye informacion sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base `Roboflow/rf-detr-nano`; solo se indica que pertenece a la familia RF-DETR y que la tarea es deteccion de objetos. No se detallan datos de entrenamiento, numero de tokens o imagenes, composicion del dataset ni si se emplearon tecnicas de ajuste como RLHF o DPO (no aplicables típicamente a un detector, pero no confirmado).

La aportacion tecnica de este repositorio es la exportacion y cuantizacion: cada precision se distribuye como grafo ONNX independiente en la ruta `onnx/{component}_{precision}.onnx`, con variantes de decodificador fusionado y de pareja separada. El autor indica que las variantes que perdian calidad o no aportaban ganancia se eliminaron en lugar de listarse, y que el grafo `fp32` (referencia a partir de la cual se generan los demas) tambien se publica. La fidelidad declarada respecto a `fp32` es de similitud coseno de las salidas sobre entradas reales: 1.000 (`fp16`), 0.994 (`int16`), 0.970 (`q8`) y 0.952 (`int8`).

## Capacidades

- Deteccion de objetos en imagenes (pipeline `object-detection`).
- Inferencia en GPU, CPU, NPU, WebGPU y WASM segun la precision elegida.
- Ejecucion desde Python, C++, C# y `onnxruntime-web` (navegador).
- Soporte de cuantizacion mixta A16W8 (`int16`) y de cuantizacion estatica (`int8`) y dinamica (`q8`).
- Uso en navegador via ONNX Runtime WebGPU (`onnxruntime-web` 1.30 o superior, importando `onnxruntime-web/webgpu`).
- No dispone de generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo exclusivamente de vision.

## Casos de uso

- Deteccion de objetos en el navegador: cargando el grafo `fp16` o `int8` con `onnxruntime-web` (WebGPU o WASM), se puede ejecutar la deteccion directamente en el cliente sin enviar imagenes al servidor, util en aplicaciones de privacidad o revision de contenido.
- Procesado en CPU sin GPU: las variantes `int8` y `q8` (35 MB y 29 MB) permiten inferencia en servidores sin acelerador, con 9.9 y 5.9 ejecuciones por segundo respectivamente en un i7-8700K.
- Despliegue en dispositivos de borde con NPU: la variante `int16` esta orientada a NPU, CPU, WebNN y WASM, con fidelidad 0.994 respecto a `fp32`.
- Automatizacion de pipelines de vision en produccion: al ser ONNX estandar, se integra en servicios C++, C# o Python sin depender de PyTorch, reduciendo el peso de la imagen de contenedor (hasta 29 MB por modelo cargado).
- Anonimizacion o censura de imagenes: deteccion de personas u objetos antes de almacenar o publicar imagenes, con la variante `fp32` o `fp16` en GPU para maximizar fidelidad.
- Vehiculos con TensorRT: la variante `int8` estatica es la indicada por el autor para TensorRT, adecuada para despliegues de baja latencia en GPU.
- Prototipado rapido en investigacion: comparar el impacto de la cuantizacion sobre las salidas usando las cinco precisiones publicadas con la misma arquitectura.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, COCO mAP u otros) en la informacion disponible. El autor si publica metricas de fidelidad, velocidad y memoria por precision, medidas en una NVIDIA RTX 4070 Ti (12 GB), un Intel i7-8700K y ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 108 MB | GPU, CPU, WebGPU, WASM | referencia | 83.3 ejecuciones/s (GPU) | 391 MB |
| `fp16` | 55 MB | GPU, CPU, WebGPU, WASM | 1.000 | 85.8 ejecuciones/s (GPU) | 283 MB |
| `int16` | 35 MB | NPU, CPU, WebNN, WASM | 0.994 | no disponible | no disponible |
| `int8` | 35 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.952 | 9.9 ejecuciones/s (CPU) | 86 MB |
| `q8` | 29 MB | CPU, WASM | 0.970 | 5.9 ejecuciones/s | 121 MB |

Notas del autor: una ejecucion equivale a una llamada de todos los componentes sobre entradas grabadas; la memoria se mide con carga ligera y aumenta con lotes mayores o con el pool de memoria por defecto de ONNX Runtime; la velocidad y memoria no medidas en las condiciones propias de cada precision aparecen vacias.

## Requisitos de hardware

- VRAM estimada: no se publica consumo de VRAM; el autor reporta memoria de proceso de 391 MB (`fp32`) y 283 MB (`fp16`) en GPU con CUDA, y 86-121 MB en CPU para `int8` y `q8`.
- GPU recomendadas: las mediciones se realizaron en una RTX 4070 Ti (12 GB); no se especifican otras GPU. La variante `int8` esta pensada tambien para TensorRT.
- Cabe en GPU de consumo: si; el propio autor mide sobre una RTX 4070 Ti. Con 108 MB en `fp32` y 55 MB en `fp16`, cualquier GPU moderna con CUDA es suficiente.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), ONNX Runtime con provider CUDA, TensorRT (`int8`), WebGPU y WASM via `onnxruntime-web` 1.30 o superior, WebNN (`int16`, `int8`), NPU (`int16`, `int8`).
- Latencia y throughput: 83.3 ejecuciones/s (`fp32`) y 85.8 ejecuciones/s (`fp16`) en GPU; 9.9 ejecuciones/s (`int8`) y 5.9 ejecuciones/s (`q8`) en un i7-8700K. No hay datos de latencia en milisegundos ni throughput para `int16`.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Unica comparacion directa disponible: el modelo original `Roboflow/rf-detr-nano` en PyTorch frente a esta exportacion ONNX, donde la ganancia es de portabilidad y reduccion de tamano (de 108 MB en `fp32` a 29-35 MB en cuantizado) con una fidelidad declarada de 0.952-0.994.

| Aspecto | rf-detr-nano-ONNX (fp16) | rf-detr-nano-ONNX (int8) | Roboflow/rf-detr-nano (original) |
|---|---|---|---|
| Formato | ONNX | ONNX | no disponible en la informacion proporcionada |
| Tamano | 55 MB | 35 MB | no disponible |
| Fidelidad vs fp32 | 1.000 | 0.952 | referencia |
| Licencia | Apache 2.0 | Apache 2.0 | Apache 2.0 |
| Ejecucion en navegador | si (WebGPU/WASM) | si (WASM) | no disponible |

## Limitaciones y advertencias

- La cuantizacion introduce perdida de calidad: `int8` baja a 0.952 de similitud coseno respecto a `fp32` y `q8` a 0.970; para tareas sensibles conviene validar la precision elegida con datos propios.
- En navegador existe un problema conocido: el import simple `onnxruntime-web` usa el provider WebGPU antiguo y algunos grafos `fp16` producen salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` con version 1.30 o superior.
- La memoria reportada se midio con carga ligera; lotes grandes o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No hay informacion sobre sesgos, dominios cubiertos, clases detectadas ni rendimiento (mAP) del modelo base en la informacion disponible.
- Al ser un modelo de vision, no soporta idiomas ni tareas de texto; los campos de idioma figuran como no disponibles.
- Licencia Apache 2.0: permite uso comercial con atribucion y cumplimiento de sus terminos; no se indican restricciones adicionales del autor de la conversion.
- El repositorio contiene cinco precisiones y variantes de decodificador; cargar el decodificador fusionado y su pareja separada a la vez duplicaria el peso en memoria. El autor recomienda cargar solo uno.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-nano-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
