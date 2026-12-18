# Thippeswammy/InfratrackAdas

## Resumen

InfratrackAdas (publicado bajo el identificador `Thippeswammy/InfratrackAdas`) es un paquete de demostración privado asociado al repositorio InfraStructer. No es un modelo de lenguaje generativo, sino un conjunto de modelos ONNX especializados en visión por computador para conducción autónoma y análisis de infraestructura vial: estimación de profundidad métrica, detección de señales de tráfico, segmentación de carretera y reidentificación de objetos rastreados. El paquete incluye además un vídeo de conducción real extraído de KITTI raw (2011-10-03, drive 0027, 471 s, 4544 fotogramas) con calibración de cámara, mapas OpenStreetMap y una red SUMO.

El propósito del paquete es alimentar el script `./demo.sh` del repositorio InfraStructer, que descarga los modelos y el vídeo de conducción y verifica su integridad mediante `SHA256SUMS` y `demo/fetch_assets.py`. Su relevancia es acotada: se trata de un artefacto de demostración interno, no de un modelo entrenado por el autor, y cada componente proviene de terceros con licencias heterogéneas (Apache 2.0, AGPL-3.0, no comercial, CC BY-NC-SA 3.0 y ODbL).

El repositorio ocupa 0.9 GB y se distribuye en formato ONNX con pesos en FP16, con los motores TensorRT excluidos porque son específicos de cada GPU y deben compilarse en la máquina que ejecuta la demostración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | conjunto heterogéneo de modelos de visión por computador (Depth Anything 3 metric-large, YOLO-TS, YOLOv8n-seg, SegFormer-B1 Cityscapes, Deep SORT mars-small128), todos en ONNX |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelos de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 (todos los modelos del paquete) |
| Idiomas soportados | no disponible |
| Licencia | mixta, detallada por componente (Apache 2.0, AGPL-3.0, no comercial, CC BY-NC-SA 3.0, ODbL) |
| Formato de pesos | ONNX (FP16) |

## Arquitectura y entrenamiento

El paquete no entrena ningún modelo propio: agrupa cinco modelos ONNX de terceros orientados a percepción vial. La estimación de profundidad métrica usa Depth Anything 3 metric-large de ByteDance Seed (Apache 2.0) a resolución 560x168 en FP16. La detección de señales de tráfico emplea un detector YOLO-TS entrenado sobre GTSDB, en FP16. La segmentación de carretera, acera y carril usa NVIDIA SegFormer-B1 Cityscapes a 1216x352 con etiquetas, en FP16 y con licencia no comercial. El seguimiento de objetos móviles se hace con Ultralytics YOLOv8n-seg (AGPL-3.0) en una pasada posterior, y la reidentificación de objetos rastreados con Deep SORT mars-small128.

El paquete incluye datos de conducción real: el vídeo `drive/drive.mp4` (KITTI raw 2011-10-03 drive 0027, 471 s, 4544 fotogramas, H.264) con intrínsecos de cámara en `calib/camera.yaml` y `drive.ini`, los mapas OpenStreetMap de la zona y su red SUMO (`drive/osm.osm`, `osm.osm.net.xml`), y la traza GPS de referencia (`drive/ground_truth.csv`) usada solo para puntuar el resultado. No se documentan datos de entrenamiento propios, técnicas de RLHF ni innovaciones técnicas del autor.

## Capacidades

- Estimación de profundidad métrica a partir de imágenes monoculares (Depth Anything 3 metric-large, FP16, 560x168).
- Detección de señales de tráfico (YOLO-TS sobre GTSDB, FP16).
- Segmentación semántica de carretera, acera y carril (SegFormer-B1 Cityscapes, 1216x352, FP16).
- Segmentación de objetos móviles en una pasada posterior (YOLOv8n-seg, FP16).
- Reidentificación de objetos rastreados entre fotogramas (Deep SORT mars-small128).
- Reproducción de una secuencia de conducción real con calibración de cámara y puntuación frente a una traza GPS de referencia.
- Integración con mapas OpenStreetMap y redes SUMO para el entorno de la secuencia.
- No dispone de capacidades de generación de texto, razonamiento, código, tool calling, agentes ni multilingüismo.

## Casos de uso

- Evaluación de pipelines de percepción vial: el paquete permite ejecutar `./demo.sh` y comparar la trayectoria estimada con `drive/ground_truth.csv` para medir el error de localización sobre una secuencia KITTI real.
- Segmentación de carretera y carril en vídeo de conducción: SegFormer-B1 Cityscapes a 1216x352 permite obtener máscaras de carretera, acera y carril fotograma a fotograma para análisis de infraestructura.
- Detección de señales de tráfico en secuencias reales: el detector YOLO-TS sobre GTSDB se aplica a los 4544 fotogramas del vídeo para inventariar señales presentes en el recorrido.
- Estimación de profundidad métrica para planificación de trayectorias: Depth Anything 3 metric-large a 560x168 proporciona profundidad en metros utilizable como entrada de un planificador o de una red SUMO.
- Seguimiento y reidentificación de objetos móviles: la combinación de YOLOv8n-seg y Deep SORT mars-small128 permite mantener identidades de vehículos y peatones a lo largo de la secuencia.
- Integración con simulación SUMO: los archivos `osm.osm.net.xml` y `osm.osm` permiten reproducir el entorno vial del recorrido en SUMO y contrastar la trayectoria real con la simulada.
- Banco de pruebas interno para validar motores TensorRT: como los motores se compilan en la máquina que ejecuta la demo, el paquete sirve para verificar la conversión ONNX a TensorRT en distintas GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El paquete completo ocupa 0.9 GB en disco (modelos ONNX en FP16 más el vídeo de 471 s y los archivos de mapa).
- VRAM estimada para inferencia: no disponible en la información proporcionada; los modelos son de visión y de tamaño moderado (Depth Anything 3 metric-large, SegFormer-B1, YOLOv8n-seg, YOLO-TS y mars-small128), por lo que es previsible que quepan en GPU consumer, aunque no se documentan cifras.
- GPU recomendadas: no disponible. La model card indica que los motores TensorRT son específicos de cada GPU y se construyen en la máquina que ejecuta la demo.
- Cabe en GPU consumer: previsiblemente sí, pero no se confirma en la información disponible.
- Opciones de despliegue: inferencia ONNX Runtime y compilación a TensorRT en la máquina local; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a modelos de visión).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. El paquete no es un modelo único sino una agregación de modelos de terceros con tareas distintas (profundidad, detección, segmentación, reidentificación), por lo que no existe una comparativa directa con un único modelo alternativo.

## Limitaciones y advertencias

- Licencias heterogéneas por componente: SegFormer-B1 Cityscapes es no comercial; YOLOv8n-seg es AGPL-3.0; el vídeo KITTI es CC BY-NC-SA 3.0; los mapas OSM son ODbL; Depth Anything 3 es Apache 2.0. El uso comercial del paquete completo queda condicionado por las componentes no comerciales y AGPL.
- La model card indica que el paquete es para uso interno y de colaboradores, y recomienda revisar los términos antes de compartirlo.
- El detector YOLO-TS sobre GTSDB y el reidentificador Deep SORT mars-small128 se incluyen "tal como los publicaron sus autores (no comprobado)", sin verificación de términos ni de procedencia.
- Los motores TensorRT no se distribuyen: deben compilarse en la máquina que ejecuta la demo, lo que introduce dependencia de GPU y de versión de TensorRT.
- El paquete no incluye modelos de lenguaje ni capacidades de generación de texto, razonamiento o tool calling; no debe evaluarse como un LLM.
- No se documentan sesgos, tasas de alucinación ni limitaciones de idioma porque no aplican a este tipo de artefacto; no obstante, los modelos de visión heredan los sesgos y dominios de sus datasets de origen (GTSDB, Cityscapes, KITTI).
- El vídeo de demostración corresponde a una única secuencia (KITTI raw 2011-10-03 drive 0027), por lo que la evaluación se limita a ese escenario.

## Enlaces

- Hugging Face: https://huggingface.co/Thippeswammy/InfratrackAdas
- Repositorio InfraStructer: no disponible (la model card menciona `./demo.sh` y `demo/fetch_assets.py`, pero no se proporciona URL)
- Depth Anything 3 (ByteDance Seed): no disponible
- NVIDIA SegFormer-B1 Cityscapes: no disponible
- Ultralytics YOLOv8n-seg: no disponible
- Deep SORT mars-small128: no disponible
- Dataset KITTI: no disponible
- OpenStreetMap: no disponible
- SUMO: no disponible
