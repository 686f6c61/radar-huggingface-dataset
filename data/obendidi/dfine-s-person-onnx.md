# obendidi/dfine-s-person-ONNX

## Resumen

D-FINE-S Person es un detector de objetos de una sola clase ("persona") derivado de la arquitectura D-FINE-S y ajustado específicamente para escenas con aglomeraciones y oclusiones parciales. Lo desarrolla el autor obendidi bajo licencia Apache-2.0 como componente del ecosistema Trackflow, una herramienta de seguimiento multiobjeto (MOT). El modelo parte de los pesos oficiales de D-FINE-S entrenados solo sobre COCO y se reajusta con imágenes densas de personas procedentes de Open Images, COCO y escenas de multitud sintéticas, evitando así los términos de conjuntos de datos no comerciales habituales en este dominio (CrowdHuman, MOT17, MOT20, etc.).

La motivación es concreta: los detectores entrenados en COCO fallan en multitudes porque COCO marca los grupos densos como regiones ignoradas (`iscrowd=1`), de modo que el modelo nunca aprende a separar individuos solapados. Este reajuste recupera esa capacidad manteniendo una licencia permisiva y un pipeline de datos totalmente comercializable.

Técnicamente es un transformer de detección (familia DETR con decodificación iterativa de refinamiento, característica de D-FINE) de 10,2 millones de parámetros, exportado a ONNX con entrada estática de 640×960 píxeles y 43,2 MB en FP32. Se distribuye con variantes FP16 e INT8 y está pensado para ejecutarse en CPU, GPU y CoreML (Apple Silicon).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE-S (transformer de detección derivado de DETR, con refinamiento iterativo de cajas) |
| Parametros totales | 10,2 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada fija 640×960) |
| Tipos de cuantizacion | FP32 (referencia), FP16, INT8 dinámica (solo MatMul/Gemm; convoluciones en FP32) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (opsets 16), entrada estática `[1, 3, 640, 960]` |
| Tamano del repositorio | 0,1 GB |
| Entrada | `pixel_values`, float32 `[1, 3, 640, 960]`, RGB en `[0, 1]`, sin normalización media/std |
| Salidas | `logits` `[1, 300, 1]` (sigmoide para clase "person"), `pred_boxes` `[1, 300, 4]` normalizadas `[cx, cy, w, h]` |
| Clases | 1 (persona) |

## Arquitectura y entrenamiento

D-FINE-S es un detector de la familia DETR que incorpora refinamiento iterativo de las cajas predichas por el decodificador, lo que mejora la localización fina sin aumentar el coste computacional de forma significativa. El modelo exportado mantiene la cabeza de detección con 300 consultas (queries), cada una con un logit de clase y una caja normalizada. La exportación se realizó desde los pesos EMA de PyTorch mediante `DFineForObjectDetection` de Transformers (versión 4.52.4, opset 16) y se simplificó con `onnxslim` para fijar la forma estática `[1, 3, 640, 960]`, condición necesaria para que CoreML ejecute el grafo en GPU.

El reajuste parte de `dfine_s_coco.pth` (sin preentrenamiento en Objects365) y utiliza aproximadamente 18.300 imágenes: 8.000 escenas densas de personas de Open Images V6 (excluyendo cajas `IsGroupOf`, `IsDepiction` e `IsInside`), 5.000 escenas de multitud sintéticas generadas pegando máscaras de instancia de personas de Open Images, 4.500 imágenes de personas de COCO 2017 (sin imágenes con `iscrowd=1`) y 800 imágenes de COCO sin personas como negativos. El entrenamiento se hace a resolución nativa 640×960 con zoom-out aleatorio (escala 1,0–3,5) y recortes por IoU, partiendo de un checkpoint 640×640 ya ajustado con los mismos datos. No se emplearon CrowdHuman, Objects365, WiderPerson, CityPersons, EuroCity Persons, BDD100K, MOTSynth, MOT17, MOT20, DanceTrack ni SportsMOT. La AP de validación en un split retenido de Open Images es 0,514 (AP50 0,756).

## Capacidades

- Detección de personas en imágenes RGB con resolución fija 640×960, hasta 300 instancias por imagen.
- Detección robusta en multitudes densas y con oclusiones parciales, gracias al reajuste sobre escenas densas y sintéticas.
- Salida de cajas normalizadas y logits de confianza listos para umbralizar con sigmoide.
- Compatible con seguimiento multiobjeto mediante Trackflow (BoT-SORT y OC-SORT), incluyendo ejecución en CPU, GPU y CoreML.
- Variantes de precisión FP16 e INT8 con pérdidas de HOTA acotadas (ver sección de benchmarks).
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje: es exclusivamente un detector visual de una clase.

## Casos de uso

- Seguimiento de personas en vídeo de vigilancia urbana: combinado con Trackflow y BoT-SORT a umbral 0,50, el detector mantiene identidades estables en escenas con aglomeración gracias a su reajuste sobre multitudes; los benchmarks MOT17-val y MOT20-val muestran mejoras claras frente a detectores COCO.
- Análisis de aforo en interiores (centros comerciales, estaciones, eventos): con umbral 0,45 encuentra más personas en grupos densos, a costa de más falsos positivos en zonas poco pobladas; útil cuando prima el recuento sobre la precisión.
- Despliegue en dispositivos Apple Silicon: la variante FP16 alcanza 54 FPS en CoreML sobre M4 Pro (frente a 44 FPS en FP32), lo que permite procesar vídeo 1080p en tiempo real en un portátil sin GPU dedicada.
- Procesamiento en CPU de servidores sin acelerador: FP32 a 17,4 FPS y 57,5 ms por fotograma en M4 Pro CPU; adecuado para pipelines de análisis por lotes o vigilancia de bajo caudal.
- Integración en pipelines de visión con ONNX Runtime: al ser un grafo ONNX estático, se puede insertar en servicios existentes de inferencia (por ejemplo, con `onnxruntime` o servidores compatibles) sin dependencias de PyTorch.
- Análisis de multitudes en eventos deportivos o conciertos: detecta asistentes y espectadores, lo que es útil para estimación de aforo aunque penalice las métricas de seguimiento en conjuntos como SportsMOT, que no etiquetan espectadores.
- Prototipado rápido con `trackflow run crowd.mp4 --model obendidi/dfine-s-person-ONNX`: un único comando permite evaluar el detector sobre vídeo propio con umbral ajustable.

## Benchmarks y rendimiento

Resultados de seguimiento (HOTA / DetA) con el script `scripts/eval_benchmarks.py` de Trackflow, sin frames de MOT17, MOT20, DanceTrack ni SportsMOT en el entrenamiento:

| Detector | Tracker, umbral | MOT17-val | MOT20-val | DanceTrack-dev | SportsMOT-dev | HOTA medio |
|---|---|---|---|---|---|---|
| `rtdetr-v2-r18` (COCO) | botsort, 0,45 | 46,54 / 40,50 | 24,25 / 17,47 | 38,75 / 51,39 | 45,30 / 42,10 | 38,71 |
| `dfine-s` (COCO) | botsort, 0,45 | 45,93 / 39,11 | 23,36 / 17,10 | 39,32 / 52,34 | 46,74 / 43,34 | 38,84 |
| este modelo | botsort, 0,45 | 49,32 / 45,00 | 36,82 / 36,42 | 44,90 / 58,69 | 38,64 / 26,95 | 42,42 |
| este modelo | botsort, 0,50 | 50,26 / 45,35 | 35,24 / 33,39 | 44,43 / 60,86 | 41,51 / 30,93 | 42,86 |
| este modelo | ocsort, 0,50 | 50,47 / 45,09 | 34,86 / 32,32 | 47,65 / 59,77 | 42,52 / 32,02 | 43,87 |

Velocidad y paridad (Apple M4 Pro, 20 fotogramas 1080p densos de MOT17-val y MOT20-val, batch 1):

| Modelo | Entrada | Tamano | CPU | CoreML | Paridad CoreML vs. CPU |
|---|---|---|---|---|---|
| `rtdetr-v2-r18` (COCO) | 640×640 | 81,1 MB | 12,8 FPS (78,0 ms) | 10,2 FPS (97,8 ms) | IoU media 1,0000, Δconf máx. 0,0002 |
| `dfine-s` (COCO) | 640×640 | 41,5 MB | 26,0 FPS (38,5 ms) | 10,4 FPS (95,9 ms) | IoU media 1,0000, Δconf máx. 0,0000 |
| este modelo | 640×960 | 43,2 MB | 17,4 FPS (57,5 ms) | 43,4 FPS (23,1 ms) | IoU media 1,0000, Δconf máx. 0,0000, 737/737 cajas |

Variantes de precisión y efecto en HOTA (botsort / ocsort, umbral 0,50):

| Fichero | Flag de Trackflow | Tamano | Cambio HOTA vs. FP32 |
|---|---|---|---|
| `onnx/model.onnx` | `--precision fp32` | 43,2 MB | referencia |
| `onnx/model_fp16.onnx` | `--precision fp16` | 21,8 MB | MOT17 −0,08 / +0,04; MOT20 −0,14 / −0,12; DanceTrack −0,34 / −0,67; SportsMOT +0,18 / −0,67 |
| `onnx/model_int8.onnx` | `--precision int8` | 27,2 MB | MOT17 −0,75 / −0,30; MOT20 −1,14 / −1,02; DanceTrack +0,39 / −0,02; SportsMOT +0,55 / −0,54 |

## Requisitos de hardware

- VRAM estimada: el modelo es muy ligero (10,2 M de parámetros); en FP32 ocupa 43,2 MB de pesos y en FP16 21,8 MB. En GPU dedicada, la inferencia completa cabe holgadamente en menos de 1 GB de VRAM incluyendo activaciones, aunque el dato exacto de VRAM pico no está disponible.
- GPU recomendadas: cualquier GPU con soporte de ONNX Runtime (CUDA o CoreML); funciona sin problemas en RTX 4090, A100, H100 y GPUs integradas. En Apple Silicon, CoreML en M4 Pro alcanza 43,4 FPS en FP32 y 54 FPS en FP16.
- GPU de consumo: sí, cabe en cualquier GPU de consumo moderna e incluso en iGPU; el cuello de botella es la resolución de entrada (640×960), no el tamaño del modelo.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, CoreML), Trackflow (`trackflow run`), y cualquier servidor compatible con ONNX. No se distribuyen pesos en formato GGUF ni safetensors; solo ONNX.
- Latencia y throughput: en M4 Pro, 57,5 ms/fotograma en CPU (17,4 FPS) y 23,1 ms/fotograma en CoreML (43,4 FPS) con FP32; FP16 sube a 54 FPS en CoreML. En INT8 la velocidad en CPU es equivalente a FP32 y su ventaja principal es el menor tamaño de descarga.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque | HOTA medio (botsort/ocsort, 0,45–0,50) |
|---|---|---|---|---|---|
| este modelo (D-FINE-S Person) | 10,2 M | 640×960 | Apache-2.0 | Persona, multitudes densas | 42,42–43,87 |
| `dfine-s` (COCO) | no disponible | 640×640 | Apache-2.0 | Detección COCO 80 clases | 38,84 |
| `rtdetr-v2-r18` (COCO) | no disponible | 640×640 | Apache-2.0 | Detección COCO (RT-DETR v2) | 38,71 |

La comparativa se limita a los detectores incluidos en los benchmarks del autor; no se dispone de datos de otros detectores específicos de personas (CrowdHuman, WiderPerson) en la información proporcionada.

## Limitaciones y advertencias

- En retransmisiones deportivas detecta también espectadores, que SportsMOT no etiqueta; por eso sus puntuaciones en SportsMOT (38,64–42,52) quedan por debajo de los detectores COCO (45,30–46,74).
- El umbral 0,45 mejora el recuento en multitudes pero incrementa los falsos positivos en escenas poco densas; el 0,50 es el ajuste general recomendado.
- La cuantización INT8 solo afecta a MatMul/Gemm; cuantizar también las convoluciones redujo un 21 % las detecciones, por lo que se descartó. La variante INT8 no acelera en CPU respecto a FP32.
- La entrada es estática (640×960): no admite resoluciones arbitrarias sin reexportar el grafo, lo que limita su uso en pipelines con imágenes de otras proporciones.
- Modelo de una sola clase: no detecta otras categorías de objetos ni proporciona atributos (pose, edad, género).
- No hay información sobre sesgos demográficos, de género o de tono de piel en la información proporcionada; al ser un detector de personas, conviene auditar su comportamiento antes de usarlo en aplicaciones de vigilancia o toma de decisiones.
- Riesgo de alucinación en el sentido de falsos positivos: en escenas con patrones que se asemejan a personas (maniquíes, reflejos, carteles) puede emitir detecciones espurias, especialmente con umbrales bajos.
- Licencia Apache-2.0: permite uso comercial, pero el autor advierte que el modelo se entrenó solo con datos comercialmente utilizables; no se ofrece garantía sobre el cumplimiento legal en jurisdicciones con normativa específica de videovigilancia.
- No se han publicado métricas de calibración de confianza ni estudios de robustez ante condiciones adversas (lluvia, poca luz, cámaras térmicas).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/obendidi/dfine-s-person-ONNX
- Repositorio Trackflow: https://github.com/obendidi/trackflow
- Paquete Python Trackflow: `pip install trackflow-python` (referenciado en la model card)
