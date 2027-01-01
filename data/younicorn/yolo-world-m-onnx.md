# Younicorn/yolo-world-m-ONNX

## Resumen

YOLO-World M ONNX es un paquete de grafos ONNX exportados a partir de los pesos `yolov8m-worldv2.pt` de Ultralytics, publicados por el usuario Younicorn. YOLO-World es un detector de objetos de vocabulario abierto (open-vocabulary): permite detectar categorías descritas con texto en lugar de limitarse a un conjunto fijo de clases preentrenadas. El repositorio agrupa en un único lugar todas las precisiones disponibles para ejecutar el modelo directamente con cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js o el navegador).

El modelo sigue una arquitectura derivada de YOLOv8 en su variante de tamaño M (medium) con la cabeza y el módulo de alineación visión-lenguaje de la segunda generación de YOLO-World. La relevancia práctica del repositorio reside en la disponibilidad de grafos cuantizados alternativos en fp32, fp16 e int16 (A16W8), con los que es posible desplegar detección de objetos en GPU, CPU, NPU, WebGPU y WASM con distintos compromisos de tamaño y velocidad.

El repositorio ocupa aproximadamente 0,3 GB e incluye los grafos y sus pesos externos (`*.onnx_data`). Cuenta con 95 descargas y no tiene likes registrados en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-World v2 (familia YOLOv8, detección de objetos de vocabulario abierto) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16 con pesos int8, A16W8) |
| Idiomas soportados | No disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un detector YOLO-World v2 en tamaño M. Se trata de un detector de objetos de una etapa con arquitectura derivada de YOLOv8, orientado a detección de vocabulario abierto: en lugar de depender de un conjunto cerrado de clases, el detector incorpora un módulo de alineación entre representaciones visuales y texto que permite detectar categorías definidas mediante texto en tiempo de inferencia. La información proporcionada no detalla la composición exacta del dataset de entrenamiento, el número de tokens, ni si se emplearon técnicas de ajuste como RLHF o DPO, datos que no están disponibles para esta ficha.

Las innovaciones destacables del paquete de ONNX están en la exportación: se publican tres precisiones validadas (`fp32`, `fp16` e `int16`), y las variantes que perdían calidad o no aportaban ventaja fueron eliminadas. La precisión int16 usa activaciones int16 con pesos int8 (A16W8) y está pensada para NPU, CPU, WebNN y WASM. El grafo fp32 actúa como referencia de fidelidad y los demás se construyen a partir de él. Los pesos externos acompañan a los archivos `.onnx`.

## Capacidades

- Detección de objetos de vocabulario abierto: detecta categorías descritas mediante texto en lugar de clases fijas.
- Inferencia directa desde cualquier programa JavaScript/TypeScript compatible con ONNX Runtime, incluidos entornos de navegador (WebGPU y WASM).
- Ejecución multiplataforma: GPU (CUDA), CPU, NPU, WebNN y WASM según la precisión.
- Tres precisiones validadas: fp32, fp16 e int16 (A16W8).
- Soporte de navegador con `onnxruntime-web` 1.30 o superior para WebGPU y WASM.
- No se describe soporte de tool calling, agentes, visión generativa, código, matemáticas ni audio.
- Idiomas: no disponible.

## Casos de uso

- Detección de objetos en navegador: usar el grafo `fp16` o `int16` con `onnxruntime-web` 1.30+ y el proveedor WebGPU (`executionProviders: ["webgpu"]`) o WASM para ejecutar detección en cliente sin backend.
- Aplicaciones de escritorio en C#, C++ o Python: cargar los grafos ONNX directamente con ONNX Runtime en aplicaciones de escritorio para análisis de imágenes y vídeo.
- Despliegue con vocabulario abierto: detectar objetos descritos por texto en lugar de clases fijas, útil para escenarios de inspección visual con categorías definidas dinámicamente.
- Procesamiento en CPU sin GPU: usar la variante `int16` (A16W8) para detección en equipos con CPU o NPU, reduciendo el tamaño del grafo a 29 MB.
- Integración en pipelines cloud de codificación en Python: cargar `fp32` o `fp16` con ONNX Runtime y CUDA para detección a gran escala sobre lotes de imágenes.
- Prototipado rápido de sistemas de visión: el paquete incluye todas las precisiones en un repositorio, lo que facilita la elección de compromiso entre tamaño, velocidad y fidelidad.

## Benchmarks y rendimiento

Las mediciones publicadas por el autor se realizaron en una NVIDIA RTX 4070 Ti (12 GB) e Intel i7-8700K con ONNX Runtime 1.29: GPU con CUDA y CPU para las precisiones pensadas para ella.

| Precision | Tamano | Plataformas | Calidad | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp32 | 114 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 67,47 % | referencia | 40,4 imagenes/s (GPU) | 489 MB |
| fp16 | 57 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 67,48 % · agreement 99,57 % | 1,000 | 37,1 imagenes/s (GPU) | 351 MB |
| int16 | 29 MB | NPU, CPU, WebNN, WASM | detection coco-val: f1 68,10 % · agreement 97,21 % | 1,000 | no disponible | no disponible |

La calidad de `fp16` y `int16` se mide con f1 en coco-val y el acuerdo con el grafo fp32 sobre entradas reales; la fidelidad es la similitud coseno de las salidas frente a fp32. La velocidad y la memoria no se midieron en las condiciones propias de `int16` y aparecen vacías en la tabla original.

## Requisitos de hardware

- VRAM estimada para inferencia: 489 MB de memoria de proceso para fp32 y 351 MB para fp16 con carga ligera; la memoria aumenta con lotes mayores o con el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: NVIDIA RTX 4070 Ti (12 GB), utilizada por el autor en las pruebas. No se indica una GPU mínima recomendada.
- Cabida en GPU de consumo: el tamaño del grafo (114 MB en fp32, 57 MB en fp16, 29 MB en int16) y la memoria de proceso (inferior a 500 MB) son compatibles con tarjetas de gama media y entrada con ONNX Runtime de por medio, siempre teniendo en cuenta el consumo del resto del pipeline (imágenes, lotes, overhead del runtime).
- Opciones de despliegue: cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js); en navegador, `onnxruntime-web` 1.30 o superior para WebGPU y WASM.
- Latencia y throughput: 40,4 imagenes/s en GPU con fp32 y 37,1 imagenes/s en GPU con fp16, según la medición del autor. Para `int16` no hay datos disponibles.
- Plataformas por precisión: fp32 y fp16 en GPU, CPU, WebGPU y WASM; int16 en NPU, CPU, WebNN y WASM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (f1 coco-val) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO-World M ONNX (fp32) | no disponible | no disponible | 67,47 % | AGPL-3.0 | ONNX (este repo) |
| YOLO-World M ONNX (fp16) | no disponible | no disponible | 67,48 % | AGPL-3.0 | ONNX (este repo) |
| YOLO-World M ONNX (int16) | no disponible | no disponible | 68,10 % | AGPL-3.0 | ONNX (este repo) |
| Otras variantes comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos de detección comparables en la información proporcionada; la tabla compara únicamente las precisiones publicadas en este repositorio.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft en red; el uso en servicios comerciales cerrados puede requerir revisión legal o una licencia alternativa de Ultralytics.
- Riesgo de alucinación y falsos positivos en detección de vocabulario abierto: las etiquetas textuales pueden desencadenar detecciones no existentes, atenuado por la f1 de ~67–68 % en coco-val.
- No hay datos de rendimiento, memoria ni calidad específicos para `int16`; conviene validarlo sobre el caso de uso antes de producción.
- En navegador, el importador `onnxruntime-web` antiguo aloja el proveedor WebGPU previo: algunos grafos `fp16` producen salidas erróneas si no se usa `onnxruntime-web/webgpu` con versión 1.30 o superior.
- No se detallan sesgos conocidos, composición del dataset ni limitaciones de idioma/idiomas soportados (no disponible).
- La memoria medida corresponde a una carga ligera: lotes grandes o el pool de memoria por defecto de ONNX Runtime requieren más memoria de la indicada.
- No se indica soporte de otras tareas (segmentación, pose, clasificación) ni de tool calling o agentes.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo-world-m-ONNX
- Pesos originales de referencia: https://github.com/ultralytics/assets/releases/latest/download/yolov8m-worldv2.pt
