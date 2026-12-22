# SyloAmada/rdd2022-rfdetr-medium

## Resumen

rdd2022-rfdetr-medium es un modelo de deteccion de objetos especializado en daños en la carretera (grietas longitudinales, grietas transversales, grietas de piel de cocodrilo y baches), obtenido mediante fine-tuning de Roboflow/rf-detr-medium sobre el dataset RDD2022. Lo publica el usuario SyloAmada en Hugging Face y sigue la receta de entrenamiento y evaluacion de DetectionBench, un marco comun para comparar familias de detectores sobre este dataset.

El modelo resuelve una tarea concreta de vision por computador: localizar y clasificar cuatro tipos de deterioro del pavimento en imagenes capturadas con smartphone, camara de salpicadero o dron. Su relevancia practica radica en que ofrece un punto de partida listo para usar en inspeccion de infraestructuras y conduccion autonoma, con licencia Apache 2.0 y un rendimiento declarado de 65,08 mAP@50 y 36,02 mAP@50-95 sobre el split de test.

La arquitectura base es RF-DETR (Real-Time Detection Transformer), un detector transformer en tiempo real de Roboflow presentado en ICLR 2026, con 33,7 millones de parametros en su variante Medium. El repositorio ocupa 0,3 GB y los pesos se distribuyen en formato safetensors y como checkpoint de PyTorch (checkpoint_best_total.pth).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR (Real-Time Detection Transformer), detector transformer en tiempo real |
| Parametros totales | 33,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors y checkpoint PyTorch (.pth) |
| Resolucion de entrada | 576 px (entrenamiento y evaluacion) |
| FLOPs | no disponible |
| Libreria | rfdetr |
| Pipeline | object-detection |
| Dataset de entrenamiento | dronefreak/RDD2022 |
| Modelo base | Roboflow/rf-detr-medium |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos basado en transformer que combina un backbone de extraccion de caracteristicas derivado de DINOv2 con un decoder de deteccion tipo DETR, optimizado para inferencia en tiempo real. La variante Medium cuenta con 33,7 millones de parametros. El modelo se ha obtenido por fine-tuning del checkpoint Roboflow/rf-detr-medium sobre el dataset RDD2022, que contiene imagenes de daños en carreteras de seis paises capturadas con distintos dispositivos (smartphone, camara de salpicadero y dron).

El entrenamiento se realizo durante 50 epocas con parada temprana en la epoca 24 (paciencia 10), batch de 5, resolucion de 576 px, optimizador AdamW con learning rate 0,0001 y semilla 42. La evaluacion se hizo con la metrica mAP de la libreria Supervision sobre un split de test reservado del 15 % (particion 70/15/15 de las imagenes con etiquetas publicas, agregadas entre paises). La taxonomia se limita a cuatro clases: longitudinal_crack, transverse_crack, alligator_crack y pothole; se descarto la quinta categoria "other" del dataset original (unos 6.500 cuadros de cajas).

## Capacidades

- Deteccion de objetos en imagenes de carretera con cuatro clases de daño: grieta longitudinal, grieta transversal, grieta de piel de cocodrilo y bache.
- Localizacion con cajas delimitadoras y puntuacion de confianza por deteccion, con umbral configurable en la llamada a predict (por ejemplo, threshold=0.25).
- Inferencia sobre imagenes individuales mediante la API de rfdetr (RFDETRMedium), cargando el checkpoint desde Hugging Face.
- Evaluacion reproducible con la receta de DetectionBench y metricas mAP@50, mAP@50-95, precision y recall.
- Capacidad de procesar imagenes de gran resolucion (algunas superiores a 4000 px de ancho) reescalandolas a la entrada de 576 px del modelo.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues: es exclusivamente un modelo de vision para deteccion.

## Casos de uso

- Inspeccion automatizada de carreteras: el modelo puede procesar imagenes capturadas por vehiculos de inspeccion o camaras de salpicadero para inventariar grietas y baches, clasificandolos en las cuatro categorias y generando alertas de mantenimiento con las coordenadas de cada deteccion.
- Mantenimiento predictivo de infraestructuras: integrado en un pipeline que analiza periodicamente imagenes de un tramo viario, permite comparar detecciones entre campañas y priorizar reparaciones segun la evolucion de los daños.
- Conduccion autonoma y asistencia al conductor: como modulo de percepcion que detecta baches y grietas en tiempo real, aportando informacion para ajustar la trayectoria o la velocidad del vehiculo.
- Cartografiado de estado del pavimento a escala municipal: procesando lotes de imagenes aereas o de dron con el modelo, se puede construir un mapa geoespacial de daños por distrito o carretera.
- Sistemas de gestion de activos viales: alimentar bases de datos de mantenimiento con detecciones etiquetadas (clase, confianza y caja) para calcular indices de deterioro y planificar presupuestos de reparacion.
- Investigacion en vision por computador aplicada: el modelo sirve como baseline reproducible dentro de DetectionBench para comparar nuevas arquitecturas o tecnicas de aumento de datos sobre RDD2022 con la misma receta y split de evaluacion.
- Analisis de imagenes de dron para auditoria de obras: al estar entrenado con imagenes de dron entre otras fuentes, puede emplearse en vuelos de reconocimiento para detectar deterioro temprano en viales de nueva construccion.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre el split de test de RDD2022 (576 px, metrica mAP de Supervision; precision y recall con el umbral de confianza que maximiza F1 a IoU 0,5). No verificados.

| Metrica | Valor |
|---|---:|
| mAP@50 | 65,08 % |
| mAP@50-95 | 36,02 % |
| Precision | 71,18 % |
| Recall | 55,98 % |

Resultados por clase:

| Clase | mAP@50 | mAP@50-95 |
|---|---:|---:|
| longitudinal_crack | 59,57 | 31,99 |
| transverse_crack | 59,86 | 30,22 |
| alligator_crack | 66,22 | 35,37 |
| pothole | 74,68 | 46,48 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada; el modelo tiene 33,7 M de parametros y el repositorio pesa 0,3 GB, por lo que el checkpoint cabe con holgura en GPU de consumo, pero no se declara un consumo de VRAM concreto.
- GPU recomendadas: no disponible; al ser un detector en tiempo real de tamaño medio, es apto para GPU de consumo y para GPU de datacenter (A100, H100) sin que la informacion proporcione recomendaciones especificas.
- Cabe en GPU de consumo: si, por el tamaño del modelo (33,7 M de parametros y 0,3 GB de repositorio), aunque no se detalla el modelo minimo.
- Opciones de despliegue: libreria rfdetr (RFDETRMedium con pretrain_weights), carga de pesos via huggingface_hub (hf_hub_download) y checkpoint PyTorch checkpoint_best_total.pth. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de vision.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

Comparativa dentro del zoo de RDD2022 publicado en la model card (misma receta DetectionBench, mismo split de test):

| Modelo | mAP@50 | mAP@50-95 | Precision | Recall |
|---|---:|---:|---:|---:|
| RF-DETR Medium (este modelo) | 65,08 | 36,02 | 71,18 | 55,98 |
| RF-DETR Small | 64,71 | 35,73 | 65,69 | 59,41 |
| YOLOv8m | 62,03 | 34,08 | 65,61 | 57,42 |
| YOLOv8s | 61,45 | 33,53 | 64,55 | 57,18 |
| YOLO26s | 61,27 | 33,30 | 64,42 | 57,13 |
| YOLO26m | 61,24 | 33,38 | 63,70 | 57,27 |
| RF-DETR Nano | 60,85 | 33,22 | 65,49 | 54,30 |
| YOLOv8n | 58,80 | 32,05 | 62,03 | 56,08 |

En parametros, RF-DETR Medium declara 33,7 M; el resto de modelos del zoo no incluye cifra de parametros en la informacion disponible. La licencia de este modelo es Apache 2.0; las licencias de los modelos comparados no se detallan en la informacion proporcionada.

## Limitaciones y advertencias

- Los resultados no son comparables con el leaderboard oficial de CRDDC2022: el conjunto de test del reto no tiene etiquetas publicas y el split de test usado aqui es una particion reservada del 15 % de las imagenes con etiquetas publicas, agregada entre paises. Las puntuaciones solo son comparables entre los modelos del zoo de la model card.
- Desequilibrio de clases: longitudinal_crack es la clase mas frecuente (44,0 %), mientras que pothole (18,1 %) y alligator_crack (17,9 %) son las mas raras de las cuatro; la precision por clase difiere notablemente entre ellas.
- Taxonomia limitada a cuatro clases: se descarto la quinta categoria "other" del dataset original (grietas en bloque, reparaciones de carretera y codigos especificos de pais, unos 6.500 cuadros de cajas), por lo que esos tipos de daño no se detectan.
- Objetivos dispersos y finos: aproximadamente un tercio de las imagenes no contiene daño dentro de la taxonomia (fotogramas de carretera limpia), con una media de 1,5 cajas por imagen; las grietas son estructuras finas que se pierden facilmente al reducir imagenes de gran tamaño (algunas de mas de 4000 px de ancho) a la resolucion de entrada del modelo.
- Mezcla desigual de paises y configuraciones de captura: las imagenes proceden de seis paises y varios dispositivos (smartphone, camara de salpicadero, dron) en proporciones muy distintas, por lo que el rendimiento puede variar sustancialmente segun el pais y la generalizacion a regiones o convenciones de daño no vistas no esta probada.
- Riesgo de falsos positivos y falsos negativos en produccion: con un recall del 55,98 % y una precision del 71,18 %, el modelo omite una parte relevante de los daños y genera detecciones erroneas; conviene calibrar el umbral de confianza segun el caso de uso.
- Datos con licencia share-alike: las imagenes de RDD2022 son CC BY-SA 4.0, con obligaciones de atribucion y comparticion; deben revisarse los terminos del dataset antes de usarlo en productos derivados.
- La licencia del modelo es Apache 2.0, pero no se detallan restricciones adicionales de uso comercial en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SyloAmada/rdd2022-rfdetr-medium
- Dataset RDD2022: https://huggingface.co/datasets/dronefreak/RDD2022
- DetectionBench (repositorio de evaluacion): https://github.com/dronefreak/DetectionBench
- Paper RDD2022 (arXiv:2209.08538): https://arxiv.org/abs/2209.08538
- Paper RF-DETR (arXiv:2511.09554): https://arxiv.org/abs/2511.09554
- Paper DINOv2 (arXiv:2304.07193): https://arxiv.org/abs/2304.07193
- Modelo base Roboflow/rf-detr-medium: https://huggingface.co/Roboflow/rf-detr-medium
