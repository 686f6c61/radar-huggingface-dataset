# Younicorn/yoloe-26l-seg-ONNX

## Resumen

YOLOE-26L-Seg-ONNX es un repositorio de grafos ONNX derivados del modelo de segmentacion YOLOE-26L-Seg publicado por Ultralytics, exportados y cuantizados por el usuario Younicorn. Se trata de un modelo de vision por computador para deteccion y segmentacion de instancias en imagenes, no de un modelo de lenguaje, por lo que no dispone de parametros en el sentido habitual de los LLM ni de ventana de contexto textual.

El repositorio incluye dos precisiones listas para inferencia: `fp16` (58 MB) y `fp32` (114 MB), con los pesos externos en ficheros `.onnx_data` adyacentes. La relevancia practica radica en que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, WebGPU, WASM, transformers.js) puede cargar los grafos directamente, lo que facilita el despliegue en entornos de produccion heterogeneos sin depender del framework original de entrenamiento.

El modelo se publica bajo licencia AGPL-3.0, heredada del modelo fuente de Ultralytics, lo que impone obligaciones copyleft relevantes para uso comercial y despliegue en servicios de red.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOE-26L-Seg (deteccion y segmentacion de instancias, familia YOLO) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp16, fp32 |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Tamano del repositorio | 0,3 GB |
| Tamano por grafo | 58 MB (fp16), 114 MB (fp32) |
| Biblioteca | onnx |

## Arquitectura y entrenamiento

El modelo fuente es `yoloe-26l-seg.pt`, un checkpoint de la familia YOLOE de Ultralytics orientado a segmentacion de instancias. El repositorio no documenta la arquitectura interna del modelo original, el numero de parametros, la composicion del dataset de entrenamiento ni si se emplearon tecnicas de ajuste como RLHF o DPO (no aplicables a un modelo de vision). No se dispone de informacion sobre innovaciones tecnicas especificas del modelo fuente en la documentacion proporcionada.

La aportacion del repositorio es la exportacion a ONNX en dos precisiones. Segun la model card, las variantes que perdian calidad o no aportaban ganancia fueron eliminadas, y se publica tambien el grafo float32 como referencia a partir del cual se construyen las demas precisiones. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales.

## Capacidades

- Deteccion de objetos y segmentacion de instancias en imagenes (tarea principal del modelo fuente YOLOE-26L-Seg).
- Inferencia en GPU, CPU, WebGPU y WASM segun la precision y el runtime.
- Carga directa desde ONNX Runtime en Python, C++, C#, transformers.js y otros lenguajes con bindings ONNX.
- Ejecucion en dos precisiones: fp16 (pesos y computo en float16) y fp32 (pesos y computo en float32).
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Segmentacion de instancias en pipelines de vision industrial: el grafo fp16 de 58 MB puede cargarse con ONNX Runtime en equipos con GPU modesta o incluso CPU, permitiendo inspeccion de piezas y control de calidad en linea sin depender de PyTorch.
- Despliegue en navegador con WebGPU o WASM: al estar en formato ONNX y con una precision fp16 de 58 MB, el modelo puede ejecutarse en el cliente mediante transformers.js u ONNX Runtime Web para tareas de segmentacion en aplicaciones web.
- Integracion en servicios backend en C++ o C#: el formato ONNX con pesos externos permite cargar el grafo desde aplicaciones nativas sin un stack de Python, reduciendo la huella de despliegue.
- Prototipado rapido en Python: la disponibilidad de grafo fp32 como referencia y fp16 optimizado permite comparar fidelidad y rendimiento en un mismo entorno con ONNX Runtime.
- Analisis de imagenes en entornos con recursos limitados: el consumo de memoria medido es de 445 MB en fp16 y 621 MB en fp32 a carga ligera, lo que permite ejecucion en equipos de gama media.
- Evaluacion de fidelidad de cuantizacion: el repositorio documenta la similitud coseno frente al grafo float32 (99,74 % en fp16), lo que sirve como caso de estudio para validar procesos de exportacion y cuantizacion de modelos de vision.

## Benchmarks y rendimiento

La model card proporciona mediciones de fidelidad, velocidad y memoria sobre una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 58 MB | GPU, CPU, WebGPU, WASM | coco-seg: fidelidad 99,74 % | 28,5 imagenes/s (GPU) | 445 MB |
| fp32 | 114 MB | GPU, CPU, WebGPU, WASM | referencia (float32) | 26,8 imagenes/s (GPU) | 621 MB |

No se han publicado resultados de benchmarks estandar (mAP, mascara AP, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se detalla VRAM reservada; la memoria del proceso medida a carga ligera es de 445 MB en fp16 y 621 MB en fp32. Un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementa el consumo.
- GPU recomendadas: los datos se midieron en una NVIDIA RTX 4070 Ti (12 GB). No se especifican otras GPU.
- Cabe en GPU de consumo: si, el modelo fp16 de 58 MB y 445 MB de memoria de proceso es compatible con GPU de gama media y baja; no se detallan modelos concretos adicionales.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM, transformers.js).
- Latencia y throughput: 28,5 imagenes/s en fp16 y 26,8 imagenes/s en fp32 sobre RTX 4070 Ti con ONNX Runtime 1.29.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia del mismo linaje, el propio repositorio cita el checkpoint original `yoloe-26l-seg.pt` de Ultralytics, pero no se aportan metricas comparativas de otros modelos de segmentacion.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones copyleft; el uso en servicios de red puede requerir la publicacion del codigo fuente modificado. Es un caveat critico para uso comercial y despliegue SaaS.
- Modelo de vision: no soporta tareas de lenguaje, razonamiento, codigo ni agentes.
- No se documentan sesgos del modelo fuente ni riesgos de alucinacion en el sentido de los LLM; en vision, el riesgo equivalente es la deteccion o segmentacion erronea, no cuantificada en la informacion disponible.
- No se aportan metricas de calidad estandar (mAP) ni evaluacion por clases o dominios, solo fidelidad frente al grafo float32.
- Las mediciones de rendimiento y memoria corresponden a un entorno concreto (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y a carga ligera; no son extrapolables sin validacion.
- El repositorio tiene un uso muy bajo (47 descargas, 0 likes) y no cuenta con pipeline declarado en Hugging Face, lo que reduce la evidencia de validacion por la comunidad.
- Los pesos externos (`*.onnx_data`) deben distribuirse junto al grafo ONNX; no son autocontenidos.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/yoloe-26l-seg-ONNX
- Checkpoint original de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yoloe-26l-seg.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets
