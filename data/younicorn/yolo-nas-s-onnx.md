# Younicorn/yolo-nas-s-ONNX

## Resumen

YOLO-NAS-S ONNX es una distribucion de grafos ONNX del modelo de deteccion de objetos YOLO-NAS en su variante pequena (S), publicada por el usuario Younicorn. El modelo original YOLO-NAS fue desarrollado por Deci AI (posteriormente adquirida por NVIDIA) y esta disponible a traves de los assets de Ultralytics. Este repositorio no entrena ni modifica el modelo: su aportacion es empaquetar el mismo detector en varias precisiones (fp16, int16 y una cuantizacion dinamica propia llamada yd-q8mf16) listas para cargar con cualquier runtime de ONNX Runtime.

La relevancia practica esta en la portabilidad: al ser grafos ONNX con pesos externos, se pueden ejecutar desde Python, C++, C#, o incluso transformers.js en el navegador via WebGPU, sin depender del ecosistema PyTorch. El autor publica mediciones de calidad (F1 sobre coco-val), velocidad y VRAM sobre una RTX 4070 Ti, lo que permite comparar precisiones de forma directa.

El modelo es un detector de objetos de una etapa, no un modelo de lenguaje: no genera texto ni razona. Su tamano es de aproximadamente 26 MB en fp16 y 14 MB en las variantes cuantizadas, con un repositorio total de 0,1 GB. La licencia es AGPL-3.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos de una etapa (YOLO-NAS, red neuronal convolucional) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp16, int16 (A16W8), yd-q8mf16 (Youni Dynamic, 8,4 bits de media) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es YOLO-NAS en variante S, un detector de objetos de una etapa basado en redes convolucionales con bloques de atencion, disenado por Deci AI. Este repositorio no aporta informacion sobre el proceso de entrenamiento original: no se detallan el numero de tokens (no aplica), la composicion del dataset ni si hubo tecnicas de alineacion como RLHF o DPO (no aplica a un detector).

La innovacion tecnica del repositorio es el empaquetado multi-precision. Cada grafo se publica como `onnx/{componente}_{precision}.onnx` con sus pesos externos al lado. La variante `yd-q8mf16` (Youni Dynamic) usa 8,4 bits de media con computo en float16, y la variante `int16` emplea activaciones int16 con pesos int8 (A16W8). El autor indica que las variantes que perdian calidad fueron eliminadas y no se listan. Los grafos float32 son la referencia y no se publican.

## Capacidades

- Deteccion de objetos sobre imagenes, con salida de cajas y clases segun el formato del modelo original YOLO-NAS.
- Ejecucion en multiples precisiones segun el hardware: fp16 para GPU y WebGPU, int16 para NPU, yd-q8mf16 para GPU, CPU y wasm (WebGPU cuando no hay MatMul a 8 bits).
- Carga directa desde cualquier programa compatible con ONNX Runtime: Python, C++, C#, transformers.js.
- No soporta tool calling ni function calling (no es un modelo de lenguaje).
- No soporta agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa texto).
- No dispone de modo thinking, vision multimodal ni audio: es exclusivamente vision por computador para deteccion.

## Casos de uso

- Deteccion de objetos en produccion sobre GPU: la variante fp16 alcanza 36,1 items/s con 427 MB de VRAM en una RTX 4070 Ti, adecuada para pipelines de video en tiempo real.
- Despliegue en navegador: la variante fp16 puede ejecutarse en WebGPU y la yd-q8mf16 en wasm, lo que permite deteccion en cliente sin backend, util para aplicaciones web de analisis de imagenes.
- Inferencia en NPU: la variante int16 esta pensada para aceleradores NPU con 409 MB de VRAM y 4,5 items/s, apropiada para dispositivos de borde con ese hardware.
- Sistemas embebidos y CPU: la yd-q8mf16 corre en CPU y wasm con 33,1 items/s y 415 MB, lo que la hace viable en servidores sin GPU o en entornos con recursos limitados.
- Integracion en aplicaciones .NET o C++: al ser ONNX, se puede cargar desde C# o C++ con ONNX Runtime sin dependencias de Python, util en software de escritorio o industrial.
- Prototipado rapido de deteccion: el repositorio ofrece varias precisiones en un solo sitio, lo que permite comparar latencia y calidad sin convertir el modelo uno mismo.
- Moderacion de contenido visual o conteo de objetos en lotes: con 26 MB en fp16, el modelo es ligero de almacenar y distribuir en contenedores.

## Benchmarks y rendimiento

Mediciones del autor sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29, CUDA salvo en las variantes solo CPU. La calidad se mide con la metrica propia de la tarea (F1 sobre coco-val y acuerdo con float32).

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 26 MB | GPU, WebGPU | detection coco-val: F1 66,75 % · agreement 99,64 % | 36,1 items/s | 427 MB |
| int16 | 14 MB | NPU | detection coco-val: F1 69,47 % · agreement 96,14 % | 4,5 items/s | 409 MB |
| yd-q8mf16 | 14 MB | GPU, CPU, wasm | detection coco-val: F1 66,90 % · agreement 97,48 % | 33,1 items/s | 415 MB |

No se han publicado resultados comparativos con otros modelos de deteccion en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 427 MB en fp16, 409 MB en int16 y 415 MB en yd-q8mf16, segun las mediciones del autor.
- GPU recomendadas: el autor mide sobre una RTX 4070 Ti (12 GB); por el consumo de VRAM, cualquier GPU consumer con al menos 1 GB libre deberia poder ejecutar las variantes fp16 y yd-q8mf16.
- Cabe en GPU consumer: si, con margen amplio (menos de 0,5 GB de VRAM).
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js; WebGPU para fp16; wasm para yd-q8mf16; NPU para int16.
- Latencia y throughput: 36,1 items/s (fp16), 33,1 items/s (yd-q8mf16) y 4,5 items/s (int16) en la RTX 4070 Ti del autor.
- Almacenamiento: repositorio de 0,1 GB; cada grafo pesa entre 14 y 26 MB mas sus pesos externos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO-NAS-S ONNX (este) | no disponible | no aplica | F1 66,75 % en coco-val (fp16) | AGPL-3.0 | Hugging Face, ONNX |
| YOLO-NAS-S original (Ultralytics assets) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | Assets de Ultralytics, PyTorch |
| Otras variantes YOLO-NAS (M, L) | no disponible | no aplica | no disponible | AGPL-3.0 | Assets de Ultralytics |

No se dispone de datos de benchmarks de alternativas en la informacion proporcionada, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Es un detector de objetos, no un modelo de lenguaje: no genera texto, no razona y no responde preguntas.
- La calidad se degrada respecto a float32: el acuerdo con float32 es del 99,64 % en fp16, 97,48 % en yd-q8mf16 y 96,14 % en int16.
- La variante int16 es notablemente mas lenta (4,5 items/s frente a 36,1 items/s en fp16) y esta orientada a NPU.
- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial en servicios en red puede obligar a liberar el codigo fuente del servicio; revisar antes de producción.
- El autor no publica los grafos float32 de referencia, solo las variantes cuantizadas.
- No se detallan sesgos del modelo original ni limitaciones por idioma (no aplica), pero al ser un detector entrenado en coco, su rendimiento en dominios distintos puede degradarse.
- Riesgo de alucinacion no aplica en el sentido de texto, pero si puede producir detecciones falsas positivas en imagenes fuera de distribucion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion externa de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo-nas-s-ONNX
- Modelo original: https://github.com/ultralytics/assets/releases/latest/download/yolo_nas_s.pt
- ONNX Runtime: https://onnxruntime.ai/
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases
