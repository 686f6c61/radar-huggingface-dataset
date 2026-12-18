# Younicorn/yolo26s-sem-ONNX

## Resumen

`yolo26s-sem-ONNX` es un repositorio de grafos ONNX exportados a partir del modelo Ultralytics `yolo26s-sem.pt`, un modelo de segmentacion de imagenes de la familia YOLO (variante "s" y tarea semantica). Lo publica el usuario Younicorn en Hugging Face con el objetivo de ofrecer una unica fuente con todas las precisiones disponibles para ejecutar el modelo en cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js, navegador via WebGPU o WASM).

El modelo resuelve la tarea de segmentacion de imagenes (`image-segmentation`) y su principal aportacion practica es la portabilidad: al estar en formato ONNX con pesos externos, puede desplegarse tanto en GPU CUDA como en CPU, WebGPU y WASM sin depender del ecosistema PyTorch. El repositorio incluye las precisiones `fp32` y `fp16`, con tamanos de 25 MB y 13 MB respectivamente, y metricas medidas sobre una RTX 4070 Ti de 12 GB y un Intel i7-8700K.

La relevancia actual es acotada: se trata de una exportacion de conveniencia, no de un modelo nuevo ni de una arquitectura innovadora. Resulta util para desarrolladores que necesiten ejecutar segmentacion YOLO en entornos ligeros o en el navegador, pero no aporta datos de entrenamiento propios ni benchmarks comparativos nuevos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (familia Ultralytics, variante `s`, tarea semantica); no se detalla la arquitectura interna |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | `fp32` y `fp16` (no se listan otras precisiones) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); un archivo por componente y precision en `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

No se proporciona informacion sobre la arquitectura interna del modelo en la informacion disponible. El repositorio indica unicamente que los grafos ONNX se exportan desde `yolo26s-sem.pt`, la variante `s` (small) de la familia YOLO26 de Ultralytics para tarea semantica (`sem`). El sufijo `s` corresponde al tamano small dentro de la escala habitual de Ultralytics (n/s/m/l/x), pero no se detallan el numero de parametros, la profundidad de la red ni la resolucion de entrada.

Tampoco se documentan datos de entrenamiento: no hay informacion sobre el numero de tokens o imagenes, la composicion del dataset, ni si hubo tecnicas de ajuste como RLHF o DPO (habituales en modelos de lenguaje, no aplicables aqui). La ficha del repositorio se limita a describir la exportacion a ONNX, las precisiones disponibles y las condiciones de medicion de rendimiento (RTX 4070 Ti de 12 GB, Intel i7-8700K, ONNX Runtime 1.29). Como innovacion tecnica destacable solo puede citarse la publicacion conjunta de todas las precisiones en un mismo repositorio y la eliminacion de variantes que perdian calidad o no aportaban ganancia.

## Capacidades

- Segmentacion de imagenes (pipeline `image-segmentation`), en su variante semantica.
- Ejecucion en multiples precisiones: `fp32` (referencia de fidelidad) y `fp16` (fidelidad del 99,91 % respecto a `fp32` en `vision coco-sem`).
- Compatibilidad con cualquier programa de ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecucion en navegador mediante ONNX Runtime Web, con proveedores WebGPU y WASM.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni multilingues.
- No se documenta modo thinking, vision multimodal ni audio.

## Casos de uso

- Segmentacion en el navegador: el modelo puede cargarse con `onnxruntime-web` (version 1.30 o posterior) usando el proveedor WebGPU o WASM, lo que permite segmentar imagenes directamente en el cliente sin servidor, adecuado para aplicaciones web donde no se quiere enviar la imagen a un backend.
- Procesamiento en CPU de bajo coste: la precision `fp16` ocupa 13 MB y se ejecuta en CPU, lo que permite integrar segmentacion en entornos sin GPU (servidores ligeros, dispositivos embebidos con x86) con un consumo de memoria del proceso en torno a 417 MB.
- Integracion en pipelines C++ o C#: al ser grafos ONNX estandar, pueden cargarse directamente desde aplicaciones de escritorio o servicios nativos sin dependencias de PyTorch, util en sistemas de vision industrial o herramientas internas.
- Prototipado rapido con transformers.js: el modelo puede usarse en aplicaciones JavaScript/TypeScript del ecosistema transformers.js para tareas de segmentacion en front-end o en Node.
- Inferencia en GPU de gama media: con `fp32` sobre una RTX 4070 Ti se miden 51,0 imagenes/s y con `fp16` 54,2 imagenes/s, lo que permite procesar lotes de imagenes en tiempo casi interactivo en una GPU de consumo.
- Evaluacion comparativa de precisiones: el repositorio publica tanto `fp32` como `fp16` con fidelidad medida, lo que facilita elegir el compromiso entre tamano, velocidad y calidad antes de desplegar en produccion.

## Benchmarks y rendimiento

Los datos de rendimiento publicados en la model card son mediciones de inferencia y fidelidad, no benchmarks academicos de calidad de segmentacion (no hay mIoU, Dice ni resultados sobre datasets estandar):

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 25 MB | GPU, CPU, WebGPU, WASM | referencia de fidelidad a float32 | 51,0 imagenes/s (GPU) | 435 MB |
| `fp16` | 13 MB | GPU, CPU, WebGPU, WASM | fidelidad 99,91 % en `vision coco-sem` | 54,2 imagenes/s (GPU) | 417 MB |

Condiciones de medida: una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K, con ONNX Runtime 1.29; la GPU con CUDA y la CPU para las precisiones destinadas a ella. La memoria indicada es la del proceso en carga ligera. No se han publicado resultados de benchmarks academicos (mIoU, Dice, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se publica VRAM especifica; se indica memoria del proceso de 435 MB (`fp32`) y 417 MB (`fp16`) en carga ligera, que incluye el runtime.
- GPU recomendadas: la medicion de referencia se hizo en una NVIDIA RTX 4070 Ti (12 GB); al ser un modelo de 25 MB en `fp32` y 13 MB en `fp16`, cabe holgadamente en cualquier GPU consumer con CUDA.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con soporte CUDA; tambien se ejecuta en CPU.
- Opciones de despliegue: cualquier runtime ONNX (ONNX Runtime en Python, C++, C#), transformers.js y ONNX Runtime Web (WebGPU y WASM, con onnxruntime-web 1.30 o posterior para el proveedor WebGPU).
- Latencia y throughput estimados: 51,0 imagenes/s en `fp32` y 54,2 imagenes/s en `fp16` sobre RTX 4070 Ti con ONNX Runtime 1.29; no se publican cifras de latencia ni throughput en CPU.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, el propio repositorio deriva de `yolo26s-sem.pt` de Ultralytics, y la familia YOLO de Ultralytics suele incluir variantes n/s/m/l/x, pero no se aportan parametros, contexto ni rendimiento de esas alternativas en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yolo26s-sem-ONNX` | no disponible | no aplica | 51,0-54,2 imagenes/s (RTX 4070 Ti) | AGPL-3.0 | Hugging Face (ONNX) |
| Alternativas de la familia YOLO26 | no disponible | no aplica | no disponible | no disponible | no disponible |
| Otros modelos de segmentacion ONNX | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial en productos o servicios distribuidos puede obligar a liberar el codigo fuente bajo la misma licencia. Conviene revisar el cumplimiento antes de integrarlo en produccion.
- No se documentan sesgos conocidos, pero al ser un modelo de vision entrenado con datos no especificados, puede heredar sesgos del dataset de origen (no disponible).
- Riesgo de alucinacion: no aplica en el sentido de modelos de lenguaje, pero si existe riesgo de segmentaciones incorrectas en imagenes fuera de la distribucion de entrenamiento; no se publican metricas de calidad (mIoU/Dice) que permitan acotarlo.
- Limitaciones de contexto o idioma: no aplica (modelo de vision sin componente linguistico); no se especifica resolucion de entrada soportada.
- Caveat de navegador: con la importacion simple de `onnxruntime-web`, algunos grafos `fp16` dan salidas incorrectas; es necesario importar `onnxruntime-web/webgpu` (1.30 o posterior) y crear la sesion con `executionProviders: ["webgpu"]`.
- Los datos de velocidad y memoria corresponden a una carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- El repositorio tiene 91 descargas y 0 likes, sin validacion comunitaria ni resultados de benchmarks academicos publicados.
- El campo de idiomas no esta disponible y el tamano del repo figura como 0.0 GB, lo que sugiere que los pesos externos (`*.onnx_data`) pueden no estar contabilizados o no estar incluidos en el calculo del tamano.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26s-sem-ONNX
- Modelo original (Ultralytics assets): https://github.com/ultralytics/assets/releases/latest/download/yolo26s-sem.pt
- ONNX Runtime Web (documentacion de proveedores WebGPU/WASM): no disponible en la informacion proporcionada
- Repositorio de Ultralytics: no disponible en la informacion proporcionada
