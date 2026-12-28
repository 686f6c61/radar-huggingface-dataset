# Thippeswammy/InfratrackAdas

## Resumen

InfratrackAdas (publicado bajo el identificador `Thippeswammy/InfratrackAdas`, aunque la model card lo denomina InfraStructer) es un repositorio de modelos ONNX y datos de demo orientado a un sistema de percepción para conducción asistida (ADAS) en el dominio de infraestructura vial. No es un modelo único entrenado por el autor: empaqueta varios modelos preentrenados de terceros convertidos a ONNX en FP16 (profundidad métrica, detección de señales de tráfico, segmentación de calzada y peatones, reidentificación para tracking) junto con una secuencia de vídeo KITTI y su red de carreteras OpenStreetMap/SUMO para ejecutar un "demo drive" reproducible.

El paquete resuelve el problema de montar de forma reproducible un pipeline completo de percepción y localización sobre una grabación real de vehículo: instalación verificada con `SHA256SUMS`, calibración de cámara, modelos de profundidad y segmentación, y datos de verdad terreno (track GPS) para puntuar el resultado. Es relevante para desarrolladores que quieran evaluar o reproducir un stack ADAS sin depender de pesos propietarios ni de cuentas con token.

El repositorio ocupa 1,0 GB, se distribuye en formato ONNX (los motores TensorRT se compilan en la máquina del usuario) y combina licencias heterogéneas: Apache 2.0, AGPL-3.0, ODbL, CC BY-NC-SA 3.0 y términos no comerciales para los modelos de segmentación. No se dispone de información sobre arquitectura propia, número de parámetros ni longitud de contexto, ya que no se trata de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible como modelo único; conjunto de modelos ONNX (Depth Anything 3 metric-large, YOLO-TS, YOLOv8n-seg, SegFormer-B1, MaskFormer R50, DeepSORT mars-small128) |
| Parametros totales | No disponible |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | FP16 (ONNX); motores TensorRT compilados en destino; el modelo de reidentificación `mars-small128.onnx` se distribuye sin especificar precisión |
| Idiomas soportados | No disponibles |
| Licencia | Mixta (`mixed-see-below`): Apache 2.0 (Depth Anything 3), AGPL-3.0 (YOLOv8n-seg), no comercial (SegFormer-B1 Cityscapes y MaskFormer R50 Mapillary Vistas), CC BY-NC-SA 3.0 (KITTI), ODbL (OpenStreetMap); YOLO-TS y mars-small128 sin verificar |
| Formato de pesos | ONNX (FP16); vídeo H.264 (`drive.mp4`); calibración YAML; red SUMO `.net.xml`; CSV de verdad terreno |

## Arquitectura y entrenamiento

El repositorio no contiene un modelo entrenado por el autor, sino un conjunto de modelos de percepción preentrenados por terceros y exportados a ONNX en FP16 para su ejecución sobre GPU mediante TensorRT. Los componentes son: `da3-metric-large-560x168.fp16.onnx` (Depth Anything 3 metric-large de ByteDance Seed, profundidad métrica, Apache 2.0); `GTSDB_best.fp16.onnx` (detector de señales de tráfico YOLO-TS entrenado sobre GTSDB, términos del autor original no verificados); `yolov8n-seg.fp16.onnx` (Ultralytics YOLOv8n-seg para objetos en movimiento, AGPL-3.0); `segformer_b1_cityscapes_1216x352_labels.fp16.onnx` (NVIDIA SegFormer-B1 Cityscapes para calzada, acera y carril, no comercial); `maskformer_r50_vistas_1216x352_labels.fp16.onnx` (MaskFormer R50 Mapillary Vistas para pasos de cebra y elementos no calzada, no comercial); y `mars-small128.onnx` (DeepSORT, reidentificación de objetos rastreados, términos no verificados).

La parte de datos incluye la grabación KITTI raw 2011-10-03 drive 0027 convertida a vídeo H.264 (471 s, 4544 fotogramas) con intrínsecos de cámara en `calib/camera.yaml`, la red de carreteras OpenStreetMap alrededor del recorrido en formato `.osm` y su red SUMO `.osm.net.xml`, y `drive/ground_truth.csv` con el track GPS de la grabación, usado únicamente para puntuar el resultado. No se documenta el entrenamiento de ningún componente, ni el número de tokens, ni si hubo ajuste fino o refuerzo; los motores TensorRT no se incluyen porque son específicos de cada GPU y se compilan en la máquina que ejecuta la demo. La instalación se verifica mediante el fichero `SHA256SUMS` y se realiza con los scripts `tools/setup/install.py models` y `tools/setup/install.py demo`.

## Capacidades

- Estimación de profundidad métrica a partir de imagen monocámara (Depth Anything 3 metric-large) en resolución 560x168.
- Detección de señales de tráfico con un detector YOLO-TS entrenado sobre el conjunto GTSDB.
- Segmentación de objetos en movimiento en una pasada posterior a la ejecución principal mediante YOLOv8n-seg.
- Segmentación semántica de calzada, acera y carril con SegFormer-B1 entrenado en Cityscapes (resolución de entrada 1216x352).
- Segmentación de pasos de cebra y elementos que no son calzada con MaskFormer R50 entrenado en Mapillary Vistas (1216x352).
- Reidentificación de objetos rastreados entre fotogramas con DeepSORT (`mars-small128`).
- Localización y puntuación de trayectoria frente a un track GPS de verdad terreno y frente a la red vial de OpenStreetMap/SUMO.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo: no es un modelo de lenguaje.

## Casos de uso

- Evaluación reproducible de un stack ADAS: el paquete permite clonar, instalar con verificación SHA256 e ejecutar una demo drive sobre un vídeo KITTI real de 471 s; es adecuado porque elimina la dependencia de pesos privados y de descargas manuales no verificadas.
- Percepción de profundidad en vehículo o simulador: usar `da3-metric-large-560x168.fp16.onnx` para obtener distancia métrica de la escena a 560x168, útil para estimar distancia a obstáculos en un pipeline de bajo consumo.
- Reconocimiento de señales de tráfico: emplear `GTSDB_best.fp16.onnx` para clasificar y localizar señales en fotogramas de cámara frontal, integrándolo como etapa previa al decision-making del vehículo.
- Segmentación de vía libre y carriles: usar SegFormer-B1 Cityscapes para separar calzada, acera y carril a 1216x352, lo que permite calcular corredores de conducción y márgenes laterales.
- Detección de pasos de cebra y zonas no transitables: aplicar MaskFormer R50 Mapillary Vistas como complemento de la segmentación de calzada para identificar cruces peatonales y elementos fuera de vía.
- Seguimiento multiobjetivo con reidentificación: combinar las detecciones de YOLOv8n-seg con `mars-small128.onnx` (DeepSORT) para mantener identidades de peatones y vehículos entre fotogramas y medir estabilidad del tracking.
- Validación de localización y pose: comparar la trayectoria estimada por el stack con `drive/ground_truth.csv` (GPS KITTI) y proyectarla sobre la red `.osm.net.xml` de SUMO para evaluar error de posicionamiento.
- Benchmarking de motores TensorRT en GPU concreta: compilar los motores ONNX en destino y medir latencia por componente en un caso de uso realista de vehículo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no aporta métricas de precisión, mAP, error de profundidad ni latencia por componente; únicamente describe los modelos, sus fuentes y los datos de la demo.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio pesa 1,0 GB en ONNX FP16; los motores TensorRT resultantes y la memoria de inferencia dependen de la GPU y del componente (Depth Anything 3 metric-large es el modelo más pesado, mientras que YOLOv8n-seg y mars-small128 son ligeros).
- GPU recomendadas: no se indica una lista concreta; la model card exige compilar los motores TensorRT en la máquina que ejecuta la demo, por lo que se requiere una GPU NVIDIA compatible con TensorRT. No se confirma soporte en A100, H100, RTX 4090 ni otras.
- Cabe en GPU de consumo: no confirmado por la documentación; el peso total (1,0 GB) y la resolución de entrada (560x168 para profundidad, 1216x352 para segmentación) sugieren que es viable en GPU de consumo NVIDIA con TensorRT, pero no se aporta confirmación oficial.
- Opciones de despliegue: ejecución vía ONNX Runtime o TensorRT; los motores TensorRT se generan con `python3 tools/setup/install.py models`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La ficha no identifica modelos comparables de la misma categoría (stack ADAS de percepción empaquetado como repositorio ONNX con demo KITTI) y la model card no publica métricas que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no admite generación de texto, tool calling, agentes ni razonamiento multi-paso; evaluarlo bajo esos criterios carece de sentido.
- Licencias heterogéneas y restrictivas: `mixed-see-below` agrupa componentes Apache 2.0, AGPL-3.0, no comerciales (SegFormer-B1 Cityscapes y MaskFormer R50 Mapillary Vistas), CC BY-NC-SA 3.0 (KITTI) y ODbL (OpenStreetMap). La demo drive y ambos modelos de segmentación son no comerciales, lo que impide su uso comercial sin licencias adicionales.
- Términos sin verificar: YOLO-TS (`GTSDB_best.fp16.onnx`) y DeepSORT mars-small128 se publican "as published (not checked)"; el usuario debe verificar su licencia antes de redistribuir o usar en producción.
- Dependencia de hardware: los motores TensorRT son específicos de GPU y deben compilarse en cada máquina; no hay binarios precompilados portables.
- Datos de calibración y vídeo únicos: la demo se limita a una grabación KITTI concreta (drive 0027) y a una red OSM/SUMO de su entorno, por lo que la generalización a otros escenarios no está documentada.
- Sin métricas publicadas: no hay mAP, error de profundidad, latencia ni tasas de error de tracking; no es posible estimar el rendimiento real sin ejecutar la demo.
- Riesgo de alucinación: no aplica en el sentido de modelos generativos, pero sí existe riesgo de falsos positivos y falsos negativos en detección y segmentación, no cuantificado en la documentación.
- Sesgos conocidos: no disponibles; dependen de los conjuntos de entrenamiento de terceros (GTSDB, Cityscapes, Mapillary Vistas, KITTI), con sesgos geográficos y de condiciones de captura propios de cada dataset.
- Idiomas soportados: no disponibles; el repositorio no declara idiomas y los modelos no son lingüísticos.

## Enlaces

- Hugging Face: https://huggingface.co/Thippeswammy/InfratrackAdas
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
