# Younicorn/yolo-world-s-ONNX

## Resumen

Younicorn/yolo-world-s-ONNX es un repositorio de grafos ONNX derivados de YOLO-World v2 en su variante small (yolov8s-worldv2), un modelo de deteccion de objetos de vocabulario abierto desarrollado originalmente por Ultralytics. El autor del repositorio, Younicorn, publica el modelo convertido a formato ONNX en varias precisiones (fp16, int16, q4f16 y q8f16) con el objetivo de facilitar su despliegue en entornos que no soportan PyTorch de forma nativa, como aplicaciones en C++, C#, WebGPU o transformers.js.

El modelo base YOLO-World combina un detector YOLOv8 con capacidad de texto abierto: en lugar de limitarse a un conjunto fijo de clases, acepta prompts textuales para detectar categorias arbitrarias. Esta conversion a ONNX no anade capacidades nuevas, sino que empaqueta el mismo modelo en un formato portable y cuantizado, con pesos externos almacenados junto a los grafos (`*.onnx_data`).

El repositorio es de tamano reducido (0,1 GB) y no cuenta con descargas ni likes en el momento de la consulta. La licencia AGPL-3.0 hereda las restricciones del modelo original de Ultralytics, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s con deteccion de vocabulario abierto (YOLO-World v2), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16, int16 (A16W8), q4f16, q8f16 |
| Idiomas soportados | no disponible (los prompts textuales dependen del encoder de texto subyacente) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una exportacion ONNX del checkpoint `yolov8s-worldv2.pt` publicado por Ultralytics. YOLO-World v2 es un detector de objetos de vocabulario abierto que combina el backbone y la cabeza de deteccion de YOLOv8 con un modulo de alineamiento vision-lenguaje, de modo que el detector puede recibir categorias definidas como texto en lugar de estar limitado a las clases de COCO. La variante "s" corresponde a la version small de la familia YOLOv8, la mas ligera de las que mantienen un equilibrio entre precision y velocidad.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un detector). La innovacion tecnica del repositorio es la conversion a ONNX en cuatro precisiones, con pesos externos, de modo que cualquier runtime de ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los grafos directamente. La model card indica que las variantes que perdian calidad fueron eliminadas y que los grafos float32 de referencia no se publican.

## Capacidades

- Deteccion de objetos de vocabulario abierto: acepta prompts textuales para definir las categorias a detectar.
- Deteccion sobre imagenes en tiempo real, con velocidades de 39,9 a 45,8 items/s segun la precision en una RTX 4070 Ti.
- Ejecucion en GPU, WebGPU, NPU y wasm segun la precision elegida.
- Integracion con cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js).
- No dispone de generacion de texto, razonamiento, codigo ni capacidades multimodales mas alla de la vision.
- No soporta tool calling ni razonamiento multi-paso.

## Casos de uso

- Deteccion de objetos en aplicaciones de escritorio en C# o C++: los grafos ONNX se cargan con ONNX Runtime sin necesidad de un entorno Python, lo que simplifica el despliegue en aplicaciones nativas de Windows.
- Deteccion en el navegador con transformers.js: las variantes fp16, q4f16 y q8f16 pueden ejecutarse en WebGPU, permitiendo inferencia en cliente sin servidor.
- Sistemas de vision en dispositivos con NPU: la variante int16 (A16W8) esta pensada para aceleradores de bajo consumo, con 5,5 items/s y 407 MB de VRAM.
- Prototipado rapido de pipelines de deteccion con categorias personalizadas: al ser de vocabulario abierto, permite probar clases nuevas sin reentrenar.
- Automatizacion de inspeccion visual en produccion: la precision q8f16 mantiene un 99,48 % de acuerdo con el grafo float32 y 44,7 items/s, adecuada para lineas de control de calidad.
- Despliegue en entornos embebidos o edge con wasm: la variante q8f16 esta marcada como compatible con wasm, lo que permite ejecucion en navegadores o runtimes ligeros.
- Investigacion en deteccion de vocabulario abierto: sirve como referencia cuantizada para comparar el impacto de la cuantizacion en la precision de deteccion.

## Benchmarks y rendimiento

Los datos de la model card se midieron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones solo para CPU.

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 26 MB | GPU, WebGPU | detection coco-val: f1 63,07 % · agreement 99,53 % | 39,9 items/s | 297 MB |
| int16 | 13 MB | NPU | detection coco-val: f1 64,57 % · agreement 96,18 % | 5,5 items/s | 407 MB |
| q4f16 | 26 MB | GPU, WebGPU | detection coco-val: f1 62,83 % · agreement 99,02 % | 45,8 items/s | 297 MB |
| q8f16 | 26 MB | GPU, wasm | detection coco-val: f1 62,99 % · agreement 99,48 % | 44,7 items/s | 297 MB |

El "agreement" mide la similitud coseno de las salidas respecto al grafo float32 en entradas reales (1 = identico). No se han publicado resultados comparativos con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 297 MB en las variantes fp16, q4f16 y q8f16; 407 MB en int16.
- GPU recomendadas: cualquier GPU con soporte CUDA o WebGPU; las mediciones se hicieron en una RTX 4070 Ti.
- Cabe en cualquier GPU de consumo actual, incluidas las de gama baja, dado el reducido consumo de VRAM.
- La variante int16 esta orientada a NPU y solo alcanza 5,5 items/s.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; la variante q8f16 es compatible con wasm.
- Throughput estimado: entre 39,9 y 45,8 items/s en GPU; 5,5 items/s en NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/yolo-world-s-ONNX | no disponible | no aplica | f1 62,83-64,57 % en coco-val | AGPL-3.0 | ONNX en HF |
| yolov8s-worldv2 (Ultralytics) | no disponible | no aplica | no disponible | AGPL-3.0 | PyTorch en GitHub |
| Otros detectores de vocabulario abierto | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a la licencia y el formato de distribucion.

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: el uso en productos propietarios o servicios en red puede obligar a liberar el codigo fuente, lo que limita su adopcion comercial.
- No hay informacion sobre sesgos del modelo base ni sobre el rendimiento en dominios distintos de COCO.
- Riesgo de detecciones erroneas en categorias poco representadas en el vocabulario del encoder de texto.
- La variante int16 pierde calidad (96,18 % de acuerdo con float32 frente a 99,53 % en fp16) y es mucho mas lenta (5,5 items/s).
- El repositorio no tiene descargas ni validacion de la comunidad; conviene verificar la integridad de los grafos antes de usarlos en produccion.
- No se publican los grafos float32 de referencia, lo que dificulta reproducir las mediciones de calidad.
- No hay informacion sobre los idiomas soportados en los prompts textuales.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo-world-s-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolov8s-worldv2.pt
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
