# OAoussama/yolo8v

## Resumen

YOLOv8s fine-tuneado para la deteccion de defectos en palas de aerogeneradores a partir de imagenes de dron. Lo desarrolla el usuario OAoussama a partir de los pesos preentrenados en COCO de Ultralytics (yolov8s.pt) y lo publica en Hugging Face bajo licencia CC-BY-4.0. Resuelve un problema de inspeccion industrial: clasificar y localizar seis tipos de dano (craze, corrosion, surface_injure, thunderstrike, crack y hide_craze) en superficies de palas eolicas, una tarea que tradicionalmente se hace con inspeccion visual manual.

El modelo es un detector de objetos de la familia YOLOv8 en su variante small, con arquitectura CNN de una sola etapa y un tamano de repo de 0,1 GB. El entrenamiento se hizo sobre el dataset WTBD (Wind Turbine Blade Defects), publicado en Scientific Data en 2026, durante 100 epocas con imgsz=1024 y semilla 42, usando Ultralytics 8.3.40.

Es relevante porque ofrece un punto de partida abierto y ligero para pipelines de mantenimiento predictivo en parques eolicos: reporta mAP50 de 0,805 y mAP50-95 de 0,503 en el split de test reservado, y su tamano permite despliegue en GPU de consumo o incluso en el borde. No es un modelo de lenguaje ni un modelo fundacional multimodal; es un detector especializado de vision por computador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (CNN de una etapa, deteccion de objetos) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | no disponible (formato nativo de Ultralytics: FP32/FP16; exportable a ONNX/TensorRT/OpenVINO segun el framework, no documentado en la model card) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | pesos de Ultralytics (.pt); tamano de repo 0,1 GB |

## Arquitectura y entrenamiento

Se trata de un fine-tune de YOLOv8s, la variante small de la familia YOLOv8 de Ultralytics. La arquitectura es una red convolucional de deteccion de objetos de una sola etapa con cabeza de prediccion anclada a multiples escalas, adecuada para deteccion en tiempo real. El checkpoint conserva la estructura y la cabecera de clases del modelo base, con `model.names` almacenando los seis indices de clase del dataset WTBD.

El entrenamiento partio de los pesos preentrenados en COCO (`yolov8s.pt`) y se ejecuto durante 100 epocas con `imgsz=1024`, semilla 42 y batch automatico, usando Ultralytics 8.3.40. El dataset de origen es WTBD, descrito en el articulo de Ji, Cheng y Wu publicado en Scientific Data (2026), compuesto por imagenes de dron de palas de aerogenerador con defectos anotados. La model card no documenta el numero de imagenes, la composicion exacta del split ni si hubo aumentos de datos o tecnicas de regularizacion adicionales.

## Capacidades

- Deteccion de objetos en imagenes: localiza y clasifica seis tipos de defecto en palas de aerogenerador (craze, corrosion, surface_injure, thunderstrike, crack, hide_craze).
- Inferencia sobre imagenes de dron a resolucion de entrada de 1024 px, coherente con el entrenamiento.
- Salida de cajas delimitadoras con etiquetas de clase y puntuaciones de confianza, leibles desde `model.names` del checkpoint.
- Integrable en pipelines de vision con Ultralytics (Python), con opcion de exportacion a otros formatos de inferencia segun el framework.
- No soporta tool calling, agentes, razonamiento multi-paso, texto, audio ni vision general: es un detector especializado de dominio.
- No se documentan capacidades multilingues (no aplica) ni modos especiales de pensamiento.

## Casos de uso

- Inspeccion automatica de palas con dron: procesar lotes de imagenes capturadas por UAV y generar un informe de defectos por pala. El modelo esta entrenado especificamente con imagenes de dron del dataset WTBD, por lo que el dominio de entrada coincide con el de produccion.
- Mantenimiento predictivo en parques eolicos: priorizar intervenciones segun la gravedad y el tipo de defecto detectado (por ejemplo, distinguir corrosion de crack superficial) para planificar reparaciones.
- Pre-triaje en inspeccion manual: usar el detector como primera pasada para descartar imagenes sin defectos y reducir la carga de revision de los tecnicos.
- Monitorizacion de evolucion de danos: comparar detecciones entre campanas de inspeccion sobre la misma pala para estimar la progresion de un defecto.
- Despliegue en el borde: al ser un modelo de 0,1 GB, puede ejecutarse en dispositivos con GPU modesta o en el propio dron si se exporta a un runtime optimizado, reduciendo la dependencia de conectividad.
- Investigacion y reproduccion: servir de baseline para comparar nuevos metodos de deteccion de defectos en palas sobre el dataset WTBD, con metricas de referencia publicadas.
- Integracion en plataformas de gestion de activos: conectar la salida del detector a un sistema de tickets o CMMS para registrar automaticamente hallazgos por aerogenerador.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre el split de test reservado:

| Metrica | Valor |
|---|---|
| mAP50 | 0,805 |
| mAP50-95 | 0,503 |

No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repo (0,1 GB) y la variante small de YOLOv8, la huella es reducida y cabe en GPUs de consumo.
- GPU recomendadas: no documentadas en la model card. Por la naturaleza del modelo (YOLOv8s, imgsz=1024), es razonable esperar buen rendimiento en RTX 3060/4060 en adelante, aunque no hay medicion publicada.
- Cabe en GPU de consumo: si, segun el tamano del checkpoint; no hay cifras oficiales de latencia.
- Opciones de despliegue: framework Ultralytics (Python); exportacion a ONNX, TensorRT u OpenVINO segun el framework, no documentada en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No hay datos en la informacion proporcionada para comparar con otros detectores fine-tuneados sobre WTBD ni con variantes de YOLOv8 (n, m, l, x). Se indica "no disponible".

## Limitaciones y advertencias

- Modelo de vision especializado: no procesa texto ni mantiene conversaciones; no debe presentarse como modelo de lenguaje.
- Dominio restringido a palas de aerogenerador y al dataset WTBD; el rendimiento fuera de ese dominio (otras superficies, otras condiciones de iluminacion o camaras) no esta validado.
- Las metricas publicadas (mAP50 0,805; mAP50-95 0,503) corresponden a un unico split de test; no hay validacion cruzada ni intervalos de confianza reportados.
- Riesgo de falsos negativos y positivos en clases poco representadas; la model card no desglosa metricas por clase, por lo que el rendimiento por tipo de defecto es desconocido.
- Las etiquetas de clase deben leerse de `model.names` en el checkpoint; codificarlas a mano puede provocar etiquetados erroneos si se reordena el `data.yaml`.
- Licencia CC-BY-4.0: permite uso comercial con atribucion; conviene revisar tambien las condiciones de los pesos base de Ultralytics (yolov8s.pt) y del dataset WTBD antes de un despliegue en produccion.
- No se documentan sesgos demograficos (no aplica) ni procedencia detallada de las imagenes mas alla del articulo citado.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OAoussama/yolo8v
- Articulo del dataset WTBD: https://doi.org/10.1038/s41597-026-06762-x
- Ultralytics (framework y pesos base YOLOv8): https://github.com/ultralytics/ultralytics
