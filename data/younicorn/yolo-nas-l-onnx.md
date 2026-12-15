# Younicorn/yolo-nas-l-ONNX

## Resumen

Younicorn/yolo-nas-l-ONNX es un repositorio que publica los grafos ONNX del modelo de deteccion de objetos YOLO-NAS L, originalmente distribuido por Ultralytics como checkpoint PyTorch (`yolo_nas_l.pt`). El autor, Younicorn, exporta el modelo a ONNX en tres precisiones distintas (fp32, fp16 e int16) para que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM, WebNN) pueda cargarlo directamente sin depender de PyTorch.

El modelo resuelve tareas de deteccion de objetos sobre imagenes (clase COCO) y ocupa un rol de utilidad practica mas que de investigacion: ofrece el mismo detector en formatos optimizados para despliegue en GPU, CPU, NPU y navegador, con pesos externos y metricas de fidelidad frente al grafo float32 de referencia. Su relevancia actual radica en que facilita integraciones ligeras en produccion y en entornos sin soporte de PyTorch.

El repositorio ocupa 0,4 GB e incluye el grafo fp32 de referencia, fp16 y una variante int16 (activaciones int16, pesos int8, A16W8). No es un modelo de lenguaje: no tiene contexto, parametros en el sentido de LLM ni capacidades conversacionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-NAS L (detector de objetos de la familia YOLO-NAS; detalles internos no disponibles en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica, es un modelo de vision) |
| Tipos de cuantizacion | fp32 (float32 pesos y computo), fp16 (float16 pesos y computo), int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni el proceso de entrenamiento; se limita a indicar que los grafos ONNX se generan a partir del checkpoint `yolo_nas_l.pt` publicado por Ultralytics. Se trata de un detector de objetos de la familia YOLO-NAS, cuyo diseño original combina bloques de atencion y convolucion, pero la informacion disponible en este repositorio no detalla la composicion exacta de capas ni el dataset de entrenamiento.

El trabajo tecnico del repositorio consiste en la exportacion a ONNX y la cuantizacion a tres precisiones, con evaluacion de fidelidad frente al grafo fp32 mediante similitud coseno y acuerdo en las detecciones sobre COCO val. Las variantes que perdian calidad o no aportaban ganancia fueron descartadas y no se listan.

## Capacidades

- Deteccion de objetos sobre imagenes en las clases de COCO (no se detalla la lista de clases en la model card).
- Ejecucion en GPU (CUDA), CPU, WebGPU, WASM y WebNN segun la precision.
- Carga directa desde cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js).
- Variante int16 orientada a NPU, CPU, WebNN y WASM.
- Grafo fp32 publicado como referencia de fidelidad.
- No dispone de tool calling, agentes, generacion de texto ni capacidades multilingues.

## Casos de uso

- Despliegue en navegador: los grafos fp16 y fp32 pueden ejecutarse con WebGPU o WASM via transformers.js u ONNX Runtime Web, lo que permite deteccion de objetos en cliente sin backend.
- Inferencia en CPU sin PyTorch: la variante int16 (A16W8) esta pensada para CPU y NPU, reduciendo el tamano a 46 MB y facilitando despliegues en entornos sin GPU.
- Servicio de deteccion en produccion con CUDA: el grafo fp16 rinde 24,7 imagenes/s y el fp32 31,8 imagenes/s en una RTX 4070 Ti, suficiente para pipelines de vision en tiempo casi real.
- Integracion en aplicaciones C++ o C#: al ser ONNX con pesos externos, se carga desde ONNX Runtime en aplicaciones de escritorio o sistemas embebidos.
- Validacion de calidad en pipelines de vision: las metricas de fidelidad (acuerdo 99,81 % en fp16, 97,24 % en int16) permiten elegir la precision segun el compromiso entre tamano y exactitud.
- Prototipado rapido en notebooks: el grafo fp32 de 178 MB sirve como referencia para comparar resultados frente a versiones cuantizadas.

## Benchmarks y rendimiento

Datos de la model card, medidos en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 89 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 71,26 %; agreement 99,81 % | 24,7 imagenes/s (GPU) | 431 MB |
| fp32 | 178 MB | GPU, CPU, WebGPU, WASM | detection coco-val: f1 72,75 % | 31,8 imagenes/s (GPU) | 637 MB |
| int16 | 46 MB | NPU, CPU, WebNN, WASM | detection coco-val: f1 72,67 %; agreement 97,24 % | no disponible | no disponible |

La memoria indicada corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. El tamano es el que carga un programa (un decoder fusionado o su par dividido, no ambos).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; la memoria de proceso medida es de 431 MB (fp16) y 637 MB (fp32) en carga ligera.
- GPU recomendadas: RTX 4070 Ti (12 GB) es la referencia medida; cualquier GPU con soporte CUDA y ONNX Runtime deberia funcionar.
- Cabe en GPU de consumo: si, con margen amplio (menos de 1 GB de memoria de proceso en carga ligera).
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM, WebNN, NPU.
- Latencia y throughput: 24,7 imagenes/s (fp16, GPU) y 31,8 imagenes/s (fp32, GPU); int16 sin medir.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/yolo-nas-l-ONNX | no disponible | no aplica | f1 72,75 % en COCO val (fp32) | AGPL-3.0 | Hugging Face |
| yolo_nas_l.pt (Ultralytics) | no disponible | no aplica | referencia float32 del que derivan los ONNX | AGPL-3.0 | GitHub Ultralytics |
| Otras variantes YOLO-NAS | no disponible | no aplica | no disponible en esta informacion | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita al checkpoint original del que derivan estos grafos.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft; el uso comercial en servicios de red puede requerir liberar el codigo fuente. Revisar antes de integrar en productos propietarios.
- La model card no documenta sesgos, composicion del dataset de entrenamiento ni clases detectadas; el riesgo de alucinacion de detecciones (falsos positivos) no esta cuantificado en la informacion disponible.
- No es un modelo de lenguaje: no tiene contexto, idiomas ni capacidades conversacionales; las filas correspondientes figuran como no disponibles.
- La variante int16 no tiene mediciones de velocidad ni memoria publicadas.
- La calidad se reporta solo como f1 y acuerdo sobre COCO val; no hay desglose por clase ni por escenario.
- La memoria medida corresponde a carga ligera; lotes mayores o configuraciones por defecto de ONNX Runtime pueden consumir mas.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo-nas-l-ONNX
- Checkpoint original YOLO-NAS L (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo_nas_l.pt
