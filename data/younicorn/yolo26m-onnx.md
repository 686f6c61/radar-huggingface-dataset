# Younicorn/yolo26m-ONNX

## Resumen

yolo26m-ONNX es la exportación a formato ONNX del modelo de detección de objetos yolo26m, publicado por el usuario Younicorn en Hugging Face. Se trata de un repositorio que agrupa los grafos ONNX del checkpoint original `yolo26m.pt` (distribuido por Ultralytics en sus releases de assets) en dos precisiones: `fp16` y `fp32`, con pesos externos en ficheros `*.onnx_data` adyacentes. El objetivo es ofrecer una alternativa portable que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM) pueda cargar directamente sin depender del ecosistema Ultralytics.

El modelo resuelve la tarea de detección de objetos sobre imágenes, con métricas reportadas sobre COCO val. El repositorio tiene un tamaño aproximado de 0,1 GB y, según la model card, las precisiones que perdían calidad o no aportaban ganancias fueron eliminadas, de modo que solo se publican `fp16` y `fp32`. La relevancia actual radica en la ubicuidad de ONNX como formato de intercambio y en la posibilidad de ejecutar el detector tanto en GPU como en CPU, WebGPU o WASM con un único artefacto.

No se dispone de información sobre la arquitectura interna, el número de parámetros ni la longitud de contexto (es un modelo de visión, no de lenguaje), ya que la model card no los detalla.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de detección de objetos; grafo ONNX derivado de `yolo26m.pt`) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantización | `fp16` (float16 pesos y cómputo), `fp32` (float32 pesos y cómputo) |
| Idiomas soportados | no disponible (no aplica; modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); ficheros `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo más allá de identificarlo como la exportación ONNX de `yolo26m.pt`. No se indica el número de capas, el tipo de backbone, la resolución de entrada ni el esquema de entrenamiento (datos, épocas, aumentos, función de pérdida). Tampoco se documenta si hubo destilación, poda o ajuste fino posterior.

La única información técnica relevante es el proceso de exportación: se generan grafos ONNX por componente y precisión, con pesos externos en ficheros `*.onnx_data` adyacentes, y se conserva el grafo `fp32` como referencia a partir del cual se construyen las demás precisiones. Las variantes que perdían calidad o no aportaban ganancia fueron descartadas, por lo que el repositorio publica únicamente `fp16` y `fp32`.

## Capacidades

- Detección de objetos sobre imágenes (tarea principal del modelo).
- Ejecución en múltiples backends de ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en GPU (CUDA), CPU, WebGPU y WASM según la precisión.
- Salida con métricas de detección evaluadas sobre COCO val (F1 y acuerdo con el grafo `fp32`).
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión multimodal, tool calling, agentes ni multilingüismo.

## Casos de uso

- Detección de objetos en aplicaciones de escritorio: el grafo `fp16` (41 MB) puede cargarse con ONNX Runtime en Python o C# para inferencia local en GPU o CPU sin instalar el stack de Ultralytics.
- Procesamiento en navegador: la precisión `fp16` es compatible con WebGPU y WASM, lo que permite ejecutar el detector en el cliente con transformers.js sin servidor.
- Sistemas embebidos y edge con CPU: el grafo `fp32` (82 MB) con ONNX Runtime en CPU (medido sobre Intel i7-8700K) sirve para escenarios donde no hay GPU disponible.
- Pipelines de visión en servidor con CUDA: el grafo `fp16` alcanza 37,3 imágenes/s en una RTX 4070 Ti, adecuado para lotes moderados de análisis de imágenes.
- Integración en aplicaciones C++ o C#: al ser ONNX estándar, el modelo se integra en aplicaciones nativas sin dependencias de Python.
- Validación y benchmarking de exportaciones: el grafo `fp32` publicado como referencia permite comparar la fidelidad de otras exportaciones o cuantizaciones frente al original.
- Prototipado rápido de detección: el tamaño reducido (0,1 GB de repositorio) y la disponibilidad de dos precisiones facilitan pruebas de concepto en entornos con recursos limitados.

## Benchmarks y rendimiento

Datos reportados en la model card, medidos sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precisión | Tamaño | Calidad | Velocidad | Memoria |
|---|---|---|---|---|
| `fp16` | 41 MB | detection coco-val: F1 74,58 %; detection coco-val-agreement: agreement 92,70 % | 37,3 imágenes/s (GPU) | 385 MB |
| `fp32` | 82 MB | detection coco-val: F1 73,14 % | 47,6 imágenes/s (GPU) | 557 MB |

Notas de la model card: la fidelidad se mide como similitud coseno de las salidas frente al grafo `fp32` sobre entradas reales (1 = idéntico); la memoria corresponde a lo que ocupa el proceso con carga ligera; el tamaño es lo que carga un programa (un decodificador fusionado o su par dividido, no ambos). No se reportan mediciones de velocidad o memoria para precisiones no medidas en sus propias condiciones.

## Requisitos de hardware

- VRAM estimada: 385 MB de memoria de proceso para `fp16` y 557 MB para `fp32` en carga ligera según la model card (con lotes mayores o el pool de memoria por defecto de ONNX Runtime, el consumo aumenta).
- GPU recomendadas: RTX 4070 Ti (12 GB) es la GPU usada para las mediciones; cualquier GPU compatible con CUDA y ONNX Runtime debería funcionar.
- Cabe en GPU consumer: sí, con margen amplio (menos de 600 MB de memoria de proceso en carga ligera).
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js; backends CUDA, CPU, WebGPU y WASM.
- Latencia y throughput: 37,3 imágenes/s en GPU para `fp16` y 47,6 imágenes/s en GPU para `fp32` (RTX 4070 Ti, ONNX Runtime 1.29). No se reportan cifras de CPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La model card no incluye comparativas con otras versiones de YOLO ni con detectores alternativos, y no se han encontrado en la información disponible métricas de terceros para contrastar.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft sobre el código derivado y puede restringir el uso comercial cerrado; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- No se documentan sesgos del modelo ni del dataset de entrenamiento (la model card no describe los datos).
- Riesgo de alucinación no aplica en el sentido habitual (es un detector, no un generador), pero sí existe riesgo de falsos positivos y falsos negativos en detección; las métricas F1 reportadas (74,58 % en `fp16`, 73,14 % en `fp32`) deben interpretarse en el contexto de COCO val.
- No se especifican limitaciones de resolución de entrada, rango de tamaños de objeto ni dominios de aplicación.
- La model card advierte que la memoria medida corresponde a carga ligera y que lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- El repositorio tiene muy poca tracción (43 descargas, 0 likes) y fue creado en diciembre de 2026; no hay evidencia de mantenimiento continuado.
- No se indica compatibilidad verificada con versiones concretas de ONNX Runtime distintas de la 1.29 usada en las mediciones.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26m-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26m.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases/latest
