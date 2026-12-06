# yehort/yolo11m-aerial-tank-v2

## Resumen

YOLO11m Aerial Tank & Armored Vehicle Detector v2 es un modelo de deteccion de objetos basado en la arquitectura YOLO11 en su variante "m" (medium), con 20,05 millones de parametros, desarrollado por el usuario yehort y publicado en Hugging Face. El modelo esta especializado en la deteccion de vehiculos militares (carros de combate y vehiculos blindados) en imagenes aereas capturadas desde UAV o drones, resolviendo el problema de la identificacion automatica de blancos en video de enlace descendente desde plataformas aereas no tripuladas.

El modelo se presenta como un detector de peso medio-pesado orientado a su despliegue en NVIDIA Jetson Orin NX o en una estacion de control en tierra (GCS) con GPU para portatiles. Detecta dos clases: `tank` (carros de combate principales como T-55, T-64, T-72 y T-80) y `armored_vehicle` (vehiculos de combate de infanteria y transportes blindados como BMP-1, BMP-2, BMD-2, BTR-70/80 y MT-LB).

La relevancia del modelo radica en su especializacion: frente a detectores genericos, este checkpoint ha sido entrenado y evaluado sobre un conjunto de validacion aereo bloqueado de 505 imagenes con negativos duros, reportando 0,8274 de mAP@50 y cero falsos positivos sobre 137 imagenes de negativos duros a un umbral de confianza de 0,50. La licencia es "all rights reserved", lo que restringe severamente su uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11 (variante medium, deteccion de objetos) |
| Parametros totales | 20,05 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640) |
| Tipos de cuantizacion | FP32 (ONNX); FP16 (TensorRT engine) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | all-rights-reserved (other) |
| Formato de pesos | ONNX FP32 `[1, 3, 640, 640]` -> `[[1, 6, 8400]]` (76,7 MB); TensorRT engine FP16; checkpoint Ultralytics `best.pt` |
| Resolucion de entrada | 640x640 |
| GFLOPs | 67,8 @ 640x640 |
| Clases | 2 (`tank`, `armored_vehicle`) |
| Framework | Ultralytics |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo parte de los pesos base `yolo11m.pt` de Ultralytics, con 20,05 millones de parametros y 67,8 GFLOPs a 640x640. Se entreno sobre un dataset propio denominado `dataset_v2` con 2.623 imagenes de entrenamiento, hasta la epoca 60, con checkpoint del mejor modelo (`best.pt`) antes de la finalizacion manual de la ejecucion. Las aumentaciones aplicadas incluyen pipeline completo HSV agnostico al color, transformaciones geometricas, mosaic y un pipeline de blur y escala de grises con Albumentations.

El autor indica explicitamente que se trata de un checkpoint con parada temprana en la epoca 60, antes del ajuste fino con `close_mosaic=10`, y que reanudar el entrenamiento durante las 20 epocas finales deberia elevar el mAP. El modelo se exporta a ONNX estatico FP32 y se recomienda compilar a TensorRT FP16 para el hardware objetivo mediante `trtexec`. No se documenta el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un detector de vision.

## Capacidades

- Deteccion de objetos en imagenes aereas: localiza y clasifica carros de combate y vehiculos blindados en capturas desde UAV.
- Dos clases de salida: `tank` (T-55, T-64, T-72, T-80 y carros de combate principales) y `armored_vehicle` (BMP-1, BMP-2, BMD-2, BTR-70/80, MT-LB, IFV y APC).
- Robustez ante negativos duros: 0 falsos positivos sobre 137 imagenes aereas de negativos duros (VisDrone) a confianza 0,50; 2 sobre 137 a confianza 0,25.
- Buen rendimiento en dominios especificos: recall@0,5 de 0,8848 sobre imagenes de tanques aereos del dataset Simuletic UAV y de 0,8788 sobre BMP-1.
- Exportacion a ONNX y TensorRT FP16 para despliegue en hardware embebido y GPU.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un detector de vision, no un modelo de lenguaje).
- No dispone de modo thinking, vision multimodal generativa ni audio.

## Casos de uso

- Vigilancia aerea con UAV: integracion del modelo en la carga util de un dron para detectar carros de combate y blindados en el flujo de video en tiempo real, aprovechando su latencia de 8,90 ms/imagen en A100 y su capacidad de ejecucion en Jetson Orin NX.
- Estacion de control en tierra (GCS): analisis del enlace descendente de video desde una GPU de portatil (por ejemplo RTX 5090 Laptop) para anotar automaticamente blancos en la consola del operador.
- Analisis forense de imagenes satelitales o aereas: procesamiento por lotes de capturas para inventariar vehiculos militares en un area de interes, con el modelo exportado a ONNX y ejecutado en servidor.
- Investigacion en vision por computador aplicada a defensa: uso como linea base o componente de un pipeline mayor de deteccion y seguimiento, dado que el autor publica una tabla comparativa de su familia de modelos (yolo11n, yolo11s, yolo11m, yolo11l) con metricas sobre el mismo benchmark bloqueado.
- Filtrado de falsos positivos en datasets aereos: el modelo puede emplearse como preetiquetador o verificador gracias a su bajo indice de falsos positivos sobre negativos duros (0/137 a confianza 0,50).
- Despliegue en hardware de borde: compilacion a TensorRT FP16 para Jetson Orin NX, permitiendo inferencia local sin conexion a la nube en plataformas con recursos limitados.
- Evaluacion comparativa de variantes YOLO11: el leaderboard del autor permite seleccionar la variante (n, s, m, l) segun el compromiso entre precision y latencia para un hardware concreto.

## Benchmarks y rendimiento

Evaluacion sobre el conjunto de validacion aereo bloqueado de 505 imagenes (439 cajas `tank`, 202 cajas `armored_vehicle`, incluyendo 32 imagenes BMP-1 y 32 imagenes de tanques aereos del dataset Simuletic UAV, mas 137 imagenes aereas de negativos duros de VisDrone):

| Metrica | Valor |
|---|---:|
| mAP@50-95 | 0,4568 |
| mAP@50 | 0,8274 |
| Precision | 0,8226 |
| Recall | 0,7870 |
| Tank AP@50 | 0,8434 |
| Armored Vehicle AP@50 | 0,8114 |
| Simuletic UAV Tank Recall@0,5 | 0,8848 |
| BMP-1 Recall@0,5 | 0,8788 |
| Falsos positivos en negativos duros (conf=0,25) | 2/137 |
| Falsos positivos en negativos duros (conf=0,50) | 0/137 |
| Latencia en A100 (batch=1) | 8,90 ms/imagen |

Comparativa dentro de la familia publicada por el autor sobre el mismo benchmark:

| Modelo | Tier | Parametros (M) | mAP@50-95 | mAP@50 | A100 ms/img |
|---|---|---:|---:|---:|---:|
| yolo11s-v1 | Edge (Orin Nano) | 9,43 | 0,5496 | 0,9025 | 8,68 |
| yolo11n-v1 | Edge-Fast (Orin Nano) | 2,61 | 0,5341 | 0,8803 | 7,45 |
| yolo11s-p2-v2 | Edge-P2 (Orin Nano) | 9,58 | 0,5001 | 0,8698 | 18,98 |
| yolo11n-p2-v2 | Edge-P2 (Orin Nano) | 2,67 | 0,4965 | 0,8708 | 8,49 |
| yolo11m-v2-ep60 (este modelo) | Edge-Heavy (Orin NX / GCS) | 20,05 | 0,4568 | 0,8274 | 8,90 |
| yolo11l-1280-v2-ep40 | GCS (RTX 5090 Laptop) | 25,31 | 0,0926 | 0,3115 | 13,90 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo es pequeno (20,05 M de parametros, 76,7 MB en ONNX FP32). En FP16 el engine TensorRT ocupa del orden de decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: NVIDIA Jetson Orin NX (objetivo principal declarado), estacion de control en tierra con RTX 5090 Laptop, y A100 para evaluacion (8,90 ms/imagen).
- Cabe en GPU consumer: si, en practicamente cualquier GPU NVIDIA moderna (RTX 30xx/40xx/50xx) e incluso en Jetson Orin Nano segun el leaderboard del autor.
- Opciones de despliegue: Ultralytics (Python), exportacion a ONNX, compilacion a TensorRT FP16 con `trtexec` (comando documentado en la model card). No se documenta soporte explicito de vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de vision).
- Latencia y throughput: 8,90 ms/imagen en A100 batch=1 (FP32 segun la tabla); el autor recomienda TensorRT FP16 en el hardware objetivo, aunque no publica latencias medidas en Orin NX ni en RTX 5090 Laptop.

## Comparativa con modelos similares

| Modelo | Parametros (M) | Entrada | mAP@50-95 | mAP@50 | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| yolo11m-v2-ep60 (este) | 20,05 | 640 | 0,4568 | 0,8274 | all-rights-reserved | Hugging Face (autor) |
| yolo11s-v1 (misma familia) | 9,43 | 640 | 0,5496 | 0,9025 | all-rights-reserved | Hugging Face (autor) |
| yolo11n-v1 (misma familia) | 2,61 | 640 | 0,5341 | 0,8803 | all-rights-reserved | Hugging Face (autor) |
| yolo11m base (Ultralytics) | 20,05 | 640 | no disponible en la informacion | no disponible en la informacion | AGPL-3.0 / Enterprise | Ultralytics |

Nota: dentro de la propia familia del autor, las variantes mas ligeras (yolo11s-v1, yolo11n-v1) superan a este modelo en mAP sobre el mismo benchmark, lo que sugiere que el checkpoint de la epoca 60 esta infraentrenado respecto a las variantes v1. No se dispone de datos de benchmarks de terceros comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia "all rights reserved": prohibida la copia, redistribucion o uso sin permiso explicito del autor. No es apta para uso comercial ni para integracion en productos sin negociacion previa.
- Checkpoint con parada temprana en la epoca 60, antes del ajuste fino con `close_mosaic=10`; el autor anticipa que el mAP mejoraria al completar las 20 epocas restantes.
- Rendimiento inferior al de las variantes mas ligeras de la misma familia en el benchmark del autor (mAP@50-95 de 0,4568 frente a 0,5496 de yolo11s-v1), lo que cuestiona su eleccion frente a alternativas mas pequenas.
- Dominio muy restringido: solo dos clases (`tank`, `armored_vehicle`) y entrenado sobre 2.623 imagenes; el rendimiento fuera de imagenes aereas de UAV o de los modelos de vehiculo cubiertos puede degradarse notablemente.
- Riesgo de alucinacion (falsos positivos) en escenarios no representados en el entrenamiento; aunque reporta 0/137 falsos positivos sobre negativos duros de VisDrone a confianza 0,50, esto no garantiza el mismo comportamiento en otros dominios.
- No dispone de capacidades linguisticas, de razonamiento ni multimodales generativas; es exclusivamente un detector de objetos.
- Uso dual: la deteccion de vehiculos militares en imagenes aereas tiene aplicaciones de defensa y vigilancia, con implicaciones eticas y legales que deben evaluarse antes de cualquier despliegue.
- El modelo se publico con 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion externa de sus metricas.

## Enlaces

- Hugging Face: https://huggingface.co/yehort/yolo11m-aerial-tank-v2
- Dataset Simuletic UAV-Aerial-View-Battle-Tank-Detection-Dataset: https://huggingface.co/datasets/Simuletic/UAV-Aerial-View-Battle-Tank-Detection-Dataset
- Dataset VisDrone estandarizado: https://huggingface.co/datasets/huseyincavus/visdrone-det-standardized
- Ultralytics YOLO11 (framework base): https://github.com/ultralytics/ultralytics
- Contacto del autor: yehor.tereshchenko@outlook.com
