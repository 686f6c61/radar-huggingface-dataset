# Younicorn/rf-detr-seg-medium-ONNX

## Resumen

`Younicorn/rf-detr-seg-medium-ONNX` es un repositorio de grafos ONNX cuantizados del modelo `Roboflow/rf-detr-seg-medium`, un detector y segmentador de instancias basado en RF-DETR (Real-Time Detection Transformer). El autor, Younicorn, publica en un unico repositorio todas las precisiones del modelo base en formato ONNX con pesos externos (`*.onnx_data`), de modo que cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlas directamente sin conversion previa.

El repositorio incluye cinco precisiones: `fp32` (referencia, 130 MB), `fp16` (66 MB), `int16` (A16W8, 41 MB), `int8` estatico (W8A8, 41 MB) y `q8` dinamico (35 MB). La fidelidad de cada variante se mide como similitud coseno frente al grafo float32 sobre entradas reales: `int16` alcanza 1.000, `q8` 0.985, `fp16` 0.957 e `int8` 0.926. Su relevancia actual radica en que permite desplegar segmentacion de instancias en CPU, NPU, WebGPU y WASM con un consumo de memoria de entre 148 MB y 571 MB, algo critico para inferencia en navegador o en dispositivos sin GPU dedicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), segmentacion de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estatico (W8A8), q8 dinamico |
| Idiomas soportados | no disponible (modelo de vision, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repo | 0.8 GB |
| Modelo base | Roboflow/rf-detr-seg-medium |
| Pipeline | image-segmentation |
| Libreria | onnx |

## Arquitectura y entrenamiento

El modelo base es RF-DETR en su variante de segmentacion de instancias (`rf-detr-seg-medium`), un transformer de deteccion en tiempo real desarrollado por Roboflow. La informacion disponible en este repositorio no detalla la arquitectura interna del backbone, el numero de capas, el mecanismo de matching ni el dataset de entrenamiento del modelo base; esos datos corresponden a la model card de `Roboflow/rf-detr-seg-medium`, no a esta ficha.

Lo que si documenta este repositorio es el proceso de exportacion y cuantizacion: cada precision se genera a partir del grafo `fp32` de referencia y se evalua midiendo la similitud coseno de las salidas frente a float32 sobre entradas reales. Las variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no se listan. Los grafos se organizan como `onnx/{component}_{precision}.onnx`, con un decoder fusionado o su par dividido (no ambos), y cada ejecucion ("run") corresponde a una llamada de todos los componentes sobre entradas grabadas.

## Capacidades

- Segmentacion de instancias de imagen: genera mascaras por instancia ademas de las cajas delimitadoras.
- Deteccion de objetos en tiempo real, heredada de la arquitectura RF-DETR.
- Inferencia en multiples backends via ONNX Runtime: GPU con CUDA, CPU, NPU, TensorRT, WebNN y WASM.
- Ejecucion en navegador con WebGPU (requiere `onnxruntime-web` 1.30 o superior) y con WASM desde cualquier import.
- Despliegue multiplataforma desde Python, C++, C# y transformers.js sin conversion adicional.
- No dispone de generacion de texto, tool calling, capacidades de agente ni soporte multilingue, al ser un modelo exclusivamente de vision.

## Casos de uso

- Segmentacion en navegador sin servidor: cargando el grafo `q8` (35 MB) o `int8` (41 MB) con `onnxruntime-web` y WASM, se puede segmentar una imagen en el cliente con 1.6 runs/s y 167 MB de memoria, evitando enviar datos a un backend.
- Procesado en dispositivos de borde con NPU: la variante `int16` (A16W8, 41 MB) mantiene fidelidad 1.000 respecto a float32 y esta pensada para NPU, WebNN y WASM, adecuada para camaras inteligentes o equipos industriales sin GPU.
- Pipeline de vision en produccion con GPU: el grafo `fp32` (130 MB) o `fp16` (66 MB) sobre CUDA ofrece 55.2 y 62.2 runs/s respectivamente en una RTX 4070 Ti, suficiente para analisis de video en tiempo real con segmentacion por instancia.
- Analisis de imagenes medicas o de control de calidad en CPU: con `int8` estatico sobre CPU (2.9 runs/s, 148 MB) se cubren escenarios de bajo volumen donde no hay GPU disponible y se prioriza el ahorro de memoria.
- Integracion en aplicaciones .NET o C++: al ser grafos ONNX estandar con pesos externos, se cargan directamente desde ONNX Runtime en C# o C++ sin dependencias de Python, util en software de escritorio o sistemas embebidos.
- Segmentacion de objetos en imagenes satelitales o de dron en campo: la combinacion de bajo consumo de memoria (148-375 MB) y soporte de TensorRT/NPU permite desplegar en equipos con recursos limitados y procesar lotes de imagenes aereas.
- Prototipado rapido de modelos de segmentacion: el repositorio incluye todas las precisiones y el grafo de referencia, lo que permite comparar calidad y velocidad entre cuantizaciones sobre el mismo modelo sin reexportar.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K para las precisiones de CPU, con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = identico). La memoria es la del proceso en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consumen mas. Los huecos indican que esa metrica no se midio en las condiciones propias de esa precision.

| Precision | Tamano | Ejecuta en | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 130 MB | GPU, CPU, WebGPU, WASM | referencia | 55.2 runs/s (GPU) | 571 MB |
| fp16 | 66 MB | GPU, CPU, WebGPU, WASM | 0.957 | 62.2 runs/s (GPU) | 375 MB |
| int16 | 41 MB | NPU, CPU, WebNN, WASM | 1.000 | no disponible | no disponible |
| int8 | 41 MB | NPU, TensorRT, CPU, WebNN, WASM | 0.926 | 2.9 runs/s (CPU) | 148 MB |
| q8 | 35 MB | CPU, WASM | 0.985 | 1.6 runs/s | 167 MB |

No se han publicado resultados de benchmarks de calidad de segmentacion (mAP, mask AP, etc.) en la informacion disponible; los datos anteriores miden fidelidad frente al grafo float32, no rendimiento absoluto de la tarea.

## Requisitos de hardware

- VRAM estimada para inferencia: el grafo `fp32` ocupa 571 MB de memoria de proceso en carga ligera y `fp16` 375 MB; `int8` y `q8` bajan a 148 MB y 167 MB respectivamente, ejecutandose en CPU.
- GPU recomendadas: la medicion de referencia se hizo en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; el modelo cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 o superior) en `fp32` y `fp16`.
- Cabe en GPU consumer: si, en todas las variantes; el consumo de memoria es inferior a 600 MB en el peor caso.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), TensorRT, WebNN, NPU y WASM; en navegador, WebGPU con `onnxruntime-web` 1.30 o superior.
- Latencia y throughput estimados: 55.2 runs/s en `fp32` y 62.2 runs/s en `fp16` sobre RTX 4070 Ti; 2.9 runs/s en `int8` y 1.6 runs/s en `q8` sobre CPU Intel i7-8700K. Un "run" es una llamada de todos los componentes sobre entradas grabadas.

## Comparativa con modelos similares

| Modelo | Tipo | Precisiones | Licencia | Disponibilidad |
|---|---|---|---|---|
| Younicorn/rf-detr-seg-medium-ONNX | ONNX cuantizado de RF-DETR seg | fp32, fp16, int16, int8, q8 | Apache 2.0 | Hugging Face, 88 descargas |
| Roboflow/rf-detr-seg-medium | Modelo base RF-DETR seg | no disponible en esta ficha | Apache 2.0 | Hugging Face |
| Otras variantes RF-DETR de Roboflow | Deteccion/segmentacion RF-DETR | no disponible en esta ficha | no disponible en esta ficha | Hugging Face |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa de rendimiento.

## Limitaciones y advertencias

- El repositorio no documenta sesgos del modelo base; al ser un modelo de vision entrenado por Roboflow, hereda los sesgos de su dataset de entrenamiento, que no se detalla aqui.
- Riesgo de alucinacion en el sentido de detecciones o mascaras espurias: la cuantizacion `int8` reduce la fidelidad a 0.926 respecto a float32, lo que puede degradar la precision de mascaras en objetos pequenos o con bordes complejos.
- La variante `int8` estatica es la de menor fidelidad (0.926); para tareas sensibles a la precision conviene usar `int16` (1.000) o `fp16` (0.957).
- En navegador, el import plano `onnxruntime-web` mantiene el proveedor WebGPU antiguo y algunos grafos `fp16` dan salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` 1.30 o superior para WebGPU.
- La memoria reportada corresponde a carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- Licencia Apache 2.0, permisiva para uso comercial, heredada del modelo base `Roboflow/rf-detr-seg-medium`.
- No se han publicado metricas absolutas de calidad de segmentacion (mAP, mask AP) en este repositorio; la fidelidad coseno no equivale a rendimiento de la tarea.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-medium-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-medium
