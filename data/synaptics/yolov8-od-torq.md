# Synaptics/yolov8-od-torq

## Resumen

Synaptics/yolov8-od-torq es un paquete de modelos de deteccion de objetos YOLOv8 (variantes nano y small) exportados a TFLite con cuantizacion INT8 y compilados con el compilador Torq de Synaptics para la NPU SL2610. Lo desarrolla Synaptics a partir de los pesos oficiales de Ultralytics (yolov8n.pt y yolov8s.pt) y esta pensado para ejecutar inferencia de deteccion en el hardware de borde de la compania.

El repositorio incluye seis variantes organizadas por modelo y resolucion de entrada (224, 320 y 640 pixeles), cada una con un fichero `model.vmfb` compilado para SL2610, un `source.tflite` cuantizado con entrada y salida FP32, y metadatos con los flags de compilacion y los checksums SHA-256. La salida sigue el formato estandar de YOLOv8: 84 canales por candidato (4 coordenadas de caja y 80 puntuaciones de clase COCO), que el usuario debe decodificar aplicando NMS.

Es relevante porque muestra el flujo completo de despliegue de un detector de objetos en una NPU concreta: cuantizacion INT8 con LiteRT, compilacion con torq-compiler v3.0.0b3 y verificacion con torq-runtime 3.0.0b3 en placas SL2619. Su licencia AGPL-3.0 y la ausencia de benchmarks propios de precision y latencia limitan su uso directo en produccion sin validacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (red convolucional de deteccion de objetos, familia Ultralytics) |
| Parametros totales | No disponible en la informacion proporcionada (variantes nano y small de YOLOv8; cifras exactas no indicadas) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica: modelo de vision con entrada de imagen fija (224x224, 320x320 o 640x640 segun variante) |
| Tipos de cuantizacion | INT8 (entrada signed int8 en VMFB; TFLite de origen con I/O FP32) |
| Idiomas soportados | Ingles (etiqueta `en` del repositorio); las clases son nombres COCO en ingles |
| Licencia | AGPL-3.0 (heredada de Ultralytics YOLOv8) |
| Formato de pesos | VMFB (Torq-compiled), TFLite (LiteRT), metadatos JSON y labels.json |

Variantes incluidas y formas de E/S:

| Variante | Entrada (NCHW, signed int8) | Salida (FP32) |
|---|---|---|
| yolov8n-224-int8 | 1x3x224x224 | 1x84x1029 |
| yolov8n-320-int8 | 1x3x320x320 | 1x84x2100 |
| yolov8n-640-int8 | 1x3x640x640 | 1x84x8400 |
| yolov8s-224-int8 | 1x3x224x224 | 1x84x1029 |
| yolov8s-320-int8 | 1x3x320x320 | 1x84x2100 |
| yolov8s-640-int8 | 1x3x640x640 | 1x84x8400 |

## Arquitectura y entrenamiento

La arquitectura de partida es YOLOv8, el detector convolucional de un solo estadio de Ultralytics, en sus variantes nano (yolov8n.pt) y small (yolov8s.pt). Los modelos originales estan entrenados sobre el conjunto COCO con 80 clases, pero esta publicacion no reentrena los pesos: parte de los checkpoints oficiales y aplica un proceso de exportacion y compilacion.

El proceso es el siguiente: exportacion a LiteRT/TFLite con cuantizacion INT8 de Ultralytics usando imagenes de COCO8 para la calibracion de smoke-test, y posterior compilacion con torq-compiler v3.0.0b3 y los flags `--torq-convert-dtypes --torq-eliminate-input-quantize-prefix`, que eliminan el prefijo de cuantizacion de la entrada. Cada `metadata.json` registra shapes, tamanos, flags y SHA-256 de ambos ficheros de modelo. Los artefactos se verificaron con inferencia de imagen en todas las variantes usando los wheels de torq-runtime 3.0.0b3 para x86_64 y aarch64, incluida una placa SL2619; la etiqueta v3.0.0b3 indica compatibilidad con ese runtime.

El preprocesado requerido para VMFB es: letterbox al tamano objetivo, conversion BGR a RGB, disposicion NCHW y resta de 128 a cada pixel de 8 bits para obtener la entrada signed int8. La salida contiene 4 coordenadas de caja y 80 puntuaciones de clase por candidato, que deben decodificarse y pasar por NMS.

## Capacidades

- Deteccion de objetos en imagenes sobre las 80 clases de COCO (personas, vehiculos, animales, objetos cotidianos, etc.), con nombres en `labels.json`.
- Inferencia en seis configuraciones de tamano y modelo (nano y small a 224, 320 y 640 pixeles), lo que permite equilibrar precision y coste computacional.
- Ejecucion en la NPU SL2610 mediante VMFB y torq-runtime 3.0.0b3; tambien se distribuyen los TFLite de origen con I/O FP32.
- Procesamiento de video mediante el demo de `object_detection` de torq-examples (segun indica el README del demo).
- Carga acelerada de E/S con el asignador `--tda dmabuf`, que usa I/O respaldado por dispositivo y es 1,2-1,6 veces mas rapido que `--tda cpu` en las imagenes de placa SL2610.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, vision generativa ni capacidades multilingues: es un detector de objetos puro, entrenado y etiquetado en ingles.

## Casos de uso

- Vision por computadora en camaras de vigilancia o domotica: integrado en una placa con NPU SL2610, el modelo procesaria fotogramas de una camara IP detectando personas y vehiculos sin depender de la nube; la variante 320 seria un buen compromiso entre resolucion y coste.
- Contadores de trafico en dispositivos de borde: usar `yolov8n-640-int8` para detectar coches y autobuses con mayor detalle en escenas amplias, y agregar los conteos localmente antes de enviarlos a un servidor.
- Robotica o automatizacion industrial: deteccion de piezas o personas en el entorno de trabajo mediante la variante 224 para minimizar la latencia del ciclo de control en la NPU.
- Aplicaciones de IoT con camara y bajo presupuesto energetico: el modelo nano cuantizado a INT8 reduce el consumo frente a FP32 y la entrada de 224 pixeles disminuye el coste de sensado y preprocesado.
- Aplicaciones moviles/embebidas con LiteRT: el `source.tflite` con I/O FP32 permite probar el modelo en frameworks estandar antes de portarlo al runtime de Torq, facilitando la validacion de la cadena de preprocesado y NMS.
- Monitorizacion de aforo o seguridad en recintos: la variante small a 640 mejoraria la deteccion de personas pequenas o lejanas, a cambio de mayor coste de inferencia, que puede compensarse usando el asignador dmabuf.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La propia model card indica que no se proporcionan resultados de precision ni latencia para estas variantes cuantizadas/compiladas concretas y que no deben atribuirse a estos artefactos los resultados FP32 de YOLOv8 upstream. El unico dato de rendimiento mencionado es que `--tda dmabuf` es 1,2-1,6 veces mas rapido que `--tda cpu` en imagenes de placa SL2610.

## Requisitos de hardware

- GPU: no aplica; el destino es la NPU SL2610 de Synaptics (y se probo tambien en placa SL2619).
- Runtime: `torq-runtime` 3.0.0b3, con wheels para x86_64 y aarch64; Python 3.12 en el entorno de demostracion.
- VRAM/capacidad de memoria: no disponible en la informacion proporcionada.
- Encaje en GPU de consumo: no aplica; no se indica soporte para GPUs NVIDIA/AMD ni para llama.cpp, vLLM, Ollama o TGI (son formatos y runtimes para LLM, no para estos VMFB/TFLite).
- Opciones de despliegue: VMFB sobre SL2610 con torq-runtime, mediante el demo `object_detection` de torq-examples (tag v3.0.0b3 o superior); alternativamente TFLite/LiteRT con I/O FP32 para pruebas en otros entornos.
- Latencia y throughput: no disponibles; solo se indica la mejora relativa de dmabuf frente a cpu (1,2-1,6x).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto/formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Synaptics/yolov8-od-torq (este) | No disponible (nano y small) | 224/320/640 | VMFB y TFLite INT8; NPU SL2610 | AGPL-3.0 | Hugging Face (84 descargas, 0 likes) |
| Ultralytics YOLOv8 (upstream) | No disponible en la informacion proporcionada | Configurable (imgsz) | PyTorch/TFLite ONNX, FP32 | AGPL-3.0 | Hugging Face y GitHub Ultralytics |
| Otros detectores de borde cuantizados INT8 | No disponible | Variable | TFLite, ONNX, VMFB | Variable | No disponible en la informacion proporcionada |

No hay en la informacion proporcionada resultados de benchmarks ni datos de parametros para hacer una comparativa numerica rigurosa.

## Limitaciones y advertencias

- Calibracion insuficiente: la cuantizacion INT8 se realizo con imagenes de COCO8 solo para smoke-test, no para calibracion de grado produccion; la precision puede degradarse respecto al modelo FP32.
- Sin benchmarks propios: no hay datos de mAP, latencia ni throughput para estas variantes; no se deben atribuir resultados de YOLOv8 FP32.
- Dependencia de hardware y runtime: los VMFB requieren torq-runtime compatible (v3.0.0b3) y el objetivo SL2610; los TFLite de origen tienen I/O FP32 y no son directamente intercambiables con los VMFB.
- Postprocesado a cargo del usuario: la salida 1x84xN debe decodificarse y aplicar NMS; un error en este paso afecta directamente a las detecciones.
- Preprocesado no estandar: la entrada VMFB es NCHW signed int8 con desplazamiento de -128 y conversion BGR a RGB; desviarse de este flujo invalida la inferencia.
- Limitaciones de idioma y clases: etiquetas y clases en ingles (COCO, 80 clases); no reconoce clases fuera de COCO.
- Licencia AGPL-3.0: impone obligaciones de copyleft; debe revisarse el uso comercial y la distribucion derivada. Los terminos de redistribucion de la imagen y el video de muestra incluidos deben comprobarse por separado.
- Sesgos: no se detalla la composicion del dataset de entrenamiento upstream; el modelo puede heredar sesgos de COCO en cuanto a distribucion geografica y condiciones de iluminacion.

## Enlaces

- Hugging Face: https://huggingface.co/Synaptics/yolov8-od-torq
- Modelo base Ultralytics YOLOv8: https://huggingface.co/Ultralytics/YOLOv8
- Repositorio Ultralytics y licencia: https://github.com/ultralytics/ultralytics/blob/main/LICENSE
- Web de Synaptics: https://www.synaptics.com/
- Articulo de Wikipedia sobre Synaptics: https://en.wikipedia.org/wiki/Synaptics
- Demo torq-examples (`object_detection`, tag v3.0.0b3 o superior): no se proporciona URL directa en la informacion disponible
- Otros enlaces encontrados en la busqueda web (driver de touchpad de Synaptics, familia TouchPad, firmware Lenovo) no guardan relacion con este modelo y se omiten.
