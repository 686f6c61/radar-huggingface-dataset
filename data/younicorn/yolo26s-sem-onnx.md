# Younicorn/yolo26s-sem-ONNX

## Resumen

yolo26s-sem-ONNX es una distribucion en formato ONNX del modelo yolo26s-sem, un modelo de vision por computador de la familia YOLO (variante "s", small) orientado a tareas de segmentacion semantica (el sufijo "sem" del nombre asi lo indica). El repositorio, publicado por el usuario Younicorn, no entrena ni modifica el modelo original: su aportacion consiste en exportar los grafos a ONNX en varias precisiones para que cualquier runtime de ONNX Runtime pueda cargarlos directamente en Python, C++, C#, WebAssembly o transformers.js.

El paquete incluye dos precisiones: fp16 (pesos y computo en coma flotante de 16 bits) y yd-q8mf16 (una cuantizacion dinamica propietaria denominada "Youni Dynamic", de 8,4 bits de media con computo en fp16). Ambas se midieron sobre una NVIDIA RTX 4070 Ti de 12 GB con ONNX Runtime 1.29 y CUDA, con una fidelidad respecto al grafo float32 de referencia del 99,91 % y el 99,12 % respectivamente.

Es relevante para quien necesite desplegar un detector/segmentador YOLO en entornos no-Python o con aceleracion WebGPU, ya que ofrece grafos ligeros (7-13 MB) con pesos externos y una licencia AGPL-3.0 heredada del modelo original de Ultralytics. La informacion disponible es escasa: no hay model card detallada, benchmarks publicos ni documentacion sobre el dataset de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (familia Ultralytics), variante "s" (small), tarea de segmentacion semantica; exportada a grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp16 (float16 pesos y computo); yd-q8mf16 (Youni Dynamic, 8,4 bits de media, computo fp16) |
| Idiomas soportados | no aplica (vision); no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un modelo YOLO de la familia Ultralytics en su variante "s" (small), especializado en segmentacion semantica. El repositorio no contiene el modelo entrenado desde cero ni documenta el proceso de entrenamiento: se limita a exportar a ONNX el checkpoint `yolo26s-sem.pt` publicado en los assets de Ultralytics. Por tanto, los datos de entrenamiento (numero de tokens o imagenes, composicion del dataset, uso de RLHF u otras tecnicas) no estan disponibles en la informacion proporcionada.

La innovacion tecnica del repositorio reside en la exportacion multi-precision y en la cuantizacion "Youni Dynamic" (yd-q8mf16), que promedia 8,4 bits manteniendo el computo en fp16. Los grafos float32 de referencia no se publican; solo se distribuyen las variantes que conservaron calidad suficiente (las que perdian calidad se eliminaron). Los pesos se almacenan en ficheros externos `*.onnx_data` junto a cada grafo `onnx/{component}_{precision}.onnx`.

## Capacidades

- Segmentacion semantica de imagenes (tarea principal del modelo `yolo26s-sem`).
- Deteccion/segmentacion de objetos de la familia YOLO, segun la tarea del checkpoint original.
- Inferencia en GPU (CUDA) y en WebGPU para la precision fp16.
- Inferencia en CPU y WebAssembly para la precision yd-q8mf16.
- Carga directa desde cualquier programa ONNX Runtime: Python, C++, C#, transformers.js.
- No se documentan capacidades de generacion de texto, tool calling, agentes ni multilingues (no aplica a un modelo de vision).
- No se documenta un modo "thinking" ni capacidades multimodales mas alla de la vision.

## Casos de uso

- Despliegue en navegador: la precision fp16 puede ejecutarse en WebGPU, lo que permite integrar la segmentacion semantica en aplicaciones web sin backend, cargando el grafo ONNX desde el cliente.
- Procesamiento en el borde (edge) sin GPU: la variante yd-q8mf16 corre en CPU y wasm, adecuada para dispositivos con recursos limitados donde no hay acelerador dedicado.
- Integracion en pipelines en C++ o C#: al ser ONNX estandar, se puede enlazar con ONNX Runtime en aplicaciones de escritorio o servicios nativos sin depender de Python.
- Prototipado rapido con transformers.js: permite probar la segmentacion en entornos JavaScript/TypeScript sin reentrenar ni convertir el modelo.
- Segmentacion semantica en tiempo real sobre GPU de gama media: con 53,0 items/s en una RTX 4070 Ti (fp16) y 411 MB de VRAM, es viable para video o flujos de camara.
- Automatizacion de analisis de imagenes en servidores con CUDA: la precision fp16 con 59,7 items/s en yd-q8mf16 ofrece un equilibrio entre velocidad y huella de memoria (405 MB).
- Evaluacion y comparacion de precisiones: el repositorio permite medir fidelidad frente a float32 y elegir el compromiso calidad/velocidad adecuado para cada despliegue.

## Benchmarks y rendimiento

Datos medidos por el autor sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29, CUDA salvo indicacion:

| Precision | Tamano | Ejecuta en | Calidad (vision coco-sem) | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 13 MB | GPU, WebGPU | fidelidad 99,91 % | 53,0 items/s | 411 MB |
| yd-q8mf16 | 7 MB | GPU, CPU, wasm | fidelidad 99,12 % | 59,7 items/s | 405 MB |

La "calidad" se define como fidelidad al grafo float32 (similitud coseno de las salidas sobre entradas reales; 1 = identico). No se han publicado resultados de benchmarks estandar (mAP, IoU, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 411 MB (fp16) y 405 MB (yd-q8mf16) en la RTX 4070 Ti de referencia.
- GPU recomendadas: cualquier GPU NVIDIA con CUDA compatible con ONNX Runtime 1.29; el autor midio sobre RTX 4070 Ti. No se documentan pruebas en A100 o H100.
- Cabe en GPU de consumo: si, con un consumo de VRAM en torno a 400 MB, muy por debajo de los 12 GB de la tarjeta de referencia.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, wasm), WebGPU (fp16), CPU (yd-q8mf16), transformers.js. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de vision de este tipo).
- Latencia y throughput: 53,0 items/s (fp16) y 59,7 items/s (yd-q8mf16) como medias sobre los datasets, segun el autor.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada. Como referencia contextual, el modelo deriva del checkpoint `yolo26s-sem.pt` de Ultralytics, pero no se aportan datos de otros modelos YOLO ni de alternativas de segmentacion semantica para establecer una comparacion cuantitativa.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26s-sem-ONNX | no disponible | no aplica | 53,0-59,7 items/s (RTX 4070 Ti) | AGPL-3.0 | Hugging Face (ONNX) |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial o la distribucion como servicio puede obligar a liberar el codigo fuente de la aplicacion que lo integra. Es la licencia heredada del checkpoint original de Ultralytics.
- El repositorio no documenta el dataset de entrenamiento ni los sesgos del modelo; no se puede evaluar su comportamiento en dominios distintos a los de entrenamiento.
- Solo se publican dos precisiones (fp16 y yd-q8mf16); las variantes que perdieron calidad fueron eliminadas y los grafos float32 de referencia no estan disponibles, lo que limita la verificacion independiente de la fidelidad reportada.
- Los pesos se almacenan en ficheros externos `*.onnx_data`; es necesario descargarlos junto al grafo `.onnx` para que la carga funcione.
- Las metricas de velocidad y VRAM proceden de una unica GPU (RTX 4070 Ti) y una unica version de ONNX Runtime (1.29); el rendimiento en otro hardware puede diferir.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos/negativos en la segmentacion segun la calidad del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion comunitaria conocida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/yolo26s-sem-ONNX
- Checkpoint original (assets de Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26s-sem.pt
- Repositorio de Ultralytics: https://github.com/ultralytics/assets
- ONNX Runtime: https://onnxruntime.ai/
