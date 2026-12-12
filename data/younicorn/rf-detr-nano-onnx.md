# Younicorn/rf-detr-nano-ONNX

## Resumen

rf-detr-nano-ONNX es una conversión a formato ONNX del modelo Roboflow/rf-detr-nano, un detector de objetos desarrollado originalmente por Roboflow dentro de la familia RF-DETR. El autor de esta conversión es el usuario Younicorn, que publica en un único repositorio todos los grafos ONNX del modelo en distintas precisiones numéricas, junto con los pesos externos correspondientes en ficheros `*.onnx_data`. El objetivo es facilitar el despliegue del detector en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, etc.) sin depender del ecosistema original de entrenamiento.

La relevancia de esta ficha radica en que permite ejecutar un detector de objetos de tipo DETR en entornos muy heterogéneos y con requisitos de recursos reducidos: los grafos van desde 55 MB en fp16 hasta 18 MB en la variante `yd-q4sf16`, lo que abre la puerta a inferencia en CPU, NPU, WebGPU o incluso wasm. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial.

No se dispone de información sobre arquitectura interna detallada, número de parámetros, longitud de contexto (no aplica, es un modelo de visión) ni datos de entrenamiento en la información proporcionada; esta ficha se limita a lo que la model card documenta sobre precisiones, tamaños y fidelidad respecto al grafo float32 de referencia.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base RF-DETR de Roboflow; detector de objetos) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | fp16, int16 (A16W8), int8 (W8A8 estático), q8 (int8 dinámico), q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | no disponible (no aplica a la tarea de detección) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (grafos `.onnx` con pesos externos en `*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base es Roboflow/rf-detr-nano, un detector de objetos de la familia RF-DETR de Roboflow. La información proporcionada no detalla la arquitectura interna (backbone, número de capas, mecanismo de atención, etc.) ni los datos de entrenamiento (número de imágenes, composición del dataset, uso de RLHF/DPO u otras técnicas). Tampoco se documenta el proceso de destilación o ajuste que dio lugar a la variante "nano".

La contribución de este repositorio es la conversión a ONNX y la cuantización del modelo base en múltiples precisiones, con pesos externos adjuntos. La model card indica que los grafos float32 son la referencia a partir de la cual se construyen las demás variantes y que no se publican. Las variantes que perdían calidad fueron eliminadas y no se listan. La calidad de cada variante se mide como fidelidad al float32 mediante similitud coseno de las salidas sobre entradas reales (1 = idéntico).

## Capacidades

- Detección de objetos en imágenes (tarea propia del modelo base RF-DETR).
- Ejecución en múltiples backends mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, wasm, NPU y TensorRT (según precisión).
- Despliegue en CPU, GPU, NPU y WebGPU según la variante de precisión elegida.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, visión multimodal, tool calling, agentes ni multilingüismo, ya que es un detector de objetos.
- No se documenta modo "thinking" ni etiquetas think.

## Casos de uso

- Detección de objetos en aplicaciones web en el navegador: usando la variante `q8f16` o `yd-q8mf16` con WebGPU/wasm, se puede ejecutar el detector directamente en el cliente sin backend, gracias a los 31 MB del grafo y a la fidelidad de 0.993 respecto al float32.
- Despliegue en dispositivos de borde con NPU: las variantes `int16` e `int8` (35 MB) están pensadas para NPU, lo que permite integrar el detector en cámaras inteligentes o gateways industriales con aceleración dedicada.
- Inferencia en CPU sin GPU: la variante `q8` (29 MB, int8 dinámico) o `yd-q4sf16` (18 MB) permiten ejecutar el detector en servidores sin acelerador, con fidelidad de 0.970 y 0.933 respectivamente.
- Integración en pipelines en C++ o C#: al ser ONNX estándar con pesos externos, cualquier programa que use ONNX Runtime puede cargar los grafos directamente, lo que facilita su inclusión en aplicaciones de escritorio o sistemas embebidos.
- Prototipado rápido en Python: cargar el grafo `fp16` (55 MB, fidelidad 1.000) en ONNX Runtime con CUDA permite validar la detección en una RTX 4070 Ti u otra GPU consumer antes de elegir una variante más ligera para producción.
- Optimización de latencia en producción con TensorRT: la variante `int8` está indicada para TensorRT, lo que permite compilar el grafo a un motor optimizado para GPUs NVIDIA en entornos de inferencia de alta concurrencia.
- Evaluación comparativa de precisiones: el repositorio permite medir el compromiso entre tamaño, fidelidad y backend para elegir la variante adecuada según los requisitos de cada despliegue.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks de detección (mAP, etc.). Solo se documenta la fidelidad de cada precisión respecto al grafo float32 (similitud coseno de salidas sobre entradas reales) y el tamaño del grafo. No se proporcionan cifras de velocidad ni de VRAM en la información disponible.

| Precisión | Tamaño | Backend | Fidelidad a float32 |
|---|---|---|---|
| fp16 | 55 MB | GPU, WebGPU | 1.000 |
| int16 | 35 MB | NPU | 0.994 |
| int8 | 35 MB | NPU, TensorRT, CPU | 0.941 |
| q8 | 29 MB | CPU | 0.970 |
| q8f16 | 31 MB | GPU, wasm | 0.993 |
| yd-q4mf16 | 19 MB | GPU, CPU, wasm | 0.917 |
| yd-q4sf16 | 18 MB | GPU, CPU, wasm | 0.933 |
| yd-q4xf16 | 21 MB | GPU, CPU, wasm | 0.934 |
| yd-q8mf16 | 31 MB | GPU, CPU, wasm | 0.993 |
| yd-q8xf16 | 33 MB | GPU, CPU, wasm | 0.993 |

No se han publicado resultados de benchmarks de detección (mAP, precisión, recall) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; los tamaños de grafo van de 18 MB a 55 MB, por lo que el consumo de memoria es muy reducido en comparación con modelos de lenguaje.
- GPU recomendadas: la model card menciona mediciones en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA; también se soportan WebGPU (fp16, q8f16, yd-*) y TensorRT (int8).
- Cabe en GPU consumer: sí, cualquier GPU con soporte CUDA o WebGPU puede ejecutar las variantes indicadas; el tamaño del grafo no es un limitante.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, wasm, NPU, TensorRT.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Se puede mencionar como referencia el modelo base Roboflow/rf-detr-nano, del cual esta conversión hereda licencia y tarea, pero no se aportan datos comparativos de rendimiento.

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/rf-detr-nano-ONNX | no disponible | no aplica | Apache 2.0 | ONNX | Hugging Face |
| Roboflow/rf-detr-nano | no disponible | no aplica | Apache 2.0 | no disponible | Hugging Face |
| Otros detectores comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos del modelo base ni de la conversión.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí existe riesgo de falsos positivos/negativos en detección, no cuantificado en la información disponible.
- Las variantes de baja precisión (`yd-q4mf16`, `yd-q4sf16`, `yd-q4xf16`) presentan fidelidad de 0.917 a 0.934 respecto al float32, lo que puede traducirse en pérdida de calidad en detecciones; la model card indica que las variantes que perdían calidad fueron eliminadas, pero no se detalla el umbral.
- La variante `int8` tiene una fidelidad de 0.941, inferior a otras variantes de 8 bits (`q8`, `q8f16`, `yd-q8*`), por lo que conviene evaluarla en el caso de uso concreto.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la comparación de fidelidad sin el modelo original.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones del modelo base Roboflow/rf-detr-nano por si hubiera restricciones adicionales no reflejadas en la model card.
- No se documentan limitaciones de idioma (no aplica) ni de contexto (no aplica).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-nano-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-nano
