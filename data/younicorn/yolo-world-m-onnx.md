# Younicorn/yolo-world-m-ONNX

## Resumen

Younicorn/yolo-world-m-ONNX es una exportación a formato ONNX del modelo YOLO-World v2 en su variante mediana (yolov8m-worldv2), un detector de objetos de código abierto con capacidad de detección guiada por texto (open-vocabulary). El modelo original procede de Ultralytics y esta ficha lo redistribuye en tres precisiones (fp32, fp16 e int16) dentro de un único repositorio, con pesos externos en ficheros `*.onnx_data`.

La relevancia de esta exportación radica en que permite ejecutar detección de objetos open-vocabulary en cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js, onnxruntime-web en navegador con WebGPU o WASM) sin depender del framework PyTorch. El repositorio ocupa 0,3 GB e incluye las tres precisiones, con métricas de fidelidad y rendimiento medidas por el autor sobre una RTX 4070 Ti de 12 GB y un Intel i7-8700K.

La precisión int16 (activaciones int16, pesos int8) reduce el tamaño a 29 MB y mantiene un F1 de 68,10 % en coco-val, mientras que fp16 ocupa 57 MB con un 99,57 % de acuerdo con el grafo fp32 de referencia. La licencia es AGPL-3.0, heredada del modelo original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m-worldv2 (detector de objetos open-vocabulary basado en YOLOv8) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | no disponible (modelo de vision; las clases se definen por texto en el prompt) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un detector de objetos YOLOv8 en su variante mediana (sufijo `m`), adaptado al paradigma YOLO-World v2 de Ultralytics, que permite detección open-vocabulary mediante prompts de texto en lugar de un conjunto fijo de clases. La arquitectura subyacente es una red convolucional YOLOv8 con cabecera de detección; el repositorio no documenta el número de parámetros ni los detalles del entrenamiento original.

La aportación de esta ficha es la exportación a ONNX en tres precisiones: fp32 (referencia), fp16 y int16 con cuantización A16W8. El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas. No se documentan datos de entrenamiento, número de tokens ni procesos de RLHF/DPO, ya que no aplican a un detector de objetos.

## Capacidades

- Detección de objetos en imágenes con clases definidas dinámicamente mediante texto (open-vocabulary).
- Ejecución en GPU (CUDA), CPU, WebGPU y WASM mediante ONNX Runtime.
- Ejecución en navegador con onnxruntime-web 1.30 o superior (import `onnxruntime-web/webgpu` para el proveedor WebGPU).
- Tres niveles de precisión para equilibrar tamaño, velocidad y fidelidad: fp32 (114 MB), fp16 (57 MB) e int16 (29 MB).
- Integración directa en programas Python, C++, C# y transformers.js.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües en el sentido de modelos de lenguaje.

## Casos de uso

- Detección de objetos en navegador sin servidor: usando onnxruntime-web con WebGPU o WASM, el grafo fp16 (57 MB) o int16 (29 MB) permite detectar objetos en el cliente con clases definidas por el usuario, sin enviar imágenes a un backend.
- Vigilancia y análisis de vídeo en edge: el grafo int16 de 29 MB cabe en dispositivos con NPU o CPU modesta y permite procesar flujos de cámara con detección open-vocabulary en tiempo real.
- Etiquetado automático de datasets: el modelo puede pre-anotar imágenes con clases arbitrarias definidas por texto, acelerando la construcción de datasets de detección.
- Control de calidad industrial: detección de defectos o componentes definidos por prompt de texto en líneas de producción, ejecutando el grafo fp16 en GPU o el int16 en CPU.
- Análisis de inventario y retail: detección de productos concretos definidos por texto en imágenes de estanterías, integrándose en pipelines C# o Python existentes vía ONNX Runtime.
- Aplicaciones de accesibilidad: descripción de escenas mediante detección de objetos con clases configurables por el usuario, ejecutándose localmente en el dispositivo.
- Prototipado rápido multiplataforma: al estar en ONNX, el mismo grafo sirve para validar en Python y desplegar después en C++ o navegador sin reentrenar.

## Benchmarks y rendimiento

Datos medidos por el autor sobre una NVIDIA RTX 4070 Ti (12 GB) con CUDA y un Intel i7-8700K, con ONNX Runtime 1.29. La fidelidad es la similitud coseno de las salidas respecto al grafo fp32 sobre entradas reales (1 = idéntico).

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 114 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 67,47 % | 40,4 imagenes/s (GPU) | 489 MB |
| fp16 | 57 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 67,48 %; agreement 99,57 % | 37,1 imagenes/s (GPU) | 351 MB |
| int16 | 29 MB | NPU, CPU, WebNN, WASM | detection coco-val: f1 68,10 %; agreement 97,21 % | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible, al no tratarse de un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada para inferencia: 489 MB de memoria de proceso en fp32, 351 MB en fp16 (medidos por el autor en carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime consume más).
- GPU recomendadas: el autor midió sobre una RTX 4070 Ti de 12 GB; cualquier GPU con soporte CUDA es adecuada dado el reducido consumo de memoria.
- Cabe en GPU consumer: sí, ampliamente; los 351-489 MB de memoria de proceso permiten ejecutarlo en GPUs consumer de gama baja.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web (WebGPU y WASM, versión 1.30 o superior), WebNN y NPU para int16, transformers.js.
- Latencia y throughput: 40,4 imágenes/s en GPU con fp32 y 37,1 imágenes/s con fp16; no se midió velocidad para int16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/yolo-world-m-ONNX (fp32) | no disponible | no aplica | F1 67,47 % coco-val; 40,4 img/s (GPU) | AGPL-3.0 | ONNX, 3 precisiones |
| yolov8m-worldv2.pt (Ultralytics, original) | no disponible | no aplica | referencia del que deriva esta exportación | AGPL-3.0 | PyTorch |
| YOLOv8m estándar (Ultralytics) | no disponible | no aplica | no disponible | AGPL-3.0 | PyTorch, exportable a ONNX |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación se limita a formato, licencia y disponibilidad.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en servicios en red puede obligar a liberar el código fuente bajo la misma licencia; revisar antes de integrar en producción.
- Modelo de visión únicamente: no procesa lenguaje ni texto generativo; las clases se definen mediante prompts de texto en el pipeline, no como capacidad conversacional.
- Riesgo de falsos positivos y negativos propio de un detector con F1 en torno al 67-68 % en coco-val; no es adecuado para aplicaciones críticas sin validación adicional.
- La precisión int16 (A16W8) reduce el acuerdo con fp32 al 97,21 %; verificar la calidad en el dominio concreto antes de desplegar.
- En navegador, el import plano `onnxruntime-web` mantiene el proveedor WebGPU antiguo, con el que algunos grafos fp16 dan salidas incorrectas; es necesario usar `onnxruntime-web/webgpu` 1.30 o superior.
- Los datos de memoria y velocidad se midieron en carga ligera; batches mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se documentan sesgos ni idiomas soportados; el comportamiento depende de las clases de texto introducidas por el usuario.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo-world-m-ONNX
- Modelo original (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolov8m-worldv2.pt
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
