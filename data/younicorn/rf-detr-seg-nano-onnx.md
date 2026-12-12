# Younicorn/rf-detr-seg-nano-ONNX

## Resumen
rf-detr-seg-nano-ONNX es una distribucion en formato ONNX del modelo Roboflow/rf-detr-seg-nano, un detector y segmentador de objetos desarrollado por Roboflow. El repositorio lo publica el usuario Younicorn y su aportacion principal no es un modelo nuevo, sino un conjunto de grafos ONNX del mismo modelo en multiples precisiones numericas, empaquetados en un unico repositorio con la convencion de nombres `onnx/{component}_{precision}.onnx` y pesos externos en ficheros `*.onnx_data`.

El modelo base pertenece a la familia RF-DETR, una arquitectura de deteccion basada en transformers (DETR) con capacidad de segmentacion de instancias, en su variante de menor tamano ("nano"). Al estar exportado a ONNX, puede cargarse desde cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js), lo que facilita su despliegue fuera del ecosistema PyTorch.

La relevancia de esta publicacion es practica: ofrece alternativas cuantizadas que van desde los 62 MB de `fp16` hasta los 21 MB de `yd-q4sf16`, con niveles de fidelidad respecto al grafo float32 documentados de forma explicita. Esto permite elegir un compromiso entre calidad y tamano segun el hardware objetivo, desde GPU y WebGPU hasta NPU y CPU. El repositorio ocupa 0,3 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo DETR (RF-DETR) con segmentacion de instancias; exportado a grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | fp16, int16 (A16W8), int8 (W8A8), q8 (int8 dinamico), q8f16, yd-q4mf16, yd-q4sf16, yd-q4xf16, yd-q8mf16, yd-q8xf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento
El modelo base Roboflow/rf-detr-seg-nano es un detector-segmentador de objetos de la familia RF-DETR, que sigue el paradigma de los transformers tipo DETR: prediccion de conjuntos de objetos y mascaras mediante atencion, en lugar de los enfoques clasicos basados en anclas y supresion no maxima. La variante "nano" corresponde al escalon de menor capacidad de la familia. No se dispone de informacion sobre el numero de parametros, el volumen de datos de entrenamiento ni el proceso de ajuste (por ejemplo, RLHF no aplica en un modelo de vision).

La contribucion de este repositorio es la exportacion y cuantizacion a ONNX. Se publican diez grafos con distintas precisiones, cada uno con su tamano y su fidelidad medida respecto al grafo float32 de referencia (similitud coseno de las salidas sobre entradas reales). Las variantes que perdian calidad fueron descartadas y no se listan; los grafos float32 de referencia no se publican. Las variantes "yd" (Youni Dynamic) aplican esquemas de cuantizacion dinamica con precision media efectiva entre 4,5 y 9,0 bits y computo en float16.

## Capacidades
- Deteccion de objetos en imagenes: localizacion y clasificacion de instancias mediante el grafo ONNX.
- Segmentacion de instancias: generacion de mascaras por objeto, segun indica el nombre del modelo base (`seg`).
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js.
- Despliegue en GPU, WebGPU, NPU, TensorRT, CPU y WebAssembly segun la precision elegida.
- Seleccion de precision en tiempo de despliegue con fidelidad documentada respecto a float32.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje, por tratarse de un modelo de vision.

## Casos de uso
- Deteccion y segmentacion en el navegador: las variantes `q8f16` y `yd-q4*f16` estan pensadas para WebGPU y wasm, lo que permite ejecutar el modelo en cliente sin backend dedicado.
- Procesamiento en dispositivos de borde con NPU: las variantes `int16` e `int8` estan orientadas a NPU, adecuadas para sistemas embebidos o hardware con acelerador neuronal.
- Inferencia en CPU sin GPU: las variantes `q8` (33 MB) y las `yd-q4*` (21-24 MB) permiten ejecutar el modelo en servidores sin acelerador, con fidelidad de 0,93-0,95 respecto a float32.
- Integracion en pipelines en C++ o C#: al ser ONNX, el modelo se carga directamente en aplicaciones nativas sin dependencia de PyTorch, util en sistemas de inspeccion industrial o vision por computador embebida.
- Prototipado rapido y evaluacion: el repositorio agrupa todas las precisiones, lo que facilita comparar calidad y tamano en un mismo entorno antes de fijar una variante para produccion.
- Despliegue con TensorRT: la variante `int8` esta indicada para TensorRT, apropiada para maximizar throughput en GPU en tareas de segmentacion a gran escala.
- Aplicaciones de analitica de imagen con requisitos de baja latencia en GPU: las variantes `fp16` y `q8f16` ofrecen alta fidelidad (0,991 y 0,951) con tamanos de 62 MB y 35 MB.

## Benchmarks y rendimiento
La model card no publica metricas de tarea (mAP, IoU u otras) sobre datasets de deteccion o segmentacion. Solo documenta fidelidad respecto al grafo float32 y tamanos. Las columnas de velocidad y VRAM aparecen vacias en la tabla original.

| Precision | Tamano | Plataforma | Fidelidad a float32 |
|---|---|---|---|
| fp16 | 62 MB | GPU, WebGPU | 0,991 |
| int16 | 38 MB | NPU | 0,959 |
| int8 | 38 MB | NPU, TensorRT, CPU | 0,914 |
| q8 | 33 MB | CPU | 0,948 |
| q8f16 | 35 MB | GPU, wasm | 0,951 |
| yd-q4mf16 | 22 MB | GPU, CPU, wasm | 0,930 |
| yd-q4sf16 | 21 MB | GPU, CPU, wasm | 0,933 |
| yd-q4xf16 | 24 MB | GPU, CPU, wasm | 0,942 |
| yd-q8mf16 | 35 MB | GPU, CPU, wasm | 0,976 |
| yd-q8xf16 | 37 MB | GPU, CPU, wasm | 0,956 |

Las mediciones se realizaron en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA, salvo las precisiones exclusivas de CPU. No se han publicado resultados de benchmarks de tarea en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible de forma numerica; los tamanos de grafo van de 21 MB a 62 MB, por lo que el modelo es muy ligero en memoria.
- GPU: medido en una RTX 4070 Ti (12 GB); las variantes `fp16` y `q8f16` estan indicadas para GPU y WebGPU.
- Cabe holgadamente en cualquier GPU de consumo actual dado su tamano; tambien en NPU (`int16`, `int8`), TensorRT (`int8`), CPU (`q8`, variantes `yd`) y wasm.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js; TensorRT para la variante `int8`.
- Latencia y throughput: no disponibles; la model card deja vacias las columnas de velocidad y VRAM.

## Comparativa con modelos similares
No se dispone de datos de rendimiento de tarea del modelo base ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| Younicorn/rf-detr-seg-nano-ONNX | no disponible | no aplica | Apache 2.0 | ONNX (multiples precisiones) |
| Roboflow/rf-detr-seg-nano (base) | no disponible | no aplica | Apache 2.0 | PyTorch (presumiblemente) |
| Alternativas de deteccion/segmentacion | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- El repositorio no incluye los grafos float32 de referencia, solo las versiones cuantizadas; la fidelidad se mide contra un grafo no publicado.
- Las variantes de menor precision (`int8` con 0,914 y las `yd-q4*` con 0,930-0,942) introducen desviaciones medibles respecto a float32 que pueden afectar a la calidad de deteccion o segmentacion en produccion.
- No se publican metricas de tarea (mAP, IoU) ni velocidad ni consumo de VRAM, lo que limita la evaluacion previa al despliegue.
- El modelo base es de vision; no procesa lenguaje ni admite tool calling ni razonamiento multi-paso.
- No se documentan sesgos, composicion del dataset de entrenamiento ni limitaciones de idioma (no aplica en sentido estricto, pero se desconoce la cobertura de dominios visuales).
- Riesgo de alucinacion en el sentido de detecciones falsas o mascaras imprecisas: no cuantificado en la informacion disponible.
- Licencia Apache 2.0 heredada del modelo base, que permite uso comercial; conviene verificar las condiciones del modelo original de Roboflow.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; sin validacion de la comunidad.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Younicorn/rf-detr-seg-nano-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-seg-nano
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
