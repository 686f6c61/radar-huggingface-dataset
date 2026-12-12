# Younicorn/yolo26l-ONNX

## Resumen

yolo26l-ONNX es un repositorio de grafos ONNX derivados del modelo YOLO26L de Ultralytics, publicado por el usuario Younicorn. No se trata de un modelo entrenado desde cero, sino de una conversión y cuantización del checkpoint original `yolo26l.pt` a formato ONNX, con el objetivo de facilitar su despliegue en entornos de inferencia heterogéneos (Python, C++, C#, transformers.js) sin depender del ecosistema PyTorch.

El repositorio empaqueta dos precisiones: `fp16` (pesos y cómputo en float16) y `yd-q8mf16` (Youni Dynamic, 8,4 bits de media con cómputo en float16). Ambas variantes están pensadas para cargarse directamente con ONNX Runtime, lo que reduce la fricción de integración en producción y permite ejecutar el modelo tanto en GPU como en CPU o WebAssembly.

La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue derivado de un modelo de detección de objetos de Ultralytics, no de un modelo de lenguaje ni de un modelo fundacional. La información disponible es escasa (repo de 0,1 GB, sin descargas ni likes, sin pipeline declarado) y la model card se limita a describir las precisiones publicadas y sus métricas medidas en una RTX 4070 Ti.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de YOLO26L de Ultralytics; no se detalla en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 (float16 pesos y computo) y yd-q8mf16 (Youni Dynamic, 8,4 bits de media, computo float16) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (con pesos externos en ficheros `*.onnx_data` junto al grafo) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo ni el proceso de entrenamiento. Se limita a indicar que los grafos ONNX se derivan de `yolo26l.pt`, el checkpoint publicado por Ultralytics en su repositorio de assets, y que el float32 actúa como referencia a partir de la cual se construyen las demás precisiones (el float32 no se publica).

En cuanto al proceso de conversión, el repositorio organiza los artefactos como `onnx/{component}_{precision}.onnx` con pesos externos adyacentes en ficheros `*.onnx_data`. La variante `yd-q8mf16` aplica una cuantización dinámica propietaria denominada Youni Dynamic, con una media de 8,4 bits y cómputo en float16. La model card indica que las variantes que perdían calidad fueron eliminadas y no se listan. No se especifican datos de entrenamiento, número de tokens, composición del dataset ni técnicas de alineación como RLHF o DPO, lo cual es coherente con un artefacto de despliegue y no con un modelo entrenado.

## Capacidades

- Detección de objetos: la model card reporta métricas bajo la etiqueta "detection coco-val", lo que indica que el grafo realiza detección sobre imágenes de validación de COCO.
- Inferencia en múltiples backends: los grafos se cargan directamente con ONNX Runtime en Python, C++, C# y transformers.js.
- Ejecución en GPU, CPU y WebAssembly: la variante `yd-q8mf16` corre en GPU, CPU y wasm (WebGPU cuando ningún MatMul está a 8 bits); la variante `fp16` corre en GPU y WebGPU.
- Precisión configurable: dos niveles de cuantización publicados con métricas de calidad y consumo de VRAM medidos.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, multilingüismo ni modalidades distintas de la visión.

## Casos de uso

- Detección de objetos en producción con ONNX Runtime: el grafo `fp16` puede integrarse en un servicio de inferencia en GPU o WebGPU con 451 MB de VRAM y 38,2 items/s medidos en una RTX 4070 Ti, adecuado para pipelines de visión por computador que ya usan ONNX Runtime.
- Despliegue en entornos con recursos limitados: la variante `yd-q8mf16` ocupa 27 MB y requiere 431 MB de VRAM, lo que permite ejecutarla en CPU o wasm cuando no hay GPU disponible, manteniendo un f1 de 76,11 % en coco-val.
- Inferencia en el navegador: gracias al soporte de WebGPU y wasm, el modelo puede ejecutarse en aplicaciones web cliente sin backend dedicado, útil para demos interactivas o procesamiento local de imágenes.
- Integración en aplicaciones .NET o C++: al ser grafos ONNX estándar, se cargan desde C# o C++ sin dependencia de PyTorch, lo que simplifica el despliegue en entornos empresariales con esas tecnologías.
- Prototipado rápido de pipelines de detección: el repositorio ofrece dos precisiones listas para usar con métricas de calidad y velocidad publicadas, lo que permite comparar coste y rendimiento antes de comprometerse con una configuración.
- Evaluación comparativa de cuantizaciones: la model card incluye métricas de fidelidad respecto a float32 (acuerdo del 99,95 % para fp16 y del 98,41 % para yd-q8mf16), lo que facilita decidir qué variante usar según la tolerancia a la pérdida de precisión.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son las métricas de las dos precisiones, medidas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA (salvo cuando la precisión es solo CPU):

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| `fp16` | 51 MB | GPU, WebGPU | detection coco-val: f1 75,78 % · agreement con float32: 99,95 % | 38,2 items/s | 451 MB |
| `yd-q8mf16` | 27 MB | GPU, CPU, wasm | detection coco-val: f1 76,11 % · agreement con float32: 98,41 % | 34,7 items/s | 431 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos de detección en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 451 MB para `fp16` y 431 MB para `yd-q8mf16`, según mediciones en una RTX 4070 Ti.
- GPU recomendadas: la model card solo documenta mediciones en una NVIDIA RTX 4070 Ti (12 GB); no se especifican otras GPU.
- Cabe en GPU de consumo: sí, con un consumo de VRAM inferior a 0,5 GB en ambas variantes, por lo que cabe en cualquier GPU de consumo moderna con al menos 1 GB de VRAM.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; la variante `yd-q8mf16` añade soporte de CPU y wasm.
- Latencia y throughput: 38,2 items/s para `fp16` y 34,7 items/s para `yd-q8mf16`, medidos como medias sobre los datasets en la RTX 4070 Ti.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card no incluye comparaciones con otras variantes de YOLO ni con modelos de detección alternativos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26l-ONNX | no disponible | no aplica | f1 75,78 % (fp16) / 76,11 % (yd-q8mf16) en coco-val | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La información disponible es muy escasa: no se documentan arquitectura, parámetros, datos de entrenamiento ni idiomas, lo que limita cualquier evaluación técnica profunda.
- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial en servicios en red puede obligar a liberar el código fuente del servicio que integra el modelo, lo que supone una restricción relevante para producción.
- El modelo es un artefacto de conversión derivado de `yolo26l.pt`; su calidad depende enteramente del checkpoint original de Ultralytics y de la fidelidad de la conversión a ONNX.
- Las métricas de calidad se limitan a detección en coco-val y a la fidelidad respecto a float32; no se documentan otros dominios, sesgos ni comportamientos fuera de distribución.
- Las mediciones de velocidad y VRAM se realizaron en una única GPU (RTX 4070 Ti) y con una versión concreta de ONNX Runtime (1.29); el rendimiento en otros hardware o versiones puede diferir.
- No se publica el grafo float32 de referencia, por lo que no es posible reproducir la comparación de fidelidad de forma independiente.
- El repositorio no tiene descargas ni likes y fue creado y actualizado en la misma fecha, lo que sugiere que no ha sido validado por la comunidad.

## Enlaces

- [Hugging Face: Younicorn/yolo26l-ONNX](https://huggingface.co/Younicorn/yolo26l-ONNX)
- [Checkpoint original yolo26l.pt (Ultralytics assets)](https://github.com/ultralytics/assets/releases/latest/download/yolo26l.pt)
