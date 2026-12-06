# Sec365/sec365-epi-1

## Resumen

Sec365 EPI-1 es un detector de objetos especializado en equipamiento de proteccion individual (EPI), desarrollado por Sec365 y publicado bajo licencia Apache-2.0. Detecta tres clases concretas: casco, persona sin casco y chaleco reflectante. Esta construido sobre la arquitectura RF-DETR, un transformer de deteccion de objetos con licencia permisiva, y se distribuye como un unico fichero ONNX de 108 MB en FP32, lo que facilita su despliegue en entornos industriales sin dependencias de frameworks con copyleft.

El modelo responde a un problema practico: la mayoria de los detectores de EPI publicos estan entrenados sobre imagenes de obra de construccion estadounidense y se distribuyen bajo AGPL-3.0 (derivados de Ultralytics YOLO), lo que obliga a abrir el codigo del producto que los integra. EPI-1 apunta a fabrica, almacen y linea de produccion, con documentacion integramente en portugues de Brasil y una licencia que permite uso comercial sin contrapartidas.

Con 15.500 imagenes de entrenamiento y 60.991 objetos anotados procedentes del dataset publico jhboyo/ppe-dataset, el modelo reporta un mAP50 de 0,938 y un mAP50:95 de 0,677 sobre el split de validacion. Es una tarea de tres clases, mas sencilla que la de los detectores comparables de 10 a 19 clases, y el propio autor lo advierte en la model card. El modelo forma parte de una serie junto a EPI-2 (guantes, gafas y botas) y SAC-1 (un SLM con mezcla de expertos para atencion y ventas).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (transformer de deteccion de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | ONNX FP32 publicado; cuantizaciones INT8/FP16 no documentadas |
| Idiomas soportados | portugues (documentacion y etiquetas de clase) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (epi-1.onnx, 108 MB) |
| Clases detectadas | casco, sin_casco, chaleco |
| Resolucion de entrada | no disponible |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo emplea RF-DETR, una familia de detectores basada en transformer (DETR-like) con licencia Apache-2.0, elegida precisamente para evitar las obligaciones de copyleft de la familia YOLO de Ultralytics. La model card no detalla el numero de parametros, la variante concreta de RF-DETR (el script de entrenamiento referencia `--size nano`) ni la resolucion de entrada. El pipeline de entrenamiento esta documentado y es reproducible: descarga del dataset jhboyo/ppe-dataset (15.500 imagenes, 60.991 objetos), conversion de formato YOLO a COCO, entrenamiento de 20 epocas y exportacion a ONNX.

El entrenamiento se realizo en una unica RTX 3060 de 12 GB durante aproximadamente 3 horas y 30 minutos. No se menciona uso de RLHF, destilacion ni tecnicas de aumento de datos especificas. La innovacion principal no es arquitectonica sino de empaquetado: licencia permisiva de extremo a extremo (arquitectura y pesos), distribucion en ONNX listo para inferencia y publicacion de metricas de validacion junto con los casos donde el modelo falla.

## Capacidades

- Deteccion de objetos en imagenes y video con tres clases: casco, persona sin casco y chaleco.
- Inferencia sobre fichero ONNX unico, sin dependencia de frameworks con copyleft.
- Script de inferencia incluido (`infer.py`) con salida visual: verde para EPI detectado, rojo para persona sin casco.
- Procesamiento de video frame a frame (la model card menciona video, aunque el script documentado opera sobre imagenes).
- Documentacion y etiquetas en portugues de Brasil.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multimodales mas alla de la vision.
- No detecta guantes, botas ni gafas en esta version (corresponden a EPI-2).

## Casos de uso

- Control de acceso a zonas de riesgo: integrado en la camara de entrada a una planta, el modelo verifica en cada frame si la persona lleva casco y chaleco antes de permitir el paso, con la clase sin_casco como senal de alarma.
- Monitorizacion continua de linea de produccion: sobre el stream de una camara fija, el detector genera alertas cuando aparece la clase sin_casco, adecuado porque el modelo esta entrenado para escenas de fabrica y almacen y no solo de obra.
- Auditoria de cumplimiento de EPI: registro periodico de detecciones para informes internos de seguridad laboral, sin valor de certificacion legal (la model card lo advierte explicitamente).
- Despliegue en dispositivos de borde: el ONNX de 108 MB en FP32 cabe en hardware modesto y puede ejecutarse con ONNX Runtime en equipos industriales sin GPU dedicada, lo que encaja con instalaciones de planta.
- Prototipado rapido de sistemas de vision: al ser Apache-2.0 y distribuirse como ONNX, se puede integrar en un producto comercial sin abrir el codigo, a diferencia de los detectores YOLO con AGPL-3.0.
- Preprocesado para analitica de seguridad: las detecciones sirven como entrada a un sistema mayor que correlacione eventos por turno, zona o trabajador, dado que el modelo solo resuelve la parte de vision.
- Validacion de proveedores: util como linea base para comparar contra un detector propio antes de entrenar un modelo a medida con imagenes del cliente.

## Benchmarks y rendimiento

Metricas reportadas por el autor sobre el split de validacion del dataset jhboyo/ppe-dataset:

| Metrica | Valor |
|---|---|
| mAP50 | 0,938 |
| mAP50:95 | 0,677 |
| Precision | 0,912 |
| Recall | 0,888 |
| Tamano del modelo | 108 MB (ONNX, FP32) |
| Hardware de entrenamiento | RTX 3060 12 GB |
| Tiempo de entrenamiento | ~3 h 30 min, 20 epocas |

Comparativa publicada en la model card frente a otros detectores de EPI de Hugging Face (numeros tomados de sus respectivas model cards):

| Modelo | mAP50 | Precision | Recall | Licencia |
|---|---|---|---|---|
| Hansung-Cho/yolov8-ppe-detection | 0,744 | 0,831 | 0,685 | AGPL-3.0 |
| killuminati1/construction-ppe-yolov8 | ~0,76 | ~0,81 | ~0,72 | AGPL-3.0 |
| Hexmon/vyra-yolo-ppe-detection | no publicado | no disponible | no disponible | AGPL-3.0 |
| melihuzunoglu/ppe-detection | no publicado | no disponible | no disponible | AGPL-3.0 |
| Sec365 EPI-1 | 0,938 | 0,912 | 0,888 | Apache-2.0 |

El autor advierte que la comparacion no es homogenea: los modelos rivales se evaluan sobre datasets de 10 a 19 clases, mientras que EPI-1 resuelve tres clases, una tarea mas sencilla. No se han publicado latencias ni throughput medidos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; un ONNX de 108 MB en FP32 requiere del orden de unos cientos de MB de memoria, pero el dato no esta publicado.
- GPU de entrenamiento documentada: RTX 3060 de 12 GB, 20 epocas en unas 3 h 30 min.
- Cabe en GPU de consumo: si, por tamano del fichero; el modelo se entreno en una RTX 3060, lo que sugiere que la inferencia es viable en gamas similares o inferiores.
- Opciones de despliegue: ONNX Runtime es la via natural al distribuirse como `.onnx`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision). Tampoco se menciona TensorRT.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Clases | mAP50 | Licencia | Formato | Documentacion |
|---|---|---|---|---|---|
| Sec365 EPI-1 | 3 (casco, sin casco, chaleco) | 0,938 | Apache-2.0 | ONNX | PT-BR |
| Hansung-Cho/yolov8-ppe-detection | 10-19 (EPI variado) | 0,744 | AGPL-3.0 | YOLO | EN |
| killuminati1/construction-ppe-yolov8 | EPI de construccion | ~0,76 | AGPL-3.0 | YOLO | EN |
| Hexmon/vyra-yolo-ppe-detection | EPI de construccion | no publicado | AGPL-3.0 | YOLO | EN |

La diferencia clave frente a los alternativas no es solo el mAP, sino la combinacion de licencia Apache-2.0, distribucion en ONNX y publicacion de metricas de validacion. El precio es un alcance mas reducido: tres clases frente a las 10-19 de los rivales.

## Limitaciones y advertencias

- Modelo de deteccion visual: identifica presencia de EPI en la imagen, no certifica conformidad con normativa de seguridad laboral (NR en Brasil).
- Entrenado con imagenes publicas de internet; el autor recomienda validar sobre el video real del cliente antes de confiar en el modelo en produccion.
- Distancia maxima fiable: personas que ocupen al menos el 3 % de la altura del frame. Los fallos de recall (~11 %) se concentran en personas pequenas al fondo o parcialmente ocluidas.
- No detecta guantes, botas ni gafas en esta version; para ello existe EPI-2.
- Dataset de solo tres clases, lo que hace los numeros de mAP no directamente comparables con detectores de 10-19 clases.
- Documentacion y etiquetas en portugues de Brasil; no hay version en castellano ni en otros idiomas.
- Sin datos publicados de sesgos, latencia, throughput ni comportamiento con cuantizacion INT8.
- Licencia Apache-2.0 permite uso comercial, pero no se ofrece garantia alguna sobre el rendimiento en dominios distintos al de entrenamiento.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion externa practicamente inexistente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Sec365/sec365-epi-1
- Dataset de entrenamiento: https://huggingface.co/datasets/jhboyo/ppe-dataset
- Modelo Sec365 EPI-2 (guantes, gafas, botas): https://huggingface.co/Sec365/sec365-epi-2
- Modelo Sec365 SAC-1 (SLM con mezcla de expertos): https://huggingface.co/Sec365/sec365-sac-1
- Sitio del autor: https://Sec365.ia.br
