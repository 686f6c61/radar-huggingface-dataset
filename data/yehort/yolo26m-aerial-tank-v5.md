# yehort/yolo26m-aerial-tank-v5

## Resumen

YOLO26m Aerial Tank & Armored Vehicle Detector (v5) es un modelo de deteccion de objetos entrenado para identificar vehiculos militares (carros de combate y vehiculos blindados) en imagenes aereas captadas desde UAV o dron. Lo desarrolla el autor independiente yehort y se publica bajo la libreria Ultralytics como un fine-tune del modelo base yolo26m, de tamano medio y 21,78 millones de parametros. Resuelve un problema de nicho: la deteccion fiable de objetivos militares en vistas cenitales, donde los detectores genericos entrenados en datasets como COCO o VisDrone rinden por debajo de lo deseable.

La version v5 es la mas completa de la coleccion del autor y se apoya en un dataset de 8.320 imagenes que combina datos aereos reales, composiciones 2D de parches con cajas delimitadoras, renders 3D con path tracing y refinamientos hibridos 3D+difusion. Segun la model card, alcanza 0,6671 mAP@50-95 y 0,9358 mAP@50 sobre un conjunto de validacion bloqueado de 505 imagenes, lo que supone una mejora sustancial frente a la version v3 del mismo autor (0,5894 mAP@50-95) y evidencia empirica de que los datos sinteticos 3D mejoran la deteccion aerea.

El modelo es relevante ahora por dos motivos: por un lado, la arquitectura YOLO26 introduce un diseno "attention-centric" de nueva generacion dentro de la familia Ultralytics; por otro, el trabajo demuestra un pipeline de generacion de datos sinteticos realistas (renders 3D con iluminacion HDRI, materiales PBR y camuflaje procedural) que puede ser reutilizado en otros dominios de deteccion con escasez de datos reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics, "NextGen attention-centric"), tamano medium |
| Parametros totales | 21,78 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen a 640 px) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; cuantizacion INT8/FP16 no documentada) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | all-rights-reserved (other) |
| Formato de pesos | ONNX (tag onnx); pesos Ultralytics .pt no confirmados en el repo |

## Arquitectura y entrenamiento

El modelo es un detector de objetos de una sola etapa basado en la arquitectura YOLO26 de Ultralytics, en su variante medium. La model card la describe como una arquitectura "NextGen attention-centric", lo que sugiere la incorporacion de mecanismos de atencion en el backbone o en el cuello del detector, aunque no se detallan los bloques concretos ni el numero de capas. Parte de los pesos base yolo26m.pt y se afina durante 100 epocas con batch de 24 e imgsz de 640 sobre una NVIDIA A100-SXM4-80GB.

El entrenamiento utiliza el dataset_v5, que fusiona el dataset_v4 (5.620 imagenes reales, sinteticas 2D, renders 3D y Simuletic) con 1.800 imagenes hibridas 3D+difusion filtradas por tamano y 900 renders 3D con path tracing, iluminacion HDRI, texturas PBR de suelo y carretera, camuflaje procedural y arboles dispersos, hasta un total de 8.320 imagenes. La innovacion tecnica destacable no esta en la arquitectura sino en la estrategia de datos: el autor demuestra que la incorporacion de renders 3D genuinos, mas alla de la simple composicion de parches 2D, mejora de forma medible la precision en deteccion aerea. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, que no aplican a este tipo de modelo.

## Capacidades

- Deteccion de objetos en imagenes aereas cenitales en dos clases: `tank` (carro de combate) y `armored_vehicle` (vehiculo blindado).
- Localizacion con cajas delimitadoras y puntuaciones de confianza por clase.
- Robustez frente a negativos duros aereos: solo 4 falsos positivos sobre 137 imagenes de VisDrone con `conf=0.25`.
- Buen recall en objetivos dificiles: 0,9515 en tanques de UAV y 0,9697 en BMP-1.
- Inferencia en formato ONNX, adecuada para despliegue en entornos edge y embebidos.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision.
- No dispone de modo thinking, vision generativa, audio ni ninguna capacidad multimodal mas alla de la deteccion.

## Casos de uso

- Vigilancia aerea con UAV: el modelo puede procesar el flujo de video de un dron en tiempo real (25,85 ms por imagen en A100, y previsiblemente desplegable en Jetson Orin NX segun la tier asignada) para detectar y localizar vehiculos blindados sobre el terreno.
- Analisis de imagenes satelitales o de reconocimiento: integrado en un pipeline de post-procesado, permite etiquetar automaticamente carros y blindados en mosaicos de imagenes de alta resolucion, reduciendo el trabajo manual de analistas.
- Monitorizacion de zonas de conflicto con fines humanitarios: deteccion de concentraciones de vehiculos militares para alerta temprana y documentacion de violaciones de alto el fuego.
- Generacion de datos etiquetados: el propio modelo puede usarse para pre-etiquetar nuevas imagenes aereas y acelerar la creacion de datasets, dado su buen recall en las clases objetivo.
- Investigacion en deteccion aerea: sirve como linea base reproducible para comparar tecnicas de aumento de datos sinteticos (renders 3D, difusion) frente a datos reales.
- Despliegue en sistemas de borde: al distribuirse en ONNX y con 21,78 M de parametros, puede ejecutarse en dispositivos con recursos limitados (Jetson, NPU embebidas) para aplicaciones de campo sin conectividad.
- Control de fronteras y seguridad perimetral: deteccion de vehiculos militares en imagenes de vigilancia aerea para activar protocolos de respuesta.

## Benchmarks y rendimiento

Resultados sobre el conjunto de validacion bloqueado de 505 imagenes (439 tanques, 202 vehiculos blindados incluyendo 32 BMP-1 y 32 imagenes Simuletic, y 137 negativos duros de VisDrone):

| Metrica | Valor |
|---|---:|
| mAP@50-95 | 0,6671 |
| mAP@50 | 0,9358 |
| Tank AP@50 | 0,9406 |
| Armored Vehicle AP@50 | 0,9311 |
| UAV Tank Recall@0.5 | 0,9515 |
| BMP-1 Recall@0.5 | 0,9697 |
| Falsos positivos en negativos duros (conf=0,25) | 4/137 |
| Parametros | 21,78 M |
| Latencia en A100 (batch=1) | 25,85 ms/imagen |

En la comparativa de la propia familia, el modelo se situa en la sexta posicion del leaderboard del autor, por detras de detectores transformer como rfdetr-large-v2 (0,7868 mAP@50-95) y dfine-xlarge-v2 (0,7374), pero supera a todos los YOLO de la coleccion y a las variantes YOLO11, YOLO12, YOLOv9 y YOLOv10 evaluadas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 21,78 M de parametros, la huella en FP32 ronda los 87 MB de pesos, y en FP16 unos 44 MB, a lo que hay que sumar activaciones y buffers (tipicamente menos de 1-2 GB en total a 640 px).
- GPU recomendadas: NVIDIA A100-SXM4-80GB para entrenamiento (segun la model card); para inferencia, cualquier GPU moderna es suficiente, incluyendo RTX 4090, RTX 3090 o T4.
- Cabe en GPU de consumo: si, dado el reducido numero de parametros; tambien en dispositivos edge tipo Jetson Orin NX u Orin Nano, segun la clasificacion por tiers del autor.
- Opciones de despliegue: ONNX Runtime, TensorRT, Ultralytics (Python), y en general cualquier runtime compatible con ONNX. No se documenta soporte explicito para vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos de vision de este tipo.
- Latencia y throughput: 25,85 ms/imagen en A100 con batch=1; el throughput con lotes mayores no esta documentado.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros (M) | mAP@50-95 | mAP@50 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| yolo26m-v5 (este modelo) | YOLO26 medium | 21,78 | 0,6671 | 0,9358 | all-rights-reserved | Hugging Face |
| rfdetr-large-v2 | GCS-DINOv2 | 33,62 | 0,7868 | 0,9493 | no disponible | coleccion del autor |
| dfine-medium-v2 | GCS-Transformer | 19,44 | 0,7146 | 0,9170 | no disponible | coleccion del autor |
| yolo26m-v3 | YOLO26 medium | 21,78 | 0,5894 | 0,9200 | all-rights-reserved | coleccion del autor |
| yolo11s-v4 | YOLO11 small | 9,43 | 0,5731 | 0,8958 | no disponible | coleccion del autor |

El modelo destaca por su relacion precision/parametros dentro de la familia YOLO y por su latencia contenida, aunque cede precision absoluta frente a los detectores transformer de mayor tamano. La comparacion con alternativas fuera de la coleccion del autor no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia all-rights-reserved: no se permite uso comercial, redistribucion ni modificacion sin autorizacion expresa del autor; es un caveat critico para produccion.
- Dominio muy restringido: solo detecta dos clases (`tank` y `armored_vehicle`); cualquier otro objeto se ignorara o podra generar falsos positivos.
- Entrenado principalmente con datos sinteticos y un subconjunto de imagenes reales; el rendimiento puede degradarse en condiciones de iluminacion, clima, altitud u oclusion no representadas en el dataset.
- Riesgo de sobreajuste al benchmark propio: los resultados proceden de un conjunto de validacion disenado por el autor, no de un benchmark publico independiente.
- No se documentan sesgos demograficos ni linguisticos por tratarse de un modelo de vision, pero si existe riesgo de sesgo geografico y de terreno derivado de la composicion del dataset.
- Riesgo de alucinacion en sentido amplio: falsos positivos sobre texturas o estructuras que se parezcan a vehiculos blindados, especialmente en entornos urbanos o con camuflaje.
- Sin soporte documentado de cuantizacion INT8 ni de pesos .pt; el despliegue en edge requiere conversion y validacion propias.
- Uso dual: la deteccion de vehiculos militares tiene aplicaciones civiles y militares; el usuario debe evaluar el cumplimiento normativo y etico en su jurisdiccion.
- Sin garantias de mantenimiento: autor independiente, cero descargas y cero likes en el momento de la ficha, lo que reduce la probabilidad de soporte a largo plazo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yehort/yolo26m-aerial-tank-v5
- Dataset hibrido 3D+difusion: https://huggingface.co/datasets/yehort/hybrid-3d-diffusion-aerial-tank-v1
- Dataset de renders 3D realistas: https://huggingface.co/datasets/yehort/realistic-3d-rendered-aerial-tank-v1
- Dataset de composicion sintetica aerea: https://huggingface.co/datasets/yehort/synthetic-aerial-tank-compositing-v1
- Dataset de renders 3D sinteticos: https://huggingface.co/datasets/yehort/synthetic-3d-rendered-aerial-tank-v1
- Contacto del autor: yehor.tereshchenko@outlook.com
- Repositorio Ultralytics (framework base): https://github.com/ultralytics/ultralytics
