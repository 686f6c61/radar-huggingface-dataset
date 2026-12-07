# yehort/rfdetr-large-aerial-tank-v2

## Resumen

RF-DETR-Large Aerial Tank & Armored Vehicle Detector v2 es un modelo de deteccion de objetos desarrollado por el usuario yehort, construido sobre la arquitectura RFDETRLarge con backbone DINOv2 y decoder DETR multi-escala. El modelo esta especializado en la deteccion de vehiculos militares (carros de combate y vehiculos blindados) en imagenes aereas capturadas desde UAV o dron, operando a una resolucion de entrada de 728x728 pixeles.

El modelo resuelve el problema de la deteccion de vehiculos militares camuflados, parcialmente ocluidos o a larga distancia en escenarios aereos, un caso de uso con aplicaciones en analisis de imagenes satelitales y de dron. Con 33,62 millones de parametros, se posiciona como un verificador de segunda etapa (Stage 2 GCS verifier) para estaciones de control en tierra equipadas con GPU RTX 5090 Laptop de 24 GB, pensado para complementar detectores mas ligeros como YOLO11x-P2.

El modelo se distribuye en formato ONNX estatico (FP32, opset 17, batch size 1) y esta disenado para desplegarse mediante TensorRT FP16. Su licencia es "all-rights-reserved", lo que restringe cualquier uso, copia o redistribucion sin permiso explicito del autor. El repositorio ocupa 0,4 GB y no registra descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RFDETRLarge (backbone DINOv2 + decoder DETR multi-escala) |
| Parametros totales | 33,62 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de deteccion de objetos) |
| Tipos de cuantizacion | FP32 (ONNX), FP16 (TensorRT) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | all-rights-reserved (other) |
| Formato de pesos | ONNX (opset 17, estatico, batch size 1) |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura RFDETRLarge, que combina un backbone de vision DINOv2 (modelo fundacional preentrenado) con un decoder DETR multi-escala. La entrada es de 728x728 pixeles. El autor indica que el modelo fue afinado durante hasta 30 epocas con batch_size=8, grad_accum_steps=2, learning rate de 1e-4 y early stopping con paciencia de 6, sobre un dataset denominado dataset_v2_coco.

El entrenamiento utilizo dos conjuntos de datos: Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset y huseyincavus/visdrone-det-standardized. El modelo detecta dos clases: tank (que agrupa T-55, T-64, T-72, T-80 y carros de combate principales) y armored_vehicle (que agrupa BMP-1, BMP-2, BMD-2, BTR-70/80, MT-LB, IFV y APC). La innovacion principal reside en el uso de representaciones DINOv2 para reconocer indicios estructurales sutiles (siluetas de torreta, canones, cadenas) a traves de colores de camuflaje arbitrarios y oclusion parcial. El autor no detalla el numero de tokens de entrenamiento ni si se aplicaron tecnicas de RLHF o DPO (no aplicables a un detector).

## Capacidades

- Deteccion de objetos en imagenes aereas de dos clases: tank y armored_vehicle.
- Reconocimiento de vehiculos camuflados, parcialmente ocluidos o a larga distancia gracias al backbone DINOv2.
- Deteccion de siluetas estructurales sutiles: torretas, canones y cadenas.
- Inferencia sobre imagenes aereas de UAV/dron y de validacion tipo VisDrone.
- Exportacion a ONNX estatico y despliegue optimizado con TensorRT FP16.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo puramente de vision).
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Verificacion de segunda etapa en estaciones de control en tierra (GCS): el modelo se usa como Stage 2 GCS verifier emparejado con YOLO11x-P2 sobre una RTX 5090 Laptop, confirmando detecciones candidatas de vehiculos militares antes de alertar al operador.
- Analisis de imagenes de dron para inteligencia de imagenes (IMINT): procesamiento de capturas aereas para localizar carros de combate y blindados en escenarios de reconocimiento, aprovechando su alta recall en BMP-1 (1,0000) y en tanques de UAV (0,9636).
- Monitorizacion de campos de batalla simulados: evaluacion de datasets sinteticos como Simuletic UAV-Aerial-View-Battle-Tank-Detection para entrenamiento y validacion de pipelines de deteccion.
- Filtrado de falsos positivos en imagenes aereas: su tasa de 0/137 falsos positivos en negativos duros a conf=0,25 lo hace adecuado como etapa de verificacion para descartar detecciones espurias en imagenes de VisDrone.
- Revision post-mision de grabaciones de UAV: analisis por lotes de fotogramas aereos para inventariar vehiculos militares detectados, con latencia de 16,43 ms/imagen en A100.
- Despliegue en entornos con GPU de gama alta: integracion en pipelines de vision por computador sobre RTX 5090 Laptop o A100 para tareas de deteccion a 728x728 con requisitos de precision elevados.
- Investigacion en deteccion de objetos aereos: uso como baseline o comparativa frente a variantes YOLO11 en la tabla de liderazgo publicada por el autor.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion aereo bloqueado de 505 imagenes (439 tank, 202 armored_vehicle, incluyendo 32 imagenes BMP-1 y 32 de Simuletic UAV, mas 137 negativos duros de VisDrone):

| Metrica | Valor |
|---|---:|
| mAP@50-95 | 0,7868 |
| mAP@50 | 0,9493 |
| Tank AP@50 | 0,9527 |
| Armored Vehicle AP@50 | 0,9459 |
| Simuletic UAV Tank Recall@0.5 | 0,9636 |
| BMP-1 Recall@0.5 | 1,0000 |
| Falsos positivos en negativos duros (conf=0,25) | 0/137 |
| Parametros | 33,62 M |
| Resolucion de entrada | 728x728 |
| Latencia en A100 (batch=1) | 16,43 ms/imagen |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo esta pensado para una RTX 5090 Laptop de 24 GB y el comando de TensorRT reserva un workspace de 4096 MiB.
- GPU recomendadas: RTX 5090 Laptop (24 GB) como estacion de control en tierra objetivo; A100 para la medicion de latencia de referencia (16,43 ms/imagen).
- Cabe en GPU de consumo: si, en RTX 5090 Laptop; no se documenta su comportamiento en GPUs de menor VRAM.
- Opciones de despliegue: ONNX Runtime y TensorRT FP16 (comando `trtexec` proporcionado por el autor); no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un detector de objetos).
- Latencia y throughput: 16,43 ms/imagen en A100 con batch=1; no se publica throughput agregado ni latencia en RTX 5090 Laptop.

## Comparativa con modelos similares

Comparativa con las alternativas de la misma familia publicadas en la tabla de liderazgo del autor, evaluadas sobre el mismo conjunto de validacion de 505 imagenes:

| Modelo | Tier | Imgsz | Parametros (M) | mAP@50-95 | mAP@50 | Recall UAV@0.5 | FP negativos duros | A100 ms/img |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| rfdetr-large-v2 | GCS-DINOv2 (RTX 5090 / A100) | 728 | 33,62 | 0,7868 | 0,9493 | 0,9636 | 0/137 | 16,43 |
| yolo11s-v1 | Edge (Jetson Orin Nano) | 640 | 9,43 | 0,5496 | 0,9025 | 0,9333 | 0/137 | 8,68 |
| yolo11n-v1 | Edge-Fast (Jetson Orin Nano) | 640 | 2,61 | 0,5341 | 0,8803 | 0,9091 | 0/137 | 7,45 |
| yolo11x-p2-v2 | GCS-P2 (RTX 5090 Laptop) | 640 | 57,79 | 0,3659 | 0,7358 | 0,8848 | 1/137 | 16,93 |

El modelo rfdetr-large-v2 obtiene el mejor mAP@50-95 (0,7868) y mAP@50 (0,9493) de la familia, con 0 falsos positivos en negativos duros, a costa de una latencia en A100 (16,43 ms) superior a las variantes YOLO11 de borde (7,45-8,68 ms) y similar a yolo11x-p2-v2 (16,93 ms). No se dispone de comparativas con detectores aereos de terceros fuera de la familia del autor.

## Limitaciones y advertencias

- Licencia all-rights-reserved: prohibida la copia, redistribucion o uso sin permiso explicito del autor; no apta para uso comercial sin autorizacion.
- Modelo especializado exclusivamente en dos clases (tank y armored_vehicle); no generaliza a otras categorias de objetos.
- Entrenado sobre datasets concretos (Simuletic UAV y VisDrone estandarizado); puede degradarse en dominios visuales, sensores o altitudes no representados.
- Riesgo de sesgo hacia los tipos de vehiculo y escenarios incluidos en el entrenamiento (T-55 a T-80, BMP, BTR, MT-LB), con posible menor rendimiento en vehiculos no vistos.
- Riesgo de alucinacion inherente a los detectores: puede generar falsos positivos en escenas aereas con objetos de forma similar (aunque reporta 0/137 en negativos duros del benchmark).
- No procesa lenguaje ni texto; sin capacidades multilingues ni de razonamiento.
- No se documentan limitaciones de contexto (no aplica) ni requisitos minimos de VRAM fuera de la RTX 5090 Laptop.
- El repositorio no registra descargas ni likes, y la model card no incluye informacion sobre validacion independiente fuera del benchmark del propio autor.
- Uso dual: la deteccion de vehiculos militares puede tener aplicaciones sensibles; el autor no detalla restricciones eticas adicionales mas alla de la licencia.

## Enlaces

- Hugging Face: https://huggingface.co/yehort/rfdetr-large-aerial-tank-v2
- Dataset Simuletic UAV-Aerial-View-Battle-Tank-Detection: https://huggingface.co/datasets/Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset
- Dataset VisDrone estandarizado: https://huggingface.co/datasets/huseyincavus/visdrone-det-standardized
- Contacto del autor: yehor.tereshchenko@outlook.com
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
