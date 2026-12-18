# Younicorn/yolo26x-pose-ONNX

## Resumen

yolo26x-pose-ONNX es un repositorio de grafos ONNX exportados a partir del modelo YOLO26x-Pose de Ultralytics, orientado a la deteccion de puntos clave (keypoint detection) sobre personas. Lo publica el usuario Younicorn en Hugging Face y su proposito es ofrecer el modelo en formato ONNX listo para ejecutarse en cualquier runtime compatible (ONNX Runtime en Python, C++, C#, transformers.js, WebGPU o WASM en navegador) sin depender del framework original.

El repositorio incluye dos precisiones: fp32 (232 MB) y fp16 (117 MB), con pesos externos en ficheros `*.onnx_data`. La motivacion principal es la portabilidad: el mismo grafo se ejecuta en GPU, CPU, WebGPU y WASM, lo que facilita el despliegue en entornos muy diversos. La licencia es AGPL-3.0, heredada del modelo original de Ultralytics.

Es relevante para desarrolladores que necesitan estimacion de pose humana en produccion o en el navegador con un modelo de codigo abierto, aunque la licencia AGPL impone obligaciones importantes en caso de uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26x-Pose (detector de objetos con cabeza de keypoints, familia YOLO de Ultralytics); exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | fp32 y fp16 |
| Idiomas soportados | no disponible (no aplica; modelo de vision) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es un YOLO26x-Pose de Ultralytics, es decir, un detector de la familia YOLO con una cabeza adicional de estimacion de puntos clave sobre las detecciones. El repositorio no entrena un modelo nuevo: exporta el checkpoint oficial `yolo26x-pose.pt` a grafos ONNX en dos precisiones. Cada grafo se organiza como `onnx/{component}_{precision}.onnx` con pesos externos adyacentes en ficheros `*.onnx_data`.

No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens (no aplica), ni sobre tecnicas de ajuste como RLHF o DPO. La unica innovacion tecnica destacable del repositorio es la exportacion multiplataforma: los grafos fp16 mantienen una fidelidad del 100,00 % respecto al grafo fp32 en la metrica coco-pose segun el autor, y son ejecutables tanto en ONNX Runtime con CUDA como en WebGPU y WASM.

## Capacidades

- Deteccion de personas y estimacion de puntos clave (keypoint detection) sobre cada deteccion.
- Ejecucion en GPU (CUDA), CPU, WebGPU y WASM mediante ONNX Runtime.
- Compatibilidad con onnxruntime-web 1.30 o superior para WebGPU; WASM funciona desde cualquiera de las dos importaciones.
- Uso directo desde Python, C++, C#, transformers.js y cualquier programa que cargue grafos ONNX.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (es un modelo de vision).
- No dispone de modo de razonamiento ni capacidades de audio.

## Casos de uso

- Analisis de video en el navegador: el grafo fp16 (117 MB) puede cargarse con onnxruntime-web y WebGPU para estimar poses en tiempo real sin backend, util en aplicaciones de fitness o rehabilitacion.
- Vigilancia de seguridad industrial: deteccion de posturas peligrosas o caidas en camaras con un pipeline ONNX Runtime en C++ sobre GPU CUDA.
- Deportes y biomecanica: extraccion de keypoints por fotograma para analizar tecnica de movimiento; el throughput medido de 34,8 imagenes/s en una RTX 4070 Ti permite procesar video a 30 fps.
- Aplicaciones de realidad aumentada: superposicion de elementos graficos sobre el cuerpo detectado en el cliente, aprovechando la ejecucion WASM o WebGPU.
- Control de acceso o conteo de personas con postura: integracion en sistemas embebidos o de escritorio via ONNX Runtime en CPU para cargas ligeras.
- Investigacion en vision por computador: uso del grafo fp32 como referencia reproducible para comparar tecnicas de cuantizacion o de exportacion.

## Benchmarks y rendimiento

El autor publica mediciones de velocidad, memoria y fidelidad en una NVIDIA RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 232 MB | GPU, CPU, WebGPU, WASM | referencia float32 | 34,3 imagenes/s (GPU) | 817 MB |
| fp16 | 117 MB | GPU, CPU, WebGPU, WASM | fidelidad 100,00 % en coco-pose | 34,8 imagenes/s (GPU) | 527 MB |

No se han publicado resultados de benchmarks estandar (mAP, AP de keypoints) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el proceso consume 817 MB en fp32 y 527 MB en fp16 con carga ligera; un batch mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: cualquier GPU con CUDA para ONNX Runtime; el autor midio en una RTX 4070 Ti. No se han publicado mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, con menos de 1 GB de memoria en carga ligera; es apto para cualquier GPU consumer moderna.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web con WebGPU o WASM (version 1.30 o superior para WebGPU), transformers.js.
- Latencia y throughput: 34,3 imagenes/s en fp32 y 34,8 imagenes/s en fp16 sobre RTX 4070 Ti. No se han publicado mediciones en CPU.

## Comparativa con modelos similares

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas concretas (por ejemplo, otros modelos de pose como YOLO-Pose de Ultralytics en PyTorch, MediaPipe Pose o OpenPose). No disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso en red o distribucion obliga a liberar el codigo fuente bajo la misma licencia; es una restriccion importante para uso comercial propietario.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de detecciones o keypoints erroneos en escenas con oclusion, poca luz o personas parcialmente visibles.
- En WebGPU, la importacion `onnxruntime-web` sin el sufijo `/webgpu` usa un proveedor antiguo que puede producir salidas incorrectas en algunos grafos fp16; es necesario importar `onnxruntime-web/webgpu` con la version 1.30 o superior.
- No se han publicado datos sobre sesgos del modelo ni sobre el dataset de entrenamiento.
- El repositorio no incluye informacion sobre parametros totales ni sobre el rendimiento en CPU, lo que dificulta dimensionar despliegues sin GPU.
- El modelo es de vision: no soporta texto, idiomas ni tareas de razonamiento.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26x-pose-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26x-pose.pt
