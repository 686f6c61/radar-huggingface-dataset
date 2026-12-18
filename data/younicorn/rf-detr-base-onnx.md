# Younicorn/rf-detr-base-ONNX

## Resumen

rf-detr-base-ONNX es una coleccion de grafos ONNX cuantizados del modelo de deteccion de objetos Roboflow/rf-detr-base, publicada por el usuario Younicorn. El repositorio ofrece el mismo detector en cuatro precisiones (fp32, fp16, int16 y q8), todas en un unico espacio con pesos externos (`*.onnx_data`), de modo que cualquier programa que use ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlas directamente. El modelo base es RF-DETR en su variante base, un detector de objetos de tipo transformer (DETR) desarrollado por Roboflow.

La relevancia de esta publicacion es practica: permite desplegar el detector en entornos muy distintos sin reentrenar ni reconvertir, desde GPU con CUDA hasta CPU, WebGPU, WASM, WebNN o NPU. Las precisiones mas bajas reducen el tamano del grafo de 108 MB (fp32) a 30 MB (q8) y la memoria del proceso de 653 MB a 188 MB, con una fidelidad respecto a float32 de 0,977 en q8 y 0,980 en int16 segun las mediciones del autor. El repositorio ocupa 0,5 GB y se distribuye bajo licencia Apache 2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos tipo transformer (DETR), base de Roboflow/rf-detr-base; exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp32, fp16, int16 (activaciones int16, pesos int8; A16W8) y q8 (int8 dinamico en pesos y activaciones) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es Roboflow/rf-detr-base, un detector de objetos basado en arquitectura transformer (familia DETR) que produce cajas y clases directamente sin necesidad de postprocesado NMS. Esta publicacion no entrena un modelo nuevo: exporta el modelo base a ONNX y genera variantes cuantizadas por componente (`onnx/{component}_{precision}.onnx`), con los pesos externos almacenados junto a cada grafo. El autor indica que las variantes que perdian calidad o no aportaban ganancia fueron eliminadas y no se listan; el grafo float32 se publica como referencia.

No se dispone de datos sobre el numero de tokens, la composicion del dataset de entrenamiento ni el uso de tecnicas de ajuste como RLHF o DPO, ya que se trata de un modelo de vision y la informacion proporcionada no los incluye. La innovacion destacable de esta publicacion es la cuantizacion sistematica con medicion de fidelidad: la similitud coseno de las salidas frente al grafo float32 es de 1,000 en fp16, 0,980 en int16 y 0,977 en q8.

## Capacidades

- Deteccion de objetos en imagenes: salida de cajas delimitadoras y clases mediante el pipeline `object-detection`.
- Ejecucion multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU, WASM, WebNN y NPU.
- Precisiones seleccionables segun el hardware: fp32 y fp16 para GPU, CPU, WebGPU y WASM; int16 para NPU, CPU, WebNN y WASM; q8 para CPU y WASM.
- Soporte en navegador con onnxruntime-web 1.30 o superior; para WebGPU se recomienda importar `onnxruntime-web/webgpu` y crear la sesion con `executionProviders: ["webgpu"]`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision.

## Casos de uso

- Deteccion de objetos en el navegador: cargando el grafo q8 o fp16 con onnxruntime-web y WASM o WebGPU, se puede ejecutar la deteccion en cliente sin servidor, util para aplicaciones web que procesan imagenes localmente por privacidad.
- Vigilancia y analitica de video en edge: el grafo int16 (36 MB) esta pensado para NPU, CPU y WebNN, lo que permite desplegar deteccion en dispositivos con aceleradores de bajo consumo.
- Procesamiento por lotes en CPU: con q8 (30 MB y 188 MB de memoria de proceso) se puede ejecutar deteccion en servidores sin GPU, a unas 2,4 ejecuciones por segundo segun la medicion del autor en un Intel i7-8700K.
- Integracion en aplicaciones de escritorio o moviles con C++ o C#: los grafos ONNX se cargan directamente con ONNX Runtime, sin dependencias de frameworks de deep learning completos.
- Prototipado y evaluacion de RF-DETR: el grafo fp32 de referencia (108 MB) permite verificar resultados antes de adoptar una precision cuantizada en produccion.
- Pipelines de vision en servidores con GPU: fp16 (55 MB) mantiene fidelidad 1,000 respecto a float32 y alcanza 80,7 ejecuciones por segundo en una RTX 4070 Ti, adecuado para flujos de analisis de imagenes de alta cadencia.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad, memoria y fidelidad en una NVIDIA RTX 4070 Ti (12 GB) con CUDA y un Intel i7-8700K, usando ONNX Runtime 1.29. Una ejecucion corresponde a una llamada de todos los componentes sobre entradas grabadas. No se publican resultados de benchmarks estandar de deteccion (COCO mAP, etc.) en la informacion disponible.

| Precision | Tamano | Plataformas | Fidelidad a fp32 (similitud coseno) | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 108 MB | GPU, CPU, WebGPU, WASM | referencia | 79,4 ejecuciones/s (GPU) | 653 MB |
| fp16 | 55 MB | GPU, CPU, WebGPU, WASM | 1,000 | 80,7 ejecuciones/s (GPU) | 421 MB |
| int16 | 36 MB | NPU, CPU, WebNN, WASM | 0,980 | no disponible | no disponible |
| q8 | 30 MB | CPU, WASM | 0,977 | 2,4 ejecuciones/s (CPU) | 188 MB |

## Requisitos de hardware

- VRAM: no se indica VRAM especifica; el autor mide memoria del proceso completo (653 MB en fp32, 421 MB en fp16, 188 MB en q8) bajo carga ligera. Un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor valida con una NVIDIA RTX 4070 Ti (12 GB) mediante CUDA; por el tamano de los grafos, cualquier GPU consumer con soporte CUDA deberia poder ejecutarlos.
- Cabe en GPU consumer: si, con fp32 (108 MB) o fp16 (55 MB), y tambien en CPU, WASM y WebGPU sin GPU dedicada.
- Opciones de despliegue: ONNX Runtime en Python, C++, C# y transformers.js; onnxruntime-web 1.30 o superior para navegador (WASM y WebGPU); WebNN y NPU para int16.
- Latencia y throughput: 79,4 ejecuciones/s en fp32 y 80,7 en fp16 sobre RTX 4070 Ti; 2,4 ejecuciones/s en q8 sobre Intel i7-8700K. No hay datos de int16.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, las cuatro precisiones del propio repositorio permiten comparar coste y fidelidad:

| Variante | Tamano | Fidelidad a fp32 | Plataformas | Licencia |
|---|---|---|---|---|
| fp32 | 108 MB | referencia | GPU, CPU, WebGPU, WASM | Apache 2.0 |
| fp16 | 55 MB | 1,000 | GPU, CPU, WebGPU, WASM | Apache 2.0 |
| int16 | 36 MB | 0,980 | NPU, CPU, WebNN, WASM | Apache 2.0 |
| q8 | 30 MB | 0,977 | CPU, WASM | Apache 2.0 |

## Limitaciones y advertencias

- Es un modelo de deteccion de objetos: no genera texto ni procesa lenguaje, por lo que no sirve para tareas de razonamiento, codigo o conversacion.
- La cuantizacion introduce perdida de fidelidad: 0,980 en int16 y 0,977 en q8 respecto a float32; para aplicaciones sensibles a la precision conviene validar con el grafo fp32.
- En navegador, la importacion simple de `onnxruntime-web` mantiene el proveedor WebGPU antiguo, con el que algunos grafos fp16 producen salidas incorrectas; es necesario onnxruntime-web 1.30 o superior y, para WebGPU, importar `onnxruntime-web/webgpu`.
- Las mediciones de velocidad y memoria son del autor en un hardware concreto y bajo carga ligera; no deben extrapolarse sin volver a medir.
- No se han publicado datos de sesgos, tasas de error por clase ni comportamiento en dominios distintos al de entrenamiento del modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Roboflow/rf-detr-base, de la que se hereda.
- No se especifican los idiomas ni el dataset de entrenamiento, por lo que no se puede evaluar el rendimiento en clases o escenas fuera de la distribucion original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/rf-detr-base-ONNX
- Modelo base: https://huggingface.co/Roboflow/rf-detr-base
