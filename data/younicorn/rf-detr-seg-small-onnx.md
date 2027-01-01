# Younicorn/rf-detr-seg-small-ONNX

## Resumen

`Younicorn/rf-detr-seg-small-ONNX` es una conversion a ONNX del modelo `Roboflow/rf-detr-seg-small`, un detector-segmentador de instancias basado en la arquitectura RF-DETR (Real-Time Detection Transformer). El repositorio, publicado por el usuario Younicorn el 12 de diciembre de 2026, empaqueta en un unico lugar los grafos ONNX del modelo en cinco precisiones distintas (`fp32`, `fp16`, `int16`, `int8` y `q8`), con los pesos externos en ficheros `*.onnx_data` adyacentes.

El objetivo de esta conversion es facilitar el despliegue en entornos heterogeneos: cualquier runtime compatible con ONNX (Python, C++, C#, `transformers.js`, `onnxruntime-web`) puede cargar los grafos directamente, y las precisiones cuantizadas permiten ejecutar el modelo en CPU, NPU, WebNN y WASM, asi como en el navegador via WebGPU.

Es relevante ahora porque reduce la barrera de entrada para llevar segmentacion de instancias a produccion fuera de entornos con GPU dedicada: el grafo `int8` ocupa 39 MB y el `q8` 33 MB, frente a los 124 MB del `fp32`, con fidelidad coseno respecto a float32 de 0,949 y 0,960 respectivamente segun las mediciones del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), segmentacion de instancias |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estatico (W8A8), q8 dinamico |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafo + pesos externos `*.onnx_data`) |
| Tamano del repositorio | 0,8 GB |
| Modelo base | `Roboflow/rf-detr-seg-small` |
| Pipeline | `image-segmentation` |
| Libreria | `onnx` |

## Arquitectura y entrenamiento

El modelo base es `Roboflow/rf-detr-seg-small`, un transformer de deteccion y segmentacion de instancias de la familia RF-DETR. Esta conversion no reentrena el modelo: reproduce sus componentes en formato ONNX, con variantes de precision que el autor genero y valido contra el grafo `fp32` de referencia. El repositorio incluye el grafo `fp32` como referencia y descarta explicitamente las variantes que perdian calidad o no aportaban ganancia.

El autor no documenta en la model card los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO), ni innovaciones tecnicas adicionales mas alla de la propia arquitectura RF-DETR. La informacion de entrenamiento corresponde, en su caso, a la model card de `Roboflow/rf-detr-seg-small`.

## Capacidades

- Segmentacion de instancias de imagenes: el pipeline declarado es `image-segmentation`.
- Deteccion de objetos y generacion de mascaras por instancia (arquitectura RF-DETR).
- Ejecucion en multiples backends via ONNX Runtime: GPU (CUDA), CPU, NPU, TensorRT, WebNN, WASM y WebGPU.
- Despliegue en navegador con `onnxruntime-web` 1.30 o superior (WebGPU y WASM).
- Integracion con cualquier lenguaje con enlace a ONNX Runtime: Python, C++, C#, `transformers.js`.
- No dispone de capacidades de generacion de texto, razonamiento, codigo ni tool calling: es un modelo puramente de vision.

## Casos de uso

- Segmentacion de instancias en produccion con GPU: cargar `onnx/fp32` o `onnx/fp16` con ONNX Runtime y el provider CUDA. El autor mide 68,8 runs/s en una RTX 4070 Ti, adecuado para pipelines de vision en tiempo real.
- Despliegue en CPU sin GPU: usar `onnx/int8` (39 MB, 3,8 runs/s en un Intel i7-8700K) para tareas de segmentacion por lotes en servidores sin acelerador.
- Inferencia en el navegador: usar `onnx/fp16` o `onnx/q8` con `onnxruntime-web` 1.30+ y el provider WebGPU, util para herramientas de anotacion o segmentacion interactiva en cliente sin backend.
- Edicion de imagenes asistida: segmentar objetos para recorte, retoque o reemplazo de fondo en aplicaciones web, aprovechando que el grafo `q8` cabe en 140 MB de memoria en proceso.
- Vision artificial industrial: segmentacion de piezas o defectos en lineas de inspeccion, con despliegue en NPU o TensorRT mediante las variantes `int16` e `int8`.
- Preprocesado para modelos de vision-lenguaje: generar mascaras y regiones de interes antes de pasar imagenes a un VLM, usando `int8` en CPU como etapa previa a un modelo mayor.

## Benchmarks y rendimiento

El autor publica una tabla de fidelidad (similitud coseno de salidas respecto al grafo `fp32` sobre entradas reales) y velocidad medida en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Fidelidad (coseno vs fp32) | Velocidad | Memoria en proceso |
|---|---|---|---|---|---|
| `fp32` | 124 MB | GPU, CPU, WebGPU, WASM | referencia | 68,8 runs/s (GPU) | 495 MB |
| `fp16` | 62 MB | GPU, CPU, WebGPU, WASM | 1,000 | 62,5 runs/s (GPU) | 339 MB |
| `int16` | 39 MB | NPU, CPU, WebNN, WASM | 0,970 | no disponible | no disponible |
| `int8` | 39 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,949 | 3,8 runs/s (CPU) | 129 MB |
| `q8` | 33 MB | CPU, WASM | 0,960 | 2,3 runs/s | 140 MB |

No se han publicado resultados de benchmarks estandar (mAP, COCO, etc.) en la informacion disponible. Las metricas anteriores corresponden a una ejecucion de todos los componentes sobre entradas registradas, segun define el autor.

## Requisitos de hardware

- VRAM / memoria estimada: el grafo `fp32` consume 495 MB en proceso con carga ligera; `fp16` 339 MB; `int8` 129 MB; `q8` 140 MB. Un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: el autor mide con una NVIDIA RTX 4070 Ti (12 GB) usando el provider CUDA; no se publican mediciones en A100, H100 u otras GPUs.
- Consumo en GPU de consumo: cabe ampliamente en cualquier GPU con 2-4 GB de VRAM o mas; con `int8` y `q8` puede ejecutarse en CPU sin GPU.
- CPU: probado en un Intel i7-8700K, con 3,8 runs/s en `int8` y 2,3 runs/s en `q8`.
- Opciones de despliegue: ONNX Runtime (CUDA, CPU, TensorRT, WebNN, WebGPU, WASM), `onnxruntime-web` 1.30+ para navegador, integraciones via `transformers.js`, C++, C#. No hay soporte documentado para vLLM, llama.cpp ni Ollama (son herramientas de LLM).
- Latencia y throughput: 68,8 runs/s en GPU con `fp32`, 62,5 runs/s con `fp16`, 3,8 runs/s en CPU con `int8` y 2,3 runs/s con `q8`.

## Comparativa con modelos similares

| Modelo | Tipo | Formatos | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/rf-detr-seg-small-ONNX` | Segmentacion de instancias (RF-DETR small) | ONNX | fp32, fp16, int16, int8, q8 | Apache 2.0 | Hugging Face, 218 descargas |
| `Roboflow/rf-detr-seg-small` | Segmentacion de instancias (RF-DETR small) | no disponible | no disponible | Apache 2.0 | Hugging Face (modelo base) |

No se dispone en la informacion proporcionada de otros modelos comparables con datos de parametros, contexto o rendimiento. La unica comparacion posible es con el modelo base del que deriva esta conversion.

## Limitaciones y advertencias

- El modelo es una conversion de inferencia: no se ha reentrenado ni ajustado, por lo que hereda sesgos y limitaciones del modelo base `Roboflow/rf-detr-seg-small`.
- El autor no documenta la composicion del dataset de entrenamiento ni sesgos conocidos; la evaluacion de fidelidad se limita a similitud coseno de salidas, no a precision de segmentacion.
- En navegador, el import `onnxruntime-web` clasico mantiene un provider WebGPU antiguo en el que algunos grafos `fp16` producen salidas incorrectas: es necesario importar `onnxruntime-web/webgpu` (1.30 o superior).
- Las precisiones `int16`, `int8` y `q8` solo estan validadas en las plataformas indicadas por el autor; no hay mediciones de velocidad para `int16` ni de memoria para `int16` y `q8`.
- El repositorio ocupa 0,8 GB porque incluye todas las precisiones: en produccion conviene descargar solo la variante necesaria.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base y de la dependencia de RF-DETR/DETR subyacentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-small-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-small
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
