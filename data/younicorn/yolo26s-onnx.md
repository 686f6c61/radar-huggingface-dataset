# Younicorn/yolo26s-ONNX

## Resumen

yolo26s-ONNX es un repositorio de grafos ONNX exportados a partir del modelo de deteccion de objetos Ultralytics yolo26s, publicado por el usuario Younicorn. El repositorio ofrece dos precisiones (fp32 y fp16) que pueden cargarse directamente en cualquier programa que use ONNX Runtime: Python, C++, C#, transformadores.js, etc. El objetivo es facilitar el despliegue de deteccion de objetos sin depender de dependencias especificas de un framework.

El modelo resuelve tareas de deteccion de objetos sobre imagenes, con metricas publicadas sobre COCO val (f1 de 69.26 % en fp32 y 71.28 % en fp16, con una fidelidad de 1.000 respecto a float32). Es relevante porque permite ejecutar el modelo en GPU, CPU, WebGPU y WASM, con un tamano de repositorio de 0.1 GB, lo que reduce la friccion para integrarlo en aplicaciones web o de escritorio. Los derechos de autor de los grafos originales pertenecen a Ultralytics y la licencia es AGPL-3.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Grafo ONNX derivado de yolo26s (Ultralytics); arquitectura interna no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp32 y fp16 |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo original yolo26s. Lo que se publica son grafos ONNX exportados desde el fichero `yolo26s.pt` de Ultralytics, organizados como `onnx/{component}_{precision}.onnx` con los pesos externos en ficheros `*.onnx_data` adyacentes. Se ofrecen dos precisiones: `fp32` (39 MB, pesos y computo en float32) y `fp16` (20 MB, pesos y computo en float16). Las variantes que perdian calidad o no aportaban ventajas se eliminaron.

No se dispone de informacion sobre el conjunto de datos de entrenamiento original, el numero de tokens ni si se emplearon tecnicas de refinamiento como RLHF o DPO. Tampoco se detallan innovaciones tecnicas del exportado mas alla de la propia conversion a ONNX y la opcion de ejecutar WebGPU mediante el proveedor de ONNX Runtime, que requiere onnxruntime-web 1.30 o posterior para evitar salidas incorrectas en algunos grafos fp16.

## Capacidades

- Deteccion de objetos sobre imagenes, con metricas publicadas sobre COCO val y coco-val-agreement.
- Ejecucion multiplataforma mediante ONNX Runtime en Python, C++, C#, transformadores.js y otros lenguajes compatibles.
- Ejecucion en navegador con WebGPU (onnxruntime-web 1.30 o posterior) y con WASM desde la importacion estandar.
- Dos precisiones seleccionables: fp32 (mayor fidelidad) y fp16 (menor tamano y mayor velocidad en GPU).
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingue.

## Casos de uso

- Deteccion de objetos en aplicaciones web: cargar el grafo fp16 en el navegador con WebGPU permite ejecutar inferencia local sin enviar imagenes a un servidor, aprovechando la compatibilidad con onnxruntime-web 1.30.
- Procesamiento de imagenes en el borde (edge): el tamanio de 20 MB en fp16 y el consumo de 295 MB de memoria del proceso lo hacen adecuado para dispositivos con recursos limitados y ejecucion en CPU o WASM.
- Integracion en pipelines de C++ o C#: al publicarse grafos ONNX con pesos externos, cualquier aplicacion de escritorio puede cargarlos con ONNX Runtime sin dependencias de Python ni de Ultralytics.
- Analisis de video en tiempo casi real: los 49.0 images/s en fp32 con GPU (RTX 4070 Ti) permiten procesar flujos de camara en aplicaciones de vigilancia o control de calidad.
- Prototipado rapido en Python: el grafo fp32 sirve como referencia de fidelidad 1.000 frente a float32 para validar detectores en entornos de investigacion.
- Sistemas de conteo y localizacion de objetos en entornos de escritorio que requieran precision moderada sin acceso a red, aprovechando la ejecucion local con ONNX Runtime.

## Benchmarks y rendimiento

| Precision | Tamano | Ejecucion | Calidad (COCO val) | Fidelidad a float32 | Velocidad (GPU) | Memoria |
|---|---|---|---|---|---|---|
| fp32 | 39 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 69.26 % | referencia | 49.0 images/s | 381 MB |
| fp16 | 20 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 71.28 % · coco-val-agreement: 90.70 % | 1.000 | 36.7 images/s | 295 MB |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K para CPU, con ONNX Runtime 1.29. La memoria se refiere al consumo del proceso con carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. No se publican resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de texto.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el consumo de memoria del proceso es de 381 MB en fp32 y 295 MB en fp16 con carga ligera.
- GPU recomendadas: se ha medido en una NVIDIA RTX 4070 Ti (12 GB); no se han probado otras GPU.
- Cabe en GPU de consumo: si, con las cifras anteriores (295-381 MB de memoria del proceso), aunque no hay pruebas publicadas en modelos concretos de GPU de gama media o baja.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformadores.js), onnxruntime-web con WebGPU (1.30+) y WASM.
- Latencia y throughput estimados: 49.0 images/s en fp32 y 36.7 images/s en fp16 con GPU (RTX 4070 Ti). No se publican cifras para CPU.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26s-ONNX | 39 MB (fp32) / 20 MB (fp16) | no disponible | COCO val f1 69.26 % (fp32), 71.28 % (fp16) | AGPL-3.0 | Hugging Face |
| yolo26s (Ultralytics, `.pt`) | pesos originales | no disponible | no disponible | AGPL-3.0 | Ultralytics releases |
| Otros export ONNX de YOLO | no disponible | no disponible | no disponible | AGPL-3.0 (heredada) | Hugging Face u otros |

No se dispone de informacion sobre modelos comparables equivalentes en el mismo tamano y tarea dentro de la informacion proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: uso comercial sujeto a obligaciones de copyleft; conviene revisar los terminos antes de integrarlo en productos distribuidos.
- Modelo de vision: no soporta texto, contexto conversacional, tool calling ni agentes; no aplica la nocion de longitud de contexto.
- La model card no detalla sesgos del modelo ni el dataset de entrenamiento original.
- Riesgo de alucinacion no aplicable en el sentido habitual; si es posible la deteccion erronea o la falta de deteccion en imagenes fuera de la distribucion de COCO.
- Ejecucion en navegador: WebGPU requiere onnxruntime-web 1.30 o posterior; con la importacion estandar, algunos grafos fp16 producen salidas incorrectas.
- Las cifras de memoria y velocidad corresponden a condiciones de carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se documentan precisions adicionales (int8, etc.); solo fp32 y fp16 estan publicadas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo26s-ONNX
- Pesos originales de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26s.pt
- ONNX Runtime: https://onnxruntime.ai/
- onnxruntime-web: https://www.npmjs.com/package/onnxruntime-web
