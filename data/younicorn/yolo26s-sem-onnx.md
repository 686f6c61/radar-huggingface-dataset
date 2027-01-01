# Younicorn/yolo26s-sem-ONNX

## Resumen

`yolo26s-sem-ONNX` es un paquete de grafos ONNX derivados del modelo de segmentacion semantica `yolo26s-sem.pt` publicado por Ultralytics. El repositorio, subido por el usuario Younicorn, convierte un unico checkpoint en artefactos portables de inferencia en dos precisiones (`fp32` y `fp16`), con pesos externos separados, de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) pueda cargarlos sin depender del stack de Ultralytics.

La relevancia practica esta en la portabilidad: los grafos `fp16` ocupan 13 MB, mantienen una fidelidad del 99,91 % respecto al grafo float32 y alcanzan 54,2 imagenes/s en una RTX 4070 Ti, lo que permite ejecutar segmentacion semantica tanto en GPU de servidor como en GPU de consumo, WebGPU y WASM en navegador. No se trata de un modelo con pesos nuevos, sino de una redistribucion optimizada del modelo original de Ultralytics, con licencia AGPL-3.0 heredada.

El repositorio registra 99 descargas y 0 likes en el momento de la consulta, y su tamano es de 0,0 GB, lo que sugiere que los pesos externos no estan incluidos o no se reportan en la ficha de Hugging Face. No hay model card sobre datos de entrenamiento, idiomas ni evaluaciones propias mas alla de las mediciones de precision y velocidad del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (red de deteccion/segmentacion tipo YOLO, variante `yolo26s-sem`), exportada a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | `fp32` y `fp16` (no se listan variantes int8; las variantes que perdian calidad o no aportaban nada fueron eliminadas) |
| Idiomas soportados | no disponible (modelo de imagen, sin entrada de texto) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX, con pesos externos `*.onnx_data`; nombres del tipo `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna ni el proceso de entrenamiento del modelo base. Lo que si se documenta es que los grafos ONNX se derivan de `yolo26s-sem.pt`, un checkpoint de segmentacion semantica publicado en el canal de releases de assets de Ultralytics, y que se exportan por componente y precision: cada archivo sigue el patron `onnx/{component}_{precision}.onnx`, acompanado de su fichero de pesos externos `*.onnx_data`. El calculo se realiza en float32 en el grafo `fp32` y en float16 en el grafo `fp16`.

No hay informacion sobre volumen de datos de entrenamiento, composicion del dataset, uso de tecnicas como RLHF o DPO (poco habituales en vision), ni innovaciones tecnicas del modelo subyacente. El unico dato tecnico adicional es operativo: la autoria advierte que en navegador, WebGPU y WASM requieren onnxruntime-web 1.30 o superior, y que el import plano de `onnxruntime-web` mantiene el proveedor WebGPU antiguo, con el que algunos grafos `fp16` producen salidas incorrectas; para WebGPU hay que importar `onnxruntime-web/webgpu` y crear la sesion con `executionProviders: ["webgpu"]`.

## Capacidades

- Segmentacion semantica de imagenes (pipeline `image-segmentation`): el modelo produce una mascara por clase sobre la imagen de entrada.
- Inferencia en GPU, CPU, WebGPU y WASM mediante ONNX Runtime, lo que cubre despliegue en servidor, escritorio y navegador.
- Dos niveles de precision intercambiables: `fp32` como referencia exacta y `fp16` con fidelidad del 0,999 respecto a float32.
- Integracion con cualquier lenguaje con bindings de ONNX Runtime: Python, C++, C# y transformers.js.
- No se documentan capacidades multimodales adicionales como texto, audio, tool calling, agentes o modo de razonamiento; el modelo es exclusivamente de vision.

## Casos de uso

- Segmentacion de imagenes en el navegador: cargando el grafo `fp16` con onnxruntime-web 1.30 y el proveedor WebGPU, se puede segmentar una imagen del usuario del lado cliente sin enviar datos a un servidor, lo que funciona para aplicaciones de edicion, privacidad reforzada o herramientas educativas.
- Procesado por lotes en servidor con GPU: con 54,2 imagenes/s en una RTX 4070 Ti, el grafo `fp16` permite anotar automaticamente grandes volumenes de imagenes (por ejemplo, catalogos de producto o imagenes medicas) en pipelines de vision que ya usan ONNX Runtime.
- Despliegue en entornos sin Python o sin PyTorch: al ser ONNX puro, se puede integrar en aplicaciones C# (.NET, WPF) o C++ (aplicaciones nativas, sistemas embebidos con ONNX Runtime), donde no es viable instalar el stack de Ultralytics.
- Inferencia en CPU con reduccion de huella: el grafo `fp16` pesa 13 MB y el `fp32` 25 MB, con un consumo de proceso medido de 417 MB en carga ligera, lo que permite ejecutarlo en servidores sin GPU o en entornos contenedorizados con memoria limitada.
- Prototipado en WASM: el soporte de WASM permite ejecutar la segmentacion en entornos sin WebGPU (navegadores antiguos, Node.js), util para pruebas y herramientas internas.
- Referencia de fidelidad para comparar exportaciones: el grafo `fp32` se publica explicitamente como referencia, lo que sirve para validar conversiones propias a otras precisiones o formatos midiendo la similitud coseno de las salidas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (mIoU en Cityscapes, ADE20K, etc.) en la informacion disponible. El autor solo reporta mediciones internas de precision y velocidad, realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Fidelidad a float32 | Velocidad | Memoria de proceso |
|---|---|---|---|---|---|
| `fp32` | 25 MB | GPU, CPU, WebGPU, WASM | referencia | 51,0 imagenes/s (GPU) | 435 MB |
| `fp16` | 13 MB | GPU, CPU, WebGPU, WASM | 0,999 (99,91 % en vision coco-sem) | 54,2 imagenes/s (GPU) | 417 MB |

La memoria indicada corresponde al proceso en carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas. Las celdas de velocidad y memoria no medidas en las condiciones propias de cada precision se dejan vacias en la tabla original.

## Requisitos de hardware

- VRAM estimada: no se publica cifra de VRAM; el consumo total del proceso medido es de 435 MB (`fp32`) y 417 MB (`fp16`) en carga ligera, lo que sugiere que caben en cualquier GPU de consumo actual.
- GPU recomendadas: la medicion se hizo en una NVIDIA RTX 4070 Ti (12 GB); no se documentan pruebas en A100, H100, RTX 4090 ni otras tarjetas.
- GPU de consumo: encaja con holgura en tarjetas consumer gracias a sus 13-25 MB de pesos y algo menos de 0,5 GB de proceso.
- Opciones de despliegue: ONNX Runtime (CUDA, CPU, WebGPU, WASM), onnxruntime-web 1.30 o superior para navegador, transformers.js, y cualquier binding de ONNX Runtime en Python, C++ o C#.
- Latencia y throughput: 51,0 imagenes/s en `fp32` y 54,2 imagenes/s en `fp16` sobre RTX 4070 Ti con ONNX Runtime 1.29. No hay datos de latencia en CPU ni de throughput en WASM.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada (no se incluyen resultados de otras variantes YOLO, ni de modelos de segmentacion como SAM o Mask R-CNN). La unica referencia disponible es el propio checkpoint origen `yolo26s-sem.pt` de Ultralytics, del que este repositorio es una exportacion ONNX, por lo que la comparativa se limita al formato y la portabilidad:

| Modelo | Formato | Precisiones | Licencia | Disponibilidad |
|---|---|---|---|---|
| `yolo26s-sem-ONNX` | ONNX con pesos externos | `fp32`, `fp16` | AGPL-3.0 | Hugging Face (99 descargas) |
| `yolo26s-sem.pt` (Ultralytics) | PyTorch `.pt` | no disponible | AGPL-3.0 | Releases de assets de Ultralytics |

## Limitaciones y advertencias

- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial en productos distribuidos o expuestos como servicio en red puede obligar a liberar el codigo fuente derivado. Hay que revisar el cumplimiento antes de integrarlo en produccion.
- El repositorio no documenta sesgos, dominio de entrenamiento ni clases soportadas por el modelo de segmentacion semantica; no se puede evaluar su comportamiento fuera de las condiciones previstas por Ultralytics.
- Riesgo de alucinacion en el sentido de segmentaciones incorrectas: al ser un modelo de vision, puede producir mascaras erroneas en imagenes fuera de distribucion; no hay evaluacion publicada de mIoU que acote ese riesgo.
- No hay informacion sobre idiomas ni sobre entradas de texto; el modelo no procesa lenguaje.
- Advertencia tecnica de navegador: con el import plano de `onnxruntime-web`, algunos grafos `fp16` dan salidas incorrectas en WebGPU; es obligatorio usar `onnxruntime-web/webgpu` 1.30 o superior.
- El tamano del repositorio se reporta como 0,0 GB, por lo que los pesos externos `*.onnx_data` pueden no estar disponibles en el repositorio de Hugging Face; conviene verificar la descarga antes de integrarlo.
- Las mediciones de velocidad y memoria corresponden a un unico equipo (RTX 4070 Ti e i7-8700K) y a una carga ligera; no deben extrapolarse sin validacion propia.
- El modelo base no ha sido auditado en la informacion disponible; la autoria del paquete ONNX es un usuario individual (Younicorn) y no Ultralytics.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Younicorn/yolo26s-sem-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26s-sem.pt
- ONNX Runtime: https://onnxruntime.ai/
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
