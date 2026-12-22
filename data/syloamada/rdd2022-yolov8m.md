# SyloAmada/rdd2022-yolov8m

## Resumen

rdd2022-yolov8m es un modelo de deteccion de objetos basado en YOLOv8m (Ultralytics) y ajustado por el usuario SyloAmada sobre el conjunto de datos RDD2022 de danos en carreteras. Su proposito es localizar y clasificar cuatro tipos de deterioro del pavimento —grieta longitudinal, grieta transversal, grieta de piel de cocodrilo y bache— en imagenes de carreteras captadas con distintos dispositivos.

El modelo parte de los pesos preentrenados de Ultralytics YOLOv8 y se entrena con el pipeline DetectionBench. Cuenta con 25,9 millones de parametros y un coste computacional de 78,9 GFLOPs a 640 px, lo que lo situa en el rango medio de la familia YOLOv8: mas preciso que las variantes nano y small, pero mas ligero que las variantes large y extra-large.

Su relevancia practica radica en que ofrece un punto de partida listo para usar en tareas de inspeccion de infraestructura viaria, con metricas publicadas sobre un split de test retenido del 15 % y una receta de entrenamiento reproducible (50 epocas, batch 16, Adam con lr 0.001, semilla 0).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (detector de una etapa, familia Ultralytics YOLOv8) |
| Parametros totales | 25.891.756 (25,9 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada de imagen a 640 px en entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos en safetensors y best.pt de Ultralytics) |
| Idiomas soportados | No aplica (modelo de vision sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | safetensors (Hub) y best.pt (Ultralytics) |
| Coste computacional | 78,9 GFLOPs a 640 px |
| Tamano del repositorio | 0,1 GB |
| Modelo base | Ultralytics/YOLOv8 |
| Dataset de entrenamiento | dronefreak/RDD2022 |
| Tarea (pipeline) | object-detection |

## Arquitectura y entrenamiento

La arquitectura es YOLOv8m de Ultralytics, un detector de objetos de una sola etapa con backbone CSP y cabeza de deteccion desacoplada (anchor-free). El ajuste fino se realizo con el framework DetectionBench sobre el dataset RDD2022, que reune imagenes de carreteras de seis paises captadas con smartphone, camara de salpicadero y dron.

La receta de entrenamiento declarada es: 50 epocas, paciencia de early stopping de 10, batch de 16, resolucion de entrada de 640 px, optimizador Adam con learning rate 0.001 y semilla 0. La taxonomia se reduce a cuatro clases (longitudinal_crack, transverse_crack, alligator_crack y pothole); se descarta el quinto grupo "other" del dataset original (unos 6.500 cuadros de cajas) para alinearse con las cuatro clases que puntua el reto CRDDC2022.

## Capacidades

- Deteccion de objetos en imagenes de carreteras con cuatro clases de dano: grieta longitudinal, grieta transversal, grieta de piel de cocodrilo y bache.
- Localizacion con cajas delimitadoras y puntuaciones de confianza por deteccion.
- Inferencia sobre imagenes de distintos dispositivos (smartphone, camara de salpicadero, dron), aunque con rendimiento variable segun el pais y la configuracion de captura.
- Integracion directa con la libreria Ultralytics (`YOLO(...).predict(...)`) y carga desde el Hub mediante `hf_hub_download`.
- No dispone de tool calling, generacion de texto, razonamiento multi-paso ni capacidades multilingues: es exclusivamente un modelo de vision para deteccion.
- No se declara modo de razonamiento ni etiquetas think.

## Casos de uso

- Inspeccion automatizada de firmes viarios: el modelo detecta y clasifica los cuatro tipos de dano en imagenes de carretera, lo que permite priorizar tramos que requieren reparacion sin recorrido manual.
- Procesamiento de imagenes de dron para inventario de infraestructura: al estar entrenado con datos de dron entre otros, puede aplicarse a vuelos de reconocimiento de carreteras para generar mapas de deterioro.
- Analisis de flotas de camaras de salpicadero: integrado en un pipeline de vision por lotes, permite revisar grabaciones o capturas periodicas de vehiculos y registrar la evolucion del estado del pavimento.
- Alimentacion de sistemas de gestion de activos (PMS): las detecciones (clase, caja y confianza) se exportan a una base de datos para calcular indices de deterioro y planificar mantenimiento.
- Prototipado rapido en investigacion: la receta reproducible (DetectionBench, 50 epocas, semilla 0) facilita comparar variantes de la familia YOLOv8 y RF-DETR sobre el mismo split.
- Sistemas de alerta en vehiculos o drones: con umbral de confianza ajustable (`conf=0.25` en el ejemplo de la model card), puede marcar baches o grietas graves en tiempo casi real en hardware modesto.
- Filtrado de imagenes para anotacion humana: al detectar automaticamente posibles danos, reduce el volumen de imagenes limpias (un tercio del dataset no contiene dano dentro de la taxonomia) que revisar manualmente.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test (15 % retenido, 640 px, `val` de Ultralytics con conf 0.001 e IoU 0.7; precision y recall al mejor F1). No verificados.

| Metrica | Valor |
|---|---|
| mAP@50 | 62,03 % |
| mAP@50-95 | 34,08 % |
| Precision | 65,61 % |
| Recall | 57,42 % |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---|---|
| longitudinal_crack | 55,97 | 30,69 |
| transverse_crack | 55,52 | 26,6 |
| alligator_crack | 62,5 | 32,91 |
| pothole | 74,15 | 46,12 |

Comparativa dentro del model zoo del autor (mismo split y receta):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Medium | 65,08 | 36,02 | 71,18 | 55,98 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 |
| YOLOv8m (este modelo) | 62,03 | 34,08 | 65,61 | 57,42 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 |
| YOLO26s | 61,27 | 33,3 | 64,42 | 57,13 |
| YOLO26m | 61,24 | 33,38 | 63,7 | 57,27 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,3 |
| YOLOv8n | 58,8 | 32,05 | 62,03 | 56,08 |

## Requisitos de hardware

- VRAM estimada para inferencia: no se proporciona cifra oficial. Con 25,9 M de parametros y 78,9 GFLOPs a 640 px, la huella de pesos en FP32 ronda los 100 MB, por lo que la inferencia cabe holgadamente en tarjetas consumer.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; tarjetas como RTX 3060, RTX 4070 o RTX 4090 permiten inferencia en tiempo real a 640 px. Para entrenamiento, se recomienda una GPU con 8 GB o mas.
- Cabe en GPU consumer: si, incluidas GPU de gama media y baja.
- Opciones de despliegue: Ultralytics (`YOLO`), exportacion a ONNX, TensorRT y otros formatos soportados por Ultralytics; carga desde el Hub con `hf_hub_download`. No se documentan recetas especificas para vLLM, llama.cpp, Ollama o TGI (no aplican a un detector de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | mAP@50 | mAP@50-95 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| YOLOv8m (este modelo) | 25,9 M | 62,03 | 34,08 | AGPL-3.0 | Hugging Face (SyloAmada/rdd2022-yolov8m) |
| YOLOv8s (RDD2022) | No disponible | 61,45 | 33,53 | AGPL-3.0 (Ultralytics) | Model zoo del autor |
| YOLOv8n (RDD2022) | No disponible | 58,8 | 32,05 | AGPL-3.0 (Ultralytics) | Model zoo del autor |
| RF-DETR Medium (RDD2022) | No disponible | 65,08 | 36,02 | No disponible | Model zoo del autor |

Dentro de la familia YOLOv8, el modelo medio supera a las variantes small y nano en mAP@50 y mAP@50-95 con un coste computacional mayor. Los modelos RF-DETR Medium y Small obtienen mejor mAP en el mismo split, pero su licencia y disponibilidad no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados no son comparables con el leaderboard oficial de CRDDC2022: el split de test es un 15 % retenido de las imagenes con etiquetas publicas, fusionadas entre paises, y solo son comparables entre los modelos del model zoo del autor.
- Desequilibrio de clases: longitudinal_crack representa el 44,0 % de las cajas, mientras que pothole (18,1 %) y alligator_crack (17,9 %) son las clases mas raras; el rendimiento por clase varia de forma notable.
- Taxonomia limitada a cuatro clases: se descarto el grupo "other" del dataset original (grietas en bloque, reparaciones y codigos especificos de pais, unos 6.500 cuadros), por lo que esos danos no se detectan.
- Objetivos dispersos y finos: cerca de un tercio de las imagenes no contienen dano dentro de la taxonomia, con una media de 1,5 cajas por imagen; las grietas finas se pierden facilmente al reescalar imagenes de mas de 4000 px a la entrada de 640 px.
- Mezcla desigual de paises y dispositivos de captura: las imagenes proceden de seis paises y varios setups (smartphone, salpicadero, dron) en proporciones muy distintas, por lo que el rendimiento puede variar sustancialmente por pais y la generalizacion a regiones no vistas no esta probada.
- Licencia AGPL-3.0: uso comercial sujeto a obligaciones de copyleft; conviene revisar las implicaciones antes de integrarlo en productos propietarios.
- Los datos de RDD2022 son CC BY-SA 4.0, con obligaciones de atribucion y share-alike.
- Riesgo de falsos positivos y negativos en imagenes con condiciones de iluminacion o textura adversas; no hay datos de calibracion ni de incertidumbre.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SyloAmada/rdd2022-yolov8m
- Dataset RDD2022: https://huggingface.co/datasets/dronefreak/RDD2022
- Repositorio DetectionBench: https://github.com/dronefreak/DetectionBench
- Paper RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
- Repositorio Ultralytics YOLOv8: https://github.com/ultralytics/ultralytics
- Documentacion de Ultralytics: https://docs.ultralytics.com/
