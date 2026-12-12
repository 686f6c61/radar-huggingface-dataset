# Younicorn/rtdetr-l-ONNX

## Resumen

rtdetr-l-ONNX es un repositorio de grafos ONNX derivados del modelo de deteccion de objetos RT-DETR-L publicado por Ultralytics (fichero `rtdetr-l.pt`). Lo mantiene el usuario Younicorn y su proposito no es entrenar un modelo nuevo, sino ofrecer el mismo detector en varias precisiones (fp16, int16, q8f16 y yd-q8xf16) empaquetadas en un unico repositorio, con pesos externos en ficheros `*.onnx_data` junto a cada grafo. Cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos directamente.

La relevancia del repositorio es practica: permite desplegar un detector RT-DETR-L en GPU, NPU, CPU o WebGPU sin tener que exportar ni cuantizar uno mismo, y ofrece metricas de calidad y velocidad medidas sobre una RTX 4070 Ti con ONNX Runtime 1.29. El modelo base RT-DETR (Real-Time Detection Transformer) es un detector end-to-end basado en transformer que elimina las NMS y los anclas del pipeline clasico de deteccion.

El tamano del repositorio es de 0,3 GB, la licencia es AGPL-3.0 (heredada del modelo original de Ultralytics) y no se proporcionan datos sobre parametros, contexto ni idiomas, ya que no es un modelo de lenguaje sino un detector de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR (Real-Time Detection Transformer), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16, int16 (A16W8), q8f16, yd-q8xf16 (Youni Dynamic, 9,0 bits de media) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es RT-DETR-L de Ultralytics, un detector de objetos end-to-end construido sobre un transformer. RT-DETR sustituye el mecanismo clasico de propuestas y supresion de no maximos (NMS) por un decodificador con consultas aprendidas que predice directamente las cajas y clases, lo que simplifica el postprocesado y reduce la latencia en produccion. La variante "L" corresponde al tamano grande de la familia RT-DETR.

Este repositorio no documenta el proceso de entrenamiento del modelo original (numero de tokens, composicion del dataset, uso de RLHF/DPO, etc.); esa informacion corresponde a la model card oficial de Ultralytics, no incluida aqui. Lo que si documenta el autor es el proceso de exportacion y cuantizacion: cada grafo se genera a partir de una referencia float32 (no publicada) y se ofrecen cuatro precisiones con pesos y computo adaptados a distintos backends. Los grafos float32 de referencia se usan como patron de fidelidad (similitud coseno de las salidas respecto al float32 sobre entradas reales) y las variantes que perdian calidad fueron eliminadas y no listadas.

## Capacidades

- Deteccion de objetos en imagenes (cajas delimitadoras y clases) sobre el conjunto COCO.
- Inferencia end-to-end sin NMS, propia de la arquitectura RT-DETR.
- Ejecucion en multiples backends: GPU CUDA, NPU, CPU, WebGPU y wasm, segun la precision elegida.
- Carga directa desde cualquier programa que use ONNX Runtime: Python, C++, C#, transformers.js.
- Cuatro niveles de precision que permiten intercambiar calidad por tamano, velocidad y consumo de VRAM.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Deteccion de objetos en tiempo real en aplicaciones de vision por computador: el grafo `fp16` ofrece 20,1 items/s con 478 MB de VRAM, adecuado para pipelines de video en directo sobre GPU.
- Despliegue en navegador con WebGPU o wasm: las variantes `fp16`, `q8f16` y `yd-q8xf16` estan pensadas para ejecutarse en WebGPU o wasm, lo que permite deteccion en el cliente sin backend dedicado.
- Inferencia en NPU: la variante `int16` (A16W8) esta orientada a aceleradores NPU, util en dispositivos de borde con ese tipo de hardware.
- Ejecucion en CPU: `yd-q8xf16` corre en CPU ademas de GPU y wasm, con 38 MB de pesos, apropiado para entornos sin GPU.
- Integracion en aplicaciones .NET o C++: al ser ONNX estandar, se puede cargar desde C# o C++ con ONNX Runtime sin dependencias de Python.
- Prototipado rapido de sistemas de deteccion: el repositorio concentra todas las precisiones en un solo sitio, lo que facilita comparar calidad, velocidad y VRAM antes de fijar una variante para produccion.
- Sistemas de moderacion o analisis de imagenes en servidor: con 478-1.081 MB de VRAM segun variante, se puede co-ubicar con otros servicios en una sola GPU consumer.

## Benchmarks y rendimiento

Medidas del autor sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29, CUDA salvo cuando la precision es solo CPU. La calidad se mide como F1 en coco-val y como acuerdo (agreement) con el grafo float32; la velocidad y la VRAM son medias sobre los datasets.

| Precision | Tamano | Ejecuta en | F1 (coco-val) | Acuerdo con float32 | Velocidad | VRAM |
|---|---|---|---|---|---|---|
| fp16 | 66 MB | GPU, WebGPU | 65,46 % | 98,83 % | 20,1 items/s | 478 MB |
| int16 | 106 MB | NPU | 65,20 % | 98,49 % | 6,0 items/s | 559 MB |
| q8f16 | 58 MB | GPU, wasm | 65,34 % | 98,53 % | 19,1 items/s | 1.081 MB |
| yd-q8xf16 | 38 MB | GPU, CPU, wasm | 65,57 % | 97,68 % | 19,8 items/s | 437 MB |

El autor indica que las variantes que perdian calidad fueron eliminadas y no se listan. No se ofrecen comparaciones con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM de inferencia: entre 437 MB (`yd-q8xf16`) y 1.081 MB (`q8f16`) segun la tabla del autor; `fp16` requiere 478 MB e `int16` 559 MB.
- GPU de referencia en las mediciones: NVIDIA RTX 4070 Ti (12 GB).
- Cabe holgadamente en cualquier GPU consumer moderna (RTX 3060 en adelante, por el consumo inferior a 1,1 GB), asi como en GPUs de datacenter (A100, H100) aunque no sea su objetivo.
- Backends soportados: ONNX Runtime en GPU CUDA, NPU, CPU, WebGPU y wasm; tambien cargable desde transformers.js.
- Despliegue: cualquier programa con ONNX Runtime (Python, C++, C#, JavaScript); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Throughput medido: 20,1 items/s (`fp16`), 19,8 items/s (`yd-q8xf16`), 19,1 items/s (`q8f16`) y 6,0 items/s (`int16`).
- No se proporcionan datos de latencia por item ni de consumo energetico.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. Como referencia cualitativa, el propio modelo base RT-DETR-L de Ultralytics es la alternativa directa (formato `.pt`, sin cuantizar), y otras familias de deteccion como YOLO serian comparables en tarea, pero no se aportan cifras de parametros, contexto ni rendimiento de esas alternativas en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rtdetr-l-ONNX | no disponible | no aplica | F1 65,46 % (fp16, coco-val) | AGPL-3.0 | Hugging Face (ONNX) |
| RT-DETR-L original (Ultralytics) | no disponible | no aplica | no disponible | AGPL-3.0 | GitHub Ultralytics |
| Alternativas YOLO | no disponible | no aplica | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: su uso en servicios en red puede obligar a liberar el codigo del servicio; es un caveat importante para uso comercial en produccion.
- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier expectativa en ese sentido es erronea.
- Solo se documenta la tarea de deteccion sobre COCO; no se detallan sesgos del dataset ni clases especificas soportadas.
- El autor no publica los grafos float32 de referencia, por lo que la fidelidad solo puede comprobarse de forma indirecta (acuerdo declarado entre 97,68 % y 98,83 %).
- Las metricas de velocidad y VRAM se midieron en una unica GPU (RTX 4070 Ti) y con una version concreta de ONNX Runtime (1.29); el rendimiento en otro hardware puede diferir.
- La variante `int16` es notablemente mas lenta (6,0 items/s) y esta limitada a NPU.
- No hay informacion sobre idiomas, sesgos, alucinacion ni limitaciones de contexto porque no aplican a un detector de objetos.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rtdetr-l-ONNX
- Modelo original RT-DETR-L (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/rtdetr-l.pt
- Repositorio de Ultralytics: https://github.com/ultralytics/assets/releases/latest
