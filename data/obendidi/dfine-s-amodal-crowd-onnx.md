# obendidi/dfine-s-amodal-crowd-ONNX

## Resumen

D-FINE-S Amodal Crowd es un detector de objetos de una sola clase (persona) especializado en multitudes densas, desarrollado por el usuario obendidi y distribuido en formato ONNX. Se basa en la arquitectura D-FINE (Detection with Fine-grained Distribution Refinement), un detector transformer que refina iterativamente las distribuciones de coordenadas de las cajas, partiendo de los pesos COCO-only de D-FINE-S y con un ajuste fino sobre un conjunto de datos propio. Su particularidad es la detección "amodal": en lugar de dibujar cajas recortadas sobre la parte visible de una persona ocluida, predice la caja de cuerpo completo (de la cabeza a los pies), lo que mejora el seguimiento en escenas con solapamientos severos.

El modelo cuenta con 10,2 millones de parámetros y una resolución de entrada fija de 640×960 píxeles. Se entrenó exclusivamente con COCO 2017 y Open Images V5/V6, más escenas sintéticas derivadas de ambos, sin usar CrowdHuman, Objects365 ni fotogramas de los conjuntos de seguimiento MOT, DanceTrack o SportsMOT. Según la model card, esta restricción permite obtener métricas de validación no contaminadas y, a la vez, mantener una licencia Apache-2.0 apta para uso comercial.

La relevancia actual reside en su orientación a producción: se distribuye como ONNX (FP32 y FP16) con paridad numérica verificada frente a PyTorch, alcanza 45,9 FPS en FP32 y 60,2 FPS en FP16 sobre CoreML en un Apple M4 Pro, y está integrado en la herramienta de seguimiento Trackflow. Está pensado para pipelines de videovigilancia, análisis de multitudes y seguimiento multiobjeto (MOT) donde la oclusión es el factor limitante.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (transformer detector con refinamiento de distribuciones), single-class |
| Parametros totales | 10,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión); entrada fija 640×960 px |
| Tipos de cuantizacion | FP32 y FP16 en ONNX; INT8 descartado por el autor (solo +8 % de velocidad en CPU y peor paridad de cajas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`onnx/model.onnx` 43,2 MB, `onnx/model_fp16.onnx` 21,8 MB) |

## Arquitectura y entrenamiento

D-FINE es un detector basado en transformer que refina las distribuciones de probabilidad de las coordenadas de las cajas de forma iterativa, en lugar de regresar directamente valores continuos. El modelo aquí presentado es la variante "S" (small), con 10,2 M de parámetros, una única clase de salida (`person`) y 300 consultas de detección. La entrada es un tensor `pixel_values` float32 de forma `[1, 3, 640, 960]` en RGB escalado a `[0, 1]`, sin normalización ImageNet. Las salidas son `logits` (`[1, 300, 1]`, logit crudo para la clase persona) y `pred_boxes` (`[1, 300, 4]`, `[cx, cy, w, h]` normalizados en `[0, 1]`).

El entrenamiento parte de los pesos COCO-only `dfine_s_coco.pth` (D-FINE v1.0, sin Objects365) y se inicializa con el modelo comercialmente seguro `dfine-s-crowd`. El conjunto de entrenamiento consta de 44.983 imágenes y 1.829.499 cajas positivas, con 10.693 regiones de ignorar. Se compone de COCO 2017 (6.000 escenas positivas con 10.008 cajas extendidas mediante ratios antropométricos de keypoints, más 1.000 negativos duros), Open Images V5/V6 (8.000 escenas densas limpias con 37.497 cajas ocluidas extendidas usando la anotación `Human head` y límites de perspectiva, más 10.000 escenas de grupo etiquetadas por `dfine-s-crowd`), y escenas sintéticas amodales derivadas exclusivamente de COCO y Open Images (10.000 escenas de oclusión real y 10.000 escenas de CrowdPaste v2 con 35-220 personas por escena). La validación usa 3.382 imágenes (2.691 de COCO val2017 y 691 de Open Images validation). No se emplearon CrowdHuman, Objects365, WiderPerson, CityPersons, BDD100K, KINS, MOTSynth, MOT17, MOT20, DanceTrack ni SportsMOT.

## Capacidades

- Detección de personas en multitudes densas con cajas amodales de cuerpo completo, incluidas personas muy ocluidas.
- Detección de una sola clase (`person`); no detecta otras categorías de objetos.
- Salida de hasta 300 detecciones por imagen con logits y cajas normalizadas.
- Integración con el pipeline de seguimiento Trackflow (tracker NLTrack, ReID ViT-tiny u OSNet, postprocesado).
- Puerta estática de espectadores (`--static-crowd-gate`) para descartar público sentado en retransmisiones deportivas.
- Inferencia en CPU, CoreML y otros backends compatibles con ONNX Runtime.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades de lenguaje, visión general o audio.

## Casos de uso

- Seguimiento multiobjeto en videovigilancia: el detector amodal mantiene la identidad de personas ocluidas en aglomeraciones, lo que reduce los cambios de identidad en trackers como NLTrack y mejora el HOTA en escenas densas (MOT20-val 51,48 frente a 27,8 de la línea base RT-DETR).
- Análisis de aforo y conteo de multitudes: al predecir cajas de cuerpo completo, el conteo no se degrada cuando las personas se solapan, lo que resulta útil en estaciones, estadios o eventos masivos.
- Retransmisiones deportivas: con `--static-crowd-gate auto` o `on` se descarta al público sentado y se conservan jugadores y personal en movimiento, lo que eleva el HOTA en SportsMOT-val a 59,03.
- Seguridad y control de flujos peatonales: la detección a 45,9 FPS en FP32 sobre CoreML permite procesar vídeo en tiempo real en hardware de consumo como un Apple M4 Pro.
- Despliegue en el borde (edge): el modelo FP16 de 21,8 MB cabe en dispositivos con recursos limitados y mantiene 60,2 FPS, adecuado para cámaras IP con inferencia local.
- Integración en pipelines de analítica de vídeo existentes: al exportarse en ONNX, se puede insertar en servicios basados en ONNX Runtime, CoreML o TensorRT sin dependencias de PyTorch.
- Investigación en seguimiento con oclusión: sirve como detector de referencia en experimentos de MOT al no haber visto fotogramas de MOT17, MOT20, DanceTrack ni SportsMOT, lo que evita fugas de datos en la evaluación.

## Benchmarks y rendimiento

Resultados de seguimiento en Trackflow (`nltrack --reid vit-tiny --postprocess`, umbral 0,55, Apple M4 Pro CoreML), sobre 81 vídeos oficiales de validación. Métrica HOTA.

| Stack | MOT17-val (7) | MOT20-val (4) | DanceTrack-val (25 / 19 HO) | SportsMOT-val (45 / 39 HO) | Media-4 (81v) |
|---|---|---|---|---|---|
| `rtdetr-v2-r18` + `vit-tiny` (t=0,45, línea base) | 50,6 | 27,8 | 47,8 | 53,8 | 45,0 |
| `dfine-s-amodal` + `vit-tiny` (`auto`) | 55,14 | 51,48 | 52,96 / 52,78 | 57,43 / 56,65 | 54,25 |
| `dfine-s-amodal` + `vit-tiny` (`on` en SportsMOT) | 55,14 | 51,48 | 52,96 / 52,78 | 59,03 / 58,37 | 54,65 |
| `dfine-s-amodal` + `osnet` (`auto`) | 54,64 | 50,34 | 51,99 | 56,11 | 53,27 |

Rendimiento y paridad numérica frente a PyTorch FP32 sobre 20 fotogramas densos de MOT20 y MOT17 (962 detecciones de referencia a t=0,55):

| Fichero | Flag Trackflow | Tamano | Backend | Velocidad (p50) | mIoU@0,55 | max Δprob | Dets@0,55 |
|---|---|---|---|---|---|---|---|
| `onnx/model.onnx` | `--precision fp32` | 43,2 MB | CPU (4 hilos) | 16,3 FPS (63,4 ms) | 1,00000 | 0,00063 | 962 / 962 |
| `onnx/model.onnx` | `--precision fp32` | 43,2 MB | CoreML (927/938 nodos) | 45,9 FPS (21,9 ms) | 1,00000 | 0,00062 | 962 / 962 |
| `onnx/model_fp16.onnx` | `--precision fp16` | 21,8 MB | CoreML (937/949 nodos) | 60,2 FPS (16,6 ms) | 0,98849 | 0,31817 | 968 / 962 |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo FP32 ocupa 43,2 MB y el FP16 21,8 MB, por lo que cualquier GPU con 1-2 GB libres es suficiente.
- GPU recomendadas: no se especifican en la model card; por tamaño, cualquier GPU moderna (RTX 3050 o superior, A100, H100) puede ejecutarlo, aunque el modelo está optimizado para inferencia en CPU y CoreML.
- Cabe en GPU de consumo: sí, con amplio margen, incluida cualquier RTX de gama de entrada o iGPU con soporte ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (CPU y CoreML), Trackflow (`trackflow run ... --device coreml`), y cualquier runtime compatible con ONNX como TensorRT o OpenVINO.
- Latencia y throughput medidos en Apple M4 Pro: 63,4 ms (16,3 FPS) en CPU con 4 hilos, 21,9 ms (45,9 FPS) en CoreML FP32 y 16,6 ms (60,2 FPS) en CoreML FP16. No se publican cifras para GPU NVIDIA.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clase | Licencia | HOTA medio-4 (81v) |
|---|---|---|---|---|---|
| `dfine-s-amodal` (este modelo) | 10,2 M | 640×960 | persona (amodal) | Apache-2.0 | 54,25 (auto) / 54,65 (on) |
| `rtdetr-v2-r18` (línea base Trackflow) | no disponible | no disponible | persona | no disponible | 45,0 |
| `dfine-s-crowd` (modelo previo del autor) | no disponible | no disponible | persona | Apache-2.0 | no disponible (el autor indica +4,4 HOTA de mejora en MOT20) |

No se dispone de datos de otros detectores amodales comparables en la información proporcionada.

## Limitaciones y advertencias

- Modelo de una sola clase: solo detecta personas; no sirve para otras categorías de objetos.
- Entrada fija de 640×960 px: requiere redimensionado y puede perder detección de personas muy pequeñas en imágenes de alta resolución.
- El umbral recomendado (0,55) y la puerta de espectadores se ajustaron sobre 23 de los 81 vídeos de validación; en los vídeos no ajustados el HOTA cae 0,42-0,48 puntos, lo que indica cierta dependencia de la calibración.
- La versión FP16 en CoreML reduce la paridad de cajas (mIoU 0,98849 y Δprob máximo 0,31817) y produce 968 detecciones frente a 962 de referencia; para aplicaciones sensibles a la precisión de cajas conviene usar FP32.
- La cuantización INT8 no está soportada de forma recomendada por el autor.
- Riesgo de falsos positivos en escenas con multitudes muy densas o con oclusiones extremas no representadas en el entrenamiento (COCO y Open Images).
- No se han publicado datos sobre sesgos demográficos, de género o de otro tipo; al ser un detector de personas, conviene auditar su comportamiento en producción.
- Licencia Apache-2.0: permite uso comercial, pero se debe conservar el aviso de licencia y atribución correspondiente.
- El modelo se publicó con fecha futura en los metadatos (2026-12-02); verificar la vigencia y posibles actualizaciones en el repositorio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obendidi/dfine-s-amodal-crowd-ONNX
- Modelo previo del autor: https://huggingface.co/obendidi/dfine-s-crowd-ONNX
- Pesos base D-FINE: https://github.com/Peterande/D-FINE
- Paquete Trackflow: `pip install trackflow-python` (no se proporciona URL del repositorio en la información disponible)
