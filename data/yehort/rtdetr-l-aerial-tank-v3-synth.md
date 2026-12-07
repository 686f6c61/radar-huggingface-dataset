# yehort/rtdetr-l-aerial-tank-v3-synth

## Resumen

RT-DETR-L Aerial Tank & Armored Vehicle Detector (v3) es un modelo de deteccion de objetos basado en la arquitectura RT-DETR (Real-Time Detection Transformer) de Ultralytics, afinado por el autor yehort para detectar dos clases de vehiculos militares —`tank` y `armored_vehicle`— en imagenes aereas capturadas desde UAV o dron. El modelo parte de los pesos preentrenados `rtdetr-l.pt` (aproximadamente 32,8 M de parametros) y se entrena sobre un conjunto mixto de imagenes reales y sinteticas (4.123 imagenes de entrenamiento) durante 80 epocas con `imgsz=640`.

La relevancia de este modelo es doble. Por un lado, forma parte de una familia comparativa de detectores (YOLO, D-FINE, RF-DETR) evaluados sobre un benchmark bloqueado de 505 imagenes aereas, lo que permite comparar arquitecturas CNN y transformer en la misma tarea. Por otro, RT-DETR es una alternativa NMS-free (sin supresion no maxima) al pipeline clasico de YOLO, lo que simplifica el postprocesado en produccion. El autor documenta de forma transparente tanto la receta de entrenamiento como un fallo de divergencia durante el primer intento y una limitacion conocida en la tasa de falsos positivos sobre negativos duros.

Se trata de un modelo muy especializado (solo dos clases, dominio aereo militar) y con licencia `all-rights-reserved`, por lo que su uso comercial requiere contacto explicito con el autor. No es un modelo de proposito general ni un LLM: es un detector de objetos de vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR (Real-Time Detection Transformer), NMS-free, implementacion de Ultralytics |
| Parametros totales | 32,81 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible (repo incluye pesos ONNX; cuantizaciones INT8/FP16 no documentadas) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | other / all-rights-reserved (todos los derechos reservados) |
| Formato de pesos | ONNX (tag `onnx`), pesos Ultralytics (`.pt`); repo de 0,2 GB |
| Entrada | imagenes aereas, `imgsz=640` en entrenamiento |
| Clases | `0: tank`, `1: armored_vehicle` |
| Dataset de entrenamiento | `yehort/synthetic-aerial-tank-compositing-v1` (v3: 4.123 imagenes reales + sinteticas) |
| Framework | Ultralytics |

## Arquitectura y entrenamiento

RT-DETR es un detector transformer de tipo DETR orientado a tiempo real. A diferencia de los DETR originales, elimina la necesidad de supresion no maxima (NMS) en el postprocesado mediante un decodificador con consultas aprendidas y un mecanismo de seleccion de consultas (query selection) sobre las caracteristicas del encoder. La variante L (large) ronda los 32,8 M de parametros y esta pensada para despliegue en GPU de escritorio o servidor (GCS, A100, RTX 5090), no para edge extremo.

El entrenamiento parte de `rtdetr-l.pt` y se afina durante 80 epocas con `batch=24`, `imgsz=640` sobre un conjunto de 4.123 imagenes (reales + sinteticas) en una NVIDIA A100-SXM4-80GB. El autor documenta que el primer intento con `optimizer=auto` divergio a perdidas NaN en la epoca 13; el reentrenamiento con `optimizer=AdamW`, `lr0=1e-4`, `lrf=0.01` y `warmup_epochs=3` completo el entrenamiento sin divergencia. Las aumentaciones incluyen mosaic reducido a 0,5 (frente al 1,0 por defecto en CNN YOLO), sin mixup ni copy-paste, y rotacion, jitter HSV y perspectiva. No se documenta uso de RLHF/DPO (no aplica a un detector) ni numero de tokens.

## Capacidades

- Deteccion de objetos en imagenes aereas con dos clases: `tank` y `armored_vehicle`.
- Deteccion NMS-free: el modelo emite directamente las detecciones finales sin postprocesado de supresion no maxima.
- Inferencia en tiempo real: latencia de 21,36 ms/imagen en A100 (batch=1), equivalente a ~47 FPS.
- Robustez a imagenes sinteticas: entrenado sobre mezcla real + sintetica (compositing aereo).
- Buen recall sobre objetivos concretos: recall@0,5 de 0,9333 en tanques UAV y 1,0000 en BMP-1 en el conjunto de validacion bloqueado.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (no es un modelo linguistico).
- No dispone de modo thinking, vision general, audio ni otras capacidades multimodales mas alla de la deteccion de objetos.

## Casos de uso

- Vigilancia aerea con UAV: el modelo puede procesar el flujo de video de un dron a 640x640 y detectar tanques y vehiculos blindados en tiempo real (21,36 ms/imagen en A100), adecuado para plataformas de monitorizacion con GPU embarcada o en estacion terrena.
- Analisis post-mision de imagenes satelitales o de dron: dado su mAP@50 de 0,8943, sirve para etiquetar automaticamente grandes lotes de imagenes aereas y priorizar la revision humana.
- Generacion de datasets etiquetados: el modelo puede usarse como preetiquetador (auto-labeling) en pipelines de anotacion, con revision manual posterior, para acelerar la creacion de nuevos conjuntos en el dominio aereo militar.
- Investigacion comparativa de arquitecturas: al compartir benchmark con YOLO, D-FINE y RF-DETR, es util para estudiar el comportamiento de detectores transformer frente a CNN en la misma tarea y dataset.
- Integracion en pipelines de vision con ONNX Runtime: el repo incluye pesos ONNX, lo que permite desplegarlo en entornos con TensorRT o ONNX Runtime sin depender del framework Ultralytics en produccion.
- Sistemas de alerta con filtrado por umbral: combinando el modelo con un umbral de confianza conservador y una etapa de verificacion (dada su tasa de falsos positivos), puede alimentar alertas de presencia de vehiculos blindados en zonas de interes.
- Docencia y evaluacion de detectores: por su documentacion detallada de receta de entrenamiento y fallos, sirve como caso de estudio de ajuste fino de RT-DETR y de divergencia por tasa de aprendizaje.

## Benchmarks y rendimiento

Resultados del autor sobre el conjunto de validacion bloqueado de 505 imagenes aereas (439 tanques, 202 vehiculos blindados incluyendo 32 BMP-1 y 32 imagenes UAV de tanque Simuletic, y 137 negativos duros de VisDrone):

| Metrica | Valor |
|---|---:|
| mAP@50-95 | 0,4784 |
| mAP@50 | 0,8943 |
| Tank AP@50 | 0,8799 |
| Armored Vehicle AP@50 | 0,9088 |
| UAV Tank Recall@0,5 | 0,9333 |
| BMP-1 Recall@0,5 | 1,0000 |
| Falsos positivos en negativos duros (conf=0,25) | 19/137 |
| Parametros | 32,81 M |
| Latencia A100 (batch=1) | 21,36 ms/img |

Comparativa dentro de la familia (mismo benchmark bloqueado):

| Modelo | Tier | Params (M) | mAP@50-95 | mAP@50 | HardNeg FP (c=0,25) | A100 ms/img |
|---|---|---:|---:|---:|---:|---:|
| rfdetr-large-v2 | GCS-DINOv2 | 33,62 | 0,7868 | 0,9493 | 0/137 | 16,43 |
| dfine-small-v2 | GCS-Transformer | 10,21 | 0,7100 | 0,9200 | 4/137 | 39,00 |
| yolo26m-v3 | Edge-Heavy-NextGen | 21,78 | 0,5894 | 0,9200 | 0/137 | 14,60 |
| yolo11s-v3 | Edge | 9,43 | 0,5511 | 0,8731 | 3/137 | 17,35 |
| rtdetr-l-v3 (este modelo) | GCS-Transformer | 32,81 | 0,4784 | 0,8943 | 19/137 | 21,36 |

## Requisitos de hardware

- VRAM estimada para inferencia: no documentada por el autor. Para un detector de 32,81 M de parametros a `imgsz=640`, la inferencia en FP16 suele requerir del orden de 1-2 GB de VRAM; en FP32, aproximadamente 2-4 GB (estimacion orientativa, no confirmada en la model card).
- GPU recomendadas: NVIDIA A100-SXM4-80GB (usada para entrenamiento y benchmark), RTX 5090 (tier GCS indicado por el autor), H100 y GPUs de estacion terrena equivalentes.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3060/4060/4090 y superiores, dado el tamano del modelo; no hay medicion publicada en estas GPUs.
- Opciones de despliegue: Ultralytics (framework nativo), ONNX Runtime (pesos ONNX incluidos en el repo), TensorRT (previa conversion desde ONNX), y cualquier runtime compatible con ONNX. No se documenta soporte para llama.cpp, Ollama ni TGI (no aplican a un detector).
- Latencia y throughput: 21,36 ms/imagen en A100 con batch=1 (~47 FPS). Throughput con batch mayor no documentado.

## Comparativa con modelos similares

| Modelo | Arquitectura | Params (M) | mAP@50-95 | mAP@50 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| rtdetr-l-v3 (este) | RT-DETR (transformer, NMS-free) | 32,81 | 0,4784 | 0,8943 | all-rights-reserved | Hugging Face (repo del autor) |
| rfdetr-large-v2 | RF-DETR (DINOv2) | 33,62 | 0,7868 | 0,9493 | no disponible | misma familia del autor |
| dfine-small-v2 | D-FINE (transformer) | 10,21 | 0,7100 | 0,9200 | no disponible | misma familia del autor |
| yolo26m-v3 | YOLO (CNN) | 21,78 | 0,5894 | 0,9200 | no disponible | misma familia del autor |

En este benchmark concreto, RT-DETR-L queda por debajo de RF-DETR-L, D-FINE-S y YOLO26m en mAP@50-95 y presenta la peor tasa de falsos positivos sobre negativos duros (19/137 frente a 0-4/137 en los modelos citados). Su punto fuerte es el recall en objetivos concretos (BMP-1 1,0000, tanques UAV 0,9333).

## Limitaciones y advertencias

- Tasa de falsos positivos elevada sobre negativos duros: 19/137 a `conf=0,25`, notablemente peor que el resto de la familia (0-5/137). El autor lo senala como limitacion conocida y recomienda tratarlo como menos fiable para rechazo de clutter.
- Divergencia documentada durante el primer entrenamiento (NaN en epoca 13 con `optimizer=auto`); la receta final usa AdamW con `lr0=1e-4`. Reproducir el entrenamiento requiere respetar esa configuracion.
- Dominio muy restringido: solo dos clases (`tank`, `armored_vehicle`) y solo imagenes aereas. No generaliza a otros objetos, vistas terrestres o clases no entrenadas.
- Riesgo de alucinacion en el sentido de falsos positivos: el modelo puede marcar vehiculos inexistentes en escenas con clutter, especialmente con umbrales de confianza bajos.
- Licencia `all-rights-reserved`: no se permite uso comercial sin autorizacion expresa del autor (contacto indicado en la model card).
- Sin datos publicados sobre sesgos demograficos o geograficos del dataset; al ser sintetico en parte, puede presentar domain gap frente a imagenes reales de otras fuentes.
- No es un modelo linguistico: no soporta contexto, idiomas, tool calling ni agentes; cualquier comparacion con LLM es inadecuada.
- Solo 0 descargas y 0 likes en el momento de la consulta: escasa validacion externa por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/yehort/rtdetr-l-aerial-tank-v3-synth
- Dataset: https://huggingface.co/datasets/yehort/synthetic-aerial-tank-compositing-v1
- Contacto del autor: yehor.tereshchenko@outlook.com
- Repositorio Ultralytics (framework): https://github.com/ultralytics/ultralytics
- Paper RT-DETR (referencia de arquitectura): https://arxiv.org/abs/2304.08069
