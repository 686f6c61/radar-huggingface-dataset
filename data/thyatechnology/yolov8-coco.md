# ThyaTechnology/yolov8-coco

## Resumen

ThyaTechnology/yolov8-coco es un repositorio de modelos de deteccion de objetos YOLOv8 exportados a formato ONNX, entrenados sobre las 80 categorias del dataset COCO (personas, vehiculos, animales y objetos cotidianos). Lo publica ThyaTechnology como parte de su demo movil, y los ficheros son exportaciones sin modificar de esa demo. El repositorio no contiene pesos en safetensors ni un modelo de lenguaje: se trata exclusivamente de grafos ONNX para inferencia de vision por computador.

El paquete incluye cuatro variantes: tres del modelo nano (entrada de 256x256 y 640x640 en salida raw, mas una version de 640x640 con NMS integrado) y una del modelo small a 640x640. Los tamanos de fichero van de 12,7 MB a 44,8 MB, lo que permite desplegar deteccion en tiempo real en dispositivos con recursos limitados (movil, edge, CPU) sin necesidad de framework de entrenamiento.

Su relevancia practica es la de un export ONNX listo para produccion: la variante con NMS integrado (opset 11) simplifica el postprocesado, mientras que las variantes raw (opset 17) ofrecen control total sobre el umbral de confianza y el NMS por clase. No obstante, el repositorio tiene 0 descargas y 0 likes, y la licencia no esta declarada en la ficha de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (detector de objetos de una etapa, CNN) |
| Parametros totales | no disponible (los ficheros son grafos ONNX; no se declara el numero de parametros) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de imagen de 256x256 o 640x640 pixeles) |
| Tipos de cuantizacion | no disponible (solo se distribuyen exportaciones ONNX en precision por defecto; no se documenta FP16/INT8) |
| Idiomas soportados | no aplica (modelo de vision; etiquetas de clase en ingles segun COCO) |
| Licencia | no disponible en la ficha de Hugging Face; los ficheros raw ONNX referencian AGPL-3.0 en sus metadatos (Ultralytics 8.0.175), los ficheros con NMS no incluyen esa metadata |
| Formato de pesos | ONNX (opset 17 en variantes raw; opset 11 en variantes con NMS integrado) |

Variantes incluidas en el repositorio:

| Fichero | Variante | Entrada (pixeles) | Salida | Tamano |
|---|---|---|---|---|
| yolov8n_coco128_256.onnx | Nano | 256 x 256 | Raw | 12,7 MB |
| yolov8n_coco128.onnx | Nano | 640 x 640 | Raw | 12,8 MB |
| yolov8n_coco_640.nms.onnx | Nano | 640 x 640 | NMS integrado | 12,8 MB |
| yolov8s_coco128.onnx | Small | 640 x 640 | Raw | 44,8 MB |

## Arquitectura y entrenamiento

YOLOv8 es un detector de objetos de una etapa basado en redes convolucionales, con un backbone de extraccion de caracteristicas y una cabeza de deteccion ancla-libre (anchor-free) que predice cajas y puntuaciones de clase directamente. Las variantes nano (n) y small (s) son las dos escalas mas pequenas de la familia YOLOv8 de Ultralytics. Los ficheros raw exportan el grafo con opset 17 y una salida `output0` de forma `[1, 84, N]`, donde los cuatro primeros canales son centro, ancho y alto de la caja en pixeles de entrada y los 80 restantes son puntuaciones de clase. Las variantes con NMS integrado usan opset 11 y aplican la supresion de no maximos dentro del propio grafo, exponiendo `num_dets`, `boxes`, `scores` y `labels`.

No se documenta en el repositorio el numero de tokens, la composicion del dataset de entrenamiento ni si hubo etapas de ajuste fino o tecnicas adicionales. La model card indica que los ficheros son exportaciones sin modificar de la demo movil de ThyaTechnology y que los metadatos de los ONNX raw identifican Ultralytics 8.0.175. El preprocesado esperado es: redimensionar manteniendo la relacion de aspecto, centrar sobre un lienzo negro, escalar RGB a rango 0-1 y alimentar un tensor float32 llamado `images` con forma `[1, 3, altura, anchura]`.

## Capacidades

- Deteccion de objetos en las 80 categorias de COCO (personas, vehiculos, animales y objetos cotidianos) con un conjunto fijo de etiquetas.
- Inferencia sobre imagen individual con tensor de entrada `[1, 3, H, W]` en float32, con rango de valores 0-1.
- Dos modos de postprocesado: salida raw (aplicar umbral de confianza y NMS por clase en el cliente) o salida con NMS integrado en el grafo ONNX.
- Ejecucion en CPU y en aceleradores compatibles con ONNX Runtime (movil, edge, escritorio, servidor).
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision.
- No se documentan capacidades de segmentacion, pose, clasificacion ni seguimiento multiobjeto.

## Casos de uso

- Deteccion en movil y edge: la variante nano de 640x640 (12,8 MB) cabe en memoria de un telefono y permite inferencia en tiempo real en ONNX Runtime Mobile para aplicaciones de conteo de personas o inventario visual.
- Vigilancia y analitica de video: la variante con NMS integrado (opset 11) simplifica el pipeline en servidor al evitar implementar NMS en el cliente; se usaria en flujos de deteccion de vehiculos o peatones.
- Control de calidad industrial: el modelo small a 640x640 (44,8 MB) ofrece mayor precision que nano para detectar piezas o defectos en cadenas de produccion con camaras fijas.
- Procesado por lotes en CPU: la variante de 256x256 reduce el coste computacional y sirve para preclasificar o filtrar imagenes antes de pasar a un detector mayor.
- Sistemas de asistencia a la conduccion a baja escala: deteccion de vehiculos, senales y peatones en prototipos con recursos limitados, usando la salida raw para ajustar umbrales por clase.
- Automatizacion de inventario en comercio: conteo de productos en estanterias o almacenes con camaras fijas, aprovechando las categorias COCO para objetos comunes.
- Integracion en pipelines ONNX Runtime: al ser grafos ONNX estandar, se pueden insertar en servicios de inferencia existentes (ONNX Runtime Server, Triton, etc.) sin dependencias de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de mAP, latencia ni comparativas numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por tamano de fichero, la variante nano (12,8 MB) requiere del orden de decenas de MB de memoria en runtime, y la small (44,8 MB) del orden de cientos de MB, pero no se publican cifras medidas.
- GPU recomendadas: no disponible; al ser ONNX, es compatible con cualquier GPU con soporte de ONNX Runtime (CUDA, TensorRT, DirectML) y con CPU.
- Cabe en GPU consumer: si, cualquier GPU consumer actual puede ejecutar estas variantes por su reducido tamano; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, TensorRT, DirectML, Mobile), ONNX Runtime Web, Triton Inference Server; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no aplican a un modelo de vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThyaTechnology/yolov8-coco (nano) | no disponible | 256 o 640 px | no aplica | no disponible (metadatos AGPL-3.0 en raw) | Hugging Face, 0 descargas |
| ThyaTechnology/yolov8-coco (small) | no disponible | 640 px | no aplica | no disponible (metadatos AGPL-3.0 en raw) | Hugging Face, 0 descargas |
| YOLOv8 de Ultralytics (original) | no disponible en esta ficha | 640 px por defecto | no aplica | AGPL-3.0 (o licencia comercial Ultralytics) | Repositorio Ultralytics |
| Otros detectores ONNX de la familia YOLO | no disponible | variable | no aplica | variable | no disponible |

No se dispone de datos de rendimiento (mAP, latencia) para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Conjunto de etiquetas fijo: solo detecta las 80 categorias de COCO; no reconoce clases fuera de ese conjunto.
- Objetos pequenos o parcialmente ocultos pueden no detectarse, especialmente a resolucion baja (256x256).
- No se declara licencia en la ficha de Hugging Face; los ONNX raw referencian AGPL-3.0 en sus metadatos (Ultralytics 8.0.175), lo que condiciona el uso comercial. Los ficheros con NMS omiten esa metadata, lo que no elimina necesariamente las obligaciones de la licencia del modelo subyacente.
- Riesgo de falsos positivos y negativos segun umbral de confianza; el usuario debe calibrar el umbral y el NMS en la salida raw.
- No hay informacion sobre sesgos del dataset COCO ni sobre el rendimiento en dominios distintos al de entrenamiento.
- Repositorio con 0 descargas y 0 likes: sin evidencia de uso en produccion ni validacion comunitaria.
- El preprocesado (redimensionar manteniendo aspecto, lienzo negro, escala 0-1, tensor `images` float32) debe implementarse correctamente; errores en el mismo degradan la deteccion.
- No se documentan cuantizaciones ni versiones optimizadas para TensorRT o CoreML.

## Enlaces

- Hugging Face: https://huggingface.co/ThyaTechnology/yolov8-coco
- Demo movil de ThyaTechnology (origen de los ficheros): https://github.com/ThyaTechnology/demo/blob/e1e8bf333c8afdd91ccca58ab1348bc3e89ca538/docs/mobile/data/models.json
- Orden de clases COCO128: https://github.com/ThyaTechnology/demo/blob/e1e8bf333c8afdd91ccca58ab1348bc3e89ca538/docs/mobile/data/coco128.yaml
- Licencia Ultralytics: https://ultralytics.com/license
