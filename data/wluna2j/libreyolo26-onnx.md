# wluna2j/libreyolo26-onnx

## Resumen

LibreYOLO26 ONNX es un paquete de checkpoints de lafamilia LibreYOLO26 convertidos a formato ONNX para ejecutarse exclusivamente con ONNX Runtime, sin dependencia de PyTorch en inferencia. Lo publica el usuario wluna2j a partir de los pesos oficiales del proyecto LibreYOLO (modelo base `LibreYOLO/LibreYOLO26n`), y cubre cinco tareas de vision por computador: deteccion de objetos, segmentacion de instancias, estimacion de pose, deteccion de cajas orientadas (OBB) e clasificacion de imagenes, en tres escalas (n, s y m).

La relevancia practica esta en el despliegue: los ONNX tienen entradas estaticas cuadradas (640x640 para deteccion, segmentacion y pose; 1024x1024 para OBB; 224x224 para clasificacion), precision FP32 y lote 1, lo que simplifica la integracion en entornos de produccion con CPU o aceleradores sin stack de PyTorch. La conversion no altera los pesos originales; solo cambia el formato.

El repo ocupa 0.5 GB e incluye 15 archivos ONNX con sus hashes SHA-256, licencias y avisos de terceros. La licencia declarada es Apache-2.0, aunque los datos de entrenamiento subyacentes (DOTA-v1.0, ImageNet-1K, COCO 2017, Objects365 v2) tienen condiciones propias que conviene revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional tipo YOLO (familia LibreYOLO26); arquitectura interna exacta no disponible |
| Parametros totales | No disponible en la model card; el tamano del archivo ONNX varia entre 11.5 MB (n-cls) y 67.0 MB (m-pose) en FP32 |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelo de vision; entrada fija por tarea: 640x640, 1024x1024 o 224x224) |
| Tipos de cuantizacion | Solo FP32 en este repo; el autor indica que el modelo base esta etiquetado como cuantizado, pero no se detallan esquemas de cuantizacion adicionales |
| Idiomas soportados | No disponible (modelo de vision, no linguistico) |
| Licencia | Apache-2.0 (pesos y codigo LibreYOLO26); herramienta de conversion LibreYOLO bajo MIT |
| Formato de pesos | ONNX (runtime: onnxruntime) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de LibreYOLO26 mas alla de su caracter de red de deteccion y vision multitarea con variantes n, s y m. Si se documenta el proceso de conversion: los checkpoints originales provienen de los repositorios `LibreYOLO/LibreYOLO26{n,s,m}[-seg|-pose|-obb|-cls]` y se exportaron con `libreyolo export --format onnx --device cpu` (LibreYOLO 1.10.0). La entrada es una imagen en formato RGB, con letterbox cuadrado, padding de valor 114, normalizada dividiendo por 255 y en orden de canales primero (NCHW). El lote es 1 y la resolucion es estatica.

Un detalle tecnico importante es que la supresion de no maximos (NMS) no esta incluida en el archivo ONNX: las salidas son predicciones ya decodificadas y el consumidor debe aplicar el filtrado por confianza, el NMS, la proyeccion a la imagen original y, en segmentacion, la decodificacion de mascaras. Los metadatos (`names`, `task`, `imgsz`, `nb_classes`, `num_keypoints`, `schema_version`) se leen via `session.get_modelmeta().custom_metadata_map`. Segun el autor, las cajas y keypoints coinciden con los pesos PyTorch dentro de 0.001 px en la imagen de prueba, aunque el wrapper de LibreYOLO en PyTorch hace padding rectangular en lugar de cuadrado, por lo que puede haber pequenas diferencias.

En cuanto a datos de entrenamiento, la model card indica que deteccion, segmentacion y pose usan COCO 2017 y Objects365 v2; OBB se entrena con DOTA-v1.0; y clasificacion parte de pesos ImageNet-1K. No se especifican numero de tokens, epocas, tecnicas de RLHF/DPO (no aplican a vision) ni innovaciones de entrenamiento adicionales.

## Capacidades

- Deteccion de objetos (salidas `boxes` y `scores`) en resolucion 640x640.
- Segmentacion de instancias con `boxes`, `scores`, `mask_coefficients`, `prototypes` y `quality`, en 640x640.
- Estimacion de pose con `boxes`, `scores`, `keypoints` y `quality`, en 640x640.
- Deteccion de cajas orientadas (OBB) para objetos rotados, con entrada 1024x1024.
- Clasificacion de imagenes con 1000 logits de salida (`output`) a 224x224.
- Tres escalas disponibles (n, s, m) para ajustar coste y precision.
- Ejecucion standalone con ONNX Runtime, sin PyTorch.
- Lectura de metadatos del modelo integrada en el archivo (`names`, `task`, `imgsz`, `nb_classes`, `num_keypoints`, `schema_version`).
- No incluye NMS, filtrado por confianza ni decodificacion de mascaras: esas etapas deben implementarse en el consumidor.
- No es un modelo linguistico; no hay capacidades de generacion de texto, tool calling ni agentes.

## Casos de uso

- Vigilancia y conteo de personas en camaras IP: usar las variantes `-pose` o `detect` a 640x640 con ONNX Runtime en un servidor edge; el modelo devuelve cajas y keypoints ya decodificados y el consumidor aplica NMS y conteo.
- Inspeccion industrial de defectos: emplear `detect` o `seg` en escala n o s para localizar y segmentar defectos en linea de produccion; al no requerir PyTorch, se integra en contenedores ligeros sobre CPU o GPU modestas.
- Analisis de imagenes aereas y satelitales: usar las variantes `-obb` a 1024x1024 para detectar objetos rotados (barcos, aviones, edificios) en ortomosaicos; revisar antes las condiciones de DOTA-v1.0 si el uso es comercial.
- Clasificacion rapida de imagenes en pipelines de ingesta: la variante `-cls` a 224x224 con 1000 clases permite etiquetar lotes de imagenes en un microservicio con ONNX Runtime antes de almacenarlas o enrutarlas.
- Analisis deportivo o biomecanico: `-pose` estima keypoints de personas para medir postura, movimiento o ergonomia en video; la salida `keypoints` y `quality` permite filtrar detecciones de baja confianza.
- Segmentacion de objetos en flujos de edicion o retoque: `-seg` devuelve coeficientes de mascara y prototipos que el cliente combina para obtener mascaras por instancia, utiles en herramientas de fondos o seleccion automatica.
- Prototipado rapido en notebooks: al cargar un unico `.onnx` con `onnxruntime.InferenceSession` y leer `imgsz` y `names` desde los metadatos, se puede montar una demo funcional sin instalar el stack completo de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta una comprobacion de equivalencia numerica con los pesos PyTorch (diferencia inferior a 0.001 px en cajas y keypoints sobre una imagen de muestra), sin metricas de precision (mAP, IoU, top-1) ni de latencia.

## Requisitos de hardware

- VRAM estimada: los archivos ONNX van de 11.5 MB (`n-cls`) a 67 MB (`m-pose`) en FP32; con lote 1 y entradas de hasta 1024x1024, la memoria de inferencia es pequena (del orden de cientos de MB a ~1 GB segun tarea y resolucion), aunque la model card no da cifras exactas.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU moderna (RTX 3060 o superior, A100, H100) es sobrada para todas las variantes. En CPU es viable por el tamano reducido de los modelos.
- Cabe en GPU de consumo: si; en la practica todas las variantes caben en GPUs de gama media y baja, y las de escala n funcionan razonablemente en CPU.
- Opciones de despliegue: ONNX Runtime (principal, library_name declarado), con proveedores CPU, CUDA y TensorRT; compatible con servidores basados en ONNX Runtime y con integraciones en C++, Python, C# y Java.
- Latencia y throughput: no disponibles en la informacion proporcionada. Dependeran del proveedor de ejecucion (CPU vs CUDA), la escala (n, s, m) y la tarea (OBB a 1024x1024 es la mas costosa).

## Comparativa con modelos similares

No se dispone de datos de rendimiento comparativos en la model card. La comparativa se limita a caracteristicas estructurales con otras familias de deteccion ONNX:

| Modelo | Tareas | Formatos | Licencia | Notas |
|---|---|---|---|---|
| LibreYOLO26 ONNX (este repo) | detect, seg, pose, obb, cls | ONNX (FP32) | Apache-2.0 (pesos); datos con condiciones propias | 3 escalas (n, s, m); NMS fuera del grafo |
| YOLOv8 / YOLO11 (Ultralytics) | detect, seg, pose, obb, cls | PT, ONNX, TensorRT, etc. | AGPL-3.0 (requiere licencia comercial para uso propietario) | Ecosistema maduro; mas documentacion y benchmarks publicos |
| YOLOv5 (Ultralytics) | detect, seg, cls | PT, ONNX | GPL-3.0 | Sin OBB; mantenimiento reducido |
| RT-DETR (PaddleDetection / otros) | detect | ONNX, Paddle | Apache-2.0 en varias implementaciones | Enfoque transformer; no cubre seg/pose/obb/cls en un solo paquete |

Los benchmarks y numeros de parametros de los modelos comparados no estan incluidos en la informacion proporcionada; no se pueden ofrecer cifras de rendimiento relativas.

## Limitaciones y advertencias

- NMS no incluido: el consumidor debe implementar filtrado por confianza, NMS, reproyeccion de cajas a la imagen original y decodificacion de mascaras (en segmentacion). Omitirlo produce salidas duplicadas y cajas fuera de escala.
- Entrada estatica cuadrada: las resoluciones estan fijadas (640x640, 1024x1024, 224x224) y el letterbox debe hacerse con padding de valor 114; no se puede cambiar la resolucion sin reconvertir el modelo.
- Lote 1: el archivo no soporta batching variable; para lotes mayores habria que exportar con `batch > 1` o iterar.
- Licencia de datos: DOTA-v1.0 (usado en `-obb`) restringe el uso a fines academicos y prohibe el uso comercial segun el propio sitio de DOTA; la model card advierte que el alcance de esos terminos sobre el modelo entrenado no esta resuelto. ImageNet-1K (usado en `-cls`) tiene condiciones propias por derechos de autor de las imagenes. Revisar los archivos `NOTICE` de cada carpeta.
- Sesgos: no se documentan analisis de sesgo; al entrenarse con COCO, Objects365, DOTA e ImageNet, hereda los sesgos de dichos conjuntos (clases, distribucion geografica y demografica).
- Alucinacion: aunque es un modelo de vision, puede producir detecciones falsas positivas o keypoints inverosimiles en imagenes fuera de distribucion; la salida `quality` (en seg, pose y obb) ayuda a filtrar.
- Contexto/idioma: no aplica; no hay capacidades linguisticas.
- Versionado: el repositorio tiene 0 descargas y 1 like en el momento de la ficha; es una publicacion reciente (creada el 2026-12-31) de un usuario individual, no del proyecto oficial. Conviene verificar los hashes SHA-256 antes de usar en produccion.
- Precision: los pesos estan en FP32; no se distribuyen variantes cuantizadas en este repositorio, por lo que el consumo de memoria y latencia sera mayor que con INT8 o FP16.

## Enlaces

- Hugging Face: https://huggingface.co/wluna2j/libreyolo26-onnx
- Modelo base: https://huggingface.co/LibreYOLO/LibreYOLO26n
- Proyecto LibreYOLO26 (repositorio): https://github.com/LibreYOLO/libreyolo26
- Organizacion LibreYOLO en Hugging Face: https://huggingface.co/LibreYOLO
- DOTA-v1.0 (condiciones de uso): https://captain-whu.github.io/DOTA/dataset.html
- ImageNet (terminos de acceso): https://www.image-net.org
