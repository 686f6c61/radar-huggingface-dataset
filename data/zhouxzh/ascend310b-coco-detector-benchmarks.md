# zhouxzh/ascend310b-coco-detector-benchmarks

## Resumen

Ascend 310B COCO Detector Benchmarks es un repositorio de referencia publicado por el usuario zhouxzh en Hugging Face que no contiene un modelo generativo, sino una coleccion de 41 detectores de objetos exportados a ONNX y compilados a formato OM para el acelerador Ascend 310B de Huawei. El objetivo es servir como banco de pruebas reproducible: para cada uno de los 41 detectores se publican los pesos ONNX, los binarios OM generados con distintas versiones del kit CANN (7, 8 y 9), los resultados de precision (COCO mAP) y las metricas de rendimiento (FPS) tanto en GPU (RTX 5090 D) como en el propio Ascend 310B en dos configuraciones de computo, 8T y 20T.

El repositorio cubre detectores clasicos y modernos: desde SSD con backbones MobileNet, ResNet o VGG, pasando por RetinaNet, las familias YOLOv3, YOLOv4, YOLOv5, YOLOX, YOLOv8, NanoDet y PicoDet, hasta variantes con entrada de 320x320 o 640x640. Cada artefacto se identifica mediante SHA-256 y sigue una convencion de nombres estricta (`<model>_<precision>_<tier>_cann<version>.om`), lo que permite auditar la identidad exacta de cada binario.

La relevancia actual es practica: ofrece evidencia medida de como se degrada o se mantiene la precision al convertir modelos ONNX a OM con distintas estrategias de cuantizacion (fp32, force_fp16, allow_mix_precision, must_keep_origin_dtype) y de cual es el coste en FPS en el acelerador de borde. Es material de consulta para quien despliegue vision por computador en hardware Ascend, no un modelo para generar texto ni para tareas de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Coleccion de 41 detectores de objetos (SSD, RetinaNet, YOLOv3/v4/v5/v8, YOLOX, NanoDet, PicoDet) exportados a ONNX y compilados a OM |
| Parametros totales | No disponible (no se publica recuento de parametros; se ofrece tamano del fichero ONNX en MiB y coste en GMACs por modelo) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (modelos de vision, sin contexto de texto) |
| Tipos de cuantizacion | fp32, force_fp16, allow_mix_precision, must_keep_origin_dtype, mixed_fp16 (segun modelo y version de CANN) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje; las etiquetas de clase son las 80 categorias de COCO) |
| Licencia | No disponible |
| Formato de pesos | ONNX (entrada) y OM (binario compilado para Ascend 310B con CANN 7, 8 y 9) |

## Arquitectura y entrenamiento

No se trata de un unico modelo con un entrenamiento propio, sino de un banco de 41 detectores preentrenados en COCO y exportados a ONNX. Las arquitecturas incluyen detectores de una etapa basados en anclas y en puntos clave: SSD con backbones MobileNetV1, MobileNetV3, ResNet34 y VGG16; RetinaNet con backbone ResNet; la familia YOLO en sus variantes v3, v4, v5, v8 y YOLOX en tamanos nano, tiny, s y m; NanoDet y NanoDet-Plus con distintas escalas; y PicoDet con backbone LCNet en tamanos s, m y l. Las resoluciones de entrada van de 320x320 a 1200x1200, con coste computacional entre 0,155 GMACs (NanoDet legacy m05) y 221,660 GMACs (SSD VGG16 1200).

El repositorio no documenta el proceso de entrenamiento de cada detector (no hay datos sobre tokens, composicion del dataset mas alla de COCO ni sobre RLHF/DPO, que no aplican). Lo que si documenta con detalle es el pipeline de conversion: exportacion a ONNX, compilacion con ATC a OM para CANN 7, 8 y 9, y evaluacion bajo un contrato comun de metricas (AP de COCO `bbox`, error numerico con entrada fija y FPS). La innovacion tecnica del repositorio es metodologica: fija la identidad de cada artefacto por SHA-256, normaliza la nomenclatura de los OM e incluye resultados de msprof para perfilar la ejecucion en el acelerador.

## Capacidades

- Deteccion de objetos en imagenes con las 80 categorias de COCO, en formato de cajas delimitadoras (`bbox`).
- Ejecucion en GPU (referencia medida en RTX 5090 D) y en el acelerador Ascend 310B en dos perfiles de computo, 8T y 20T.
- Conversion y validacion cruzada entre versiones de CANN (7, 8 y 9) con modos de precision configurables.
- Analisis de impacto de cuantizacion: comparacion de AP entre fp32, force_fp16, allow_mix_precision, must_keep_origin_dtype y mixed_fp16.
- Perfilado de rendimiento con msprof para obtener latencia y throughput en el hardware de destino.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente vision por computador.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad de generacion de texto.

## Casos de uso

- Seleccion de detector para despliegue en Ascend 310B: consultar las tablas de AP y FPS por modelo y perfil (8T/20T) para elegir el detector que maximiza precision dentro del presupuesto de latencia del producto.
- Validacion de una conversion ONNX a OM: usar los pares ONNX/OM publicados y sus SHA-256 como referencia para comprobar que una compilacion propia con ATC produce un binario equivalente y con la misma precision.
- Auditoria de cuantizacion: comparar el AP fp32 frente a force_fp16 o allow_mix_precision de un mismo detector para decidir si la perdida de precision es aceptable en produccion; por ejemplo, RetinaNet-9 cae de 0,310 a 0,076 en 20T con force_fp16.
- Benchmarking de hardware de borde: emplear los 41 modelos como suite estandar para medir FPS de un Ascend 310B nuevo o de una version de CANN recien instalada.
- Docencia e investigacion en vision por computador: disponer de una familia homogenea de detectores clasicos y modernos evaluados bajo el mismo protocolo COCO para comparar arquitecturas sin sesgo de implementacion.
- Integracion en pipelines de video vigilancia o inspeccion industrial: elegir entre NanoDet o PicoDet de 320x320 (mas de 100 FPS en 8T) para tiempo real y reservar YOLOv4 o YOLOX-s para casos donde prime la precision.
- Reproducibilidad de resultados: seguir la guia de reproduccion del repositorio para regenerar las tablas de AP y FPS y verificar la evidencia publicada antes de adoptar un modelo.

## Benchmarks y rendimiento

Los datos publicados son mediciones propias del autor sobre COCO `bbox`, no resultados de papers. Se muestran extractos representativos; la tabla completa cubre los 41 modelos.

| Modelo | Entrada | GMACs | RTX 5090 D AP / FPS | 20T AP / FPS | 8T AP / FPS |
|---|---|---:|---:|---:|---:|
| `ssd_mobilenet_v1_300_pre_nms` | 300x300 | 1,276 | 0,203619 / 1553,6 | 0,200680 / 33,9 | 0,200680 / 41,6 |
| `ssd_resnet34_1200_pre_nms` | 1200x1200 | 216,864 | 0,220212 / 135,5 | 0,220243 / 1,5 | 0,220243 / 1,4 |
| `retinanet-9` | 480x640 | 94,743 | 0,310233 / 170,7 | 0,075805 / 6,3 (force_fp16) | 0,310232 / 5,1 (allow_mix_precision) |
| `tiny-yolov3-raw` | 416x416 | 2,806 | 0,165544 / 2143,3 | 0,165456 / 144,7 | 0,165456 / 87,0 |
| `yolov4_416_nchw` | 416x416 | 36,974 | 0,365712 / 254,9 | 0,419158 / 4,8 | 0,419158 / 4,3 |
| `yolov5n` | 640x640 | 2,714 | 0,273858 / 1290,4 | 0,273695 / 53,4 | 0,273695 / 38,1 |
| `yolox_s` | 640x640 | 14,411 | 0,395499 / 560,1 | 0,395699 / 41,5 | 0,395699 / 26,4 |
| `nanodet_plus_m_320` | 320x320 | 0,474 | 0,268163 / 1039,3 | 0,268091 / 207,9 | 0,268091 / 121,9 |
| `picodet_s_320_coco_lcnet` | 320x320 | 0,555 | 0,114763 / 772,3 | 0,114786 / 180,5 | 0,114888 / 121,8 |
| `yolov8n` | 640x640 | 4,891 | 0,367604 / 790,1 | 0,367637 / 26,7 | 0,367637 / 25,1 |

Observaciones destacables: el perfil 20T no siempre es mas rapido que el 8T (por ejemplo, `ssd_mobilenet_v1_300` rinde 33,9 FPS en 20T frente a 41,6 en 8T), y la eleccion del modo de precision altera radicalmente la precision en algunos modelos (RetinaNet-9 con force_fp16 en 20T baja a 0,076 de AP). Los FPS en GPU no son directamente comparables con los del acelerador por diferencias de lote y protocolo.

## Requisitos de hardware

- Inferencia en Ascend 310B en dos perfiles de computo, 8T y 20T; el repositorio publica FPS medidos para ambos.
- Referencia GPU: RTX 5090 D, con FPS medidos para los 41 modelos (de 135,5 a 2143,3 FPS segun complejidad).
- VRAM estimada: no disponible de forma agregada; el tamano de los ficheros ONNX va de 1,92 MiB (`nanodet_legacy_m05_320`) a 245,59 MiB (`yolov4_416_nchw`), y los OM de 2,15 a 125,06 MiB, lo que da una idea del peso en memoria.
- Cabe en GPU de consumo: si, los detectores mas ligeros (NanoDet, PicoDet-s, YOLOv5n, YOLOX-nano) caben en GPUs de gama media; los de 1200x1200 con VGG o ResNet requieren mas memoria.
- Despliegue: el runtime objetivo es el Ascend 310B con CANN 7, 8 o 9; en GPU se usan los ONNX con ONNX Runtime u otro runtime compatible.
- Latencia y throughput: publicados por modelo en las tablas de CANN7, CANN8 y CANN9, con resultados brutos de msprof en `docs/07-msprof-raw-results.md`.
- Herramientas de conversion: ATC (Ascend Tensor Compiler) del kit CANN, con modos de precision configurables.

## Comparativa con modelos similares

La comparativa natural es interna al propio repositorio, ya que reune detectores de la misma categoria bajo un protocolo comun. Se comparan tres detectores ligeros de 320x320 y dos de 640x640.

| Modelo | Entrada | GMACs | AP (20T) | FPS (20T) | FPS (8T) | Licencia |
|---|---|---:|---:|---:|---:|---|
| `nanodet_plus_m_320` | 320x320 | 0,474 | 0,268091 | 207,9 | 121,9 | No disponible |
| `picodet_s_320_coco_lcnet` | 320x320 | 0,555 | 0,114786 | 180,5 | 121,8 | No disponible |
| `yolox_nano` | 416x416 | 0,824 | 0,251561 | 175,6 | 132,5 | No disponible |
| `yolov5n` | 640x640 | 2,714 | 0,273695 | 53,4 | 38,1 | No disponible |
| `yolov8n` | 640x640 | 4,891 | 0,367637 | 26,7 | 25,1 | No disponible |

Frente a alternativas externas (por ejemplo, los mismos detectores en sus repositorios originales de Ultralytics, Megvii o PaddleDetection), la diferencia es que aqui se ofrece el binario OM ya compilado y la evidencia de precision y FPS en Ascend 310B, algo que los repositorios originales no proporcionan. No se dispone de datos de benchmarks de terceros en la informacion proporcionada para establecer una comparacion con cifras externas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier expectativa en ese sentido es erronea.
- La licencia no esta declarada, lo que impide asumir permisos de uso comercial; es imprescindible contactar con el autor o verificar la licencia de cada detector original antes de produccion.
- Los resultados de AP y FPS son mediciones del autor bajo su propio protocolo; no han pasado por una revision independiente y pueden no ser reproducibles en otro hardware o configuracion de CANN.
- La precision puede degradarse de forma severa segun el modo de cuantizacion elegido (caso de RetinaNet-9 con force_fp16 en 20T, que cae a 0,076 de AP); no debe asumirse que cualquier modo de precision es seguro.
- El perfil 20T no garantiza mayor throughput que el 8T en todos los modelos; es necesario medir por caso.
- Algunos modelos presentan discrepancias entre el AP medido en GPU y en Ascend (por ejemplo, `nanodet_legacy_m05_320` baja de 0,134537 a 0,118908), lo que indica sensibilidad a la conversion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.
- El contenido de la model card esta mayoritariamente en chino; la documentacion de reproduccion esta en `docs/` y conviene revisarla antes de usar los artefactos.
- Riesgo de alucinacion: no aplica directamente, pero si el riesgo de falsos positivos y negativos propio de cada detector en escenas fuera de la distribucion de COCO.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zhouxzh/ascend310b-coco-detector-benchmarks
- Espejo HF Mirror: https://hf-mirror.com/zhouxzh/ascend310b-coco-detector-benchmarks
- Manifiesto de sumas SHA-256: https://huggingface.co/zhouxzh/ascend310b-coco-detector-benchmarks/blob/main/SHA256SUMS
- Contrato de evaluacion y correspondencia ONNX-OM: https://huggingface.co/zhouxzh/ascend310b-coco-detector-benchmarks/blob/main/docs/01-evaluation-contract.md
- Guia de reproduccion y evidencia: https://huggingface.co/zhouxzh/ascend310b-coco-detector-benchmarks/blob/main/docs/02-reproduction-and-evidence.md
- Tablas CANN9: https://huggingface.co/zhouxzh/ascend310b-coco-detector-benchmarks/blob/main/docs/tables/cann9/README.md
- Resultados brutos CANN7: https://huggingface.co/zhouxzh/ascend310b-coco-detector-benchmarks/blob/main/docs/04-cann7-raw-results.md
- Resultados brutos CANN8: https://huggingface.co/zhouxzh/ascend310b-coco-detector-benchmarks/blob/main/docs/05-cann8-raw-results.md
- Resultados brutos CANN9: https://huggingface.co/zhouxzh/ascend310b-coco-detector-benchmarks/blob/main/docs/06-cann9-raw-results.md
- Resultados brutos de msprof: https://huggingface.co/zhouxzh/ascend310b-coco-detector-benchmarks/blob/main/docs/07-msprof-raw-results.md
- Indice de documentacion: https://huggingface.co/zhouxzh/ascend310b-coco-detector-benchmarks/blob/main/docs/README.md
- Paper SSD (arXiv:1512.02325): https://arxiv.org/abs/1512.02325
- Paper MobileNetV2/SSDLite (arXiv:1905.02244): https://arxiv.org/abs/1905.02244
- Paper YOLOX (arXiv:2107.08430, referenciado como arXiv:2111.00902 en los tags): https://arxiv.org/abs/2111.00902
- Paper NanoDet (arXiv:2110.09585): https://arxiv.org/abs/2110.09585
- Paper referenciado arXiv:2405.14458: https://arxiv.org/abs/2405.14458
- Paper referenciado arXiv:2502.12524: https://arxiv.org/abs/2502.12524
- Paper referenciado arXiv:2509.25164: https://arxiv.org/abs/2509.25164
