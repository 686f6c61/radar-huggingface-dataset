# yehort/dfine-medium-aerial-tank-v2

## Resumen

D-FINE-medium Aerial Tank & Armored Vehicle Detector (v2) es un modelo de deteccion de objetos de la familia DETR, concretamente una adaptacion de la arquitectura D-FINE en su variante medium, publicada por el usuario yehort. El modelo parte de los pesos preentrenados `ustc-community/dfine-medium-coco` y se ha reentrenado para una tarea muy especifica: detectar carros de combate y vehiculos blindados en imagenes aereas capturadas por drones (UAV). Resuelve el problema de la deteccion de vehiculos militares en escenarios de vision aerea, un dominio donde los detectores genericos suelen tener un rendimiento limitado por el tamano reducido de los objetos y la variabilidad de perspectivas.

El modelo cuenta con 19,52 millones de parametros y se distribuye en formato safetensors y ONNX, lo que facilita su integracion tanto en pipelines de `transformers` como en entornos de inferencia optimizados. Maneja dos clases: `tank` (carro de combate) y `armored_vehicle` (vehiculo blindado). En el benchmark interno del autor, sobre un conjunto de validacion fijo de 505 imagenes aereas, alcanza un mAP@50-95 de 0,7146 y un mAP@50 de 0,9170, situandose como la segunda mejor entrada de su propia tabla comparativa, por detras de `rfdetr-large-v2`.

Su relevancia radica en que demuestra que un backbone D-FINE medium, con la mitad de parametros que un detector grande tipo RF-DETR, puede acercarse a los resultados de este ultimo en dominios especializados, con un coste de inferencia mayor (42,24 ms/imagen en A100) pero con una huella de memoria notablemente inferior. La licencia es "all rights reserved", lo que condiciona fuertemente su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | D-FINE (familia DETR, transformer con backbone medium) |
| Parametros totales | 19.521.698 (19,52 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de deteccion, no de lenguaje) |
| Tipos de cuantizacion | no disponible (se distribuyen safetensors y ONNX; no se documentan cuantizaciones especificas) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | all-rights-reserved (other) |
| Formato de pesos | safetensors, ONNX |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura D-FINE, una variante de la familia DETR que incorpora un mecanismo de refinamiento de distribuciones (distribution refinement) para mejorar la localizacion de objetos. Se trata de un transformer detector con backbone medium, mas grande que la variante small del mismo autor, y con la cabeza de deteccion reinitializada para dos clases. La entrada se procesa a una resolucion de imagen de 640 pixeles, segun se desprende de la tabla comparativa del autor.

El entrenamiento partio de los pesos `ustc-community/dfine-medium-coco` y se realizo mediante el `Trainer` de Hugging Face `transformers` durante 30 epocas, con batch de 6, learning rate de 8e-5, scheduler coseno, optimizador AdamW y precision fp16, sobre una NVIDIA A100-SXM4-80GB. El conjunto de datos fue `dataset_v2_coco`, una conversion a formato COCO de `dataset_v2`, con 2.623 imagenes de entrenamiento. No se documenta el numero total de tokens ni composicion detallada del dataset mas alla de las imagenes aereas de drones. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un modelo de vision. La innovacion principal es el propio escalado del backbone D-FINE medium frente a la variante small, para comprobar si un backbone mayor mejora la precision en el dominio aereo.

## Capacidades

- Deteccion de objetos en imagenes aereas de drones (UAV) para dos clases: `tank` y `armored_vehicle`.
- Localizacion precisa de vehiculos militares con un mAP@50 de 0,9170 en el conjunto de validacion del autor.
- Alta sensibilidad en la deteccion de carros de combate: recall@0.5 de 0,9455 para tanques UAV y 1,0000 para BMP-1.
- Baja tasa de falsos positivos en negativos duros: 1 falso positivo sobre 137 imagenes de hard-negatives a confianza 0,25.
- Inferencia en formato ONNX, lo que permite despliegue en entornos sin PyTorch.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general, tool calling, agentes ni multilingues; es exclusivamente un detector de objetos.
- No se documenta modo thinking, audio ni ninguna capacidad especial adicional.

## Casos de uso

- Vigilancia aerea con drones: el modelo puede procesar flujos de imagenes capturadas por UAV en tiempo real para detectar carros de combate y vehiculos blindados, aprovechando su recall@0.5 de 0,9455 en tanques y su baja tasa de falsos positivos en negativos duros (1/137).
- Analisis de imagenes satelitales o aereas post-mision: integrado en pipelines de procesamiento por lotes, permite inventariar vehiculos militares en zonas de interes a partir de conjuntos de imagenes de alta resolucion redimensionadas a 640 px.
- Monitorizacion de fronteras o zonas de conflicto: con un mAP@50 de 0,9170, es adecuado para sistemas de alerta temprana que requieran identificar concentraciones de vehiculos blindados en imagenes aereas.
- Investigacion en vision aerea: sirve como baseline reproducible para experimentos de deteccion de objetos pequenos en dominios militares, dado que el autor publica una tabla comparativa completa con 19 modelos y metricas detalladas.
- Despliegue en entornos con recursos moderados: con 19,52 M de parametros y formato ONNX, puede ejecutarse en GPUs de gama media o en estaciones de trabajo sin necesidad de hardware de altisima gama, a diferencia de detectores mas grandes como `rfdetr-large-v2` (33,62 M).
- Evaluacion comparativa de arquitecturas DETR vs YOLO: el modelo forma parte de una familia con variantes small, medium y otras arquitecturas (YOLO, RT-DETR, RF-DETR), lo que permite estudiar el equilibrio entre precision y coste computacional en dominios especializados.
- Verificacion de objetivos en simuladores o entrenamiento militar: puede emplearse para etiquetar automaticamente imagenes aereas en entornos simulados, reduciendo el trabajo manual de anotacion.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion fijo de 505 imagenes aereas (439 tanques, 202 vehiculos blindados, 137 negativos duros), segun la model card del autor:

| Metrica | Valor |
|---|---|
| mAP@50-95 | 0,7146 |
| mAP@50 | 0,9170 |
| Tank AP@50 | 0,9185 |
| Armored Vehicle AP@50 | 0,9156 |
| UAV Tank Recall@0.5 | 0,9455 |
| BMP-1 Recall@0.5 | 1,0000 |
| Hard-Negative FP (conf=0,25) | 1/137 |
| Latencia A100 (batch=1) | 42,24 ms/imagen |

Comparativa con los modelos mas cercanos de la tabla del autor:

| Modelo | Parametros (M) | mAP@50-95 | mAP@50 | Latencia A100 (ms/img) |
|---|---|---|---|---|
| rfdetr-large-v2 | 33,62 | 0,7868 | 0,9493 | 16,43 |
| dfine-medium-v2 (este modelo) | 19,44 | 0,7146 | 0,9170 | 42,24 |
| dfine-small-v2 | 10,21 | 0,7100 | 0,9200 | 39,00 |
| yolo26n-v3 | 2,53 | 0,5981 | 0,9163 | 30,24 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 19,52 M de parametros en fp16, el peso de los pesos ronda los 40 MB, por lo que la VRAM necesaria es modesta (tipicamente menos de 2 GB incluyendo activaciones a 640 px).
- GPU recomendadas: NVIDIA A100-SXM4-80GB para el benchmark oficial (42,24 ms/imagen); cualquier GPU con al menos 4 GB de VRAM deberia poder ejecutar el modelo en fp16 o fp32.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060, RTX 4060, RTX 4090 y similares, dado el reducido tamano del modelo.
- Opciones de despliegue: `transformers` (pipeline de object-detection), ONNX Runtime (se distribuye un archivo ONNX), y potencialmente TensorRT o OpenVINO si se convierte el modelo.
- Latencia y throughput: 42,24 ms/imagen en A100 con batch=1, segun el autor. No se documenta throughput para otros hardwares ni para lotes mayores.

## Comparativa con modelos similares

| Modelo | Parametros (M) | mAP@50-95 | mAP@50 | Licencia | Formato |
|---|---|---|---|---|---|
| dfine-medium-v2 (este) | 19,44 | 0,7146 | 0,9170 | all-rights-reserved | safetensors, ONNX |
| dfine-small-v2 | 10,21 | 0,7100 | 0,9200 | no disponible | no disponible |
| rfdetr-large-v2 | 33,62 | 0,7868 | 0,9493 | no disponible | no disponible |
| yolo26n-v3 | 2,53 | 0,5981 | 0,9163 | no disponible | no disponible |

El modelo se situa en un punto intermedio: mejora ligeramente a `dfine-small-v2` en mAP@50-95 (0,7146 frente a 0,7100) con casi el doble de parametros, pero queda por debajo de `rfdetr-large-v2` (0,7868). Frente a las variantes YOLO, ofrece mayor precision en mAP@50-95 pero con una latencia notablemente superior en A100 (42,24 ms frente a 14,60-30,24 ms de las variantes YOLO26/YOLO11).

## Limitaciones y advertencias

- Licencia "all rights reserved": no se permite uso comercial sin autorizacion expresa del autor; es imprescindible contactar con `yehor.tereshchenko@outlook.com` para cualquier uso productivo.
- Dominio muy restringido: solo detecta dos clases (`tank` y `armored_vehicle`); no es un detector generico y fallara en cualquier otra categoria de objeto.
- Entrenado exclusivamente con imagenes aereas de drones; su rendimiento en imagenes terrestres, satelitales de otra resolucion o con otras perspectivas no esta documentado.
- Riesgo de sesgo: el dataset de entrenamiento (2.623 imagenes) puede no representar toda la variabilidad de vehiculos blindados, condiciones de iluminacion, climatologia o terrenos; el rendimiento en escenarios no vistos es incierto.
- Riesgo de alucinacion: como todo detector, puede generar falsos positivos en imagenes con objetos visualmente similares (vehiculos civiles grandes, maquinaria) o en negativos duros no representados en el conjunto de validacion.
- Latencia elevada para aplicaciones en tiempo real: 42,24 ms/imagen en A100 (unas 23 imagenes por segundo) puede ser insuficiente para drones con requisitos estrictos de tiempo real, especialmente en hardware embebido.
- Sin datos sobre cuantizacion: no se documentan versiones INT8 ni FP16 optimizadas para edge, lo que limita el despliegue en dispositivos de bajos recursos.
- Modelo de vision sin capacidades linguisticas: no soporta texto, tool calling ni agentes; cualquier caso de uso que requiera interaccion en lenguaje natural necesita un modelo adicional.
- Fecha de creacion futura (2026-12-07) en los metadatos de Hugging Face, lo que puede indicar un error de registro o una publicacion planificada; conviene verificar la disponibilidad real del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/yehort/dfine-medium-aerial-tank-v2
- Modelo base: https://huggingface.co/ustc-community/dfine-medium-coco
- Contacto del autor: yehor.tereshchenko@outlook.com
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion proporcionada.
