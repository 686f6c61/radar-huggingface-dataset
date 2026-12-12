# Younicorn/rf-detr-seg-large-ONNX

## Resumen

rf-detr-seg-large-ONNX es una distribucion en formato ONNX del modelo Roboflow/rf-detr-seg-large, un detector-segmentador de objetos basado en la arquitectura RF-DETR (Real-Time Detection Transformer) desarrollada por Roboflow. Este repositorio, publicado por el usuario Younicorn, no entrena un modelo nuevo: empaqueta los grafos ONNX del modelo original en multiples precisiones dentro de un unico repositorio, con los pesos externos almacenados junto a cada grafo (`*.onnx_data`).

El interes practico del repositorio reside en la variedad de precisiones disponibles (fp16, int16, int8, q4f16, q8, q8f16 y cinco variantes propietarias "Youni Dynamic" entre 4,5 y 9,0 bits), lo que permite elegir un compromiso entre fidelidad numerica respecto a float32, tamano del grafo y hardware de destino (GPU, NPU, CPU, WebGPU, wasm). Los tamanos van de 23 MB a 66 MB, lo que lo hace apto para despliegues en el borde y en navegador.

La relevancia actual es la de un artefacto de despliegue: cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los grafos directamente, sin necesidad de convertir el modelo desde PyTorch. La licencia Apache 2.0 heredada del modelo base facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), tarea de deteccion y segmentacion de objetos |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q4f16, q8 (int8 dinamico), q8f16, yd-q4mf16 (4,85 bits medios), yd-q4sf16 (4,5 bits medios), yd-q4xf16 (5,3 bits medios), yd-q8mf16 (8,4 bits medios), yd-q8xf16 (9,0 bits medios) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente, Roboflow/rf-detr-seg-large, pertenece a la familia RF-DETR, un detector transformer en tiempo real orientado a deteccion y segmentacion de objetos. Este repositorio no aporta informacion sobre el numero de parametros, los datos de entrenamiento, el numero de tokens de imagen vistos ni si hubo etapas de ajuste fino especificas; la model card solo documenta el proceso de exportacion a ONNX y las metricas de fidelidad de cada precision.

La innovacion tecnica del repositorio es el proceso de cuantizacion y validacion: cada variante se evalua midiendo la similitud coseno de sus salidas respecto al grafo float32 de referencia sobre entradas reales (1 = identico). Las variantes que perdian calidad se descartaron y no se publican. Las variantes "Youni Dynamic" aplican una cuantizacion de precision mixta por capa, con medias de 4,5 a 9,0 bits, y estan pensadas para ejecutarse en GPU, CPU y wasm, con soporte de WebGPU cuando ninguna operacion MatMul queda a 8 bits. Los grafos float32 de referencia no se publican.

## Capacidades

- Deteccion de objetos y segmentacion de instancias sobre imagenes, heredadas del modelo base RF-DETR.
- Inferencia en tiempo real con grafos ligeros (23-66 MB) aptos para dispositivos con recursos limitados.
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Soporte de aceleracion en GPU (CUDA), NPU, CPU, WebGPU y wasm segun la precision elegida.
- Precisiones de 8 bits (int8, q8, q8f16) para despliegue en CPU y TensorRT.
- Precisiones de 4 bits (q4f16, yd-q4mf16, yd-q4sf16) para minimizar el tamano en GPU y WebGPU.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues: es un modelo puramente visual.

## Casos de uso

- Deteccion de objetos en el navegador: las variantes q4f16, q8f16 y yd-*f16 se ejecutan con WebGPU o wasm via transformers.js, lo que permite procesar video o imagenes del cliente sin enviar datos al servidor.
- Segmentacion en dispositivos de borde: los grafos de 23-42 MB caben en NPU y CPU de dispositivos embebidos, utiles para inspeccion visual en fabrica o agricultura de precision.
- Procesamiento por lotes en servidor con GPU: la variante fp16 (66 MB, fidelidad 0,993) ofrece un resultado casi identico a float32 para pipelines de analisis de imagenes a gran escala.
- Moderacion de contenido visual: la deteccion y segmentacion de instancias permite localizar objetos concretos en imagenes subidas por usuarios antes de aplicar reglas de negocio.
- Analisis de imagenes satelitales o de dron: el bajo coste de inferencia permite procesar tiles de imagen en CPU o GPU de forma economica, con la precision int8 o q8 para entornos sin acelerador.
- Automatizacion de inventario y logistica: la segmentacion de instancias facilita contar y localizar productos en estanterias o cintas transportadoras mediante un grafo ONNX integrado en el sistema de vision existente.
- Integracion en aplicaciones .NET o C++: al ser ONNX puro, se puede cargar desde ONNX Runtime en C# o C++ sin dependencias de PyTorch, lo que simplifica el despliegue en entornos corporativos.

## Benchmarks y rendimiento

La model card solo publica la fidelidad de cada precision respecto al grafo float32 (similitud coseno sobre entradas reales). No se incluyen resultados de mAP, IoU ni otras metricas de la tarea, ni cifras de velocidad o VRAM (las columnas correspondientes estan vacias).

| Precision | Tamano | Hardware | Fidelidad a float32 |
|---|---|---|---|
| fp16 | 66 MB | GPU, WebGPU | 0,993 |
| int16 | 42 MB | NPU | 0,970 |
| int8 | 42 MB | NPU, TensorRT, CPU | 0,921 |
| q4f16 | 23 MB | GPU, WebGPU | 0,936 |
| q8 | 36 MB | CPU | 0,958 |
| q8f16 | 38 MB | GPU, wasm | 0,956 |
| yd-q4mf16 | 24 MB | GPU, CPU, wasm | 0,919 |
| yd-q4sf16 | 23 MB | GPU, CPU, wasm | 0,916 |
| yd-q4xf16 | 26 MB | GPU, CPU, wasm | 0,945 |
| yd-q8mf16 | 38 MB | GPU, CPU, wasm | 0,993 |
| yd-q8xf16 | 40 MB | GPU, CPU, wasm | 0,984 |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones exclusivas de CPU.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; los grafos ocupan entre 23 MB y 66 MB, por lo que la huella de pesos es minima y el consumo dominante sera el de las activaciones y el tamano de imagen de entrada.
- GPU recomendadas: cualquier GPU con soporte CUDA para las variantes fp16, q4f16, q8f16 e yd-*; la RTX 4070 Ti (12 GB) es la referencia de medida. Para WebGPU, cualquier GPU integrada o dedicada compatible con el navegador.
- Cabe en GPU de consumo: si, con amplio margen, dado el tamano de los grafos.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; TensorRT para int8; ejecucion en NPU para int16 e int8; wasm para q8f16 y yd-*.
- Latencia y throughput: no disponibles; la model card no publica cifras de velocidad.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base ni de alternativas en la informacion proporcionada, por lo que no es posible una comparativa cuantitativa fiable. Como referencia estructural, este repositorio se diferencia de una simple exportacion ONNX por incluir once precisiones en un mismo artefacto y por documentar la fidelidad numerica de cada una frente a float32. Cualquier comparacion con otros detectores (por ejemplo, variantes de YOLO o DETR) requeriria metricas de tarea (mAP, IoU) que no se han publicado aqui.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni razonamiento multi-paso; cualquier uso conversacional es ajeno a su proposito.
- La fidelidad se mide solo respecto a float32; no se garantiza que el modelo base mantenga su calidad de deteccion y segmentacion en cada precision, especialmente en int8 (0,921) y en las variantes de 4 bits (0,916-0,945).
- Los grafos float32 de referencia no se publican, lo que impide reproducir la validacion de fidelidad sin acceso al modelo original.
- No se documentan sesgos del modelo base ni limitaciones por tipo de imagen, dominio o resolucion de entrada.
- La licencia Apache 2.0 permite uso comercial, pero se hereda del modelo base Roboflow/rf-detr-seg-large; conviene verificar las condiciones del repositorio original.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia: no hay evidencia de uso en produccion ni validacion independiente.
- Al ser una redistribucion de terceros, la trazabilidad del proceso de exportacion y cuantizacion depende unicamente de la documentacion del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-large-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-large
- ONNX Runtime: https://onnxruntime.ai/
- transformers.js: https://github.com/huggingface/transformers.js
