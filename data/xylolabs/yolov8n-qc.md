# Xylolabs/YOLOv8n-QC

## Resumen

YOLOv8n-QC es una colección de binarios de contexto QNN cuantizados del detector de objetos Ultralytics YOLOv8n, preparados para ejecutarse sobre la NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor de ejecución QNN. Lo publica el usuario Xylolabs en Hugging Face y se distribuye como artefacto de despliegue en el borde (edge), no como pesos entrenables: incluye builds W8A8 y W8A16 para el modelo `1x3x640x640` con 80 clases COCO.

El interés practico reside en que permite ejecutar deteccion de objetos en tiempo real sobre hardware Qualcomm de gama media (medido en un QCS6490 DragonWing con Hexagon HTP v68) con latencias de 7,24 ms y 138 FPS en W8A8, y 18,7 ms y 53,4 FPS en W8A16, manteniendo una similitud coseno frente a FP32 superior a 0,999 en ambos casos. El repositorio ocupa aproximadamente 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Ultralytics YOLOv8n (detector de objetos de una etapa, 3 cabezas de deteccion crudas pre-DFL) |
| Parametros totales | no disponible (YOLOv8n es el modelo nano de la familia YOLOv8; no se detalla el recuento en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija `1x3x640x640`) |
| Tipos de cuantizacion | W8A8 y W8A16 (binarios de contexto QNN) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje; las etiquetas son las 80 clases COCO) |
| Licencia | AGPL-3.0 (heredada de Ultralytics YOLOv8n) |
| Formato de pesos | ONNX / binarios de contexto QNN (`*_ctx.onnx`) para ONNX Runtime QNN |

## Arquitectura y entrenamiento

El modelo subyacente es YOLOv8n de Ultralytics, un detector de objetos de una etapa con backbone y neck convolucionales y tres cabezas de deteccion crudas antes de la capa DFL (Distribution Focal Loss). La entrada es fija, con forma `1x3x640x640`, y la salida corresponde a 80 clases COCO. No se trata de un modelo reentrenado ni ajustado: el autor parte del YOLOv8n de Ultralytics y genera binarios de contexto QNN cuantizados para la NPU Hexagon.

Las variantes publicadas son W8A8 (pesos y activaciones en 8 bits, 3,69 MB) y W8A16 (pesos en 8 bits, activaciones en 16 bits, 3,85 MB). La cuantizacion se realiza para el objetivo QNN/Hexagon HTP v68 y se ejecuta con `onnxruntime-qnn`. No se documentan en la informacion disponible detalles del dataset de calibracion, el numero de muestras usadas ni el proceso de cuantizacion paso a paso.

## Capacidades

- Deteccion de objetos en imagenes de entrada fija `1x3x640x640` sobre 80 clases COCO.
- Ejecucion acelerada en NPU Qualcomm Hexagon (HTP v68 en la medicion publicada) mediante ONNX Runtime con el proveedor QNN.
- Dos perfiles de precision intercambiables: W8A8 orientado a maximo rendimiento y W8A16 orientado a mayor fidelidad numerica.
- Salidas crudas de las tres cabezas pre-DFL, lo que exige un postprocesado (decodificacion DFL y NMS) en el pipeline de la aplicacion.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Vision en el borde para camaras IP o de vigilancia: el detector se ejecuta en la NPU del SoC y procesa flujos de video a 138 FPS en W8A8, suficiente para multiples camaras a 30 FPS por dispositivo.
- Robotica movil y drones con SoC Qualcomm: la latencia de 7,2 ms en W8A8 permite bucles de percepcion a alta frecuencia sin cargar la CPU ni la GPU.
- Automocion y ADAS de bajo coste: deteccion de peatones, vehiculos y senales con un modelo de 3,69 MB que cabe en memoria muy limitada.
- Control de calidad industrial en linea: inspeccion de piezas en cinta transportadora usando la NPU integrada en el controlador.
- Dispositivos IoT con camara (timbre, camara de puerta, wearables): inferencia local sin enviar video a la nube, con consumo energetico reducido al usar Hexagon.
- Sistemas de conteo y analitica de aforo: deteccion de personas en comercios o transporte publico con postprocesado propio sobre las salidas crudas pre-DFL.
- Evaluacion y prototipado de despliegues QNN: el repositorio incluye un script `run_edge_vision_qc.py` y un archivo `yolov8n_eval.npz` para validar precision y rendimiento antes de integrar el binario en produccion.

## Benchmarks y rendimiento

Medido en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada `1x3x640x640`):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 3,69 MB | 138,08 FPS | 7,242 ms | 0,999044 |
| QCS6490 DragonWing | W8A16 | 3,85 MB | 53,43 FPS | 18,715 ms | 0,999806 |

No se han publicado en la informacion disponible resultados de mAP u otras metricas de deteccion (por ejemplo, mAP@50 o mAP@50-95 sobre COCO) para estas variantes cuantizadas.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon, con binarios generados para HTP v68 (QCS6490 DragonWing en las mediciones publicadas).
- VRAM/espacio en memoria: los binarios pesan 3,69 MB (W8A8) y 3,85 MB (W8A16); el repositorio completo ocupa unos 0,2 GB.
- GPU: no aplica; el artefacto esta pensado para la NPU Hexagon, no para GPU NVIDIA ni AMD.
- No cabe en el sentido habitual de GPU de consumo porque no es un formato para CUDA; para ejecucion en CPU o GPU convencional habria que usar el ONNX original de YOLOv8n, no estos binarios de contexto QNN.
- Opciones de despliegue: ONNX Runtime con `onnxruntime-qnn` sobre dispositivos Qualcomm; el repositorio incluye el script `run_edge_vision_qc.py` como referencia de ejecucion.
- Latencia y throughput: 7,242 ms y 138,08 FPS en W8A8; 18,715 ms y 53,43 FPS en W8A16, ambos en QCS6490 DragonWing en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| YOLOv8n-QC (W8A8) | no disponible (YOLOv8n) | 1x3x640x640 | no aplica | 138,08 FPS / 7,242 ms en QCS6490 | AGPL-3.0 | Hugging Face (Xylolabs/YOLOv8n-QC) |
| YOLOv8n (Ultralytics, FP32 ONNX) | no disponible | 1x3x640x640 | no aplica | no disponible en la informacion | AGPL-3.0 | GitHub Ultralytics |
| YOLOv8s / YOLOv8m (Ultralytics) | no disponible | 1x3x640x640 | no aplica | no disponible en la informacion | AGPL-3.0 | GitHub Ultralytics |

La comparativa se limita a la familia YOLOv8 de Ultralytics porque no se han proporcionado datos de otros detectores cuantizados para Hexagon. No se dispone de cifras de rendimiento de las alternativas en el mismo hardware.

## Limitaciones y advertencias

- La licencia AGPL-3.0 heredada de Ultralytics YOLOv8n impone obligaciones de copyleft: el uso comercial en productos distribuidos o en servicios en red requiere evaluar el cumplimiento o adquirir una licencia comercial de Ultralytics.
- Los binarios estan generados para un objetivo concreto (Hexagon HTP v68); no son portables a otras versiones de HTP ni a otros aceleradores sin regenerar el contexto QNN.
- La entrada es fija `1x3x640x640`; no se soportan resoluciones dinamicas sin reexportar el modelo.
- Las salidas son cabezas crudas pre-DFL, por lo que la aplicacion debe implementar decodificacion DFL y NMS; no se incluye un pipeline de postprocesado completo en la informacion disponible.
- No se publican metricas de precision de deteccion (mAP) de las variantes cuantizadas, solo similitud coseno frente a FP32; la fidelidad numerica no garantiza por si sola el mismo mAP.
- El modelo solo detecta las 80 clases COCO; no cubre clases personalizadas ni dominios especificos sin reentrenamiento.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/YOLOv8n-QC
- Benchmarks detallados: BENCHMARKS.md (referenciado en la model card del repositorio)
- Aviso de licencia: NOTICE (referenciado en la model card del repositorio)
- Ultralytics YOLOv8n: https://github.com/ultralytics/ultralytics
- Script de ejecucion: `yolov8n-qc/run_edge_vision_qc.py` (incluido en el repositorio)
- Assets del proyecto: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/
