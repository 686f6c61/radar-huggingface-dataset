# Younicorn/rf-detr-large-ONNX

## Resumen

`Younicorn/rf-detr-large-ONNX` es un paquete de grafos ONNX cuantizados del modelo de deteccion de objetos `Roboflow/rf-detr-large` (RF-DETR, Real-Time Detection Transformer). Lo publica el usuario Younicorn con licencia Apache 2.0 y contiene, en un unico repositorio, todas las precisiones disponibles bajo la ruta `onnx/{component}_{precision}.onnx`, con los pesos externos en ficheros `*.onnx_data` adyacentes. El repositorio ocupa 0,7 GB y se actualizo el 31 de diciembre de 2026.

El problema que resuelve es el despliegue multiplataforma de un detector de objetos de alta calidad sin depender de PyTorch: cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargar los grafos directamente, y en navegador funcionan tanto WebGPU como WASM (con onnxruntime-web 1.30 o superior). La aportacion principal es la matriz de precisiones medida y validada frente al grafo float32 de referencia, con metricas de fidelidad (similitud coseno), velocidad y memoria, lo que permite elegir el compromiso calidad/coste adecuado a cada hardware.

No se dispone de informacion sobre la arquitectura interna, el numero de parametros, los datos de entrenamiento ni la longitud de contexto: la model card solo describe el empaquetado ONNX y sus variantes de cuantizacion. Para todos esos datos se indica "no disponible" en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Roboflow/rf-detr-large, familia RF-DETR, detection transformer; no se detalla en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (tarea de vision: deteccion de objetos sobre imagen) |
| Tipos de cuantizacion | fp32, fp16, int16 (A16W8: activaciones int16, pesos int8), int8 (estatico W8A8), q8 (dinamico int8) |
| Idiomas soportados | no disponible (no aplica a la tarea; la model card no declara idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX con pesos externos (`onnx/{component}_{precision}.onnx` + `*.onnx_data`) |

Variantes de precision publicadas, segun la model card (medidas en una NVIDIA RTX 4070 Ti de 12 GB y un Intel i7-8700K con ONNX Runtime 1.29; la fidelidad es la similitud coseno de las salidas frente al grafo float32 sobre entradas reales):

| Precision | Tamano | Ejecuta en | Fidelidad (vs float32) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 122 MB | GPU, CPU, WebGPU, WASM | referencia | 67,7 runs/s (GPU) | 803 MB |
| fp16 | 62 MB | GPU, CPU, WebGPU, WASM | 0,985 | 71,4 runs/s (GPU) | 497 MB |
| int16 | 40 MB | NPU, CPU, WebNN, WASM | 0,996 | no medida | no medida |
| int8 | 40 MB | NPU, TensorRT, CPU, WebNN, WASM | 0,928 | 2,2 runs/s (CPU) | 227 MB |
| q8 | 34 MB | CPU, WASM | 0,964 | 1,7 runs/s | 252 MB |

Notas de la model card sobre esta tabla: la memoria corresponde al proceso con carga ligera (un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen mas); el tamano es lo que carga un programa (un decodificador fusionado o su par dividido, no ambos); las celdas vacias de velocidad o memoria no se midieron en esas condiciones; una "run" es una llamada de todos los componentes sobre entradas grabadas. Las variantes que perdian calidad o no aportaban nada se eliminaron.

## Arquitectura y entrenamiento

La model card no documenta la arquitectura del modelo original: solo indica que se trata de grafos ONNX derivados de `Roboflow/rf-detr-large` y clasificados en la pipeline `object-detection`. No se especifican mecanismos de atencion, cabezas de deteccion, backbone, numero de capas ni componentes concretos. Lo unico verificable es la estructura del paquete: un grafo por componente y precision, con pesos externos en ficheros `*.onnx_data`, y la existencia de un decodificador fusionado o su par dividido (la model card menciona "merged decoder, or its split pair").

Tampoco hay informacion sobre datos de entrenamiento (numero de tokens, composicion del dataset, resolucion de las imagenes), ni sobre si el modelo original se entreno con RLHF, DPO o cualquier otro esquema. No hay innovaciones tecnicas documentadas mas alla del propio proceso de exportacion y cuantizacion a ONNX, para el que se declara que las variantes defectuosas o sin ganancia se descartaron y que se publica el grafo float32 de referencia a partir del cual se construyen las demas.

## Capacidades

- Deteccion de objetos sobre imagenes: es la unica capacidad declarada por la pipeline (`object-detection`).
- Exportacion y ejecucion en ONNX Runtime desde Python, C++, C# y transformers.js.
- Ejecucion en GPU CUDA (articulos fp32 y fp16), en NPU y TensorRT (int16 e int8), en WebNN (int16 e int8) y en CPU y WASM (todas las precisiones listadas).
- Ejecucion en navegador via WebGPU (proveedor WebGPU de ONNX Runtime, importando `onnxruntime-web/webgpu` 1.30 o superior) y via WASM.
- Soporte de cuantizacion dinamica (q8), estatica W8A8 (int8) y A16W8 (int16) como alternativas al float32 y float16.
- Soporte de tool calling / function calling: no disponible (no documentado; la model card no menciona interfaz textual).
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision generativa, audio: no disponibles.

## Casos de uso

- Deteccion de objetos en navegador sin backend GPU dedicado: los grafos `q8` (34 MB, 1,7 runs/s en CPU) e `int8` (2,2 runs/s en CPU) caben en un entorno WASM y se cargan desde cualquier pagina mediante onnxruntime-web; el grafo `fp32` y el `fp16` son opcion cuando hay WebGPU 1.30 disponible, con 67,7 y 71,4 runs/s respectivamente en la RTX 4070 Ti de referencia.
- Servicio de inferencia en servidor con CUDA: el grafo `fp16` (62 MB, fidelidad 0,985 respecto a float32, 71,4 runs/s en GPU) reduce a la mitad el peso y el consumo de memoria frente a `fp32` (803 MB frente a 497 MB) manteniendo velocidad igual o superior, lo que sirve para despliegues con muchas peticiones paralelas.
- Despliegue en chip o NPU de borde: las variantes `int16` (40 MB, fidelidad 0,996, la mas alta tras float16) e `int8` (40 MB, fidelidad 0,928) estan pensadas para NPU, TensorRT, WebNN y WASM, lo que permite llevar el detector a dispositivos de baja memoria que no ejecutan CUDA.
- Procesamiento por lotes en CPU de bajo presupuesto: con `int8` o `q8` la memoria de proceso baja a 227 MB y 252 MB respectivamente, por lo que es viable procesar imagenes en servidor sin GPU siempre que el throughput de 1,7 a 2,2 runs/s sea suficiente para el volumen de trabajo.
- Integracion en aplicaciones .NET o C++ existentes: al publicarse como grafos ONNX con pesos externos, se cargan con las APIs de ONNX Runtime para C# y C++ sin incorporar un runtime de PyTorch al binario, lo que simplifica el empaquetado y la distribucion.
- Pipeline mixto con seleccion dinamica de precision: los ficheros de los cinco niveles de cuantizacion conviven en el mismo repositorio, de modo que un mismo codigo puede elegir `fp16` en GPU y `q8` en CPU o WASM segun el hardware detectado en tiempo de ejecucion.
- Prototipado en modelos rapidos de deteccion con requisito de licencia permisiva: la licencia Apache 2.0 heredada de `Roboflow/rf-detr-large` permite uso comercial e integracion en productos propietarios, siempre que se cumplan las condiciones de atribucion de dicha licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks sobre conjuntos de datos (COCO, LVIS u otros) en la informacion disponible; no hay valores de mAP, precision o recall. Los unicos datos numericos publicados son los de la tabla de precisiones de la model card, reproducidos aqui como rendimiento medido en la RTX 4070 Ti de 12 GB con ONNX Runtime 1.29:

| Precision | Fidelidad coseno vs fp32 | Velocidad GPU | Velocidad CPU | Memoria de proceso | Tamano en disco |
|---|---|---|---|---|---|
| fp32 | referencia | 67,7 runs/s | no medida | 803 MB | 122 MB |
| fp16 | 0,985 | 71,4 runs/s | no medida | 497 MB | 62 MB |
| int16 | 0,996 | no medida | no medida | no medida | 40 MB |
| int8 | 0,928 | no medida | 2,2 runs/s | 227 MB | 40 MB |
| q8 | 0,964 | no medida | 1,7 runs/s | 252 MB | 34 MB |

Nota metodologica de la model card: la fidelidad se calcula como similitud coseno de las salidas del grafo cuantizado frente a las del grafo float32 sobre entradas reales (1 significa identico), y una "run" equivale a una llamada de todos los componentes del grafo sobre entradas grabadas.

## Requisitos de hardware

- Memoria: el grafo `fp32` consume 803 MB de proceso con carga ligera y el `fp16` 497 MB; las variantes `int8` y `q8` bajan a 227 MB y 252 MB. Son cifras de la RTX 4070 Ti con ONNX Runtime 1.29 y pool de memoria por defecto; lotes mayores o el pool por defecto incrementan el consumo.
- GPU de referencia en las mediciones: NVIDIA RTX 4070 Ti de 12 GB, junto con un Intel i7-8700K para las precisiones destinadas a CPU.
- Los grafos `fp32` y `fp16` se ejecutan en GPU CUDA, CPU, WebGPU y WASM; `int16` en NPU, CPU, WebNN y WASM; `int8` en NPU, TensorRT, CPU, WebNN y WASM; `q8` en CPU y WASM.
- Cabe en GPU de consumo: con 40 MB (`int16`, `int8`) y 34 MB (`q8`) o 62 MB (`fp16`), el peso del modelo es trivial comparado con cualquier GPU de consumo actual; no se especifica una VRAM minima medida.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js); en navegador, WASM con cualquiera de los dos imports de `onnxruntime-web`, y WebGPU solo importando `onnxruntime-web/webgpu` 1.30 o superior (el import plano `onnxruntime-web` mantiene un proveedor WebGPU antiguo con el que algunos grafos `fp16` dan salidas incorrectas).
- Latencia y throughput: 67,7 runs/s (`fp32`) y 71,4 runs/s (`fp16`) en GPU; 2,2 runs/s (`int8`) y 1,7 runs/s (`q8`) en CPU. No hay datos de latencia en milisegundos ni para NPU, TensorRT o WebNN.

## Comparativa con modelos similares

No se dispone de informacion sobre modelos comparables dentro de la documentacion proporcionada, por lo que no se puede construir una tabla comparativa de parametros, contexto o rendimiento frente a alternativas de la misma categoria. La unica comparacion disponible es interna, entre las precisiones del propio paquete ONNX:

| Variante | Tamano | Fidelidad vs fp32 | Velocidad | Memoria | Licencia |
|---|---|---|---|---|---|
| Younicorn/rf-detr-large-ONNX (fp32) | 122 MB | referencia | 67,7 runs/s (GPU) | 803 MB | apache-2.0 |
| Younicorn/rf-detr-large-ONNX (fp16) | 62 MB | 0,985 | 71,4 runs/s (GPU) | 497 MB | apache-2.0 |
| Younicorn/rf-detr-large-ONNX (int16) | 40 MB | 0,996 | no medida | no medida | apache-2.0 |
| Younicorn/rf-detr-large-ONNX (int8) | 40 MB | 0,928 | 2,2 runs/s (CPU) | 227 MB | apache-2.0 |
| Younicorn/rf-detr-large-ONNX (q8) | 34 MB | 0,964 | 1,7 runs/s (CPU) | 252 MB | apache-2.0 |
| Roboflow/rf-detr-large (modelo base) | no disponible | no disponible | no disponible | no disponible | apache-2.0 |

## Limitaciones y advertencias

- No se publican metricas de calidad de deteccion (mAP u otras), por lo que no se puede cuantificar el impacto real de la cuantizacion en la precision de las cajas mas alla de la similitud coseno declarada.
- La fidelidad de `int8` estatica es la mas baja del paquete (0,928) y la de `fp16` es 0,985: conviene validar sobre el dominio propio antes de sustituir a float32 en produccion.
- En navegador, el import plano `onnxruntime-web` usa un proveedor WebGPU antiguo con el que algunos grafos `fp16` producen salidas incorrectas; es obligatorio importar `onnxruntime-web/webgpu` 1.30 o superior.
- Las mediciones de memoria corresponden a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas memoria.
- La model card no documenta sesgos, riesgos de alucinacion (no aplica a una tarea de deteccion, aunque si puede haber falsos positivos y negativos), limitaciones de idioma ni restricciones de contexto.
- No se indican parametros totales, arquitectura ni datos de entrenamiento, lo que dificulta estimar costes de adaptacion o fine-tuning.
- La licencia es Apache 2.0, heredada de `Roboflow/rf-detr-large`: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios, pero se recomienda revisar la licencia del modelo base antes de redistribuir.
- El repositorio tiene solo 122 descargas y 0 likes, sin senales de validacion por parte de la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/rf-detr-large-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-large
- Pagina de la tarea: https://huggingface.co/tasks/object-detection
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- No se han proporcionado otros enlaces (papers, blogs, repositorios de codigo o demos) en la informacion disponible.
