# Younicorn/yolo-world-s-ONNX

## Resumen

Younicorn/yolo-world-s-ONNX es una colección de grafos ONNX exportados y cuantizados a partir de los pesos oficiales de YOLOv8s-WorldV2 (YOLO-World, modelo de detección de objetos de vocabulario abierto de Ultralytics), publicada por el usuario Younicorn en Hugging Face el 12 de diciembre de 2026. El repositorio reúne tres precisiones (`fp32`, `fp16` e `int16` con activaciones de 16 bits y pesos de 8 bits) en un único espacio de nombres `onnx/{component}_{precision}.onnx`, con los pesos externos en ficheros `*.onnx_data` adyacentes, de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

El valor práctico del paquete es que evita al desarrollador la exportación y cuantización manual: ofrece un grafo de referencia en float32 (fidelidad coseno 1,000 respecto a sí mismo; F1 de 64,75 % en COCO-val) y variantes más ligeras para despliegue en GPU, CPU, NPU, WebGPU y WASM. La variante `fp16` ocupa 26 MB y mantiene una fidelidad coseno de 1,000 con 36,8 imágenes/s en una RTX 4070 Ti; la `int16` (A16W8) baja a 13 MB con fidelidad 1,000 y una concordancia del 96,18 % en COCO-val-agreement. Es relevante ahora porque incluye un flujo de ejecución en navegador con `onnxruntime-web` 1.30 o superior, donde el proveedor WebGPU antiguo producía salidas erróneas en algunos grafos `fp16`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s-WorldV2 (detector YOLO de una etapa con vocabulario abierto), exportado a grafo ONNX |
| Parametros totales | No disponible (el repositorio de 0,1 GB empaqueta los grafos y pesos de las tres precisiones, no un recuento de parámetros) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de visión por computador; resolución de entrada definida por el grafo YOLO, no por una ventana de contexto de texto) |
| Tipos de cuantizacion | `fp32` (pesos y cómputo float32), `fp16` (pesos y cómputo float16), `int16` (activaciones int16 con pesos int8, A16W8) |
| Idiomas soportados | No disponible (la detección es sobre imágenes; no se documentan idiomas para las etiquetas de vocabulario abierto) |
| Licencia | AGPL-3.0 (heredada de los pesos originales YOLOv8s-WorldV2) |
| Formato de pesos | ONNX con pesos externos en ficheros `*.onnx_data`, un grafo por componente y precisión bajo `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El modelo base es YOLOv8s-WorldV2, el detector de objetos de vocabulario abierto de Ultralytics: una arquitectura YOLOv8 de escala «s» extendida con texto/etiquetas de vocabulario para detectar categorías no fijas de antemano. Este repositorio no contiene un entrenamiento propio: son exportaciones a ONNX del fichero `yolov8s-worldv2.pt` publicado en `https://github.com/ultralytics/assets/releases/latest/download/yolov8s-worldv2.pt`, y cada grafo se ha cuantizado a partir del grafo float32 de referencia. El autor indica que las variantes que perdían calidad o no aportaban ganancia se eliminaron y no se listan.

La innovación técnica del paquete está en la cuantización y la evaluación de fidelidad: se mide la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico), y se reportan dos métricas de calidad en COCO-val (F1 y concordancia con el float32). Se documenta además un detalle de compatibilidad relevante: el import `onnxruntime-web/webgpu` (versión 1.30 o posterior) crea la sesión con `executionProviders: ["webgpu"]`, mientras que el import plano `onnxruntime-web` conserva el proveedor WebGPU antiguo, donde algunos grafos `fp16` devuelven salidas incorrectas; WASM funciona desde cualquiera de los dos imports. No se documentan datos de entrenamiento (tokens, composición del dataset, RLHF/DPO), porque el paquete solo distribuye inferencia.

## Capacidades

- Detección de objetos de vocabulario abierto sobre imágenes: la base YOLOv8s-WorldV2 permite detectar categorías definidas por el usuario como texto, no solo clases fijas de un dataset.
- Inferencia CPU y GPU: `fp32` y `fp16` se ejecutan en GPU, CPU, WebGPU y WASM; `int16` (A16W8) está orientada a NPU, CPU, WebNN y WASM.
- Ejecución en navegador: soporte documentado para `onnxruntime-web` 1.30 o superior con proveedor WebGPU y para WASM.
- Portabilidad de runtime: los grafos ONNX se cargan desde Python, C++, C# y transformers.js sin conversión adicional.
- No documentado: tool calling, function calling, agentes, razonamiento multi-paso, capacidades multilingües, visión generativa, audio, modo de pensamiento o cualquier capacidad de generación de texto.

## Casos de uso

- Vigilancia de flota o cámara IP en el borde: cargar el grafo `int16` en un dispositivo con NPU o CPU de bajo consumo para detectar vehículos, personas o equipos con el vocabulario que defina el usuario, aprovechando que 13 MB de grafo caben en memoria de sistemas embebidos.
- Análisis de imágenes en el navegador sin backend: usar `onnxruntime-web` 1.30+ con WebGPU y el grafo `fp16` (26 MB) para etiquetar fotos que el usuario sube a una web, de modo que la imagen no sale del dispositivo.
- Procesado por lotes en servidor: `fp32` en GPU con ONNX Runtime y CUDA rinde 45,5 imágenes/s en una RTX 4070 Ti, adecuado para tareas offline de catalogación o control de calidad en línea de producción.
- Integración en aplicaciones C#/.NET de escritorio: el repositorio entrega grafos ONNX listos para ONNX Runtime, sin necesidad de dependencias de PyTorch, lo que reduce el tamaño del instalador y simplifica el despliegue en Windows.
- Detección con categorías personalizadas en comercio electrónico: definir etiquetas como «zapato», «bolso» o tipos de prenda para moderación y clasificación de listados, apoyándose en la naturaleza de vocabulario abierto de YOLO-World.
- Prototipado e investigación en WASM: comparar la degradación de calidad entre precisiones (F1 de 64,75 % en `fp32`, 63,07 % en `fp16`, 64,57 % en `int16`; concordancia de 99,53 % y 96,18 % respectivamente) con un mismo pipeline y sin GPU.
- Automatización con robots o drones: el grafo `fp32` o `fp16` se puede embarcar en un runtime C++ sobre CPU/GPU de plataforma, con 307-403 MB de memoria de proceso en carga ligera según el autor.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (evaluación en una NVIDIA RTX 4070 Ti de 12 GB con CUDA y un Intel i7-8700K con ONNX Runtime 1.29; el autor advierte que la memoria puede aumentar con lotes mayores o con el pool de memoria por defecto, y que las celdas vacías no se midieron en las condiciones de esa precisión).

| Precision | Tamano | Ejecucion | Calidad | Fidelidad (coseno a float32) | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| `fp32` | 52 MB | GPU, CPU, WebGPU, WASM | detection coco-val: F1 64,75 % | referencia | 45,5 imagenes/s (GPU) | 403 MB |
| `fp16` | 26 MB | GPU, CPU, WebGPU, WASM | detection coco-val: F1 63,07 %; coco-val-agreement: 99,53 % | 1,000 | 36,8 imagenes/s (GPU) | 307 MB |
| `int16` (A16W8) | 13 MB | NPU, CPU, WebNN, WASM | detection coco-val: F1 64,57 %; coco-val-agreement: 96,18 % | 1,000 | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible, lo cual es coherente con un modelo de detección de objetos y no de lenguaje.

## Requisitos de hardware

- VRAM estimada: el autor reporta 403 MB de memoria de proceso en `fp32` y 307 MB en `fp16` bajo carga ligera en ONNX Runtime 1.29; no se publica la memoria de `int16`.
- GPU recomendadas: la medición de referencia se hizo en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se enumeran otras GPU, aunque los grafos son compatibles con cualquier GPU soportada por ONNX Runtime.
- Cabe en GPU de consumo: sí. Con 26-52 MB por grafo y 307-403 MB de memoria de proceso, es viable en tarjetas de consumo como la propia RTX 4070 Ti, y en la práctica en cualquier GPU con ONNX Runtime; no se han publicado medidas en GPU integradas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, con CUDA o CPU), `onnxruntime-web` 1.30 o superior (WebGPU y WASM), WebNN para la variante `int16` y NPU para `int16`. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: 45,5 imágenes/s en `fp32` y 36,8 imágenes/s en `fp16` en la RTX 4070 Ti; no se midieron velocidad ni memoria de `int16`, ni latencias por imagen en CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Precisiones distribuidas | Tamano | Calidad coco-val | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Younicorn/yolo-world-s-ONNX | Exportación ONNX cuantizada de YOLOv8s-WorldV2 | `fp32` (52 MB), `fp16` (26 MB), `int16` A16W8 (13 MB) | 0,1 GB de repo | F1 64,75 % (`fp32`), 63,07 % (`fp16`), 64,57 % (`int16`) | AGPL-3.0 | Hugging Face, 199 descargas |
| YOLOv8s-WorldV2 original (`yolov8s-worldv2.pt`) | Pesos PyTorch de Ultralytics | Solo float32 en `.pt` | No disponible | No disponible en la informacion | AGPL-3.0 | Release de Ultralytics en GitHub |
| Otros detectores YOLO de escala «s» en ONNX | Exportaciones comunitarias ONNX | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos verificados de otros modelos comparables en la información proporcionada, por lo que la comparación cuantitativa con alternativas de distinto linaje (por ejemplo, DETR o Grounding DINO) queda como no disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0: es una licencia copyleft fuerte; usarla en un servicio en red obliga a atender los requisitos de liberación de código derivado. No es apta para productos propietarios cerrados sin revisión legal.
- Risco de detección errónea: el rendimiento declarado es un F1 de 64,75 % en COCO-val para `fp32`, no un modelo de precisión perfecta; en producción hay que validar sobre datos propios y ajustar umbrales.
- Degradación de calidad por precisión: `fp16` baja a F1 63,07 % (concordancia 99,53 % con float32) e `int16` a 64,57 % en F1 pero con concordancia 96,18 %, lo que implica diferencias apreciables en las salidas frente a `fp32`.
- Compatibilidad de runtime: en navegador se requiere `onnxruntime-web` 1.30 o superior y el import `onnxruntime-web/webgpu`; con el import antiguo algunos grafos `fp16` dan salidas incorrectas.
- Memoria dependiente del runtime: el autor advierte que el pool de memoria por defecto de ONNX Runtime y lotes mayores consumen más de los 307-403 MB reportados, así que el presupuesto de memoria debe recortarse.
- Cobertura de precisiones incompleta: no hay mediciones de velocidad ni memoria para `int16`, ni medidas en CPU de velocidad, lo que dificulta planificar despliegues en borde.
- Sesgos y cobertura lingüística: no se documentan sesgos ni idiomas; la detección con vocabulario abierto depende de cómo se formulen las etiquetas, y el comportamiento en idiomas distintos del inglés no está verificado.
- Procedencia y soporte: es un repositorio de terceros con 0 likes y 199 descargas, sin garantía de mantenimiento ni de correspondencia exacta con futuras versiones de los pesos de Ultralytics.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo-world-s-ONNX
- Pesos base YOLOv8s-WorldV2 (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolov8s-worldv2.pt
- Documentación de ONNX Runtime Web (proveedor WebGPU): no disponible en la información proporcionada
- Paper o blog del modelo: no disponible en la información proporcionada
- Demos: no disponible en la información proporcionada
