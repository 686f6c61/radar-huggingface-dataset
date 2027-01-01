# Younicorn/yolo-world-l-ONNX

## Resumen

YOLO-World L ONNX es un paquete de grafos ONNX exportados a partir del modelo de deteccion de objetos de vocabulario abierto YOLOv8L-WorldV2 de Ultralytics, publicado por el usuario Younicorn. El repositorio empaqueta en un unico lugar distintas precisiones (`fp32`, `fp16` e `int16`) de los componentes del modelo (detector y decodificador, con pesos externos en ficheros `*.onnx_data`), de modo que cualquier programa con ONNX Runtime pueda cargarlos directamente sin depender de PyTorch.

El modelo resuelve deteccion de objetos abierta: detecta categorias definidas por texto en lugar de limitarse a un conjunto cerrado de clases, lo que lo hace util para pipelines donde las clases cambian segun el dominio. La relevancia de este repositorio concreto reside en la cuantizacion: la variante `int16` (activaciones int16, pesos int8, A16W8) ocupa 48 MB y mantiene una fidelidad coseno de 1.000 frente al grafo float32 en entradas reales, con un F1 en COCO val de 67.76 %. La variante `fp16` baja a 94 MB con F1 67.61 %. El proyecto se publica bajo licencia AGPL-3.0, la misma del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO-World v2 (detector de objetos de vocabulario abierto, backbone y detector YOLOv8-large) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16 + pesos int8, A16W8) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

Tabla de precisiones publicada por el autor:

| Precision | Tamano | Ejecuta en | Calidad | Fidelidad a fp32 | Velocidad | Memoria |
|---|---|---|---|---|---|---|
| fp32 | 188 MB | GPU, CPU, WebGPU, WASM | COCO val: F1 67.55 % | referencia | 37.9 imagenes/s (GPU) | 675 MB |
| fp16 | 94 MB | GPU, CPU, WebGPU, WASM | COCO val: F1 67.61 %; agreement 99.72 % | 1.000 | 34.6 imagenes/s (GPU) | 445 MB |
| int16 | 48 MB | NPU, CPU, WebNN, WASM | COCO val: F1 67.76 %; agreement 97.49 % | 1.000 | no disponible | no disponible |

Medidas tomadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29; la GPU con CUDA y la CPU para las precisiones pensadas para ella.

## Arquitectura y entrenamiento

El modelo subyacente es YOLOv8L-WorldV2, un detector YOLO-large con capacidad de vocabulario abierto (deteccion guiada por texto) en su version v2 de la linea YOLO-World de Ultralytics. Este repositorio no entrena el modelo: exporta a ONNX el fichero `yolov8l-worldv2.pt` oficial y lo convierte a tres precisiones, con los componentes separados por fichero (`onnx/{componente}_{precision}.onnx`) y los pesos externos al lado.

El autor indica que las variantes que perdian calidad o no aportaban beneficio fueron eliminadas y no se listan; el grafo float32 se publica como referencia de construccion de las demas. No se detallan en la informacion disponible el numero de tokens ni la composicion del dataset de entrenamiento, ni si hubo tecnicas de ajuste como RLHF (no aplica a un modelo de vision) o destilacion.

## Capacidades

- Deteccion de objetos de vocabulario abierto: las clases se especifican por texto, no solo las clases fijas de COCO.
- Exportacion en tres precisiones (fp32, fp16, int16) con fidelidad verificada frente al grafo float32.
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js y navegador.
- Soporte de inferencia en GPU (CUDA), CPU, WebGPU, WASM, WebNN y NPU segun la precision.
- Compatibilidad con `onnxruntime-web` 1.30 o superior para WebGPU; la importacion simple `onnxruntime-web` mantiene el proveedor WebGPU antiguo y puede dar salidas incorrectas con algunos grafos fp16.
- No dispone de capacidades de lenguaje, razonamiento textual, tool calling ni agentes.

## Casos de uso

- Deteccion en el navegador: las variantes fp16 (94 MB) y fp32 pueden ejecutarse con el proveedor WebGPU de ONNX Runtime 1.30+ importando `onnxruntime-web/webgpu`; la int16 (48 MB) permite inferencia en WASM o NPU en dispositivos sin GPU dedicada.
- Sistemas de vigilancia o conteo con clases definidas por el operador: al ser un modelo de vocabulario abierto, se pueden cambiar las categorias (personas, vehiculos, animales) sin reentrenar el detector, integrarlo en un servicio de ONNX Runtime y desplegar la precision que quepa en el hardware del sitio.
- Automatizacion industrial en el borde (edge): la variante int16 de 48 MB, con fidelidad coseno 1.000 y agreement 97.49 % frente al grafo float32, es adecuada para inspeccion de piezas en dispositivos con NPU o CPU.
- Integracion en aplicaciones C# o C++ de escritorio: los grafos ONNX se cargan con las API nativas de ONNX Runtime sin dependencia de PyTorch, lo que simplifica la distribucion en productos Windows o Linux.
- Pipelines de analisis de imagenes por lotes en servidor: con fp32/fp16 en CUDA se logran 37.9 y 34.6 imagenes/s en una RTX 4070 Ti, suficiente para procesado offline de conjuntos de imagenes con un consumo de memoria de 675 MB y 445 MB respectivamente.
- Prototipado rapido de demos web: la version fp16 con WebGPU permite cargar el modelo en una pagina sin backend y mostrar detecciones en tiempo real, util para validar casos de uso antes de montar un servicio en produccion.

## Benchmarks y rendimiento

| Metrica | fp32 | fp16 | int16 |
|---|---|---|---|
| Deteccion COCO-val (F1) | 67.55 % | 67.61 % | 67.76 % |
| Agreement con COCO-val | no disponible | 99.72 % | 97.49 % |
| Fidelidad coseno frente a fp32 | 1.000 (referencia) | 1.000 | 1.000 |
| Velocidad (RTX 4070 Ti) | 37.9 imagenes/s | 34.6 imagenes/s | no disponible |
| Memoria del proceso | 675 MB | 445 MB | no disponible |
| Tamano en disco | 188 MB | 94 MB | 48 MB |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y en un Intel i7-8700K con ONNX Runtime 1.29; la memoria corresponde a una carga ligera (un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen mas).

## Requisitos de hardware

- VRAM estimada: 675 MB para fp32, 445 MB para fp16, entornos mas reducidos para int16 (no medido).
- GPU recomendadas: cualquier GPU con CUDA; las medidas publicadas usan una RTX 4070 Ti.
- Cabe en GPU de consumo: si, con amplio margen; incluso las variantes fp32 y fp16 son aptas para tarjetas de gama media y baja, y la int16 para NPU, CPU y WebNN.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; WebGPU o WASM en navegador con `onnxruntime-web` 1.30 o posterior; WebNN para NPU.
- Latencia y throughput: 37.9 imagenes/s (fp32) y 34.6 imagenes/s (fp16) en RTX 4070 Ti; no hay datos de latencia ni velocidad para int16 en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| YOLO-World L ONNX (este) | no disponible | no aplica | AGPL-3.0 | ONNX (fp32, fp16, int16) | Hugging Face, 160 descargas |
| yolov8l-worldv2.pt (Ultralytics, original) | no disponible | no aplica | AGPL-3.0 | PyTorch (.pt) | Repositorio de assets de Ultralytics |
| Otros exportes ONNX de YOLO-World | no disponible | no aplica | segun autor | ONNX | no disponible |

No se dispone de resultados comparativos de otros modelos en la informacion proporcionada; solo los F1 frente a COCO-val del propio repositorio (67.55-67.76 %).

## Limitaciones y advertencias

- Licencia AGPL-3.0: obliga a compartir el codigo fuente de las obras derivadas y puede ser incompatible con el uso comercial cerrado; conviene revisar las condiciones antes de integrarlo en productos propietarios.
- La variante int16 solo se ha validado en NPU, CPU, WebNN y WASM; WebGPU no aparece en su columna de ejecucion, por lo que no se garantiza su funcionamiento en ese proveedor.
- En navegador, con el proveedor WebGPU antiguo de `onnxruntime-web` (importacion sin `/webgpu`), algunos grafos fp16 producen salidas erroneas; es necesario usar `onnxruntime-web/webgpu` 1.30 o posterior.
- La memoria y velocidad medidas corresponden a una carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se facilitan datos sobre sesgos, tasa de alucinacion (no aplica al ser un detector), idiomas soportados ni parametros totales.
- El agreement de int16 frente a COCO-val baja al 97.49 % frente al 99.72 % de fp16; en aplicaciones sensibles a falsos positivos o negativos puede ser preferible fp16 o fp32.
- El repositorio no documenta el proceso de exportacion de ONNX ni los comandos para reproducirlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Younicorn/yolo-world-l-ONNX
- Modelo original (Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolov8l-worldv2.pt
- Documentacion de ONNX Runtime: https://onnxruntime.ai
- ONNX Runtime Web: https://www.npmjs.com/package/onnxruntime-web
- Repositorio de Ultralytics: https://github.com/ultralytics/ultralytics
