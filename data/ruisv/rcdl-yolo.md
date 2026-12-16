# ruisv/rcdl-yolo

## Resumen

`ruisv/rcdl-yolo` es un paquete de modelos YOLO en versiones nano (YOLOv8n, YOLO11n y YOLO26n) compilados en formato int8 para la NPU de los SoC Rockchip RK3588 y RK3588S. Lo publica el autor ruisv dentro del proyecto RCDL, una biblioteca C++17/Python que orquesta NPU, RGA y VPU como un pipeline de copia cero. El objetivo es eliminar la friccion del despliegue en placa: los pesos ya vienen compilados y calibrados, sin necesidad de exportar a ONNX, calibrar ni instalar rknn-toolkit2.

El repositorio cubre cinco tareas de vision por computador: deteccion de objetos (80 clases COCO), segmentacion de instancias, estimacion de pose (17 keypoints), deteccion de cajas orientadas (15 clases DOTA) y clasificacion de imagen (1000 clases ImageNet). Cada modelo se distribuye en dos builds: `.rknn`, generado con rknn-toolkit2 2.3.2 para el runtime oficial librknnrt, y `.rnpu`, generado con el compilador propio de RCDL para su runtime alternativo, que solo requiere el driver del kernel rknpu.

Su relevancia practica esta en el rendimiento medido sobre RK3588S: el detector `yolov8n` infiere en 12,47 ms con el runtime propio de RCDL (15,1 ms de tarea completa), frente a 18,4 ms de inferencia y 33,3 ms de tarea completa con librknnrt. El paquete ocupa 0,1 GB y esta pensado para equipos embebidos con NPU de 6 TOPS.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN tipo YOLO (Ultralytics YOLOv8n, YOLO11n, YOLO26n), version nano |
| Parametros totales | no disponible (variantes nano; los ficheros compilados pesan entre 2,6 y 5,0 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de 640x640, 224x224 en clasificacion) |
| Tipos de cuantizacion | int8 (cuantizacion completa de los pesos y activaciones) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.rknn` (runtime librknnrt) y `.rnpu` (runtime propio de RCDL) |

## Arquitectura y entrenamiento

Los modelos base son las variantes nano de la familia YOLO de Ultralytics. YOLOv8n y YOLO11n emplean cabezas de deteccion clasicas con distribucion focal loss (DFL) en la regresion de cajas; YOLO26n introduce una cabeza NMS-free, sin DFL, lo que traslada parte del coste al CPU en lugar de a la NPU. Las tareas de segmentacion, pose y cajas orientadas anaden cabezas especificas sobre el mismo backbone, y la de clasificacion usa una cabeza de 1000 clases.

Los datos de entrenamiento son los estandar de Ultralytics por tarea: COCO para deteccion, segmentacion y pose; DOTA v1 para cajas orientadas; e ImageNet para clasificacion. No se detalla en la informacion disponible el numero de tokens ni si hubo etapas de ajuste adicionales. La innovacion tecnica del paquete no esta en el entrenamiento sino en la compilacion: ambos formatos son builds int8 calibrados, y el `.rnpu` prescinde de librknnrt y usa unicamente el driver rknpu del kernel de la placa. El pipeline de RCDL realiza el letterboxing en el RGA y remapea las cajas a pixeles de origen, de modo que la entrada al modelo es uint8 RGB con la division por 255 integrada.

## Capacidades

- Deteccion de objetos en 80 clases COCO con las tres familias (YOLOv8n, YOLO11n, YOLO26n).
- Segmentacion de instancias (YOLOv8n-seg y YOLO26n-seg).
- Estimacion de pose de personas con 17 keypoints (YOLOv8n-pose y YOLO26n-pose).
- Deteccion de cajas orientadas en 15 clases DOTA para imagenes aereas (YOLOv8n-obb y YOLO26n-obb).
- Clasificacion de imagen en 1000 clases ImageNet (YOLO26n-cls).
- Ejecucion en NPU de Rockchip RK3588 y RK3588S con cuantizacion int8.
- Dos runtimes intercambiables: librknnrt (`.rknn`) y el runtime propio de RCDL (`.rnpu`), conmutable mediante la variable de entorno `RCDL_OPEN_NPU=1`.
- API de tareas en Python (`rcdl.Engine(...).detector(...)`) y en C++17.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues por ser un modelo de vision.

## Casos de uso

- Vigilancia y analitica de video en placa: el detector `yolov8n` procesa un fotograma en 15,1 ms de tarea completa sobre RK3588S con el runtime de RCDL, lo que permite analizar flujos de video en tiempo real sin GPU ni servidor.
- Conteo de personas y control de aforo: `yolov8n-pose` detecta personas y 44 articulaciones por encima de 0,5 en la imagen de prueba en 16,4 ms, suficiente para estimar ocupacion y posturas en camaras fijas.
- Inspeccion aerea con cajas orientadas: `yolov8n-obb` detecta 30 cajas rotadas en 15,8 ms sobre 15 clases DOTA, adecuado para drones con RK3588 que localizan vehiculos, barcos o aviones en imagenes cenitales.
- Segmentacion de instancias para robotica de bajo coste: `yolov8n-seg` genera 5 instancias en 38,8 ms de tarea completa, util para separar objetos en escenas de manipulacion o navegacion.
- Clasificacion rapida en el borde: `yolo26n-cls` clasifica en 1,6 ms de tarea completa (clase 812, space shuttle, con 0,988 de confianza en la prueba), apto para filtrado previo de imagenes antes de un modelo mayor.
- Pipelines de camara con copia cero: al integrar NPU, RGA y VPU en RCDL, el letterboxing y el remapeo de cajas ocurren en hardware, lo que reduce el consumo de CPU en dispositivos alimentados por bateria.
- Prototipado y evaluacion de modelos YOLO en embebido: los builds `.rknn` y `.rnpu` permiten comparar ambos runtimes sin cambiar el codigo, cambiando solo `RCDL_OPEN_NPU=1`.

## Benchmarks y rendimiento

Resultados medidos en RK3588S con los builds `.rknn` (librknnrt 2.3.2, driver NPU 0.9.8, un nucleo NPU, mediana de cinco ejecuciones tras calentamiento):

| Modelo | NPU (ms) | Tarea completa (ms) | Resultado en imagen de prueba |
|---|---|---|---|
| `yolov8n` | 18,4 | 33,3 | 1 autobus, 4 personas |
| `yolo11n` | 27,7 | 67,9 | 1 autobus, 4 personas |
| `yolo26n` | 36,9 | 70,5 | 1 autobus, 4 personas |
| `yolov8n-seg` | 31,3 | 122,1 | 5 instancias |
| `yolov8n-pose` | 35,2 | 79,7 | 4 personas |
| `yolov8n-obb` | 21,7 | 70,0 | 33 cajas rotadas |
| `yolo26n-cls` | 2,9 | 3,8 | space shuttle, 0,931 |

Resultados con los builds `.rnpu` (runtime propio de RCDL):

| Modelo | Inferencia RK3588S (ms) | Tarea completa RK3588S (ms) | Inferencia RK3588 (ms) | Tarea completa RK3588 (ms) | Resultado en imagen de prueba |
|---|---|---|---|---|---|
| `yolov8n` | 12,47 | 15,1 | 12,47 | 15,9 | 1 autobus, 4 personas |
| `yolo11n` | 15,15 | 17,8 | 15,14 | 17,8 | 1 autobus, 4 personas |
| `yolo26n` | 16,05 | 18,7 | 16,00 | 18,6 | 1 autobus, 4 personas |
| `yolov8n-seg` | 16,73 | 38,8 | 20,34 | 45,2 | 5 instancias |
| `yolov8n-pose` | 13,59 | 16,4 | 13,51 | 16,6 | 4 personas, 44 articulaciones sobre 0,5 |
| `yolov8n-obb` | 11,56 | 15,8 | 11,29 | 15,3 | 30 cajas rotadas |
| `yolo26n-cls` | 1,35 | 1,6 | 1,33 | 1,6 | clase 812 (space shuttle), 0,988 |

La model card senala que YOLO11n y YOLO26n infieren mas lento que YOLOv8n en esta NPU y detectan los mismos cinco objetos; la ventaja de YOLO26 esta en el CPU, porque su cabeza no tiene DFL que reducir. No se han publicado resultados de benchmarks estandar (COCO mAP, etc.) en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: SoC Rockchip RK3588 o RK3588S con NPU (6 TOPS, hasta tres nucleos; las mediciones usan un nucleo).
- VRAM: no aplica; los modelos residen en memoria del sistema y en la NPU. El repositorio completo ocupa 0,1 GB y cada fichero compilado entre 2,6 y 5,0 MB.
- No cabe ni esta pensado para GPU de consumo (RTX 4090, etc.); es un despliegue exclusivamente sobre NPU Rockchip.
- Runtime `.rknn`: requiere librknnrt 2.3.2 (y driver NPU 0.9.8 en las mediciones).
- Runtime `.rnpu`: requiere RCDL 0.3.0 o superior y unicamente el driver rknpu del kernel de la imagen de placa; no necesita librknnrt.
- Despliegue: biblioteca RCDL (C++17/Python) con API `rcdl.Engine`; no se mencionan vLLM, llama.cpp, Ollama ni TGI porque no son aplicables a este tipo de modelo.
- Latencia y throughput: inferencia de 11,3 a 20,3 ms segun modelo y tarea en RK3588/RK3588S con `.rnpu`; tarea completa de 1,6 a 45,2 ms. El repositorio incluye `benchmarks/bench.py --runtime rknn` para reproducir las mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento en RK3588S | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ruisv/rcdl-yolo` (YOLOv8n/11n/26n) | variantes nano (no detallado) | 640x640 (224x224 clasificador) | 12,47 ms inferencia (yolov8n, `.rnpu`) | AGPL-3.0 | Hugging Face, builds `.rknn` y `.rnpu` |
| Ultralytics YOLOv8n / YOLO11n / YOLO26n (originales) | variantes nano | 640x640 | no disponible en NPU sin compilacion | AGPL-3.0 / Enterprise | GitHub Ultralytics, pesos PyTorch |
| YOLOv8n exportado a RKNN por el usuario | variantes nano | 640x640 | no disponible (depende de la calibracion) | AGPL-3.0 | Requiere rknn-toolkit2 y calibracion propia |

La diferencia principal frente a los modelos originales de Ultralytics es que aqui los pesos ya estan compilados y calibrados en int8 para la NPU de Rockchip, con dos runtimes disponibles, mientras que el flujo habitual exige exportar a ONNX, calibrar y convertir con rknn-toolkit2.

## Limitaciones y advertencias

- Licencia AGPL-3.0: al ser modelos de Ultralytics, el software que los distribuya o los sirva por red queda sujeto a AGPL-3.0. Un producto cerrado o comercial necesita una licencia Enterprise de Ultralytics.
- Solo funcionan en NPU Rockchip RK3588/RK3588S; no son ejecutables en GPU ni en CPU de proposito general sin el flujo de conversion correspondiente.
- La cuantizacion int8 puede degradar la precision frente a los pesos originales en float; no se publican metricas de mAP para cuantificar la perdida.
- Los modelos mas nuevos no son mas rapidos en esta NPU: YOLO11n y YOLO26n infieren mas lento que YOLOv8n y detectan los mismos objetos en la imagen de prueba.
- Las mediciones se hicieron con un solo nucleo NPU; el rendimiento con varios nucleos no esta documentado.
- No hay datos de sesgos, alucinacion ni cobertura multilingue porque no es un modelo de lenguaje.
- El modelo `.rnpu` depende de RCDL 0.3.0 o superior y del driver rknpu del kernel; versiones anteriores de RCDL no lo cargaran.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruisv/rcdl-yolo
- Repositorio RCDL: https://github.com/ruisv/rcdl
- Documentacion del runtime NPU propio: https://github.com/ruisv/rcdl/blob/main/docs/OPEN_NPU.md
- Tabla de resultados de benchmarks: https://github.com/ruisv/rcdl/blob/main/benchmarks/RESULTS.md
- Ultralytics (modelos base): https://github.com/ultralytics/ultralytics
- Licencia Enterprise de Ultralytics: https://www.ultralytics.com/license
