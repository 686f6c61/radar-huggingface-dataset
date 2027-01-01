# Younicorn/yolo-world-x-ONNX

## Resumen

YOLO-World-X ONNX es un repositorio de grafos ONNX exportados a partir de `yolov8x-worldv2.pt`, el modelo de detección de objetos de vocabulario abierto (open-vocabulary) de la familia YOLO-World en su variante extra-large (x) de Ultralytics. Desarrollado y publicado por el usuario Younicorn, ofrece el modelo en tres precisiones (fp32, fp16 e int16) dentro de un único repositorio, de modo que cualquier programa compatible con ONNX Runtime pueda cargarlo directamente sin necesidad de disponer del framework original de PyTorch/Ultralytics.

El modelo resuelve el problema de la detección de objetos sin catálogo cerrado: YOLO-World combina un detector YOLOv8 con codificación de texto para localizar categorías descritas en lenguaje natural. La exportación a ONNX y la cuantización a int16 (activaciones int16, pesos int8, A16W8) reducen el peso de 292 MB (fp32) a 74 MB, lo que facilita el despliegue en CPU, NPU y navegador mediante ONNX Runtime, WebGPU o WASM.

El repositorio es relevante ahora porque facilita la inferencia en entornos sin GPU dedicada y en el navegador, con una fidelidad declarada completa (coseno 1.000) respecto al grafo fp32 de referencia. El proyecto se publica bajo licencia AGPL-3.0, heredada del modelo base de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO-World v2 (variante extra-large «x»), exportado a grafo ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplicable (modelo de detección de imágenes) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8: activaciones int16, pesos int8) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (pesos externos `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es `yolov8x-worldv2.pt`, un detector YOLO-World v2 de Ultralytics que extiende la arquitectura YOLOv8 con anclaje a vocabulario abierto basado en texto. En este repositorio no se entrena ningún modelo nuevo: se distribuyen grafos ONNX exportados del checkpoint oficial, con pesos externos en ficheros `*.onnx_data` adyacentes a cada grafo (`onnx/{component}_{precision}.onnx`).

Las precisiones disponibles son fp32 (pesos y cómputo en float32), fp16 (pesos y cómputo en float16) e int16 (activaciones int16 y pesos int8, esquema A16W8). Según la model card, se descartaron las variantes que perdían calidad o no aportaban ganancias. No se detallan en la información disponible el conjunto de datos de entrenamiento, el número de tokens ni si hubo fases de RLHF/DPO, por lo que esos datos deben considerarse no disponibles.

## Capacidades

- Detección de objetos en imágenes mediante pipeline `object-detection`, incluyendo detección de vocabulario abierto característica de YOLO-World.
- Ejecución en GPU (CUDA), CPU, NPU, WebGPU y WASM a través de ONNX Runtime.
- Compatible con Python, C++, C#, transformers.js y onnxruntime-web (requiere versión 1.30 o superior para WebGPU).
- Tres niveles de precisión intercambiables (fp32, fp16, int16) para ajustar calidad, tamaño y consumo de memoria.
- No se documentan capacidades de generación de texto, razonamiento, tool calling, agentes ni procesamiento de audio o vídeo.

## Casos de uso

- Detección de objetos en navegador: cargando el grafo fp16 o int16 con onnxruntime-web 1.30 y el proveedor WebGPU o WASM, se puede ejecutar detección en cliente sin backend, útil para aplicaciones web que procesan imágenes localmente por privacidad.
- Edge computing en NPU: la precisión int16 (74 MB, A16W8) está pensada para NPU, CPU y WebNN, lo que permite desplegar detección en dispositivos embebidos con presupuesto de memoria reducido.
- Vigilancia y análisis de imagen en CPU: con fp16 o int16 y ONNX Runtime sobre CPU (medido en un Intel i7-8700K), se pueden procesar lotes de imágenes en servidores sin GPU dedicada.
- Integración en pipelines C++/C#: el formato ONNX con pesos externos se carga directamente en aplicaciones de escritorio o servicios nativos sin dependencias de PyTorch.
- Sistemas de inspección industrial: la variante int16 con 74 MB permite empotrar el detector en líneas de producción con hardware limitado y latencia controlada.
- Prototipado rápido con vocabulario abierto: al derivar de YOLO-World v2, el modelo permite detectar categorías no fijas durante el desarrollo, y su exportación consolidada en un solo repositorio simplifica la selección de precisión según el hardware objetivo.

## Benchmarks y rendimiento

La model card incluye métricas propias medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Fidelidad (coseno a fp32) | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp32 | 292 MB | GPU, CPU, WebGPU, WASM | coco-val: F1 67,87 % | referencia | 31,8 img/s (GPU) | 791 MB |
| fp16 | 146 MB | GPU, CPU, WebGPU, WASM | coco-val: F1 67,85 %; acuerdo coco-val-agreement: 99,51 % | 1,000 | 33,5 img/s (GPU) | 505 MB |
| int16 | 74 MB | NPU, CPU, WebNN, WASM | coco-val: F1 68,20 %; acuerdo coco-val-agreement: 97,41 % | 1,000 | no medido | no medido |

No se publican en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K (no aplicables a un detector de objetos) ni comparativas con otros detectores.

## Requisitos de hardware

- VRAM/memoria estimada: 791 MB de proceso para fp32, 505 MB para fp16 y calculada (no medida) para int16 en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: según la medición, NVIDIA RTX 4070 Ti (12 GB) con CUDA ejecuta fp32 y fp16 a 31,8 y 33,5 imágenes/s respectivamente. No se especifican requisitos para A100, H100, RTX 4090 ni otras GPU.
- Consumer GPU: el modelo cabe ampliamente en GPU de consumo con más de 1 GB de memoria disponible (fp32) y en torno a 0,5 GB (fp16).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ (WebGPU y WASM), transformers.js, WebNN y ejecución en NPU.
- Latencia y throughput: 31,8 imágenes/s (fp32) y 33,5 imágenes/s (fp16) en RTX 4070 Ti con ONNX Runtime 1.29; no hay mediciones publicadas de latencia para CPU, NPU ni int16.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO-World-X ONNX (este) | no disponible | no aplicable | coco-val F1 67,87 % (fp32) | AGPL-3.0 | Hugging Face, ONNX |
| YOLOv8x-worldv2.pt (Ultralytics) | no disponible | no aplicable | referencia del que deriva | AGPL-3.0 | GitHub releases de Ultralytics |
| Otros detectores YOLOv8 ONNX | no disponible | no aplicable | no disponible en la información | AGPL-3.0 (Ultralytics) | Disponibles en otros repositorios |

Comparativa limitada a la información disponible: el modelo base `yolov8x-worldv2.pt` es la única referencia directa documentada, ya que el repositorio contiene su exportación.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial de la exportación está sujeto a las obligaciones de la AGPL-3.0 del modelo base de Ultralytics; conviene revisar las condiciones antes de integrarlo en productos propietarios.
- Solo se documentan mediciones en GPU (RTX 4070 Ti) y CPU (i7-8700K); no hay datos de latencia o memoria para NPU, WebGPU ni WASM.
- La precisión int16 (A16W8) no tiene mediciones propias de velocidad ni memoria en la información disponible.
- En WebGPU con `onnxruntime-web` 1.30+, es necesario importar `onnxruntime-web/webgpu`; el import clásico usa un proveedor WebGPU antiguo que puede dar salidas incorrectas con algunos grafos fp16.
- Los grafos int16 no están indicados para GPU con CUDA, WebGPU ni WebGL; solo NPU, CPU, WebNN y WASM.
- El modelo es un detector de vocabulario abierto, pero no se documentan sesgos ni tasas de alucinación; sus errores se manifestarían como detecciones falsas o categorías mal etiquetadas según el vocabulario consultado.
- No se publican detalles de entrenamiento, composición de datos ni idiomas soportados (campo de idiomas no disponible).

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo-world-x-ONNX
- Modelo base (release oficial de Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolov8x-worldv2.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets
- ONNX Runtime (documentación del runtime): https://onnxruntime.ai
- onnxruntime-web (WebGPU/WASM): https://www.npmjs.com/package/onnxruntime-web
