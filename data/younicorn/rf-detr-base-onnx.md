# Younicorn/rf-detr-base-ONNX

## Resumen

`Younicorn/rf-detr-base-ONNX` es un repositorio de grafos ONNX del modelo de deteccion de objetos Roboflow/rf-detr-base, preparados para ejecutarse en ONNX Runtime desde Python, C++, C#, transformadores.js o el navegador. Incluye cuatro precisiones (fp32, fp16, int16 y q8) con sus pesos externos (`*.onnx_data`) y la misma arquitectura base del modelo original.

El objetivo practico del paquete es facilitar el despliegue en produccion: reducir el peso (de 108 MB en fp32 a 30 MB en q8) y habilitar ejecucion en GPU, CPU, WebGPU, WASM o NPU segun la precision. La fidelidad frente al grafo fp32 se documenta con similitud coseno de 1.000 en fp16, 0.980 en int16 y 0.977 en q8.

Es relevante ahora porque el despliegue web de deteccion de objetos con WebGPU madura con onnxruntime-web 1.30, y este repositorio ofrece exportaciones listas para `executionProviders: ["webgpu"]` con metricas de velocidad y memoria medidas en GPU y CPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (rf-detr base, exportado a ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), q8 (int8 dinamico) |
| Idiomas soportados | no disponible (modelo de vision, sin entrada textual) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Detalle por precision segun el autor:

| Precision | Tamano | Plataformas | Fidelidad (coseno vs fp32) | Velocidad medida | Memoria |
|---|---|---|---|---|---|
| `fp32` | 108 MB | GPU, CPU, WebGPU, WASM | referencia | 79.4 runs/s (GPU) | 653 MB |
| `fp16` | 55 MB | GPU, CPU, WebGPU, WASM | 1.000 | 80.7 runs/s (GPU) | 421 MB |
| `int16` | 36 MB | NPU, CPU, WebNN, WASM | 0.980 | no disponible | no disponible |
| `q8` | 30 MB | CPU, WASM | 0.977 | 2.4 runs/s (CPU) | 188 MB |

## Arquitectura y entrenamiento

El modelo base es Roboflow/rf-detr-base, un detector de objetos basado en transformer (RT-DETR, deteccion end-to-end). Este repositorio no entrena un modelo nuevo: exporta grafos ONNX del modelo original en varias precisiones, separando el decodificador en version unificada o par dividido, con los pesos externos en `*.onnx_data`. El grafo fp32 se publica como referencia y las demas precisiones se derivan de el.

No se documenta en la informacion disponible el numero de tokens, la composicion del dataset del entrenamiento original, ni si se aplicaron tecnicas de RLHF o DPO (no aplicables de forma directa a un detector de objetos). Las precisiones `int16` (activaciones int16 y pesos int8, A16W8) y `q8` (int8 dinamico) se obtuvieron descartando variantes que perdian calidad o no aportaban ganancia.

## Capacidades

- Deteccion de objetos en imagenes mediante el pipeline `object-detection`.
- Ejecucion en ONNX Runtime en Python, C++, C#, transformadores.js y navegador.
- Ejecucion en GPU con CUDA, CPU, WebGPU (onnxruntime-web 1.30 o superior), WASM, WebNN y NPU segun la precision.
- Cuantizacion seleccionable por despliegue: fp32/fp16 para maxima fidelidad en GPU o WebGPU; int16 para NPU/CPU/WebNN; q8 para CPU/WASM con menor huella de memoria.
- Modelo de vision end-to-end basado en transformer, con decodificador unificado o dividido.
- Soporte de inferencia en el navegador con `executionProviders: ["webgpu"]`.

## Casos de uso

- Deteccion de objetos en el navegador: se puede cargar la precision fp16 (55 MB) con onnxruntime-web 1.30 en modo WebGPU y ejecutar un detector sobre imagenes de usuario sin backend, con 80.7 runs/s en la GPU de referencia del autor.
- Servicio de deteccion en CPU: la precision q8 (30 MB, 188 MB de memoria, 2.4 runs/s) cabe en servidores sin GPU y permite inferencia en CPU o WASM para procesamiento por lotes de baja frecuencia.
- Deteccion en dispositivos de borde con NPU: la precision int16 (A16W8, 36 MB) esta orientada a ejecucion en NPU y WebNN, util en hardware dedicado de vision.
- Integracion en aplicaciones de escritorio: en C++ o C# se carga el grafo ONNX directamente con ONNX Runtime y se usa para inspeccion visual, control de calidad o conteo de objetos en tiempo real.
- Validacion de imagenes en formularios web: usando WASM o WebGPU se puede detectar el objeto esperado antes de subir la imagen al servidor, reduciendo trafico y latencia.
- Evaluacion comparativa de precisiones: el repositorio expone los cuatro grafos con fidelidad medida, lo que permite elegir la precision con la relacion calidad/memoria adecuada para cada despliegue.
- Prototipado rapido en transformadores.js: la carga directa de ONNX permite probar deteccion de objetos en notebooks o paginas web sin convertir pesos adicionales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni metricas de deteccion como mAP).

Metricas de despliegue medidas por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Plataformas | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 108 MB | GPU, CPU, WebGPU, WASM | referencia | 79.4 runs/s (GPU) | 653 MB |
| `fp16` | 55 MB | GPU, CPU, WebGPU, WASM | 1.000 | 80.7 runs/s (GPU) | 421 MB |
| `int16` | 36 MB | NPU, CPU, WebNN, WASM | 0.980 | no disponible | no disponible |
| `q8` | 30 MB | CPU, WASM | 0.977 | 2.4 runs/s (CPU) | 188 MB |

Notas del autor: las medidas de velocidad y memoria corresponden a una llamada de cada componente sobre entradas grabadas; un lote mayor o el pool de memoria por defecto de ONNX Runtime aumentan el consumo. Los huecos en velocidad o memoria indican que no se midieron en esas condiciones.

## Requisitos de hardware

- VRAM estimada: no disponible directamente; el autor mide memoria de proceso de 653 MB (fp32) y 421 MB (fp16) en GPU.
- GPU recomendadas: cualquier GPU con moderada potencia de inferencia; el autor uso una RTX 4070 Ti (12 GB). A100, H100 y RTX 4090 son compatibles al cargar ONNX Runtime con CUDA. En navegador, WebGPU con onnxruntime-web 1.30 o superior.
- Cabe en GPU de consumo: si; fp16 ocupa 55 MB de disco y unos 421 MB de memoria de proceso.
- CPU: q8 funciona en CPU y WASM (30 MB, 188 MB de memoria, 2.4 runs/s); int16 esta orientado a NPU, CPU, WebNN y WASM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web (WebGPU o WASM), WebNN y NPU. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos).
- Latencia y throughput: medidos como 79.4 runs/s (fp32, GPU), 80.7 runs/s (fp16, GPU) y 2.4 runs/s (q8, CPU) en el hardware de referencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/rf-detr-base-ONNX` | no disponible | no disponible (vision) | apache-2.0 | ONNX (fp32, fp16, int16, q8) | Hugging Face (97 descargas) |
| `Roboflow/rf-detr-base` | no disponible | no disponible (vision) | apache-2.0 | pesos de PyTorch del modelo original | Hugging Face |
| RT-DETR (referencia) | no disponible | no disponible (vision) | apache-2.0 | PyTorch/ONNX segun distribucion | repositorios oficiales |

No se dispone de comparativas con otros detectores (por ejemplo, YOLO o DETR) dentro de la informacion proporcionada.

## Limitaciones y advertencias

- No se documentan en la informacion disponible sesgos conocidos, tasas de alucinacion ni limitaciones de idioma (el modelo opera sobre imagenes).
- La informacion de arquitectura detallada, parametros y datos de entrenamiento del modelo base no se detalla en este repositorio; hay que consultar la model card de Roboflow/rf-detr-base.
- En navegador, la importacion plana `onnxruntime-web` mantiene un proveedor WebGPU antiguo y algunos grafos `fp16` producen salidas incorrectas; es obligatorio importar `onnxruntime-web/webgpu` (1.30 o superior).
- El grafo q8 reduce la fidelidad a 0.977 y su rendimiento en CPU es de 2.4 runs/s; para aplicaciones de tiempo real es preferible fp16 en GPU.
- Las metricas de memoria corresponden a carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime aumentan el consumo.
- La licencia apache-2.0 proviene de Roboflow/rf-detr-base; para uso comercial conviene revisar tambien las condiciones del modelo original.
- El repositorio tiene 0 likes y 97 descargas, por lo que el soporte comunitario y la madurez de este paquete concreto son limitados.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/rf-detr-base-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-base
- onnxruntime-web (WebGPU): https://www.npmjs.com/package/onnxruntime-web
- ONNX Runtime: https://onnxruntime.ai/
