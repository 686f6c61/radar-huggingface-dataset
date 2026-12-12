# Younicorn/rtdetr-x-ONNX

## Resumen

RT-DETR-X ONNX es una coleccion de grafos ONNX del modelo de deteccion de objetos RT-DETR-X publicado originalmente por Ultralytics. El repositorio, mantenido por el usuario Younicorn, no entrena ningun modelo nuevo: exporta los pesos oficiales de RT-DETR-X a formato ONNX en varias precisiones (fp16, int16 y una cuantizacion propia denominada yd-q8mf16) para que cualquier programa compatible con ONNX Runtime pueda cargarlos directamente en Python, C++, C#, o transformers.js.

RT-DETR (Real-Time Detection Transformer) es un detector de objetos basado en transformer que elimina la necesidad de componentes post-procesado como NMS, ofreciendo deteccion end-to-end en tiempo real. La variante X es la de mayor capacidad de la familia. Este repositorio empaqueta cada componente y precision en archivos `onnx/{component}_{precision}.onnx` con pesos externos adyacentes (`*.onnx_data`).

La relevancia practica del repositorio es la portabilidad: permite desplegar un detector de objetos competitivo en GPU, NPU, CPU y WebGPU sin depender del framework PyTorch, con tamanos que van de 71 MB a 236 MB y requisitos de VRAM por debajo de 1 GB. La licencia AGPL-3.0, heredada del modelo original, condiciona fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR (Real-Time Detection Transformer), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision para deteccion de objetos) |
| Tipos de cuantizacion | fp16, int16 (A16W8), yd-q8mf16 (Youni Dynamic, 8.4 bits de media) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es RT-DETR-X, un detector de objetos end-to-end basado en transformer que sustituye el post-procesado clasico de NMS por un mecanismo de consultas (queries) y decodificacion directa de cajas. El repositorio no aporta informacion sobre el dataset de entrenamiento original, el numero de tokens o imagenes, ni sobre el proceso de alineacion; esos datos corresponden al modelo original de Ultralytics, no a esta exportacion.

La innovacion tecnica de este repositorio es la conversion a ONNX y la cuantizacion. Se publican tres precisiones: `fp16` (pesos y computo en float16, 133 MB), `int16` (activaciones int16 con pesos int8, A16W8, 236 MB, orientado a NPU) y `yd-q8mf16` (Youni Dynamic, 8.4 bits de media con computo float16, 71 MB). Los grafos float32 son la referencia de la que se derivan las demas precisiones y no se publican. Las variantes que perdian calidad fueron descartadas y no se listan. La calidad se mide como fidelidad al grafo float32 mediante similitud coseno sobre entradas reales, y como metrica propia de la tarea (F1 en coco-val).

## Capacidades

- Deteccion de objetos en imagenes: el modelo devuelve cajas delimitadoras y clases directamente, sin necesidad de NMS posterior.
- Inferencia end-to-end en tiempo real, adecuada para video y flujos de camara.
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js y WebGPU.
- Despliegue en GPU, NPU, CPU y wasm segun la precision elegida.
- Cuantizacion dinamica propia (yd-q8mf16) que reduce el tamano a 71 MB manteniendo el computo en float16.
- No soporta tool calling, agentes, razonamiento multi-step ni capacidades multilingues: es exclusivamente un modelo de vision para deteccion.

## Casos de uso

- Vigilancia y videovigilancia en tiempo real: con 17,5 items/s en fp16 sobre una RTX 4070 Ti y 830 MB de VRAM, el modelo puede procesar flujos de camara en un servidor modesto sin cargar el resto de la GPU.
- Deteccion en dispositivos edge con NPU: la variante int16 (A16W8) esta pensada para aceleradores NPU, lo que permite integrarla en hardware de bajo consumo para inspeccion industrial o domotica.
- Aplicaciones web en el navegador: la variante yd-q8mf16 (71 MB) funciona en wasm y WebGPU, habilitando deteccion de objetos del lado del cliente sin backend, util para privacidad o para reducir costes de servidor.
- Analisis de imagenes en pipelines de C++ o C#: al ser ONNX puro, se integra en aplicaciones de escritorio o sistemas embebidos que no usan Python ni PyTorch.
- Pre-procesado en sistemas de conteo y seguimiento: la salida directa de cajas sin NMS simplifica la integracion con trackers y logica de conteo en aplicaciones de aforo o trafico.
- Prototipado rapido de deteccion: al cargarse desde cualquier runtime ONNX, sirve para validar ideas de deteccion antes de invertir en un despliegue con el modelo original.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo-CPU. La calidad se expresa como F1 en coco-val y como acuerdo (agreement) con el grafo float32.

| Precision | Tamano | Plataforma | F1 coco-val | Acuerdo con float32 | Velocidad | VRAM |
|---|---|---|---|---|---|---|
| fp16 | 133 MB | GPU, WebGPU | 66,85 % | 99,32 % | 17,5 items/s | 830 MB |
| int16 | 236 MB | NPU | 67,05 % | 98,48 % | 5,6 items/s | 954 MB |
| yd-q8mf16 | 71 MB | GPU, CPU, wasm | 66,58 % | 97,83 % | 20,1 items/s | 469 MB |

No se han publicado resultados de benchmarks comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 469 MB (yd-q8mf16), 830 MB (fp16) y 954 MB (int16), medidos en RTX 4070 Ti.
- GPU recomendadas: cualquier GPU con soporte CUDA; las mediciones se hicieron en una RTX 4070 Ti de 12 GB. Cabe holgadamente en GPUs de consumo de gama media y baja.
- Cabe en GPU de consumo: si, con margen amplio; el consumo de VRAM es inferior a 1 GB en todas las precisiones.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, wasm y aceleradores NPU para la variante int16.
- Latencia y throughput: 17,5 items/s en fp16, 20,1 items/s en yd-q8mf16 y 5,6 items/s en int16, segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RT-DETR-X ONNX (este) | no disponible | no aplica | F1 66,85 % en coco-val (fp16) | AGPL-3.0 | Hugging Face, ONNX |
| RT-DETR-X original (Ultralytics) | no disponible | no aplica | no disponible en la informacion | AGPL-3.0 | GitHub/Ultralytics |
| Otros detectores ONNX (YOLO, etc.) | no disponible | no aplica | no disponible en la informacion | variable | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada; la comparativa cuantitativa con otras familias de detectores no esta disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en servicios en red obliga a liberar el codigo fuente bajo la misma licencia; es una restriccion importante para produccion.
- Es una exportacion, no un modelo entrenado: cualquier limitacion del RT-DETR-X original (clases de COCO, sesgos del dataset de entrenamiento) se hereda.
- Riesgo de falsos positivos y negativos inherente a la deteccion de objetos; el F1 de 66,85 % en coco-val indica margen de error considerable.
- La precision int16 tiene menor velocidad (5,6 items/s) y esta orientada a NPU; no es la opcion adecuada para GPU de alto rendimiento.
- La variante yd-q8mf16 pierde algo de fidelidad (97,83 % de acuerdo) frente a fp16 (99,32 %).
- Los grafos float32 de referencia no se publican, lo que dificulta reproducir las mediciones de fidelidad.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion por parte de la comunidad.
- No hay informacion sobre idiomas ni sobre el dataset de entrenamiento original en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/rtdetr-x-ONNX
- Pesos originales RT-DETR-X: https://github.com/ultralytics/assets/releases/latest/download/rtdetr-x.pt
