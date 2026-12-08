# yehort/rtdetr-x-aerial-tank-v5

## Resumen

RT-DETR-X Aerial Tank & Armored Vehicle Detector (v5) es un modelo de deteccion de objetos basado en la arquitectura RT-DETR (Real-Time Detection Transformer) en su variante `x`, con 67,31 millones de parametros. Lo desarrolla el autor independiente yehort y esta especializado en la deteccion de vehiculos militares (carros de combate y vehiculos blindados) en imagenes aereas capturadas desde UAV o dron. El modelo se distribuye a traves de Hugging Face con la libreria Ultralytics y pesos en formato ONNX.

El modelo resuelve el problema de la deteccion de objetivos militares en escenarios de vision aerea oblicua, donde los angulos de vision rasantes y las oclusiones parciales complican la tarea. Para ello se ha entrenado sobre un dataset hibrido que combina imagenes aereas reales con renders 3D sinteticos fotorrealistas generados con Blender/Cycles y refinamiento 3D+diffusion. La propuesta se posiciona como una alternativa basada en transformer a la familia YOLO dentro de la misma linea de trabajo del autor.

La relevancia del modelo radica en su estrategia de evaluacion: el autor publica un leaderboard completo de 19 modelos evaluados sobre un benchmark fijo de 505 imagenes, lo que permite comparar de forma directa arquitecturas transformer y YOLO bajo el mismo protocolo. RT-DETR-X v5 destaca por un recall muy alto en casos dificiles (UAV y BMP-1) a costa de una tasa de falsos positivos en negativos duros notablemente superior a la de los modelos YOLO de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR (Real-Time Detection Transformer), variante `x` |
| Parametros totales | 67,31 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de deteccion de objetos, no generativo) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | all-rights-reserved (otros terminos, uso restringido) |
| Formato de pesos | ONNX (repo de 0,4 GB) |

## Arquitectura y entrenamiento

El modelo parte de los pesos base `rtdetr-x.pt` (67,31 M de parametros) y se afina sobre el dataset `dataset_v5`, compuesto por 8.320 imagenes de entrenamiento que combinan datos aereos reales con datos sinteticos. La parte sintetica proviene del dataset `yehort/oblique-realistic-3d-rendered-aerial-tank-v1`, generado mediante renders 3D con path tracing en Blender/Cycles, usando modelos PBR reales de carros de combate, activos de arboles reales y una camara de dron oblicua consciente de la escala, sesgada hacia angulos de vision frontales y laterales poco profundos. Ademas, se aplico un refinamiento hibrido 3D+diffusion sobre las imagenes sinteticas.

El entrenamiento se realizo en una NVIDIA A100-SXM4-80GB. El proceso se interrumpio por una reasignacion de prioridad de GPU y se reanudo desde checkpoint mediante `RTDETR(...).train(resume=True)`, con parada temprana en la epoca 64 de 80 (paciencia de 20 epocas sin mejora; el mejor checkpoint se observo en la epoca 44). Las augmentaciones aplicadas fueron mosaic, escala de 0,25 a 1,75x, rotacion de 45 grados, perspectiva y cizalladura, jitter HSV fuerte y transformaciones de Albumentations (blur, escala de grises y CLAHE), con una receta identica en toda la familia de modelos para permitir comparaciones justas. RT-DETR es un detector transformer de extremo a extremo que elimina la necesidad de anclas y de supresion no maxima (NMS) posterior, lo que simplifica el despliegue en produccion.

## Capacidades

- Deteccion de objetos en imagenes aereas con dos clases: `tank` (carro de combate) y `armored_vehicle` (vehiculo blindado).
- Deteccion en angulos de vision oblicuos y rasantes tipicos de camaras montadas en dron.
- Alto recall en casos dificiles: 0,9758 en recall@0,5 para carros en imagenes de UAV y 1,0000 para el vehiculo BMP-1.
- Inferencia de extremo a extremo sin NMS, lo que reduce la latencia de postprocesado.
- Exportacion a ONNX para despliegue en entornos de inferencia heterogeneos.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues, al ser un modelo puramente de vision por computador.

## Casos de uso

- Vigilancia aerea con dron: el modelo se integra en la carga util de un UAV para detectar carros y blindados en tiempo real durante misiones de reconocimiento, aprovechando su recall de 0,976 en objetivos tipo carro vistos desde el aire.
- Analisis de imagenes de satelite y reconocimiento aereo: procesado por lotes de capturas para inventariar vehiculos militares en una zona, con la ventaja de que el modelo esta entrenado con angulos oblicuos que otros detectores genericos no cubren bien.
- Monitorizacion de conflictos y verificacion de fuentes abiertas (OSINT): ayuda a analistas a localizar vehiculos blindados en imagenes aereas publicas, aunque la licencia all-rights-reserved limita su uso comercial y requiere contacto con el autor.
- Generacion de datasets sinteticos como base: el pipeline 3D+diffusion documentado sirve de referencia para quien quiera construir sus propios datasets aereos sinteticos con Blender/Cycles y afinar detectores similares.
- Despliegue en estaciones de control en tierra (GCS): el autor lo orienta explicitamente a RTX 5090 o A100 en una estacion en tierra, con una latencia de 57,50 ms/imagen en A100 (batch=1), adecuada para procesado casi en tiempo real de flujos de video.
- Benchmarking de arquitecturas de deteccion: el leaderboard publicado permite usar el modelo como referencia para comparar RT-DETR frente a YOLO y D-FINE en tareas de deteccion aerea con clases desbalanceadas y negativos duros.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion fijo de 505 imagenes aereas (439 `tank`, 202 `armored_vehicle`, incluyendo 32 BMP-1 y 32 imagenes de carro desde UAV, mas 137 negativos duros de VisDrone):

| Metrica | Valor |
|---|---:|
| mAP@50-95 | 0,5280 |
| mAP@50 | 0,9017 |
| Tank AP@50 | 0,9080 |
| Armored Vehicle AP@50 | 0,8955 |
| UAV Tank Recall@0,5 | 0,9758 |
| BMP-1 Recall@0,5 | 1,0000 |
| Falsos positivos en negativos duros (conf=0,25) | 12/137 |
| Parametros | 67,31 M |
| Latencia en A100 (batch=1) | 57,50 ms/imagen |

En el leaderboard completo de la familia, este modelo ocupa el puesto 17 de 19 en mAP@50-95 (0,5759 en la entrada `rtdetr-x-v3` con la misma arquitectura y dataset v3), por debajo de variantes D-FINE y RF-DETR, pero con un recall competitivo en los casos mas dificiles. La tasa de falsos positivos en negativos duros (12/137) es la mas alta de la tabla, un compromiso que el propio autor declara de forma explicita.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 67,31 M de parametros en ONNX en precision FP32, la huella ronda los 270 MB de pesos, mas memoria de activaciones que depende del tamano de imagen de entrada.
- GPU recomendadas: el autor orienta el modelo a RTX 5090 y A100 para despliegue en estacion en tierra; la latencia medida es de 57,50 ms/imagen en A100 (batch=1).
- Cabe en GPU de consumo: si, cualquier GPU consumer moderna con al menos 6-8 GB de VRAM puede ejecutar la inferencia en ONNX, aunque el autor no publica cifras para estas tarjetas.
- Opciones de despliegue: ONNX Runtime, TensorRT (previa conversion), y el ecosistema Ultralytics para carga y exportacion; no se documentan integraciones con vLLM, llama.cpp ni Ollama, que no aplican a un modelo de deteccion.
- Latencia y throughput estimados: 57,50 ms/imagen en A100 con batch=1; el throughput agregado con batching no esta documentado.

## Comparativa con modelos similares

Comparacion con alternativas de la misma familia y tarea, segun el leaderboard del autor sobre el benchmark de 505 imagenes:

| Modelo | Parametros (M) | mAP@50-95 | mAP@50 | Recall UAV | Recall BMP-1 | FP negativos duros | Latencia A100 (ms/img) |
|---|---:|---:|---:|---:|---:|---:|---:|
| rtdetr-x-v5 (este modelo) | 67,31 | 0,5280 | 0,9017 | 0,9758 | 1,0000 | 12/137 | 57,50 |
| rfdetr-large-v2 | 33,62 | 0,7868 | 0,9493 | 0,9636 | 1,0000 | 0/137 | 16,43 |
| dfine-large-v2 | 31,08 | 0,7548 | 0,9467 | 0,9394 | 1,0000 | 2/137 | 58,22 |
| rtdetrv2-r50-v2 | 42,73 | 0,7370 | 0,9359 | 0,9212 | 1,0000 | 2/137 | 46,61 |
| yolo11x-v5 | 56,88 | 0,6516 | 0,9243 | 0,9576 | 0,9394 | 1/137 | 34,64 |

El modelo ofrece el mayor recall en UAV de la comparativa, pero queda por detras en mAP global y en control de falsos positivos frente a RF-DETR y D-FINE, con un coste de latencia superior al de RF-DETR.

## Limitaciones y advertencias

- Tasa de falsos positivos elevada en negativos duros (12/137 a conf=0,25), la mas alta de la familia; en produccion requerira umbrales de confianza mas altos o postprocesado adicional.
- mAP@50-95 de 0,5280, por debajo de alternativas como RF-DETR o D-FINE en el mismo benchmark; no es la mejor opcion si prima la precision global.
- Dataset de entrenamiento pequeno (8.320 imagenes) y con fuerte peso de datos sinteticos, lo que puede introducir un sesgo de dominio hacia el estilo visual de los renders 3D.
- Solo dos clases (`tank` y `armored_vehicle`); no detecta otras categorias de vehiculos, personas ni infraestructura.
- El entrenamiento se interrumpio y reanudo desde checkpoint, con parada temprana en la epoca 64 de 80; el autor reconoce que el mejor checkpoint se observo en la epoca 44.
- Licencia all-rights-reserved: no se permite uso comercial sin autorizacion expresa; es necesario contactar con el autor (yehor.tereshchenko@outlook.com) para cualquier explotacion.
- Riesgo de uso dual: la deteccion de vehiculos militares en imagenes aereas tiene aplicaciones sensibles; conviene revisar las implicaciones eticas y legales antes de desplegarlo.
- No se documentan sesgos demograficos ni de otro tipo, pero la naturaleza del dataset (renders 3D y datos aereos de dominios especificos) limita la generalizacion a otras condiciones de iluminacion, terreno o sensores.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/rtdetr-x-aerial-tank-v5
- Dataset sintetico asociado: https://huggingface.co/datasets/yehort/oblique-realistic-3d-rendered-aerial-tank-v1
- Repositorio de Ultralytics (libreria de carga): https://github.com/ultralytics/ultralytics
- Paper de RT-DETR: https://arxiv.org/abs/2304.08069
- No se han encontrado en la informacion proporcionada otros enlaces a papers, blogs, repos o demos del autor.
