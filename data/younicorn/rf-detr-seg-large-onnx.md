# Younicorn/rf-detr-seg-large-ONNX

## Resumen

`rf-detr-seg-large-ONNX` es un paquete de grafos ONNX cuantizados del modelo `Roboflow/rf-detr-seg-large`, un detector y segmentador de instancias basado en RF-DETR (arquitectura transformer de deteccion de objetos). Lo publica el usuario Younicorn y su proposito es ofrecer el modelo en multiples precisiones (fp32, fp16, int16, int8 y q8) dentro de un unico repositorio, de modo que cualquier runtime de ONNX Runtime pueda cargarlo directamente en Python, C++, C#, WebGPU o WASM.

El repositorio tiene un tamano de 0,8 GB y contiene todos los grafos junto con sus pesos externos (`*.onnx_data`). La relevancia de esta publicacion radica en que permite desplegar un modelo de segmentacion de instancias en entornos muy diversos, desde GPUs de escritorio hasta navegadores y CPUs, eligiendo la precision segun el equilibrio entre fidelidad numerica (medida como similitud coseno frente al grafo fp32) y consumo de memoria.

La licencia es Apache 2.0, heredada del modelo base de Roboflow, lo que facilita su uso comercial. No se dispone de informacion sobre idiomas ni sobre parametros totales del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (detector y segmentador de instancias basado en transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estatico (W8A8), q8 dinamico |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `Roboflow/rf-detr-seg-large` emplea la arquitectura RF-DETR, un transformer de deteccion de objetos que incorpora una cabeza de segmentacion de instancias. Esta publicacion no reentrena el modelo: genera grafos ONNX a partir de los pesos originales en distintas precisiones, conservando el grafo fp32 como referencia de fidelidad para las demas variantes.

No se proporciona informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo etapas de RLHF o DPO, ya que se trata de un modelo de vision y la model card se centra exclusivamente en el proceso de exportacion y cuantizacion a ONNX. Las variantes que perdian calidad o no aportaban ventaja fueron descartadas segun indica el autor.

## Capacidades

- Segmentacion de instancias de imagenes (pipeline `image-segmentation`).
- Deteccion de objetos como parte del proceso de segmentacion.
- Inferencia en multiples backends de ONNX Runtime: GPU con CUDA, CPU, NPU, TensorRT, WebNN, WebGPU y WASM.
- Ejecucion en navegador mediante `onnxruntime-web` 1.30 o superior (importando `onnxruntime-web/webgpu` para el proveedor WebGPU).
- Seleccion de precision segun el compromiso fidelidad/rendimiento/memoria.
- No se dispone de informacion sobre soporte de tool calling, agentes, razonamiento multilingue ni modos especiales, por tratarse de un modelo de vision.

## Casos de uso

- Segmentacion de objetos en aplicaciones web: el grafo q8 o int8 puede ejecutarse en WASM o WebGPU dentro del navegador, permitiendo segmentar imagenes del usuario sin enviarlas a un servidor.
- Analisis de imagenes medicas o industriales en CPU: la variante int8 corre a 1,9 runs/s en CPU con 218 MB de memoria, adecuada para inspeccion visual en linea con hardware modesto.
- Procesamiento en tiempo real en GPU de escritorio: la variante fp16 alcanza 56,9 runs/s en una RTX 4070 Ti con 457 MB, util para videovigilancia o conteo de objetos en video.
- Despliegue en dispositivos edge con NPU: la variante int16 (A16W8) esta pensada para NPU y WebNN, con 42 MB de tamano.
- Integracion en pipelines C++ o C#: los grafos ONNX se cargan directamente en cualquier programa que use ONNX Runtime, facilitando la incorporacion en sistemas existentes.
- Prototipado e investigacion: el grafo fp32 como referencia permite validar la fidelidad de las variantes cuantizadas en nuevos conjuntos de datos.
- Automatizacion de anotacion de datasets: la segmentacion de instancias puede generar mascaras para etiquetado semiautomatico en proyectos de vision por computador.

## Benchmarks y rendimiento

Datos de rendimiento y fidelidad publicados por el autor (medidos en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Fidelidad (similitud coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 131 MB | GPU, CPU, WebGPU, WASM | referencia | 54,6 runs/s (GPU) | 741 MB |
| fp16 | 66 MB | GPU, CPU, WebGPU, WASM | 0,993 | 56,9 runs/s (GPU) | 457 MB |
| int16 | 42 MB | NPU, CPU, WebNN, WASM | 0,970 | no disponible | no disponible |
| int8 | 42 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,921 | 1,9 runs/s (CPU) | 218 MB |
| q8 | 36 MB | CPU, WASM | 0,958 | 1,2 runs/s | 251 MB |

Una ejecucion ("run") corresponde a una llamada de cada componente del modelo sobre entradas registradas. No se han publicado resultados de benchmarks estandar (mAP, IoU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el proceso consume 741 MB en fp32, 457 MB en fp16, 218 MB en int8 y 251 MB en q8 en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: cualquier GPU compatible con CUDA para las variantes fp32 y fp16; el autor midio en una RTX 4070 Ti (12 GB). Para int8 se menciona TensorRT y NPU.
- Cabe en GPU de consumo: si, las variantes fp32 y fp16 caben holgadamente en GPUs consumer como la RTX 4070 Ti; las variantes int8, int16 y q8 estan orientadas a CPU, NPU y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), TensorRT, WebNN, onnxruntime-web con WebGPU o WASM (requiere onnxruntime-web 1.30 o superior para el proveedor WebGPU).
- Latencia y throughput: 54,6 runs/s en fp32 y 56,9 runs/s en fp16 sobre GPU; 1,9 runs/s en int8 y 1,2 runs/s en q8 sobre CPU. No se dispone de datos de latencia en milisegundos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rf-detr-seg-large-ONNX (este) | no disponible | no disponible (vision) | 54,6-56,9 runs/s GPU; 1,2-1,9 runs/s CPU | apache-2.0 | Hugging Face, ONNX |
| Roboflow/rf-detr-seg-large | no disponible | no disponible (vision) | no disponible | apache-2.0 | Hugging Face (modelo base en pesos originales) |
| Otras variantes RF-DETR de Roboflow | no disponible | no disponible (vision) | no disponible | no disponible | Hugging Face |

La comparativa se limita al modelo base del que deriva esta publicacion; no se dispone de datos de otros modelos de segmentacion comparables en la informacion proporcionada.

## Limitaciones y advertencias

- No se dispone de informacion sobre sesgos del modelo base ni sobre su comportamiento en dominios fuera de los datos de entrenamiento originales.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero la segmentacion puede producir mascaras erroneas en objetos no vistos durante el entrenamiento.
- Las variantes cuantizadas pierden fidelidad respecto a fp32 (0,921 en int8, 0,958 en q8, 0,970 en int16, 0,993 en fp16); en aplicaciones sensibles a la precision conviene usar fp16 o fp32.
- En navegador, el import `onnxruntime-web` clasico mantiene el proveedor WebGPU antiguo y algunos grafos fp16 dan salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` con version 1.30 o superior.
- El consumo de memoria medido corresponde a carga ligera; batches mayores o el pool de memoria por defecto de ONNX Runtime aumentan el uso.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base de Roboflow.
- No se dispone de informacion sobre idiomas ni sobre parametros totales, lo que limita la evaluacion de requisitos de hardware mas alla de las mediciones publicadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-large-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-large
