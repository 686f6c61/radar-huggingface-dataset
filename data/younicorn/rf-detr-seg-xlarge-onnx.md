# Younicorn/rf-detr-seg-xlarge-ONNX

## Resumen

RF-DETR Seg XLarge ONNX es una exportación a formato ONNX del modelo Roboflow/rf-detr-seg-xlarge, un detector y segmentador de objetos basado en la arquitectura RF-DETR (Real-Time Detection Transformer) desarrollada por Roboflow. Este repositorio, publicado por el usuario Younicorn, no contiene pesos en formato nativo de PyTorch, sino una colección de grafos ONNX en distintas precisiones (fp16, int8, q4f16, q8, entre otras) junto con sus pesos externos en ficheros `*.onnx_data`. El objetivo es permitir la ejecución del modelo en cualquier runtime compatible con ONNX Runtime, incluyendo Python, C++, C#, o transformers.js en el navegador.

La relevancia de esta ficha radica en que el modelo original es un transformer de detección en tiempo real con capacidades de segmentación, y esta exportación facilita su despliegue en entornos de producción heterogéneos (GPU, CPU, NPU, WebGPU) sin depender del ecosistema PyTorch. El repositorio ocupa 0,4 GB y ofrece diez variantes de precisión, cada una con un equilibrio distinto entre fidelidad al modelo float32, tamaño y plataforma de ejecución.

No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplica a un modelo de visión) ni los datos de entrenamiento en la información proporcionada. La licencia es Apache 2.0, heredada del modelo base de Roboflow.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer) con cabeza de segmentación |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q4f16, q8, q8f16, yd-q4mf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | no disponible (modelo de visión, no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base Roboflow/rf-detr-seg-xlarge emplea la arquitectura RF-DETR, un transformer de detección en tiempo real que combina un backbone de extracción de características con un decoder transformer para la predicción de cajas y máscaras de segmentación. La información proporcionada no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO (poco habituales en modelos de visión). Tampoco se especifican innovaciones técnicas concretas del modelo original más allá de su naturaleza DETR.

La contribución de este repositorio es la exportación a ONNX en múltiples precisiones. Según la model card, las variantes que perdieron calidad fueron eliminadas y no se listan. Los grafos float32 son la referencia a partir de la cual se construyen las demás variantes, pero no se publican. Las variantes "yd" (Youni Dynamic) emplean un esquema de cuantización dinámica propia con medias de 4,85, 5,3, 8,4 y 9,0 bits según la variante, siempre con cómputo en float16.

## Capacidades

- Detección de objetos: localización y clasificación de objetos en imágenes mediante cajas delimitadoras.
- Segmentación de instancias: generación de máscaras por objeto, gracias a la cabeza de segmentación del modelo base.
- Ejecución multiplataforma: los grafos ONNX se cargan directamente en ONNX Runtime para Python, C++, C#, o transformers.js.
- Despliegue en GPU, CPU, NPU y WebGPU según la precisión seleccionada.
- Cuantización flexible: diez variantes de precisión con distinta fidelidad al modelo float32 (desde 0,902 en q4f16 hasta 0,989 en q8f16).
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al tratarse de un modelo de visión.

## Casos de uso

- Detección de objetos en producción sobre GPU: usar la variante `fp16` (70 MB, fidelidad 0,986) en un servidor con ONNX Runtime y CUDA para tareas de inspección visual o conteo de objetos en tiempo real.
- Segmentación de instancias en el navegador: la variante `q4f16` (25 MB, fidelidad 0,902) o `q8f16` (41 MB, fidelidad 0,989) permite ejecutar el modelo vía WebGPU en transformers.js sin infraestructura de servidor.
- Despliegue en dispositivos edge con NPU: las variantes `int16` (45 MB) e `int8` (45 MB) están pensadas para NPUs y TensorRT, adecuadas para cámaras inteligentes o sistemas embebidos.
- Procesamiento en CPU sin GPU: la variante `q8` (39 MB, fidelidad 0,964) está orientada a CPU y permite integrar detección y segmentación en pipelines batch sin acelerador hardware.
- Aplicaciones de visión en C++ o C#: al ser grafos ONNX estándar, se integran en aplicaciones de escritorio o industriales mediante ONNX Runtime sin dependencia de Python.
- Prototipado rápido multiplataforma: la disponibilidad de diez precisiones permite seleccionar la variante según el compromiso entre tamaño, fidelidad y plataforma, facilitando la validación en distintos entornos antes de fijar una en producción.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad al modelo float32 (similitud coseno de las salidas sobre entradas reales, donde 1 es idéntico) y tamaños de fichero, pero no incluye resultados de benchmarks estándar de detección o segmentación (mAP, COCO, etc.). Tampoco se proporcionan datos de velocidad ni VRAM, ya que las columnas correspondientes aparecen vacías en la tabla original.

| Precision | Tamano | Plataforma | Fidelidad a float32 |
|---|---|---|---|
| fp16 | 70 MB | GPU, WebGPU | 0,986 |
| int16 | 45 MB | NPU | 0,977 |
| int8 | 45 MB | NPU, TensorRT, CPU | 0,928 |
| q4f16 | 25 MB | GPU, WebGPU | 0,902 |
| q8 | 39 MB | CPU | 0,964 |
| q8f16 | 41 MB | GPU, wasm | 0,989 |
| yd-q4mf16 | 26 MB | GPU, CPU, wasm | 0,926 |
| yd-q4xf16 | 28 MB | GPU, CPU, wasm | 0,947 |
| yd-q8mf16 | 40 MB | GPU, CPU, wasm | 0,986 |
| yd-q8xf16 | 43 MB | GPU, CPU, wasm | 0,976 |

No se han publicado resultados de benchmarks de detección o segmentación (mAP, máscaras) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Los tamaños de fichero van de 25 MB (q4f16) a 70 MB (fp16), por lo que el modelo es muy ligero en memoria de pesos; el consumo real de VRAM dependerá de la resolución de entrada y del runtime.
- GPU recomendadas: la model card menciona mediciones en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, lo que indica que una GPU de gama media-alta es suficiente.
- Compatibilidad con GPU de consumo: sí, por el reducido tamaño de los grafos; cualquier GPU con soporte CUDA o WebGPU debería poder ejecutar las variantes correspondientes.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js; también se mencionan TensorRT (para int8) y NPU (para int16 e int8).
- Latencia y throughput: no disponibles; las columnas de velocidad y VRAM de la tabla original están vacías.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El modelo base Roboflow/rf-detr-seg-xlarge podría compararse con otros detectores-segmentadores DETR, pero no se han facilitado datos de rendimiento ni especificaciones de alternativas, por lo que la comparativa se indica como no disponible.

## Limitaciones y advertencias

- No se publican los grafos float32 de referencia, solo las variantes cuantizadas; esto limita la verificación independiente de la fidelidad declarada.
- Las métricas de fidelidad son similitud coseno frente a float32, no métricas de calidad de la tarea (mAP, IoU); una fidelidad alta no garantiza un rendimiento óptimo en detección o segmentación.
- Las columnas de velocidad y VRAM están vacías en la model card, por lo que no hay datos de latencia o throughput verificables.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que implica ausencia de validación comunitaria.
- El modelo es de visión; no aplica para tareas de texto, razonamiento lingüístico ni generación de código.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base; conviene verificar las condiciones de Roboflow/rf-detr-seg-xlarge.
- No se detallan sesgos, riesgos de alucinación (no aplica en el sentido lingüístico) ni limitaciones de idioma, al no ser un modelo de lenguaje.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-xlarge-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-xlarge
