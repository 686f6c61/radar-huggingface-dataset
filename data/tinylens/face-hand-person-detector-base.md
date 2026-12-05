# tinylens/face-hand-person-detector-base

## Resumen
tinylens/face-hand-person-detector-base es un detector de objetos especializado que localiza caras, manos y personas en imagenes con un unico modelo. Lo desarrolla tinylens y parte de D-FINE small (ustc-community/dfine-small-coco), un detector transformer con 10,2 millones de parametros que se ha afinado sobre anotaciones de Open Images V7. Resuelve un problema concreto: sustituir tres detectores independientes (uno de caras, otro de manos, otro de personas) por un solo pase de inferencia ligero, con licencia Apache-2.0 y pesos disponibles en safetensors y ONNX.

El modelo es relevante por su relacion tamano-rendimiento: con 15 MB en int8 ONNX y unos 57 ms por imagen en CPU, supera en AP a detectores YOLOv8 dedicados de tamano similar o mayor en las tres clases. Su publico natural son pipelines de edicion de imagen, anonimizacion de caras, analisis de gestos o preprocesado para modelos mayores, donde el coste computacional y la licencia permisiva son determinantes.

No es un modelo generativo ni linguistico: es un detector puro de tres clases, sin soporte de texto, tool calling ni razonamiento. Toda su utilidad esta en la deteccion visual de alta velocidad.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (detector transformer con refinamiento de cajas, base dfine-small-coco) |
| Parametros totales | 10.251.189 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640) |
| Tipos de cuantizacion | fp32 (ONNX, 45 MB) e int8 (ONNX, 15 MB); pesos safetensors en fp32 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, ONNX (fp32 e int8) |

## Arquitectura y entrenamiento
El modelo es un D-FINE, una familia de detectores transformer que refina iterativamente las cajas predichas y usa una cabeza de clasificacion y regresion sobre un conjunto fijo de consultas (300 detecciones por imagen). Se parte del checkpoint dfine-small-coco, preentrenado en COCO, y se afina a 640x640 durante 48.000 pasos con batch 16, AdamW con learning rate 0,0002 y 1.000 pasos de calentamiento. El entrenamiento usa recortes aleatorios (70-100% por lado) y volteos horizontales, y conserva el checkpoint con mejor AP medio de validacion. Las filas de la clase persona en las cabezas de clasificacion se inicializan desde la clase person de COCO.

Los datos de entrenamiento son imagenes de Open Images V7: 13.462 imagenes de train donde cara, mano y persona estan verificadas por humanos, mas 59.996 adicionales donde cara y persona estan verificadas. Las anotaciones son cajas de Open Images (CC BY 4.0 sobre imagenes CC BY 2.0). La innovacion practica es la consolidacion de tres tareas de deteccion en una sola cabeza de tres clases, con una perdida de precision minima respecto a detectores especializados y una reduccion drastica de coste de despliegue.

## Capacidades
- Deteccion de caras, manos y personas en imagenes RGB, con hasta 300 detecciones por imagen y probabilidades sigmoideas por clase.
- Salida de cajas en formato centro x, centro y, ancho, altura relativas a la imagen, lo que facilita el reescalado a coordenadas originales.
- Inferencia en CPU rapida (53-57 ms por imagen en int8 con ONNX Runtime, 12 hilos) y en GPU mediante transformers u ONNX Runtime.
- Integracion nativa con transformers mediante DFineForObjectDetection, sin codigo remoto.
- Exportacion ONNX lista para produccion, con variante int8 de 15 MB.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas o multimodales mas alla de la deteccion visual.

## Casos de uso
- Anonimizacion de caras en fotos y video: el detector localiza todas las caras con un umbral bajo y permite aplicar desenfoque o pixelado antes de publicar; la demo oficial ya incluye esta funcion y el modelo corre en el navegador.
- Preprocesado para modelos de edicion o generacion de imagen: detectar caras y manos permite aplicar inpainting, retoque o control de pose solo en las regiones relevantes, reduciendo el area de proceso.
- Analisis de gestos y manos en interfaces: en aplicaciones de realidad aumentada o control por gestos, el detector proporciona cajas de manos a bajo coste en CPU, aptas para dispositivos sin GPU.
- Moderacion de contenido visual: identificar personas y caras en lotes de imagenes permite clasificar, recortar o revisar contenido antes de un pipeline de moderacion mas costoso.
- Automatizacion de recortes y encuadres: generar miniaturas o recortes centrados en personas o caras para galerias, redes sociales o catalogos, usando las cajas y la puntuacion de confianza.
- Analisis de aforo y presencia: contar personas en imagenes o fotogramas muestreados de video para estudios de ocupacion, con la ventaja de que el modelo cabe en CPU y no requiere GPU dedicada.
- Etiquetado asistido de datasets: preanotar caras, manos y personas en imagenes nuevas para acelerar el etiquetado humano, gracias a la licencia Apache-2.0 y a la salida estandar de cajas.

## Benchmarks y rendimiento
Resultados publicados por el autor sobre 8.000 imagenes de test de Open Images V7, AP estilo COCO (IoU 0,50:0,95) y AP50 por clase, a 640 px:

| Modelo | Parametros | Licencia | Face AP (AP50) | Hand AP (AP50) | Person AP (AP50) | CPU ms/imagen |
|---|---|---|---|---|---|---|
| tinylens/face-hand-person-detector-small, fp32 | 3,7M | apache-2.0 | 57,08 (82,92) | 34,20 (63,86) | 51,80 (71,22) | 22 |
| tinylens/face-hand-person-detector-small, int8 | 3,7M | apache-2.0 | 57,17 (83,01) | 34,44 (63,99) | 51,81 (71,09) | 23 |
| tinylens/face-hand-person-detector-base, fp32 | 10,2M | apache-2.0 | 63,54 (87,96) | 38,52 (70,74) | 59,26 (76,94) | 53 |
| tinylens/face-hand-person-detector-base, int8 | 10,2M | apache-2.0 | 63,45 (87,84) | 38,56 (71,03) | 59,09 (76,82) | 57 |
| adetailer face_yolov8n | 3,2M | apache-2.0 | 50,94 (80,50) | - | - | 14 |
| adetailer face_yolov8s | 11,2M | apache-2.0 | 51,49 (81,24) | - | - | 28 |
| adetailer hand_yolov8n | 3,2M | apache-2.0 | - | 25,27 (49,68) | - | 12 |
| adetailer hand_yolov8s | 11,2M | apache-2.0 | - | 26,81 (52,32) | - | 27 |
| YOLO-Face-Person-Detector (YOLOv8x) | 68,2M | agpl-3.0 | 44,53 (79,57) | - | 49,51 (67,59) | 190 |
| D-FINE nano COCO (clase person) | 3,8M | apache-2.0 | - | - | 51,45 (70,32) | 34 |
| D-FINE small COCO (clase person) | 10,3M | apache-2.0 | - | - | 55,20 (72,82) | 74 |

El autor indica que la version int8 supera a todos los modelos comparados en todas las clases, tanto en AP como en AP50. Los criterios de aceptacion se fijaron antes del entrenamiento: superar al mejor modelo comparable de tamano similar o mayor en cada clase y que int8 quedara a menos de 1 punto de fp32. La primera version del modelo base no cumplio por 0,27 puntos en persona (54,93 frente a 55,20) y no se publico; la segunda, con mas datos, si paso. Los modelos comparados se entrenaron con otros datos y convenciones de cajas, lo que les penaliza en AP; los tiempos de CPU son orientativos (ONNX Runtime o PyTorch, 12 hilos).

## Requisitos de hardware
- VRAM estimada: inferior a 1 GB en fp32 (45 MB de pesos ONNX) y alrededor de 15 MB en int8; practicamente cualquier GPU consumer sirve.
- GPU recomendadas: no requiere GPU; funciona en CPU. Con GPU, cualquier RTX 3060 o superior acelera la inferencia, aunque el cuello de botella es minimo.
- Cabe en cualquier GPU consumer, incluidas integradas, y en Raspberry Pi o moviles via ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (recomendado para produccion), transformers con DFineForObjectDetection, exportacion a otros runtimes ONNX; no se menciona soporte de vLLM, llama.cpp ni Ollama (no aplican a un detector).
- Latencia y throughput: 53-57 ms por imagen en CPU de 12 hilos con ONNX Runtime int8; 22-23 ms para la variante small. En GPU la latencia baja a pocos milisegundos, aunque el autor no publica cifras de GPU.

## Comparativa con modelos similares
| Modelo | Parametros | Clases | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| tinylens/face-hand-person-detector-base | 10,2M | cara, mano, persona | 640x640 | Face AP 63,54; Hand 38,52; Person 59,26 | apache-2.0 | Hugging Face, ONNX y safetensors |
| tinylens/face-hand-person-detector-small | 3,7M | cara, mano, persona | 640x640 | Face AP 57,08; Hand 34,20; Person 51,80 | apache-2.0 | Hugging Face, ONNX y safetensors |
| adetailer face_yolov8s | 11,2M | solo cara | 640x640 | Face AP 51,49 | apache-2.0 | Hugging Face |
| YOLO-Face-Person-Detector (YOLOv8x) | 68,2M | cara y persona | 640x640 | Face AP 44,53; Person 49,51 | agpl-3.0 | Hugging Face |
| D-FINE small COCO | 10,3M | 80 clases COCO | 640x640 | Person AP 55,20 | apache-2.0 | Hugging Face |

El modelo base ofrece la mejor combinacion de cobertura (tres clases), precision y licencia permisiva frente a alternativas especializadas o de mayor tamano. La variante small es la opcion cuando el coste de CPU importa mas que la precision.

## Limitaciones y advertencias
- Solo detecta tres clases (cara, mano, persona); no reconoce otras categorias ni proporciona puntos clave, segmentacion ni atributos.
- Entrenado exclusivamente con cajas de Open Images V7 en imagenes verticales y con anotaciones humanas; puede degradarse en dominios muy distintos (ilustraciones, rayos X, vision nocturna, angulos extremos).
- La entrada se redimensiona a 640x640 sin mantener la relacion de aspecto, lo que distorsiona objetos en imagenes muy panoramicas o verticales.
- Riesgo de falsos positivos y negativos en manos pequeñas u ocluidas; el AP de mano (38,52) es notablemente inferior al de cara y persona.
- No hay datos publicados sobre sesgos demograficos; al entrenar con Open Images, hereda los sesgos de anotacion y composicion de ese dataset.
- Licencia Apache-2.0 permite uso comercial, pero las imagenes de entrenamiento son CC BY 2.0 y las anotaciones CC BY 4.0; conviene revisar la atribucion si se redistribuyen datos derivados.
- No es un modelo linguistico: no procesa texto, no soporta tool calling ni agentes, y no debe evaluarse con benchmarks de lenguaje.
- El autor advierte que los tiempos de CPU son aproximados y dependen del hardware y del runtime.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tinylens/face-hand-person-detector-base
- Modelo hermano small: https://huggingface.co/tinylens/face-hand-person-detector-small
- Demo en navegador: https://huggingface.co/spaces/tinylens/face-hand-person-detector
- Modelo base D-FINE small COCO: https://huggingface.co/ustc-community/dfine-small-coco
- Modelo base D-FINE nano COCO: https://huggingface.co/ustc-community/dfine-nano-coco
- adetailer (YOLOv8 para caras y manos): https://huggingface.co/Bingsu/adetailer
- YOLO-Face-Person-Detector: https://huggingface.co/iitolstykh/YOLO-Face-Person-Detector
