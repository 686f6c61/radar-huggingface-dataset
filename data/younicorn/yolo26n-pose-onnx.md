# Younicorn/yolo26n-pose-ONNX

## Resumen

yolo26n-pose-ONNX es un repositorio de grafos ONNX exportados a partir del modelo `yolo26n-pose.pt` de Ultralytics, orientado a la deteccion de puntos clave (keypoint detection) sobre personas. Lo publica el usuario Younicorn en Hugging Face y su proposito es ofrecer el modelo en formatos listos para inferencia en cualquier runtime compatible con ONNX (Python, C++, C#, transformers.js, ONNX Runtime Web), sin necesidad de disponer del framework original de Ultralytics.

El repositorio agrupa dos precisiones (`fp32` y `fp16`) en una misma estructura de directorios (`onnx/{component}_{precision}.onnx`), con los pesos externos en ficheros `*.onnx_data` adyacentes. La variante `fp32` ocupa 13 MB y la `fp16` 7 MB, lo que lo hace adecuado para despliegues ligeros en GPU de consumo, CPU e incluso navegador mediante WebGPU o WASM.

Su relevancia actual radica en la portabilidad: al estar en ONNX, el modelo se integra en pipelines heterogeneos y en aplicaciones web sin depender de PyTorch, con una fidelidad declarada del 91,46 % en `fp16` respecto al grafo `fp32` de referencia sobre el conjunto coco-pose.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (grafo ONNX derivado de `yolo26n-pose.pt` de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | `fp32` y `fp16` (no se listan variantes int8; el autor indica que las variantes que perdian calidad o no aportaban se eliminaron) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna ni el proceso de entrenamiento del modelo original. Se trata de una exportacion a ONNX del checkpoint `yolo26n-pose.pt` publicado por Ultralytics, con la tarea de deteccion de puntos clave sobre personas (pipeline `keypoint-detection`). La nomenclatura `n` corresponde a la variante nano de la familia YOLO, coherente con los tamanos de fichero reportados (13 MB en `fp32` y 7 MB en `fp16`).

No se proporcionan datos sobre el numero de tokens, composicion del dataset, ni si hubo tecnicas de ajuste como RLHF o DPO (no aplicables a un modelo de vision). La unica innovacion tecnica destacable documentada es la exportacion multi-precision con pesos externos, que permite cargar el grafo en ONNX Runtime con distintos proveedores de ejecucion (CUDA, CPU, WebGPU, WASM). El autor advierte que en navegador, WebGPU y WASM requieren `onnxruntime-web` 1.30 o superior, y que la importacion `onnxruntime-web/webgpu` es la que expone el proveedor WebGPU actualizado; con la importacion clasica `onnxruntime-web`, algunos grafos `fp16` producen salidas incorrectas.

## Capacidades

- Deteccion de puntos clave (keypoints) sobre personas en imagenes, tarea principal del pipeline `keypoint-detection`.
- Inferencia en multiples entornos: Python, C++, C#, transformers.js y navegador.
- Ejecucion en GPU (CUDA), CPU, WebGPU y WASM segun la precision.
- Dos precisiones disponibles (`fp32` y `fp16`) con fidelidad medida frente al grafo `fp32` de referencia.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, por tratarse de un modelo de vision.

## Casos de uso

- Analisis de postura en aplicaciones deportivas: el modelo puede estimar los puntos clave del cuerpo en imagenes o fotogramas de video para calcular angulos articulares y detectar posturas incorrectas, gracias a su tamano reducido (7-13 MB) y a la posibilidad de ejecutarse en tiempo real en GPU de consumo.
- Monitorizacion ergonomica en puestos de trabajo: integrado en un pipeline de camara con ONNX Runtime, permite estimar la postura del trabajador y generar alertas cuando se detectan posturas de riesgo, sin depender de PyTorch.
- Aplicaciones web de estimacion de pose en el navegador: usando `onnxruntime-web` 1.30 o superior con el proveedor WebGPU (o WASM como alternativa), el modelo puede ejecutarse en cliente sin enviar imagenes a un servidor, lo que reduce latencia y mejora la privacidad.
- Control por gestos o interaccion corporal: los keypoints permiten mapear movimientos del cuerpo a acciones de interfaz en aplicaciones de realidad aumentada o instalaciones interactivas, aprovechando la inferencia en CPU o GPU segun el hardware disponible.
- Analisis de video para seguridad y prevencion de caidas: el modelo puede procesarse por fotograma en un servidor con GPU (por ejemplo, una RTX 4070 Ti, donde el autor reporta 47,2 imagenes/s en `fp32` y 42,0 imagenes/s en `fp16`) para detectar caidas o comportamientos anomalos.
- Prototipado rapido en entornos sin Python: al ser ONNX con pesos externos, puede cargarse directamente desde C++, C# o transformers.js, lo que facilita integrarlo en aplicaciones de escritorio o moviles existentes sin reescribir el stack en Python.
- Evaluacion y comparacion de precisión en pipelines de vision: la disponibilidad de `fp32` como referencia y `fp16` con fidelidad medida (91,46 % en coco-pose) permite a los equipos decidir el compromiso entre tamano, velocidad y calidad en su despliegue concreto.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad, memoria y fidelidad realizadas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. No se reportan resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K, etc.), que no aplican a un modelo de vision.

| Precision | Tamano | Ejecucion | Fidelidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp32` | 13 MB | GPU, CPU, WebGPU, WASM | referencia (float32) | 47,2 imagenes/s (GPU) | 285 MB |
| `fp16` | 7 MB | GPU, CPU, WebGPU, WASM | 91,46 % en coco-pose | 42,0 imagenes/s (GPU) | 315 MB |

Notas del autor: la fidelidad se mide como similitud coseno de las salidas frente al grafo `fp32` sobre entradas reales (1 = identico); la memoria corresponde al proceso en carga ligera (lotes mayores o el pool de memoria por defecto de ONNX Runtime consumen mas); el tamano es lo que carga un programa (un decoder fusionado o su par dividido, no ambos). Las celdas vacias de velocidad o memoria no se midieron en las condiciones propias de esa precision.

## Requisitos de hardware

- VRAM estimada para inferencia: el autor reporta 285 MB de memoria de proceso en `fp32` y 315 MB en `fp16` en carga ligera; no se detalla el desglose de VRAM dedicada.
- GPU recomendadas: el autor midio sobre una NVIDIA RTX 4070 Ti (12 GB); no se especifican otras GPU recomendadas.
- Cabe en GPU de consumo: si, dado el tamano del grafo (13 MB en `fp32`, 7 MB en `fp16`) y el consumo de memoria reportado; no se detallan modelos concretos de GPU de consumo mas alla de la RTX 4070 Ti usada en las mediciones.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), ONNX Runtime Web con proveedores WebGPU y WASM (`onnxruntime-web` 1.30 o superior para WebGPU y WASM), y proveedor CUDA en GPU.
- Latencia y throughput estimados: 47,2 imagenes/s en `fp32` y 42,0 imagenes/s en `fp16` sobre RTX 4070 Ti con ONNX Runtime 1.29; no se reportan cifras de latencia ni throughput en CPU.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia estructural, el propio autor indica que este repositorio deriva de `yolo26n-pose.pt` de Ultralytics, pero no se ofrecen metricas de ese checkpoint original ni de alternativas de la misma categoria.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26n-pose-ONNX | no disponible | no aplica | 47,2 img/s (`fp32`), 42,0 img/s (`fp16`) en RTX 4070 Ti; fidelidad `fp16` 91,46 % | AGPL-3.0 | Hugging Face (ONNX) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada.
- Riesgo de alucinacion: no aplica en el sentido habitual de modelos de lenguaje; en vision, el riesgo es de detecciones o keypoints erroneos, sin datos publicados sobre tasas de error por escenario.
- Limitaciones de contexto o idioma: no aplica (modelo de vision sin componente linguistico); no se documenta el rango de condiciones de imagen (resolucion, iluminacion, oclusion) bajo el que el modelo mantiene su calidad.
- Restricciones de licencia: AGPL-3.0, la misma del checkpoint original de Ultralytics. Es una licencia copyleft fuerte que impone obligaciones de liberacion de codigo en caso de distribucion o de uso en red, lo que puede condicionar el uso comercial en productos propietarios; conviene revisar el cumplimiento antes de integrarlo en produccion.
- Caveats para produccion: el autor advierte que en navegador, con la importacion clasica `onnxruntime-web`, algunos grafos `fp16` producen salidas incorrectas; es necesario usar `onnxruntime-web/webgpu` 1.30 o superior para WebGPU. Las mediciones de memoria corresponden a carga ligera y pueden aumentar con lotes mayores o con el pool de memoria por defecto de ONNX Runtime. Las variantes que perdian calidad o no aportaban se eliminaron, por lo que no hay cuantizaciones int8 disponibles en el repositorio. El repo figura con 0.0 GB de tamano en la ficha de Hugging Face, lo que puede indicar que los pesos externos no estan contabilizados en esa cifra o que el contenido es minimo; conviene verificar la integridad de los ficheros `*.onnx_data` al descargar.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26n-pose-ONNX
- Checkpoint original de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26n-pose.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases/latest
- ONNX Runtime: https://onnxruntime.ai/
- ONNX Runtime Web: https://onnxruntime.ai/docs/tutorials/web/
