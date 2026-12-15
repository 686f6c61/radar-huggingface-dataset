# Younicorn/rtdetr-x-ONNX

## Resumen

rtdetr-x-ONNX es un repositorio de grafos ONNX derivados del modelo RT-DETR-X de Ultralytics, un detector de objetos en tiempo real basado en la arquitectura RT-DETR (Real-Time Detection Transformer). Lo publica el usuario Younicorn y su funcion principal es ofrecer el modelo en formatos ONNX cuantizados listos para ejecutarse en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, WebGPU, WASM, etc.), sin necesidad de depender del framework original de Ultralytics.

El repositorio agrupa varias precisiones en un solo lugar, con los pesos externos almacenados junto a cada grafo (`*.onnx_data`). El autor ha medido calidad y rendimiento en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29, descartando las variantes que perdian calidad o no aportaban ventajas. El tamano total del repositorio es de 0,6 GB y la licencia es AGPL-3.0, heredada del modelo original.

Es relevante porque facilita el despliegue de un detector de objetos transformer en entornos de produccion con restricciones de runtime, incluyendo navegador y dispositivos sin GPU dedicada, manteniendo una fidelidad alta respecto al grafo float32 de referencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR (Real-Time Detection Transformer), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16 (float16 pesos y computo), int16 (activaciones int16, pesos int8, A16W8) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Precisiones publicadas segun la model card:

| Precision | Tamano | Plataformas | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp16 | 133 MB | GPU, CPU, WebGPU, WASM | detection coco-val: F1 66,85 %; agreement 99,37 % | 31,1 imagenes/s (GPU) | 491 MB |
| int16 | 236 MB | NPU, CPU, WebNN, WASM | detection coco-val: F1 67,05 %; agreement 98,48 % | no disponible | no disponible |

## Arquitectura y entrenamiento

El modelo subyacente es RT-DETR-X, un detector de objetos de la familia RT-DETR (Real-Time Detection Transformer) publicado por Ultralytics. RT-DETR combina un backbone convolucional con un decoder transformer para producir predicciones de cajas y clases sin necesidad de supresion no maxima (NMS) posterior, lo que simplifica el pipeline de inferencia. El repositorio no contiene el modelo original en PyTorch, sino sus grafos exportados a ONNX en distintas precisiones.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes, ni sobre procesos de ajuste fino o alineacion. La model card unicamente documenta el proceso de exportacion, las precisiones disponibles y las mediciones realizadas en el hardware indicado. Los grafos float32 de referencia no se publican; las precisiones fp16 e int16 se construyen a partir de ellos y se evaluan por similitud coseno de salidas y por F1 en COCO val.

## Capacidades

- Deteccion de objetos en imagenes: devuelve cajas delimitadoras y clases sobre entradas de imagen.
- Inferencia en tiempo real: 31,1 imagenes/s en GPU con la variante fp16 (medido en RTX 4070 Ti).
- Ejecucion multiplataforma via ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, NPU, WebNN.
- Cuantizacion A16W8 (int16) orientada a CPU, NPU y WebNN.
- Compatibilidad con el ecosistema ONNX Runtime sin dependencias de Ultralytics.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes, al ser un modelo puramente de vision por computador.

## Casos de uso

- Deteccion de objetos en aplicaciones web: el grafo fp16 puede cargarse con transformers.js u ONNX Runtime Web sobre WebGPU o WASM, permitiendo deteccion en el navegador sin backend dedicado y con 133 MB de peso.
- Vigilancia y analitica de video en servidor: con 31,1 imagenes/s en una RTX 4070 Ti, el modelo fp16 es adecuado para procesar varios flujos de camara en tiempo real en una unica GPU de gama media.
- Despliegue en dispositivos edge con NPU: la variante int16 (A16W8) esta pensada para NPU, CPU y WebNN, lo que permite ejecutar deteccion en hardware de bajo consumo sin GPU dedicada.
- Pipelines de C++ o C# en produccion industrial: al ser grafos ONNX con pesos externos, se integran directamente en aplicaciones nativas mediante ONNX Runtime sin portar el framework de entrenamiento.
- Prototipado rapido en Python: cualquier programa con `onnxruntime` puede cargar el grafo y obtener detecciones, util para validar casos de uso antes de invertir en optimizacion.
- Sistemas de conteo y localizacion de objetos en imagenes fijas: la salida del detector sirve para tareas de inventario, control de calidad o analisis de escenas, aprovechando la fidelidad del 99,37 % respecto al grafo float32 en fp16.
- Integracion en aplicaciones de escritorio o moviles con runtime ONNX: el formato unico y los pesos externos simplifican el empaquetado del modelo junto al binario.

## Benchmarks y rendimiento

Datos publicados en la model card (medidos en RTX 4070 Ti 12 GB e Intel i7-8700K con ONNX Runtime 1.29):

| Precision | Metrica | Valor |
|---|---|---|
| fp16 | detection coco-val F1 | 66,85 % |
| fp16 | agreement con float32 | 99,37 % |
| fp16 | velocidad GPU | 31,1 imagenes/s |
| fp16 | memoria en carga ligera | 491 MB |
| int16 | detection coco-val F1 | 67,05 % |
| int16 | agreement con float32 | 98,48 % |

No se han publicado resultados de benchmarks adicionales (por ejemplo, mAP detallado por clase o latencias por imagen) en la informacion disponible. Tampoco hay comparativas con otros detectores en la model card.

## Requisitos de hardware

- VRAM estimada: 491 MB en carga ligera para fp16 segun la medicion del autor; el consumo real aumenta con el tamano de batch y con el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: el autor midio con una NVIDIA RTX 4070 Ti (12 GB); cualquier GPU con soporte CUDA y al menos 1 GB de VRAM libre deberia poder ejecutar la variante fp16.
- Cabe en GPU de consumo: si, la variante fp16 ocupa 133 MB en disco y 491 MB en memoria en carga ligera, por lo que es viable en GPU de gama media y baja.
- Ejecucion en CPU: soportada para fp16 y, de forma especifica, para int16 (A16W8), orientada a NPU, CPU, WebNN y WASM.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU, WASM, WebNN y NPU.
- Latencia y throughput: 31,1 imagenes/s en GPU con fp16; no se publican cifras de latencia ni throughput para int16 ni para CPU.

## Comparativa con modelos similares

| Modelo | Tipo | Formato | Precisiones | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rtdetr-x-ONNX | RT-DETR-X exportado | ONNX | fp16, int16 | AGPL-3.0 | Hugging Face (Younicorn/rtdetr-x-ONNX) |
| RT-DETR-X original (Ultralytics) | RT-DETR-X | PyTorch (.pt) | float32 | AGPL-3.0 | GitHub Ultralytics assets |
| Otros detectores ONNX (YOLO, etc.) | CNN | ONNX | multiples | depende del modelo | no disponible en la informacion proporcionada |

No se dispone de datos comparativos de rendimiento con otros detectores en la informacion proporcionada. La comparativa se limita a formato, precisiones y licencia.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso en productos o servicios en red puede requerir publicar el codigo fuente. Es un caveat importante para uso comercial cerrado.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir las mediciones de fidelidad desde el repositorio.
- La memoria de 491 MB corresponde a una carga ligera; con batches mayores o el pool por defecto de ONNX Runtime el consumo crece y puede superar lo indicado.
- No se documentan sesgos del modelo; al ser un detector entrenado sobre COCO, su rendimiento fuera de las clases de ese dataset es incierto.
- Riesgo de falsos positivos y negativos inherente a la deteccion: el F1 de 66,85 % en COCO val implica margen de error apreciable en escenas complejas.
- No hay informacion sobre idiomas, contexto ni capacidades de texto porque el modelo es exclusivamente de vision.
- El repositorio tiene 39 descargas y 0 likes en el momento de la consulta; es un artefacto reciente y poco validado por la comunidad.
- El autor indica que las variantes que perdian calidad o no aportaban ventajas fueron eliminadas, pero no detalla cuales ni con que criterio.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/rtdetr-x-ONNX
- Modelo original RT-DETR-X (Ultralytics assets): https://github.com/ultralytics/assets/releases/latest/download/rtdetr-x.pt
