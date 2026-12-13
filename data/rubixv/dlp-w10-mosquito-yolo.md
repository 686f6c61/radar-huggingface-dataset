# RubixV/dlp-w10-mosquito-yolo

## Resumen

`RubixV/dlp-w10-mosquito-yolo` es un repositorio de checkpoints de deteccion de objetos orientado especificamente a la deteccion de mosquitos, publicado por el usuario RubixV en Hugging Face. No se trata de un modelo de lenguaje ni de un modelo fundacional, sino de un conjunto de pesos entrenados sobre arquitecturas YOLO (yolo11m, yolo11l, yolo26l) combinadas en las versiones mas avanzadas con clasificadores de imagen tipo ConvNeXt y EVA-02 en un esquema de dos etapas. El repositorio ocupa 1,2 GB y acumula 47 descargas en el momento de redactar esta ficha.

El problema que aborda es la deteccion automatica de mosquitos en imagenes, una tarea relevante para vigilancia entomologica, monitorizacion de vectores de enfermedades y estudios ecologicos. El autor documenta tres iteraciones de entrenamiento (`v1-yolo11m-960`, `v2-yolo11l-convnext` y `v3-yolo26l-yolo11l-eva02`) con mejoras progresivas en las metricas de validacion, pasando de un mAP50 de 0,4799 en la primera version a 0,7952 en la tercera.

La relevancia de este repositorio es acotada: es un artefacto de investigacion aplicada con documentacion minima, sin model card descriptiva, sin licencia declarada y sin informacion sobre el conjunto de datos de entrenamiento. Resulta util como punto de partida para quien necesite un detector de mosquitos preentrenado, pero no constituye un modelo de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Deteccion de objetos YOLO (yolo11m, yolo11l, yolo26l) con ensamblado WBF y clasificadores ConvNeXt-Base y EVA-02-Base en las versiones 2 y 3 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | no disponible |
| Formato de pesos | checkpoints de Ultralytics (`.pt`) y pesos de timm para los clasificadores; no se especifica conversion a ONNX, TensorRT ni otros formatos |

## Arquitectura y entrenamiento

El repositorio contiene tres pipelines de deteccion entrenados de forma incremental. La version 1 emplea un unico detector yolo11m a resolucion de entrada de 960 pixeles. La version 2 combina un detector yolo11l con un clasificador ConvNeXt-Base preentrenado en ImageNet-22k y ajustado en ImageNet-1k a 384 pixeles, en un esquema de dos etapas (deteccion seguida de clasificacion). La version 3 amplia el ensamblado: combina las predicciones de yolo26l e yolo11l mediante Weighted Boxes Fusion (WBF) y anade los clasificadores ConvNeXt-Base y EVA-02-Base (patch 14, 448 pixeles, preentrenado con MIM en ImageNet-22k) para refinar la clasificacion.

No se documenta el volumen de datos de entrenamiento, la composicion del dataset, el numero de clases ni si se aplicaron tecnicas de aumento de datos o ajuste fino con RLHF (no aplicable en vision). La model card se limita a una tabla de checkpoints con hiperparametros de resolucion y metricas de validacion. Tampoco se indica el procedimiento de particion train/val/test ni la procedencia de las imagenes.

## Capacidades

- Deteccion de mosquitos en imagenes a resolucion de 960 pixeles de entrada.
- Clasificacion de recortes detectados mediante clasificadores ConvNeXt-Base y EVA-02-Base en las versiones 2 y 3.
- Ensamblado de predicciones de multiples detectores mediante Weighted Boxes Fusion (version 3).
- Evaluacion con test-time augmentation (TTA), con metricas top-1 reportadas para v1 y v2.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni capacidades de agente.
- No dispone de capacidades multilingues (no procesa lenguaje).
- No se documentan capacidades de segmentacion, pose ni tracking.

## Casos de uso

- Vigilancia entomologica: el modelo puede procesar imagenes de trampas de captura de mosquitos y generar detecciones con coordenadas para que un tecnico revise la presencia y abundancia de especimenes en cada zona monitorizada.
- Monitorizacion de vectores de enfermedades: integrado en un pipeline de camaras trampa, el detector puede alertar de forma automatica cuando se supera un umbral de mosquitos detectados, apoyando programas de salud publica.
- Investigacion ecologica: el modelo permite cuantificar poblaciones de mosquitos en muestras fotograficas de campo, reduciendo el tiempo de conteo manual en estudios de biodiversidad.
- Clasificacion de especies en dos etapas: la version 2 y la 3 permiten recortar cada deteccion y pasarla por ConvNeXt o EVA-02 para asignar una clase, util para distinguir generos o especies en laboratorio.
- Control de calidad en criaderos: en instalaciones de cria masiva de mosquitos (por ejemplo, para tecnicas del insecto esteril), el detector puede verificar la densidad de individuos en bandejas a partir de fotografias.
- Automatizacion de inventarios en colecciones entomologicas: el modelo puede preetiquetar imagenes de especimenes en museos o colecciones, acelerando la catalogacion y la revision manual posterior.
- Prototipado rapido con Ultralytics: al estar en formato `.pt`, se puede cargar directamente con la libreria Ultralytics y desplegar en entornos con GPU consumer para pruebas de concepto.

## Benchmarks y rendimiento

Datos extraidos de la tabla de checkpoints de la model card:

| Version | Modelo base | imgsz | val_mAP50 | val_mAP50-95 | top1_mAP (sin TTA) | top1_mAP (con TTA) |
|---|---|---|---|---|---|---|
| v1-yolo11m-960 | yolo11m | 960 | 0,4799 | 0,3488 | 0,2763 | 0,3083 |
| v2-yolo11l-convnext | yolo11l + ConvNeXt-Base | 960 | 0,7301 | 0,5328 | 0,2791 | 0,2837 |
| v3-yolo26l-yolo11l-eva02 | yolo26l + yolo11l (WBF) + ConvNeXt-Base + EVA-02-Base | 960 | 0,7952 | 0,5895 | no disponible (NaN) | no disponible (NaN) |

No se han publicado resultados comparativos con otros detectores de mosquitos ni con modelos genericos de deteccion (YOLOv8, Faster R-CNN, DETR) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia orientativa, un detector yolo11l a 960 pixeles requiere del orden de 2 a 4 GB de VRAM en FP16; el ensamblado de la version 3 (dos detectores mas dos clasificadores) puede requerir 6 a 10 GB segun el lote y la precision.
- GPU recomendadas: RTX 4090, RTX 3090, A100 o H100 para procesamiento por lotes a alta resolucion; GPUs consumer de gama media (RTX 3060, RTX 4060) pueden ejecutar la version 1 con latencia aceptable.
- Cabe en GPU consumer: si, al menos la version 1 y probablemente la version 2 en GPUs con 8 GB o mas. La version 3 requiere comprobar el consumo real del ensamblado.
- Opciones de despliegue: Ultralytics (carga directa de `.pt`), exportacion a ONNX o TensorRT para produccion, y despliegue en servicios de inferencia propios. No se documenta integracion con vLLM, llama.cpp, Ollama ni TGI (no aplicables a vision).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/resolucion | mAP | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| RubixV/dlp-w10-mosquito-yolo (v3) | Deteccion + clasificacion (YOLO + ConvNeXt + EVA-02) | no disponible | 960 px | mAP50 0,7952 | no disponible | Hugging Face |
| YOLO11 (Ultralytics) | Deteccion generica | 2,6 M (n) a 56,9 M (x) | configurable | no comparable (clases COCO) | AGPL-3.0 / comercial | Ultralytics, Hugging Face |
| YOLOv8 (Ultralytics) | Deteccion generica | 3,2 M a 68,2 M | configurable | no comparable (clases COCO) | AGPL-3.0 / comercial | Ultralytics, Hugging Face |
| DETR / RT-DETR | Deteccion transformer | variable | configurable | no comparable (clases COCO) | Apache 2.0 (RT-DETR) | Hugging Face, repos oficiales |

La comparacion directa no es posible porque los modelos genericos estan entrenados sobre COCO y este repositorio sobre un dataset de mosquitos no documentado. No se dispone de alternativas especificas de deteccion de mosquitos en la informacion proporcionada.

## Limitaciones y advertencias

- Ausencia total de model card descriptiva: no se documenta el dataset, el numero de clases, la procedencia de las imagenes ni el procedimiento de evaluacion, lo que impide reproducir los resultados.
- Licencia no declarada: no se puede asumir uso comercial sin consultar al autor; el uso en produccion conlleva riesgo legal.
- Metricas de clasificacion de la version 3 marcadas como NaN: no hay evidencia de rendimiento del ensamblado final en la tarea de clasificacion.
- Riesgo de sobreajuste al dominio de entrenamiento: al desconocerse la composicion del dataset, el modelo puede degradarse en condiciones de iluminacion, fondo o camara distintas.
- Sin informacion sobre sesgos: no se puede evaluar el sesgo respecto a especies, regiones geograficas o condiciones de captura.
- Sin soporte documentado de conversion a formatos de despliegue (ONNX, TensorRT) ni de cuantizacion.
- El repositorio tiene muy pocas descargas (47) y ningun "like", lo que sugiere escasa validacion por parte de la comunidad.
- Fechas de creacion y actualizacion (diciembre de 2026) posteriores a la fecha habitual de referencia; conviene verificar la integridad de los artefactos antes de usarlos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RubixV/dlp-w10-mosquito-yolo
- Ultralytics (framework de los detectores): https://github.com/ultralytics/ultralytics
- ConvNeXt (clasificador de la version 2 y 3): https://github.com/facebookresearch/ConvNeXt
- EVA-02 (clasificador de la version 3): https://github.com/baaivision/EVA
- Weighted Boxes Fusion: https://github.com/ZFTurbo/Weighted-Boxes-Fusion
