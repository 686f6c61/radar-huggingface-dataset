# Younicorn/yolo26m-ONNX

## Resumen

Younicorn/yolo26m-ONNX es un repositorio de grafos ONNX exportados a partir del modelo de deteccion de objetos yolo26m de Ultralytics. El autor, Younicorn, publica en un unico repositorio todas las precisiones disponibles (fp32 y fp16), con los pesos externos adjuntos en ficheros `*.onnx_data`, de modo que cualquier programa compatible con ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente sin conversiones adicionales.

El modelo resuelve la tarea de deteccion de objetos, con un pipeline declarado `object-detection` y un tamano de repositorio de 0,1 GB. La relevancia practica del repositorio esta en la disponibilidad de variantes cuantizadas en fp16 y fp32 con metricas de fidelidad medidas frente al grafo de referencia, lo que facilita el despliegue en GPU, CPU y navegador (WebGPU y WASM) con ONNX Runtime.

La informacion disponible no incluye detalles sobre la arquitectura interna del modelo original, el numero de parametros, la longitud de contexto ni los idiomas soportados, por lo que esos campos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de deteccion de objetos de Ultralytics, exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y fp16 (variantes que perdian calidad o no aportaban mejora fueron eliminadas) |
| Idiomas soportados | no disponible (tarea de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); rutas `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna del modelo original yolo26m ni su proceso de entrenamiento: no se indica el numero de tokens, la composicion del dataset ni si hubo etapas de ajuste con refuerzo o preferencias. Lo que si se documenta es el proceso de exportacion: se generan grafos ONNX por componente y precision, con los pesos externos en ficheros `*.onnx_data` junto al grafo, y se conserva el grafo float32 como referencia a partir del cual se construyen las demas variantes.

La innovacion tecnica destacable del repositorio es la publicacion conjunta de todas las precisiones utiles en un mismo lugar, acompanada de metricas de fidelidad medidas como similitud coseno entre las salidas de cada grafo y las del grafo float32 sobre entradas reales (1 = identico). Las variantes que perdian calidad o no aportaban ganancia fueron descartadas y no se listan. Para navegador, el autor advierte que WebGPU y WASM requieren onnxruntime-web 1.30 o posterior, y que la importacion `onnxruntime-web/webgpu` con `executionProviders: ["webgpu"]` es necesaria para evitar salidas incorrectas en algunos grafos fp16 con el proveedor WebGPU antiguo.

## Capacidades

- Deteccion de objetos sobre imagenes, con pipeline `object-detection`.
- Inferencia en GPU, CPU, WebGPU y WASM mediante ONNX Runtime.
- Carga directa desde Python, C++, C# y transformers.js sin conversion previa.
- Ejecucion en navegador con onnxruntime-web 1.30 o posterior (WebGPU y WASM).
- Variantes fp32 y fp16 con metricas de fidelidad frente al grafo de referencia.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multimodalidad de texto.

## Casos de uso

- Deteccion de objetos en servidor con GPU: cargar `onnx/{component}_fp32.onnx` o la variante fp16 en ONNX Runtime con CUDA para procesar lotes de imagenes; segun el autor, el grafo fp32 alcanza 47,6 imagenes/s en una RTX 4070 Ti.
- Deteccion en el navegador sin backend: usar onnxruntime-web con WASM para ejecutar el grafo fp16 (41 MB) en clientes ligeros, aprovechando que el repositorio incluye pesos externos listos para cargar.
- Deteccion acelerada por WebGPU en aplicaciones web: importar `onnxruntime-web/webgpu` (1.30 o posterior) y crear la sesion con `executionProviders: ["webgpu"]` para evitar los fallos de salida documentados en algunos grafos fp16 con el proveedor antiguo.
- Integracion en aplicaciones de escritorio en C++ o C#: los grafos ONNX se cargan directamente con ONNX Runtime en el runtime nativo, sin dependencias de Python.
- Despliegue en CPU con requisitos de memoria ajustados: la variante fp16 ocupa 385 MB de memoria en carga ligera y 41 MB de peso, frente a los 557 MB y 82 MB de fp32, segun las mediciones del autor.
- Validacion de fidelidad en pipelines de vision: usar la similitud coseno frente al grafo float32 (acuerdo del 92,70 % en coco-val-agreement para fp16) como criterio para decidir que precision desplegar en produccion.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29 (GPU con CUDA, CPU para las precisiones destinadas a ella):

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 82 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 73,14 % | 47,6 imagenes/s (GPU) | 557 MB |
| fp16 | 41 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 74,58 % · detection coco-val-agreement: agreement 92,70 % | 37,3 imagenes/s (GPU) | 385 MB |

Notas del autor: la fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales; la memoria es la que consume el proceso en carga ligera (lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas); el tamano es lo que carga un programa (un decoder fusionado o su par dividido, no ambos). Los campos vacios no se midieron en las condiciones propias de esa precision.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el autor reporta 557 MB de memoria de proceso para fp32 y 385 MB para fp16 en carga ligera.
- GPU recomendadas: el autor midio en una NVIDIA RTX 4070 Ti (12 GB); no se documentan otras GPU.
- Cabe en GPU de consumo: si, segun las mediciones en RTX 4070 Ti; no se detallan otros modelos de GPU.
- Opciones de despliegue: ONNX Runtime en GPU (CUDA), CPU, WebGPU y WASM; onnxruntime-web 1.30 o posterior para navegador; carga directa desde Python, C++, C# y transformers.js.
- Latencia y throughput: 47,6 imagenes/s (GPU) para fp32 y 37,3 imagenes/s (GPU) para fp16, medidos en RTX 4070 Ti con ONNX Runtime 1.29.

## Comparativa con modelos similares

No se han publicado en la informacion disponible datos de modelos comparables (mismo tamano o misma tarea) que permitan una comparativa con cifras.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft para uso en red y distribucion; hay que evaluar su compatibilidad con productos comerciales cerrados.
- El repositorio no documenta sesgos, dominios de entrenamiento ni cobertura de clases; no hay informacion sobre el dataset de evaluacion mas alla de coco-val.
- Riesgo de alucinacion no aplica a una tarea de deteccion, pero no hay datos sobre falsos positivos o negativos por clase.
- Algunos grafos fp16 dan salidas incorrectas con el proveedor WebGPU antiguo de `onnxruntime-web`; es obligatorio usar la importacion `onnxruntime-web/webgpu` con la version 1.30 o posterior.
- Los pesos externos (`*.onnx_data`) deben cargarse junto al grafo; un programa que cargue un decoder fusionado y su par dividido a la vez duplicara el consumo de memoria.
- La memoria reportada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No hay informacion sobre parametros, arquitectura interna ni idiomas; no se puede asumir nada mas alla de la deteccion de objetos.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26m-ONNX
- Modelo original (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26m.pt
