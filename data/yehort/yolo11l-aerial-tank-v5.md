# yehort/yolo11l-aerial-tank-v5

## Resumen

yolo11l-aerial-tank-v5 es un detector de objetos basado en la arquitectura YOLO11 en su variante de tamano "l" (large), desarrollado por el usuario yehort y publicado en Hugging Face. El modelo esta especializado en la deteccion de vehiculos militares (carros de combate y vehiculos blindados) en imagenes aereas y oblicuas capturadas desde drones o UAV. Resuelve el problema de la deteccion automatica de objetivos militares en escenarios de reconocimiento aereo, un caso de uso con demanda creciente en aplicaciones de vigilancia, analisis de imagenes satelitales y sistemas de mando y control.

El modelo parte de los pesos preentrenados yolo11l.pt de Ultralytics (25,31 millones de parametros) y se afino sobre el dataset dataset_v5, que combina datos aereos reales con renders sinteticos 3D fotorrealistas generados mediante Blender/Cycles y refinamiento hibrido 3D+diffusion. Esta estrategia de aumento de datos sinteticos busca mejorar la robustez del detector ante angulos de vision oblicuos y condiciones de iluminacion variadas, tipicas de camaras montadas en drones.

La relevancia del modelo radica en su orientacion a despliegue en entornos de borde (edge computing), concretamente en plataformas como NVIDIA Jetson Orin NX y estaciones de control en tierra (GCS). Con un rendimiento de 0,6285 mAP@50-95 y 0,9273 mAP@50 en un conjunto de validacion bloqueado de 505 imagenes, el modelo se posiciona como una opcion equilibrada entre precision y coste computacional dentro de la familia de modelos del mismo autor. La licencia es "all-rights-reserved", lo que restringe su uso comercial sin autorizacion expresa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante large, detector de objetos de una etapa) |
| Parametros totales | 25,31 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuye en formato ONNX y pesos Ultralytics) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | all-rights-reserved (other) |
| Formato de pesos | ONNX, pesos Ultralytics (.pt) |
| Tamano del repositorio | 0,2 GB |
| Clases detectadas | tank (0), armored_vehicle (1) |
| Resolucion de entrada | 640 px (imgsz) |
| Framework | Ultralytics |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO11 en su variante large, un detector de objetos de una etapa basado en una red neuronal convolucional con cuello de botella CSP y cabecera de deteccion anclada. Cuenta con 25,31 millones de parametros y opera sobre imagenes de 640 px de resolucion. La arquitectura YOLO11 incorpora mejoras respecto a versiones anteriores en terminos de eficiencia computacional y precision, aunque el autor no detalla innovaciones adicionales especificas en la model card.

El entrenamiento se realizo mediante fine-tuning de los pesos yolo11l.pt sobre el dataset dataset_v5, compuesto por 8.320 imagenes de entrenamiento que combinan datos aereos reales, renders sinteticos 3D fotorrealistas (generados con Blender/Cycles, modelos PBR reales de tanques y arboles, y una camara oblicua de dron con sesgo hacia angulos de vision frontal y lateral poco profundos) y refinamiento hibrido 3D+diffusion. Se aplicaron aumentos de datos que incluyen mosaic, escalado de 0,25x a 1,75x, rotacion de 45 grados, perspectiva y cizalladura, jitter HSV fuerte, y tecnicas de Albumentations como desenfoque, escala de grises y CLAHE. El entrenamiento se ejecuto en una NVIDIA A100-SXM4-80GB durante 100 epocas, con dos interrupciones y reanudaciones desde checkpoint (la ultima fase de 54 epocas adicionales duro 3,44 horas). No se menciona el uso de RLHF ni DPO, tecnicas no aplicables a un modelo de vision.

## Capacidades

- Deteccion de objetos en imagenes aereas y oblicuas: identifica dos clases, tank (carro de combate) y armored_vehicle (vehiculo blindado), con precisiones AP@50 de 0,9262 y 0,9283 respectivamente.
- Robustez ante angulos de vision oblicuos: el entrenamiento con renders 3D de camara oblicua sesgada hacia angulos frontales y laterales poco profundos mejora la deteccion en escenarios tipicos de drones.
- Deteccion en tiempo real en entornos de borde: disenado para despliegue en NVIDIA Jetson Orin NX y estaciones de control en tierra.
- Manejo de negativos duros: el modelo muestra solo 1 falso positivo de 137 en imagenes aereas de negativos duros (VisDrone) a confianza 0,25.
- Capacidad de deteccion de vehiculos especificos: recall@0,5 de 0,9394 tanto para tanques en imagenes de UAV como para el modelo BMP-1.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingues ni de generacion de texto.
- No incorpora modo thinking, vision adicional mas alla de la deteccion, ni audio.

## Casos de uso

- Vigilancia y reconocimiento aereo con drones: el modelo se integra en la carga util de un UAV para detectar carros de combate y vehiculos blindados en tiempo real, aprovechando su latencia de 48,61 ms por imagen en A100 y su optimizacion para Jetson Orin NX.
- Analisis post-mision de imagenes capturadas: procesamiento por lotes de imagenes aereas almacenadas para identificar y catalogar vehiculos militares, con una tasa de acierto (mAP@50) del 92,73 % en el conjunto de validacion.
- Estaciones de control en tierra (GCS): despliegue en el puesto de mando para recibir y analizar imagenes de reconocimiento, gracias a la compatibilidad con el ecosistema Ultralytics y el formato ONNX.
- Monitorizacion de zonas de conflicto: deteccion automatica de concentraciones de vehiculos blindados en imagenes satelitales o de dron para alertar sobre movimientos de tropas.
- Entrenamiento y simulacion militar: generacion de datos sinteticos 3D para aumentar datasets reales y mejorar la robustez de detectores en condiciones de vision oblicua, replicando el pipeline del autor.
- Investigacion en deteccion de objetos aereos: uso como baseline en estudios comparativos de arquitecturas YOLO, RT-DETR y D-FINE para la deteccion de vehiculos militares en imagenes aereas.
- Control de fronteras y seguridad perimetral: deteccion de vehiculos blindados en zonas restringidas mediante camaras aereas, con un bajo indice de falsos positivos (1/137 en negativos duros).

## Benchmarks y rendimiento

Los resultados publicados por el autor en el conjunto de validacion bloqueado de 505 imagenes (439 tanques, 202 vehiculos blindados, 32 BMP-1, 32 imagenes de UAV y 137 negativos duros de VisDrone) son los siguientes:

| Metrica | Valor |
|---|---|
| mAP@50-95 | 0,6285 |
| mAP@50 | 0,9273 |
| Tank AP@50 | 0,9262 |
| Armored Vehicle AP@50 | 0,9283 |
| UAV Tank Recall@0,5 | 0,9394 |
| BMP-1 Recall@0,5 | 0,9394 |
| Hard-Negative FP (conf=0,25) | 1/137 |
| Parametros | 25,31 M |
| Latencia A100 (batch=1) | 48,61 ms/img |

En la comparativa de la familia de modelos del mismo autor, yolo11l-v5 ocupa la posicion 8 de 22, con un mAP@50-95 de 0,6285, por detras de rfdetr-large-v2 (0,7868), dfine-large-v2 (0,7548) y dfine-xlarge-v2 (0,7374), y por delante de yolo11m-p2-v5 (0,6033) y yolo26n-v3 (0,5981).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; para un modelo YOLO11l de 25,31 M de parametros en precision FP32 se estiman alrededor de 100 MB de pesos, mas el espacio para activaciones y buffers, tipicamente inferior a 2 GB en FP16.
- GPU recomendadas: NVIDIA A100-SXM4-80GB (usada en el entrenamiento y benchmark), NVIDIA Jetson Orin NX (objetivo de despliegue en borde), estaciones de control en tierra con GPU dedicada.
- Cabe en GPU de consumo: si, en tarjetas como RTX 4090, RTX 3090 o RTX 4070, dado el reducido tamano del modelo.
- Opciones de despliegue: Ultralytics (libreria nativa), ONNX Runtime, TensorRT (para Jetson Orin NX), y potencialmente otras herramientas compatibles con ONNX.
- Latencia y throughput: 48,61 ms/imagen en A100 con batch=1 (aproximadamente 20,6 imagenes por segundo). No se proporcionan datos de latencia para Jetson Orin NX ni para otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Contexto/Resolucion | mAP@50-95 | mAP@50 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| yolo11l-aerial-tank-v5 | 25,31 | 640 px | 0,6285 | 0,9273 | all-rights-reserved | Hugging Face (yehort) |
| rfdetr-large-v2 | 33,62 | 728 px | 0,7868 | 0,9493 | no disponible | Hugging Face (yehort) |
| dfine-large-v2 | 31,08 | 640 px | 0,7548 | 0,9467 | no disponible | Hugging Face (yehort) |
| yolo26m-v5 | 21,78 | 640 px | 0,6671 | 0,9358 | no disponible | Hugging Face (yehort) |
| yolo11m-p2-v5 | 20,55 | 640 px | 0,6033 | 0,9046 | no disponible | Hugging Face (yehort) |

Los modelos rfdetr-large-v2 y dfine-large-v2 superan a yolo11l-v5 en mAP@50-95, aunque con mayor numero de parametros y, en el caso de dfine-large-v2, mayor latencia en A100 (58,22 ms frente a 48,61 ms). yolo26m-v5 ofrece un mAP@50-95 superior (0,6671) con menos parametros (21,78 M) y menor latencia (25,85 ms), lo que lo posiciona como una alternativa mas eficiente dentro de la misma familia.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo esta entrenado exclusivamente con imagenes aereas y oblicuas de vehiculos militares; puede fallar en condiciones de iluminacion extrema, oclusiones severas o angulos no representados en el dataset.
- Riesgo de alucinacion: como todo detector de objetos, puede generar falsos positivos en imagenes con objetos visualmente similares (vehiculos civiles, estructuras) o en negativos duros no representados; el autor reporta 1 falso positivo de 137 en el conjunto de negativos duros, pero este dato no garantiza un comportamiento equivalente en dominios no vistos.
- Limitaciones de contexto o idioma: no aplica, al ser un modelo de vision sin capacidades de lenguaje.
- Restricciones de licencia: la licencia es "all-rights-reserved", lo que prohibe el uso comercial, la redistribucion o la modificacion sin autorizacion expresa del autor. Es imprescindible contactar con yehor.tereshchenko@outlook.com para cualquier uso mas alla de la evaluacion personal.
- Caveats para produccion: el modelo se distribuye en formato ONNX y pesos Ultralytics, pero no se detallan procesos de cuantizacion ni optimizaciones para despliegue en hardware especifico mas alla de la mencion a Jetson Orin NX; la latencia en A100 (48,61 ms) puede no ser representativa del rendimiento en otros dispositivos. Ademas, el dataset de entrenamiento incluye datos sinteticos, lo que puede introducir una brecha de dominio respecto a imagenes reales no representadas.
- Uso dual: al tratarse de un detector de vehiculos militares, su uso debe considerar las implicaciones eticas y legales asociadas a aplicaciones de vigilancia y defensa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/yolo11l-aerial-tank-v5
- Dataset utilizado: https://huggingface.co/datasets/yehort/oblique-realistic-3d-rendered-aerial-tank-v1
- Repositorio Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com
- Contacto del autor: yehor.tereshchenko@outlook.com
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion proporcionada.
