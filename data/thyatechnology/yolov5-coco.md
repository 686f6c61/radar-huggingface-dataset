# ThyaTechnology/yolov5-coco

## Resumen

ThyaTechnology/yolov5-coco es un repositorio de Hugging Face que aloja dos exportaciones ONNX de modelos YOLOv5 (variantes Nano y Small) entrenados para deteccion de objetos sobre las 80 categorias de COCO. Lo publica ThyaTechnology como parte de su demo movil, y los ficheros son exportaciones sin modificar de los modelos de Ultralytics. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB declarado en la plataforma.

El modelo resuelve la tarea de deteccion de objetos en imagenes de 640 x 640 pixeles, devolviendo cajas delimitadoras y puntuaciones de clase en un tensor de salida de forma `[1, 84, N]`. Su relevancia practica radica en que ofrece pesos ONNX ligeros (10.8 MB el Nano y 36.8 MB el Small) listos para inferencia en entornos con recursos limitados, como aplicaciones moviles o servicios web de baja latencia, sin necesidad de framework de entrenamiento.

No se trata de un modelo de lenguaje ni de un modelo generativo: es un detector de objetos de vision por computador con un conjunto fijo de etiquetas y sin informacion publicada sobre licencia, idiomas ni parametros en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv5 (familia de detectores de una etapa basados en CNN) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen 640 x 640) |
| Tipos de cuantizacion | no disponible (se distribuyen exportaciones ONNX en float32) |
| Idiomas soportados | no disponible (etiquetas de clase en ingles, 80 categorias COCO) |
| Licencia | no disponible en la ficha de Hugging Face; los metadatos de los ONNX referencian AGPL-3.0 de Ultralytics |
| Formato de pesos | ONNX (opset 17), ficheros `yolov5n_coco128.onnx` y `yolov5s_coco128.onnx` |

## Arquitectura y entrenamiento

Los ficheros son exportaciones ONNX de YOLOv5, un detector de objetos de una etapa que predice cajas y clases directamente sobre una rejilla de caracteristicas. La model card indica que se usan dos variantes: Nano (`yolov5n_coco128.onnx`, 10.8 MB) y Small (`yolov5s_coco128.onnx`, 36.8 MB), ambas con entrada de 640 x 640 pixeles. El tensor de entrada se llama `images`, es float32 y tiene forma `[1, 3, height, width]`; el tensor de salida `output0` tiene forma `[1, 84, N]`, donde los cuatro primeros canales son coordenadas de centro, ancho y alto de la caja en pixeles de entrada y el resto son puntuaciones de clase. La exportacion usa ONNX opset 17 y salida "raw", de modo que el consumidor debe aplicar umbral de confianza y NMS por clase.

No hay informacion en la model card sobre numero de tokens, composicion del dataset de entrenamiento, ni sobre procesos de RLHF o DPO (no aplican a un detector). Los metadatos de los ONNX identifican Ultralytics 8.0.175 y referencian AGPL-3.0. Los nombres de fichero (`coco128`) y la referencia a la demo movil sugieren que los pesos provienen del conjunto COCO128, aunque la model card no detalla el procedimiento de entrenamiento ni el numero de imagenes utilizadas.

## Capacidades

- Deteccion de objetos en imagenes de 640 x 640 pixeles sobre las 80 categorias de COCO (personas, vehiculos, animales y objetos cotidianos).
- Salida con cajas delimitadoras (centro, ancho, alto) y puntuaciones de clase por deteccion.
- Inferencia mediante ONNX Runtime en CPU o GPU, sin dependencia de PyTorch en tiempo de ejecucion.
- Preprocesado definido: redimensionado preservando relacion de aspecto, centrado sobre lienzo negro y escalado de valores RGB al rango 0-1.
- Postprocesado requerido por el usuario: umbral de confianza y NMS por clase.
- No dispone de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Deteccion de personas y vehiculos en aplicaciones moviles: el modelo Nano (10.8 MB) cabe en el almacenamiento de un telefono y puede ejecutarse con ONNX Runtime Mobile para contar personas o vehiculos en camaras de vigilancia o apps de aforo.
- Moderacion de contenido en imagenes: el modelo Small (36.8 MB) puede filtrar imagenes que contengan determinadas categorias COCO (por ejemplo, armas o personas) antes de subirlas a una plataforma, aplicando un umbral de confianza conservador.
- Analisis de trafico en tiempo real: integrado en un pipeline de video, el detector permite contar vehiculos y peatones por fotograma; la salida raw `[1, 84, N]` facilita el postprocesado con NMS y el seguimiento posterior con un tracker.
- Inventario y conteo en comercio minorista: deteccion de productos y personas en estanterias o pasillos usando la variante Small para mayor precision en objetos pequenos.
- Automatizacion de procesos en industria: deteccion de piezas o componentes en lineas de montaje con camaras fijas, donde la entrada de 640 x 640 y la baja latencia del ONNX permiten inferencia en el borde.
- Prototipado rapido de pipelines de vision: al ser un ONNX autocontenido con preprocesado y postprocesado documentados, sirve como linea base para comparar con detectores mas modernos antes de invertir en entrenamiento propio.
- Sistemas de alerta en drones o robots de bajo consumo: la variante Nano reduce el coste computacional y permite ejecucion en CPU o en GPUs integradas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano de los ficheros (10.8 MB y 36.8 MB), la huella en memoria es muy reducida y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no se especifican; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 4090, A100, H100) puede ejecutar el modelo, aunque el modelo esta disenado para entornos ligeros.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y tambien en CPU.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, CoreML, DirectML), OpenCV DNN, y conversiones a otros runtimes; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplican a un detector de objetos.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThyaTechnology/yolov5-coco (Nano) | no disponible | 640 x 640 | no aplica | no disponible (metadatos AGPL-3.0) | Hugging Face, ONNX |
| ThyaTechnology/yolov5-coco (Small) | no disponible | 640 x 640 | no aplica | no disponible (metadatos AGPL-3.0) | Hugging Face, ONNX |
| YOLOv8 (Ultralytics) | no disponible en esta ficha | configurable | no aplica | AGPL-3.0 / licencia comercial | Ultralytics, ONNX, PyTorch |
| YOLOv5 oficial (Ultralytics) | no disponible en esta ficha | 640 x 640 | no aplica | AGPL-3.0 | GitHub, PyTorch, ONNX |

La comparativa se limita a alternativas de la misma familia; no se dispone de datos de rendimiento (mAP, latencia) para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Conjunto de etiquetas fijo de 80 categorias COCO; no detecta clases fuera de ese conjunto.
- Los objetos pequenos o parcialmente ocultos pueden no detectarse, especialmente a baja resolucion, segun advierte la propia model card.
- La licencia no esta declarada en la ficha de Hugging Face; los metadatos de los ONNX referencian AGPL-3.0 de Ultralytics, lo que impone obligaciones de copyleft para uso comercial y distribucion. Conviene verificar la licencia antes de integrar en produccion.
- No se documenta el dataset de entrenamiento ni el procedimiento de evaluacion, por lo que no hay garantias de precision mas alla de la referencia a COCO128.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso o validacion por la comunidad.
- La salida es "raw": el consumidor debe implementar umbral de confianza y NMS por clase; un postprocesado incorrecto degrada gravemente los resultados.
- No hay soporte de video, audio, texto ni tareas generativas; es exclusivamente un detector de imagenes.

## Enlaces

- Hugging Face: https://huggingface.co/ThyaTechnology/yolov5-coco
- Demo movil de Thya (origen de los ficheros): https://github.com/ThyaTechnology/demo/blob/e1e8bf333c8afdd91ccca58ab1348bc3e89ca538/docs/mobile/data/models.json
- Orden de clases COCO128: https://github.com/ThyaTechnology/demo/blob/e1e8bf333c8afdd91ccca58ab1348bc3e89ca538/docs/mobile/data/coco128.yaml
- Licencia de Ultralytics: https://ultralytics.com/license
