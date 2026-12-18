# Younicorn/rf-detr-medium-ONNX

## Resumen

`Younicorn/rf-detr-medium-ONNX` es un repositorio de grafos ONNX cuantizados del modelo de deteccion de objetos `Roboflow/rf-detr-medium` (RF-DETR, Real-Time Detection Transformer). Lo publica el usuario Younicorn y su proposito es ofrecer una unica fuente con todas las precisiones (fp32, fp16, int16, int8 y q8) listas para cargar en cualquier runtime de ONNX (Python, C++, C#, transformers.js y navegador via WebGPU/WASM).

El modelo resuelve la deteccion de objetos en tiempo real con arquitectura transformer (DETR), y esta version aporta el empaquetado y la cuantizacion para despliegue en entornos con recursos limitados: reduce el peso de 121 MB (fp32) a 33 MB (q8) y la memoria de proceso de 563 MB a 143 MB (int8), manteniendo una fidelidad coseno frente a fp32 entre 0,914 y 0,973 segun precision.

Es relevante ahora porque facilita ejecutar un detector transformer de calidad en CPU, NPU, WebNN, WASM y WebGPU sin depender de frameworks pesados, con numeros medidos en hardware concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29). El repo ocupa 0,7 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de deteccion de objetos (RF-DETR, base `Roboflow/rf-detr-medium`), exportado a grafos ONNX por componentes |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8), int8 estatico (W8A8), q8 dinamico (int8 en pesos y activaciones) |
| Idiomas soportados | no disponible (tarea de vision; sin idiomas) |
| Licencia | Apache 2.0 (heredada de `Roboflow/rf-detr-medium`) |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), organizados como `onnx/{component}_{precision}.onnx` |
| Libreria | onnx |
| Pipeline | object-detection |
| Tamano del repo | 0,7 GB |
| Descargas / likes | 82 / 0 |

## Arquitectura y entrenamiento

El modelo base es RF-DETR en variante medium de Roboflow, un detector de objetos basado en transformer (familia DETR) que predice cajas y clases de forma directa sin anclas ni NMS. Este repositorio no entrena un modelo nuevo: exporta el modelo base a ONNX dividido por componentes (`{component}_{precision}.onnx`), con pesos externos adyacentes, y genera variantes cuantizadas.

Las precisiones disponibles y sus caracteristicas son: `fp32` (pesos y computo float32, grafo de referencia), `fp16` (float16), `int16` (activaciones int16 y pesos int8, esquema A16W8), `int8` (int8 estatico W8A8) y `q8` (int8 dinamico en pesos y activaciones). Segun la model card, las variantes que perdian calidad o no aportaban nada fueron eliminadas. La fidelidad se mide como similitud coseno de las salidas frente al grafo fp32 sobre entradas reales.

## Capacidades

- Deteccion de objetos en imagenes (cajas delimitadoras y clases) mediante el pipeline `object-detection`.
- Ejecucion multiplataforma a traves de ONNX Runtime: Python, C++, C#, transformers.js y navegador.
- Aceleracion por GPU con CUDA, por NPU, por TensorRT (int8), por WebNN y por WASM.
- Ejecucion en navegador con WebGPU (requiere `onnxruntime-web` 1.30 o superior e importar `onnxruntime-web/webgpu`) y con WASM.
- Seleccion de precision segun compromiso calidad/velocidad/memoria (de fp32 a q8).
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Deteccion de objetos en el navegador: cargando el grafo `fp16` o `q8` con `onnxruntime-web` via WebGPU o WASM, se puede procesar video de la webcam o imagenes subidas sin enviar datos al servidor, util para privacidad y para reducir costes de backend.
- Vigilancia y analitica de video en edge: desplegando `int8` o `q8` sobre CPU o NPU en dispositivos con poca memoria (143-161 MB de proceso), se detectan objetos en flujos de camaras con latencias de unos pocos fotogramas por segundo (3,9 runs/s en int8 CPU, 2,8 runs/s en q8).
- Automatizacion industrial y control de calidad: integrando el grafo `fp16` en pipelines de inspeccion visual para localizar defectos o piezas, con 74,3 runs/s en GPU (RTX 4070 Ti) y fidelidad 0,973 frente a fp32.
- Conteo y seguimiento en comercio minorista: analisis de aforo y trafico de personas con `int8` en servidores modestos o cajas edge, aprovechando el bajo consumo de memoria.
- Procesado por lotes en servidor con GPU: usando `fp32` o `fp16` con CUDA para maximizar fidelidad (fp32 como referencia) en tareas offline de etiquetado o anotacion asistida.
- Integracion en aplicaciones de escritorio: cargando los grafos ONNX desde C++ o C# en herramientas nativas (por ejemplo, inspeccion de imagenes medicas o industriales) sin dependencias de Python.
- Despliegue en TensorRT: empleando la variante `int8` para maximizar throughput en GPU con precision reducida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de deteccion (mAP, COCO, etc.) en la informacion disponible. La model card solo aporta metricas de fidelidad frente a fp32, velocidad y memoria medidas en un entorno concreto (NVIDIA RTX 4070 Ti de 12 GB e Intel i7-8700K, ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Fidelidad (coseno vs fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 121 MB | GPU, CPU, WebGPU, WASM | referencia | 71,8 runs/s (GPU) | 563 MB |
| fp16 | 61 MB | GPU, CPU, WebGPU, WASM | 0,973 | 74,3 runs/s (GPU) | 373 MB |
| int16 | 39 MB | NPU, CPU, WebNN, WASM | 0,970 | no disponible | no disponible |
| int8 | 39 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,914 | 3,9 runs/s (CPU) | 143 MB |
| q8 | 33 MB | CPU, WASM | 0,965 | 2,8 runs/s | 161 MB |

Notas de la model card: una "run" es una llamada a todos los componentes sobre entradas grabadas; la memoria corresponde al proceso con carga ligera; el tamano es lo que carga un programa (un decodificador fusionado o su par dividido, no ambos).

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de VRAM; la model card reporta memoria de proceso de 563 MB (fp32), 373 MB (fp16), 143 MB (int8) y 161 MB (q8) en carga ligera.
- GPU recomendadas: la medicion se hizo en una NVIDIA RTX 4070 Ti de 12 GB con CUDA; no se especifican otras GPU.
- Cabe en GPU de consumo: si, el grafo fp16 ocupa 61 MB y el proceso 373 MB, por lo que cabe holgadamente en cualquier GPU de consumo moderna con CUDA.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, C), `onnxruntime-web` 1.30+ para WebGPU y WASM, `onnxruntime-web/webgpu` para el proveedor WebGPU, TensorRT (variante int8), WebNN y NPU.
- Latencia y throughput: 71,8 runs/s en fp32 GPU, 74,3 runs/s en fp16 GPU, 3,9 runs/s en int8 CPU y 2,8 runs/s en q8 CPU (medidos en RTX 4070 Ti e i7-8700K).
- CPU: ejecutable en CPU con int8, q8, int16 y fp32/fp16; medido en Intel i7-8700K.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. Como referencia cualitativa, el propio modelo base `Roboflow/rf-detr-medium` es la alternativa directa (mismo modelo, sin cuantizar ni exportar a ONNX), y las variantes de precision de este repositorio compiten entre si en el eje calidad/velocidad/memoria segun la tabla anterior.

## Limitaciones y advertencias

- Es un modelo de vision: no procesa texto, no tiene ventana de contexto ni soporte multilingue.
- La fidelidad de las variantes cuantizadas es inferior a fp32 (0,914 en int8, 0,965 en q8, 0,970 en int16, 0,973 en fp16); int8 es la que mas pierde calidad.
- Las mediciones de velocidad y memoria corresponden a un hardware y una version concretos (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y a una carga ligera; con lotes mayores o el pool de memoria por defecto de ONNX Runtime el consumo aumenta.
- En navegador, la importacion simple `onnxruntime-web` usa el proveedor WebGPU antiguo y algunos grafos fp16 dan salidas incorrectas; es necesario `onnxruntime-web/webgpu` 1.30 o superior. WASM funciona con cualquiera de las dos importaciones.
- No se publican resultados de benchmarks de deteccion (mAP) ni evaluaciones de sesgo o robustez del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base `Roboflow/rf-detr-medium` y de los datos de entrenamiento originales.
- El repositorio ocupa 0,7 GB y contiene todas las precisiones; para produccion conviene descargar solo los componentes y la precision necesarios.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/rf-detr-medium-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-medium
- ONNX Runtime: https://onnxruntime.ai/
- Documentacion de ONNX Runtime Web (WebGPU/WASM): https://onnxruntime.ai/docs/tutorials/web/
