# Younicorn/yolo-nas-m-ONNX

## Resumen

YOLO-NAS-M ONNX es una distribucion en formato ONNX del modelo de deteccion de objetos YOLO-NAS en su variante mediana (M), publicada por el usuario Younicorn. El modelo original procede del repositorio de assets de Ultralytics (fichero `yolo_nas_m.pt`) y se ha reconvertido a grafos ONNX en varias precisiones para permitir su ejecucion en ONNX Runtime desde Python, C++, C#, WebGPU o transformers.js. El repositorio agrupa en un unico lugar todas las precisiones disponibles, con pesos externos al lado de cada grafo (`*.onnx_data`).

El interes practico de esta ficha no esta en un modelo de lenguaje, sino en un detector de objetos listo para despliegue en produccion con distintos compromisos de velocidad, memoria y fidelidad numerica. El autor publica mediciones sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29, lo que permite elegir la precision adecuada segun el hardware objetivo: GPU, NPU, CPU o WebAssembly.

La relevancia actual radica en la estandarizacion de ONNX como formato de inferencia portable y en la existencia de variantes cuantizadas que reducen el peso del modelo de 68 MB (fp16) a 36 MB (int16 y yd-q8mf16) manteniendo una fidelidad alta respecto al grafo float32 de referencia. La licencia AGPL-3.0 heredada del modelo original condiciona fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-NAS (detector de objetos, familia Neural Architecture Search); grafo exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 (float16 pesos y computo), int16 (activaciones int16, pesos int8, A16W8), yd-q8mf16 (Youni Dynamic, 8,4 bits de media, computo float16) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

Se trata de un detector de objetos de la familia YOLO-NAS en variante M, exportado a ONNX. La model card no detalla la arquitectura interna ni el proceso de entrenamiento del modelo original; unicamente indica que los grafos ONNX se derivan del checkpoint `yolo_nas_m.pt` publicado en los assets de Ultralytics. No se proporciona informacion sobre el dataset de entrenamiento, el numero de imagenes, la composicion de clases ni si hubo tecnicas de aumento de datos o destilacion.

La innovacion tecnica de esta publicacion es la conversion y cuantizacion del modelo a multiples precisiones dentro de un mismo repositorio. El autor descarta explicitamente las variantes que perdian calidad y conserva tres: fp16 (68 MB, ejecutable en GPU y WebGPU), int16 (36 MB, orientado a NPU) y yd-q8mf16 (36 MB, "Youni Dynamic", ejecutable en GPU, CPU y wasm). Los grafos float32 se usan como referencia de fidelidad pero no se publican.

## Capacidades

- Deteccion de objetos en imagenes: el modelo devuelve cajas delimitadoras y clases sobre el dataset COCO-val, con un F1 de 69,62 % en la variante fp16.
- Inferencia portable: los grafos ONNX se cargan directamente desde cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js).
- Ejecucion en multiples backends: GPU CUDA, WebGPU, NPU, CPU y WebAssembly segun la precision elegida.
- Cuantizacion seleccionable: permite intercambiar calidad por velocidad y consumo de VRAM sin cambiar de modelo.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo thinking, vision generativa ni audio.

## Casos de uso

- Deteccion de objetos en tiempo real en aplicaciones de escritorio: la variante fp16 alcanza 30,7 items/s en una RTX 4070 Ti con 607 MB de VRAM, adecuada para procesar video en directo desde una webcam o stream.
- Despliegue en navegador: la variante yd-q8mf16 puede ejecutarse en WebGPU y wasm, lo que permite integrar deteccion de objetos en una aplicacion web sin backend dedicado.
- Inferencia en dispositivos de borde con NPU: la variante int16 esta pensada para NPUs y consume 429 MB de VRAM, con 3,2 items/s, suficiente para tareas de vigilancia o conteo por lotes.
- Procesamiento por lotes en CPU: yd-q8mf16 funciona en CPU con 437 MB de VRAM y 32,0 items/s, util para pipelines de analisis de imagenes almacenadas donde no hay GPU disponible.
- Integracion en pipelines de vision existentes: al ser ONNX estandar, se puede insertar en flujos de preprocesado y postprocesado ya existentes en Python o C++ sin reentrenar.
- Prototipado rapido de sistemas de deteccion: el repositorio unico con todas las precisiones simplifica la comparacion de latencia y calidad antes de fijar una variante para produccion.
- Sistemas de conteo y seguimiento de objetos: combinado con un tracker externo, el detector sirve como base para conteo de personas o vehiculos en imagenes o video.

## Benchmarks y rendimiento

Datos publicados por el autor, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29:

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 68 MB | GPU, WebGPU | detection coco-val: f1 69,62 %; agreement 99,89 % | 30,7 items/s | 607 MB |
| int16 | 36 MB | NPU | detection coco-val: f1 69,39 %; agreement 97,49 % | 3,2 items/s | 429 MB |
| yd-q8mf16 | 36 MB | GPU, CPU, wasm | detection coco-val: f1 69,64 %; agreement 98,94 % | 32,0 items/s | 437 MB |

La metrica "agreement" mide la similitud coseno de las salidas respecto al grafo float32 en entradas reales (1 = identico). No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, al no ser un modelo de lenguaje.

## Requisitos de hardware

- VRAM estimada: 607 MB en fp16, 429 MB en int16 y 437 MB en yd-q8mf16, segun las mediciones del autor en una RTX 4070 Ti.
- GPU recomendadas: el autor mide en una RTX 4070 Ti (12 GB); cualquier GPU con soporte CUDA y suficiente VRAM para 607 MB deberia poder ejecutar la variante fp16. No se proporcionan mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, con menos de 1 GB de VRAM en todas las variantes medidas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU, wasm); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: 30,7 items/s en fp16, 32,0 items/s en yd-q8mf16 y 3,2 items/s en int16, medidos en la RTX 4070 Ti indicada.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La model card no incluye comparaciones con otras variantes de YOLO-NAS, YOLOv8, YOLOv9 ni otros detectores. Los unicos puntos de comparacion internos son las tres precisiones publicadas del propio modelo, resumidas en la tabla de benchmarks.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso comercial o despliegue en red obliga a liberar el codigo fuente bajo la misma licencia; es una restriccion relevante para produccion.
- El modelo original no se detalla en la model card: se desconoce el dataset de entrenamiento, los sesgos de clase y el rendimiento fuera de COCO-val.
- Riesgo de falsos positivos y negativos inherente a la deteccion de objetos; el F1 de 69,62 % en COCO-val implica un margen de error considerable.
- La variante int16 pierde fidelidad respecto a float32 (agreement 97,49 %) y su velocidad es muy inferior (3,2 items/s), por lo que no es adecuada para tiempo real.
- Los grafos float32 de referencia no se publican, lo que limita la verificacion independiente de la fidelidad declarada.
- No hay informacion sobre el rendimiento en dominios distintos de COCO (imagenes medicas, satelitales, industriales).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/yolo-nas-m-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo_nas_m.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases/latest
