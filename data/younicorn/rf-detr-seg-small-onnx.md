# Younicorn/rf-detr-seg-small-ONNX

## Resumen

`Younicorn/rf-detr-seg-small-ONNX` es un repositorio de grafos ONNX cuantizados del modelo `Roboflow/rf-detr-seg-small`, un detector y segmentador de instancias basado en RF-DETR (Real-time Detection Transformer). Lo publica el usuario Younicorn y su valor principal es que empaqueta en un unico repositorio todas las precisiones de inferencia (`fp32`, `fp16`, `int16`, `int8` y `q8`) para que cualquier programa de ONNX Runtime pueda cargarlas directamente en Python, C++, C#, WebGPU o WASM.

El modelo base es un transformer de deteccion y segmentacion de instancias de tamano "small" orientado a tiempo real, pensado para entornos con restricciones de latencia y memoria. Las versiones cuantizadas reducen el peso de 124 MB (`fp32`) hasta 33 MB (`q8`) con una fidelidad (similitud coseno frente al grafo `fp32`) entre 0,958 y 1,000, lo que permite desplegarlo en CPU, NPU o navegador sin GPU dedicada.

Es relevante ahora porque la segmentacion de instancias en el navegador (WebGPU/WASM con `onnxruntime-web` 1.30 o superior) y en dispositivos de borde es una demanda creciente, y este repositorio ofrece variantes medidas y verificadas en lugar de conversiones sin validar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-time Detection Transformer) con cabeza de segmentacion de instancias; exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision) |
| Tipos de cuantizacion | `fp32`, `fp16`, `int16` (A16W8: activaciones int16, pesos int8), `int8` (W8A8 estatico), `q8` (int8 dinamico) |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), un fichero por componente y precision (`onnx/{component}_{precision}.onnx`) |

## Arquitectura y entrenamiento

El modelo base `Roboflow/rf-detr-seg-small` es un detector transformer de la familia DETR optimizado para tiempo real, con una cabeza adicional de segmentacion de instancias (mascaras por objeto). El repositorio de Younicorn no reentrena el modelo: convierte y cuantiza el modelo base a grafos ONNX por componente, manteniendo los pesos externos junto a cada grafo.

Las precisiones disponibles y sus metricas medidas por el autor (en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K, con ONNX Runtime 1.29) son:

| Precision | Tamano | Ejecucion | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 124 MB | GPU, CPU, WebGPU, WASM | referencia | 68,8 runs/s (GPU) | 495 MB |
| `fp16` | 62 MB | GPU, CPU, WebGPU, WASM | 1,000 | 62,5 runs/s (GPU) | 339 MB |
| `int16` | 39 MB | NPU, CPU, WebNN, WASM | 0,970 | no medida | no medida |
| `int8` | 39 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,958 | 4,2 runs/s (CPU) | 128 MB |
| `q8` | 33 MB | CPU, WASM | 0,960 | 2,3 runs/s | 140 MB |

La fidelidad se define como la similitud coseno de las salidas frente al grafo `fp32` sobre entradas reales. El autor indica que las variantes que perdian calidad o no aportaban nada fueron eliminadas. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o el proceso de ajuste del modelo base.

## Capacidades

- Deteccion de objetos y segmentacion de instancias (mascaras por objeto) en imagenes.
- Inferencia en tiempo real: 68,8 ejecuciones por segundo en GPU con `fp32` y 62,5 con `fp16`.
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, WebGPU y WASM.
- Ejecucion en navegador con `onnxruntime-web` 1.30 o superior (import `onnxruntime-web/webgpu` para el proveedor WebGPU).
- Ejecucion en CPU, NPU, WebNN y TensorRT segun la precision elegida.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Segmentacion de instancias en el navegador: cargando el grafo `fp16` o `int8` con `onnxruntime-web` 1.30 y el proveedor WebGPU, se puede segmentar imagenes subidas por el usuario sin enviar datos al servidor, con 62 MB (`fp16`) o 33 MB (`q8`) de descarga.
- Deteccion y segmentacion en dispositivos de borde sin GPU: la variante `int8` (39 MB, 128 MB de memoria, 4,2 runs/s en CPU) es adecuada para Raspberry Pi o mini-PC que procesan fotogramas a baja frecuencia.
- Analisis de imagenes medicas o industriales en local: el uso de `fp32` o `fp16` con fidelidad 1,000 respecto a la referencia permite mantener la precision del modelo original en entornos sin conexion.
- Control de calidad en lineas de produccion: la velocidad de 62,5-68,8 runs/s en GPU permite inspeccionar piezas a mas de 60 imagenes por segundo con segmentacion por instancia.
- Conteo y medicion de objetos en aplicaciones moviles o web: la version `q8` (33 MB) cabe en el presupuesto de descarga de una aplicacion web y se ejecuta en WASM en cualquier navegador.
- Pipeline de vision en C++ o C#: los grafos ONNX con pesos externos se integran directamente en aplicaciones de escritorio o servicios .NET sin dependencias de Python.
- Prototipado rapido con `fp32`: el grafo de referencia (124 MB) sirve para validar resultados antes de pasar a una precision cuantizada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (mAP, IoU, etc.) en la informacion disponible. El autor solo reporta metricas de fidelidad, velocidad y memoria frente al grafo `fp32`:

| Precision | Fidelidad (similitud coseno) | Velocidad | Memoria |
|---|---|---|---|
| `fp32` | referencia | 68,8 runs/s (GPU) | 495 MB |
| `fp16` | 1,000 | 62,5 runs/s (GPU) | 339 MB |
| `int16` | 0,970 | no medida | no medida |
| `int8` | 0,958 | 4,2 runs/s (CPU) | 128 MB |
| `q8` | 0,960 | 2,3 runs/s (CPU) | 140 MB |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. Una ejecucion ("run") corresponde a una llamada de todos los componentes sobre entradas grabadas. El autor advierte que la memoria indicada es la del proceso con carga ligera y que lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas.

## Requisitos de hardware

- VRAM estimada: no disponible como cifra de VRAM; el autor reporta memoria de proceso de 495 MB (`fp32`), 339 MB (`fp16`), 128 MB (`int8`) y 140 MB (`q8`).
- GPU recomendadas: el autor midio con una NVIDIA RTX 4070 Ti (12 GB) usando CUDA. No se especifican otros modelos.
- Cabe en GPU de consumo: si, el grafo `fp32` ocupa 124 MB de pesos y 495 MB de memoria de proceso, por lo que cualquier GPU con al menos 1 GB de VRAM libre es suficiente.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), `onnxruntime-web` 1.30 o superior para WebGPU y WASM, TensorRT (variante `int8`), WebNN (variantes `int16` e `int8`) y NPU (variantes `int16` e `int8`).
- Latencia y throughput: 68,8 runs/s en GPU (`fp32`), 62,5 runs/s en GPU (`fp16`), 4,2 runs/s en CPU (`int8`) y 2,3 runs/s en CPU (`q8`).
- Nota sobre WebGPU: el import `onnxruntime-web/webgpu` (1.30 o superior) usa el proveedor WebGPU propio de ONNX Runtime; el import `onnxruntime-web` clasico mantiene el proveedor antiguo, con el que algunos grafos `fp16` dan salidas incorrectas. WASM funciona con cualquiera de los dos imports.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos comparables en la informacion proporcionada. La unica referencia directa es el modelo base sin cuantizar:

| Modelo | Formato | Precision | Tamano | Licencia |
|---|---|---|---|---|
| `Younicorn/rf-detr-seg-small-ONNX` | ONNX | `fp32` a `q8` | 33-124 MB por grafo | apache-2.0 |
| `Roboflow/rf-detr-seg-small` | no disponible | no disponible | no disponible | apache-2.0 |

## Limitaciones y advertencias

- El repositorio no incluye evaluacion de calidad de segmentacion (mAP, IoU); la fidelidad reportada mide solo la similitud de salidas frente al grafo `fp32`, no la precision real del modelo.
- La variante `int8` pierde un 4,2 % de fidelidad respecto a `fp32` (0,958) y `q8` un 4,0 % (0,960); en tareas sensibles a la precision de las mascaras conviene validar antes de usarlas en produccion.
- En navegador, algunos grafos `fp16` dan salidas incorrectas si se usa el import `onnxruntime-web` clasico en lugar de `onnxruntime-web/webgpu` 1.30 o superior.
- Las mediciones de velocidad y memoria se hicieron en un unico equipo (RTX 4070 Ti e i7-8700K); no hay datos para otras GPU, NPU o CPUs.
- Las variantes `int16` no tienen velocidad ni memoria medidas.
- El modelo es exclusivamente de vision: no soporta texto, idiomas, tool calling ni agentes.
- Licencia apache-2.0, heredada de `Roboflow/rf-detr-seg-small`; permite uso comercial con las obligaciones habituales de atribucion.
- No se dispone de informacion sobre sesgos, dominios de entrenamiento ni comportamiento fuera de la distribucion de las imagenes de entrenamiento del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-small-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-small
