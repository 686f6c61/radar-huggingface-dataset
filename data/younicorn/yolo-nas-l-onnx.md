# Younicorn/yolo-nas-l-ONNX

## Resumen
YOLO-NAS-L ONNX es una distribucion en formato ONNX del modelo de deteccion de objetos YOLO-NAS Large, publicada por el usuario Younicorn. No se trata de un modelo entrenado desde cero por ese autor, sino de una conversion y cuantizacion de los pesos oficiales de YOLO-NAS-L distribuidos por Ultralytics en su repositorio de assets. El objetivo es ofrecer grafos ONNX listos para ejecutar en cualquier runtime compatible (ONNX Runtime en Python, C++, C#, WebGPU, transformers.js) con varias precisiones empaquetadas en un mismo repositorio.

El modelo resuelve la tarea de deteccion de objetos sobre imagenes, con una metrica reportada de F1 del 71,26 % en COCO val para la variante fp16. La relevancia practica esta en la portabilidad: al estar en ONNX con pesos externos, se puede desplegar en entornos heterogeneos (GPU, CPU, NPU, wasm) sin depender del framework original. El repositorio ocupa 0,2 GB e incluye tres precisiones: fp16, int16 y yd-q8mf16.

La informacion disponible es escasa en cuanto a arquitectura interna, datos de entrenamiento y benchmarks detallados mas alla de la tabla de precisiones de la model card. Esta ficha se limita a lo publicado y marca como no disponible todo lo que no consta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: YOLO-NAS Large, red neuronal de deteccion de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16, int16 (A16W8), yd-q8mf16 (Youni Dynamic, 8,4 bits de media) |
| Idiomas soportados | no disponible (no aplica a un detector de objetos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Precisiones publicadas y metricas declaradas en la model card (medidas en una NVIDIA RTX 4070 Ti de 12 GB con ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| `fp16` | 89 MB | GPU, WebGPU | deteccion coco-val: f1 71,26 % · agreement 99,81 % | 30,7 items/s | 535 MB |
| `int16` | 46 MB | NPU | deteccion coco-val: f1 72,67 % · agreement 97,24 % | 2,5 items/s | 449 MB |
| `yd-q8mf16` | 47 MB | GPU, CPU, wasm (WebGPU cuando ningun MatMul esta a 8 bits) | deteccion coco-val: f1 71,41 % · agreement 99,10 % | 29,9 items/s | 457 MB |

## Arquitectura y entrenamiento
La informacion disponible no detalla la arquitectura interna del modelo base YOLO-NAS Large mas alla de su naturaleza de detector de objetos. La model card indica que los grafos ONNX se construyen a partir de los pesos oficiales `yolo_nas_l.pt` publicados por Ultralytics, y que los grafos float32 son la referencia a partir de la cual se generan las variantes cuantizadas (aunque esos grafos float32 no se publican). No se aportan datos sobre numero de tokens, composicion del dataset de entrenamiento, ni sobre si hubo RLHF/DPO, ya que no es un modelo de lenguaje.

La innovacion tecnica destacable de esta publicacion es el empaquetado multi-precision en un unico repositorio, con pesos externos junto a cada grafo, y la definicion de la precision propietaria `yd-q8mf16` (Youni Dynamic), que promedia 8,4 bits con computo en float16. La model card senala que las variantes que perdian calidad fueron eliminadas y no se listan. La metrica de "agreement" se define como la similitud coseno de las salidas respecto al grafo float32 sobre entradas reales (1 = identicas).

## Capacidades
- Deteccion de objetos sobre imagenes (tarea principal del modelo YOLO-NAS Large).
- Ejecucion en multiples backends via ONNX Runtime: Python, C++, C#, WebGPU y transformers.js.
- Soporte de GPU, CPU, NPU y wasm segun la precision elegida.
- Cuantizacion dinamica propia (`yd-q8mf16`) con computo float16 y pesos de 8 bits en media.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision multimodal, tool calling ni agentes.
- No se documentan capacidades multilingues (no aplica).

## Casos de uso
- Deteccion de objetos en produccion sobre GPU: usar el grafo `fp16` con ONNX Runtime y CUDA para obtener un throughput de aproximadamente 30,7 items/s con 535 MB de VRAM, adecuado para pipelines de vision en tiempo casi real.
- Despliegue en navegador: emplear `fp16` o `yd-q8mf16` con WebGPU o wasm para ejecutar deteccion en cliente sin backend dedicado, gracias a la compatibilidad con transformers.js y wasm.
- Inferencia en dispositivos con NPU: usar la variante `int16` (A16W8) para entornos de bajo consumo, aceptando un throughput menor (2,5 items/s) a cambio de 449 MB de VRAM.
- Sistemas embebidos y CPU: la variante `yd-q8mf16` corre en CPU y wasm, lo que permite integrar deteccion en servidores sin GPU o en dispositivos de borde.
- Integracion en aplicaciones .NET o C++: al ser ONNX estandar con pesos externos, se carga directamente desde C# o C++ sin dependencias del framework de entrenamiento original.
- Prototipado rapido y evaluacion: comparar las tres precisiones en un mismo repositorio para medir el compromiso entre calidad (F1 y agreement) y velocidad antes de fijar una variante en produccion.
- Moderacion o analitica de imagenes por lotes: procesar lotes de imagenes con `fp16` en GPU para tareas de conteo o localizacion de objetos.

## Benchmarks y rendimiento
Los unicos datos publicados son los de la tabla de precisiones de la model card, medidos en una RTX 4070 Ti con ONNX Runtime 1.29. No se aportan resultados de benchmarks estandar adicionales (mAP, latencia por imagen, etc.) ni comparaciones con otros modelos.

| Precision | F1 (coco-val) | Agreement vs float32 | Velocidad (items/s) | VRAM |
|---|---|---|---|---|
| `fp16` | 71,26 % | 99,81 % | 30,7 | 535 MB |
| `int16` | 72,67 % | 97,24 % | 2,5 | 449 MB |
| `yd-q8mf16` | 71,41 % | 99,10 % | 29,9 | 457 MB |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 535 MB (`fp16`), 449 MB (`int16`), 457 MB (`yd-q8mf16`) segun la model card.
- GPU de referencia en las mediciones: NVIDIA RTX 4070 Ti de 12 GB.
- Cabe holgadamente en cualquier GPU consumer con al menos 1 GB de VRAM libre; el modelo es muy ligero en memoria.
- `fp16` requiere GPU o WebGPU; `int16` esta orientado a NPU; `yd-q8mf16` corre en GPU, CPU y wasm.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU), transformers.js.
- Throughput medido: 30,7 items/s (`fp16`), 29,9 items/s (`yd-q8mf16`), 2,5 items/s (`int16`). No se publica latencia por item.

## Comparativa con modelos similares
No se dispone de datos de otros modelos en la informacion proporcionada para establecer una comparativa con cifras verificables. Como referencia cualitativa, el modelo base YOLO-NAS-L compite en la categoria de detectores de objetos de una etapa con familias como YOLOv8 o YOLOv9, pero no se aportan parametros, contexto ni rendimiento de esas alternativas en esta ficha.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO-NAS-L ONNX (este) | no disponible | no aplica | F1 71,26 % en coco-val (fp16) | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial en servicios en red puede obligar a liberar el codigo fuente derivado; revisar implicaciones legales antes de produccion.
- No se documentan sesgos especificos, pero al ser un detector entrenado sobre COCO puede heredar los sesgos de composicion de ese dataset.
- Riesgo de falsos positivos y negativos inherente a la deteccion de objetos; la metrica F1 del 71,26 % implica un margen de error considerable.
- La variante `int16` presenta un agreement del 97,24 % frente a float32, inferior al de las otras dos, y un throughput mucho menor (2,5 items/s).
- No se publican los grafos float32 de referencia, lo que limita la verificacion independiente de las cuantizaciones.
- No hay informacion sobre idiomas ni sobre el dataset exacto de entrenamiento del modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- La fecha de creacion indicada (2026-12-12) es futura respecto a la redaccion habitual de fichas; conviene verificar la integridad del repositorio antes de usarlo.

## Enlaces
- Hugging Face: https://huggingface.co/Younicorn/yolo-nas-l-ONNX
- Pesos originales YOLO-NAS-L (Ultralytics assets): https://github.com/ultralytics/assets/releases/latest/download/yolo_nas_l.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases
