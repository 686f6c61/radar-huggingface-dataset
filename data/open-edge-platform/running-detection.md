# open-edge-platform/running-detection

## Resumen

Running detection es un caso de uso de analitica para entornos de metro, publicado por open-edge-platform, que detecta personas que corren o se desplazan por encima de un umbral de velocidad configurable. Se construye sobre YOLO26 (Ultralytics, por defecto) o DETR (Facebook, como alternativa), ambos detectores de objetos entrenados con COCO, y se exporta a OpenVINO IR con soporte para FP32, FP16 e INT8.

El pipeline combina deteccion de objetos, seguimiento multiobjeto mediante el `gvatrack` de DLStreamer (filtro de Kalman) y estimacion de velocidad por desplazamiento del centro de la caja delimitadora entre fotogramas. Cada persona detectada recibe un ID de seguimiento persistente y se marca como "corriendo" cuando la velocidad estimada supera el umbral durante una ventana sostenida, lo que suprime el ruido de un solo fotograma.

Es relevante porque ofrece una implementacion lista para desplegar en CPU, GPU y NPU de Intel mediante OpenVINO, con variantes de distinto tamano para equilibrar rendimiento y recall en escenas densas, y con la opcion de cambiar a un detector transformer con licencia permisiva (Apache-2.0) cuando el licenciamiento AGPL de YOLO26 no es aceptable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector YOLO26 (Ultralytics, por defecto) o DETR (Facebook, alternativa) + tracker `gvatrack` de DLStreamer (filtro de Kalman) |
| Parametros totales | No disponible (depende de la variante: `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l` o `detr-resnet-50`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 (mixed-precision con NNCF) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | MIT (repositorio); los pesos base tienen su propia licencia: YOLO26 AGPL-3.0, DETR Apache-2.0 |
| Formato de pesos | OpenVINO IR (`.xml`/`.bin`) y directorio `*_openvino_model/`; pesos originales PyTorch |

## Arquitectura y entrenamiento

El pipeline parte de un detector de objetos entrenado sobre COCO y filtrado en tiempo de ejecucion a la clase `person` (clase 0 de COCO). La variante por defecto es YOLO26 en cuatro tamanos (`yolo26n`, `yolo26s`, `yolo26m`, `yolo26l`) con entrada de 640 x 640 y salida `[1, 300, 6]`. Como alternativa se ofrece DETR (`detr-resnet-50`), un detector basado en transformer y libre de NMS, con entrada de 800 x 800 y salida `[1, 100, 6]`; el script de exportacion incrusta en el IR de OpenVINO la normalizacion, la decodificacion de cajas y el remapeo de clases, de modo que ambos modelos producen el mismo formato de salida y los mismos IDs de clase.

Sobre las detecciones se aplica el tracker `gvatrack` de DLStreamer, que asigna un ID persistente a cada persona entre fotogramas. La velocidad se estima a partir del desplazamiento del centro de la caja delimitadora entre fotogramas consecutivos, y la condicion de "corriendo" exige que la velocidad supere el umbral durante una ventana corta y sostenida. La cuantizacion INT8 se realiza con cuantizacion post-entrenamiento de NNCF usando un fotograma de calibracion extraido del video de ejemplo; la model card advierte que para precision de produccion debe sustituirse por un conjunto de calibracion representativo. No se detallan en la informacion disponible el numero de tokens ni la composicion del dataset de entrenamiento, mas alla de que los detectores base se entrenaron con COCO.

## Capacidades

- Deteccion de objetos de la clase `person` en video, con variantes de distinto tamano para ajustar rendimiento y recall.
- Seguimiento multiobjeto con IDs persistentes por persona mediante filtro de Kalman (`gvatrack`).
- Estimacion de velocidad por persona a partir del desplazamiento de la caja delimitadora entre fotogramas.
- Clasificacion de "corriendo" mediante umbral de velocidad configurable y ventana de sostenimiento temporal.
- Ejecucion en CPU, GPU y NPU de Intel mediante OpenVINO, con precisiones FP32, FP16 e INT8.
- Compatibilidad con el mismo pipeline de DLStreamer tanto para YOLO26 como para DETR, seleccionable con la constante `MODEL` en cada ejemplo.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling ni agentes; es un modelo de vision por computador.

## Casos de uso

- Seguridad en andenes: detectar personas que corren hacia puertas de tren que se cierran o cruzan el anden a toda velocidad, usando el seguimiento persistente para no confundir una deteccion aislada con una carrera real.
- Deteccion de incidentes: identificar carreras repentinas que puedan indicar una persecucion, una reyerta o una emergencia, aprovechando la ventana de sostenimiento para reducir falsos positivos por ruido de un fotograma.
- Monitorizacion de flujo de personas: distinguir el paso normal del movimiento rapido anormal en vestibulos y pasillos, con variantes grandes (`yolo26m`, `yolo26l`) para mejorar el recall en escenas densas.
- Zonas de velocidad restringida: aplicar un umbral de velocidad en escaleras mecanicas, rampas y escaleras fijas para marcar incumplimientos de zonas de solo caminar.
- Despliegue en edge de alta tasa de fotogramas: usar `yolo26n` o `yolo26s` en INT8 sobre CPU o NPU de Intel para procesar video en directo con baja latencia.
- Sustitucion por licencia: emplear DETR (`detr-resnet-50`, Apache-2.0) en lugar de YOLO26 (AGPL-3.0) cuando el producto distribuido no pueda asumir obligaciones AGPL, aceptando un menor rendimiento por fotograma.
- Analitica retrospectiva de grabaciones: procesar video almacenado con el mismo pipeline de OpenVINO y DLStreamer para extraer eventos de carrera y revisar incidentes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware soportado: CPU, GPU y NPU de Intel mediante OpenVINO. FP32 solo en CPU y GPU; FP16 e INT8 en CPU, GPU y NPU.
- VRAM estimada: no disponible. Depende de la variante elegida (`yolo26n` a `yolo26l` o `detr-resnet-50`) y de la precision; la model card no publica cifras.
- GPU recomendadas: no disponible. El modelo esta orientado a aceleracion OpenVINO en hardware Intel (CPU, GPU integrada o discreta y NPU); no se indican modelos concretos.
- Cabe en GPU de consumo: no disponible, aunque las variantes `yolo26n` y `yolo26s` en INT8 estan pensadas para despliegue edge de alta tasa de fotogramas.
- Opciones de despliegue: OpenVINO (runtime de inferencia), DLStreamer con `gvatrack` para el pipeline de video, y los scripts de exportacion y cuantizacion incluidos (`export_and_quantize.sh`). Requiere Python 3.11+ y `ffmpeg` para codificar el video de salida.
- Latencia y throughput estimados: no disponible. La model card solo indica cualitativamente que YOLO26 ofrece el maximo throughput en dispositivos edge y que DETR es mas pesado y funciona a una tasa de fotogramas menor.

## Comparativa con modelos similares

| Modelo | Variantes | Entrada | Salida | Licencia | Notas |
|---|---|---|---|---|---|
| YOLO26 (por defecto) | `yolo26n`, `yolo26s`, `yolo26m`, `yolo26l` | 640 x 640 | `[1, 300, 6]` | AGPL-3.0 | Maximo throughput en edge; recomendado para alta tasa de fotogramas |
| DETR | `detr-resnet-50` | 800 x 800 | `[1, 100, 6]` | Apache-2.0 | Detector transformer sin NMS; mas pesado y con menor tasa de fotogramas |

No se dispone en la informacion proporcionada de comparativas con otros modelos de deteccion o de analitica de velocidad.

## Limitaciones y advertencias

- La licencia MIT del repositorio no cubre los pesos base: YOLO26 se distribuye bajo AGPL-3.0, lo que impone obligaciones de copyleft en uso comercial o distribuido; DETR es Apache-2.0 y evita ese problema a cambio de menor rendimiento.
- La cuantizacion INT8 del script usa un unico fotograma de calibracion extraido del video de ejemplo; la model card advierte que para precision de produccion debe sustituirse por un conjunto de calibracion representativo.
- La estimacion de velocidad se basa en el desplazamiento en pixeles del centro de la caja entre fotogramas, por lo que depende de la calibracion de la camara y de la perspectiva; no se documenta conversion a unidades fisicas.
- Solo se detecta la clase `person`; no hay deteccion de otros objetos ni de atributos como direccion, edad o porte.
- El pipeline requiere DLStreamer y el tracker `gvatrack`, lo que limita el despliegue a entornos compatibles con esa pila; la validacion previa se hizo con la pila de desarrollo RC1.
- No hay datos publicados de benchmarks, latencia, throughput ni tasas de falsos positivos, por lo que la evaluacion en produccion debe hacerse con datos propios.
- El modelo esta etiquetado solo para ingles (`en`), aunque al ser un detector de vision el impacto linguistico es limitado.
- Riesgo de sesgos y alucinacion: no disponible en la informacion proporcionada; al ser un detector, el riesgo principal es de falsos positivos y falsos negativos en escenas densas u oclusiones.

## Enlaces

- Hugging Face: https://huggingface.co/open-edge-platform/running-detection
- Documentacion de YOLO26 (Ultralytics): https://docs.ultralytics.com/models/yolo26/
- DETR ResNet-50 (Facebook): https://huggingface.co/facebook/detr-resnet-50
- Guia de instalacion de OpenVINO GenAI: https://docs.openvino.ai/2026/get-started/install-openvino/install-openvino-genai.html
- Guia de instalacion de DLStreamer en Ubuntu: https://docs.openedgeplatform.intel.com/dev/edge-ai-libraries/dlstreamer/install/install_guide_ubuntu.html
- Script de exportacion y cuantizacion: https://huggingface.co/open-edge-platform/running-detection/resolve/main/export_and_quantize.sh
- Paper de DETR (arXiv:2005.12872): https://arxiv.org/abs/2005.12872
