# TeamParadox/parallax-det-v5

## Resumen

Parallax det_v5 es un conjunto de dos detectores de objetos entrenados por TeamParadox (FRC Team 2102, Team Paradox) para el sistema de scouting por vision Parallax, orientado al juego de la competicion FIRST Robotics Competition (FRC) de 2026, denominado REBUILT. El modelo resuelve la deteccion de robots, balones de combustible, aperturas de hub y bumpers (azul y rojo) directamente sobre el video de retransmision del evento, con un detector especifico por tipo de camara. Se distribuye bajo licencia AGPL-3.0 y la libreria Ultralytics.

El repositorio contiene dos pesos: `det_v5_main_yolo26l.pt`, un YOLO26l entrenado a 1280 px y usado a 960 px para la camara principal (wide), y `det_v5_corner_rtdetrl.pt`, un RT-DETR-L a 1024 px para las camaras de esquina. La version v5 se construyo especificamente para los casos que rompian el tracking de det_v4: robots rapidos con desenfoque de movimiento, robots parcialmente ocultos por la barandilla o la trinchera, y robots muy cercanos a las camaras de esquina.

Es relevante ahora porque mejora de forma clara en los casos dificiles (deteccion de robots en fotogramas con desenfoque y confianza media sobre esos fotogramas) aunque no gana en el split de validacion compartido, lo que ilustra un compromiso tipico en vision aplicada: rendimiento medio estable frente a robustez en escenarios limite. El tamano del repositorio es de aproximadamente 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos detectores: YOLO26l (camara principal) y RT-DETR-L (camaras de esquina) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de deteccion de objetos) |
| Licencia | AGPL-3.0 |
| Formato de pesos | `.pt` (PyTorch, libreria Ultralytics) |

Otros parametros operativos: tamano de inferencia de 960 px para el modelo principal y 1024 px para el de esquinas; cinco clases (`fuel_ball`, `robot`, `hub_opening`, `blue_bumper`, `red_bumper`).

## Arquitectura y entrenamiento

El sistema combina dos familias de detectores. El modelo principal es un YOLO26l, un detector de una etapa de la familia YOLO (Ultralytics), entrenado a resolucion 1280 y ejecutado a 960. El modelo de esquinas es un RT-DETR-L, un detector transformer end-to-end basado en DETR con decodificador eficiente, ejecutado a 1024. La eleccion de arquitecturas distintas por vista responde a las caracteristicas de cada camara: la principal prioriza velocidad y cobertura amplia, mientras que las de esquina se benefician del modelado global de RT-DETR para objetos cercanos y parcialmente ocluidos.

El entrenamiento uso aproximadamente 12.000 fotogramas: el dataset publicado `TeamParadox/parallax-det-v5` mas fotogramas de un partido simulado cedido por el equipo FRC 3128 (2.500 renders de Blender y 18 fotogramas de su video de retransmision simulado con 10 copias aumentadas). Los fotogramas del equipo 3128 no estan incluidos en el dataset publicado. Los scripts de construccion y entrenamiento son `scripts/det_v5/build_det_v5.py` y `scripts/det_v5/train_det_v5.py`. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa, algo por otra parte ajeno a un detector de objetos.

## Capacidades

- Deteccion de objetos en video de retransmision con cinco clases: `fuel_ball`, `robot`, `hub_opening`, `blue_bumper` y `red_bumper`.
- Deteccion especifica por vista: modelo principal para camara wide y modelo RT-DETR para camaras de esquina.
- Robustez frente a desenfoque de movimiento en robots rapidos (mejora de confianza de 0,17 a 0,77 en el caso de sprint desenfocado en camara de esquina).
- Deteccion de robots parcialmente ocluidos por barandilla o trinchera.
- Deteccion de robots cercanos a camaras de esquina.
- Lectura de bumpers para identificar el color de alianza (azul o rojo), base del sistema de nombrado de robots de Parallax.
- Integracion con el ecosistema Ultralytics (`YOLO`, `RTDETR`) y descarga via `huggingface_hub`.
- No dispone de tool calling, razonamiento multi-paso, capacidades multilingues ni modos de pensamiento: es un detector puro.

## Casos de uso

- Scouting automatizado en directo: el sistema Parallax usa estos detectores para rastrear cada robot del campo a partir del livestream del evento, alimentando estadisticas de posicion y tiempo de juego sin instrumentacion en el robot.
- Identificacion de alianzas por bumper: la deteccion de `blue_bumper` y `red_bumper` permite asignar cada robot a su alianza y nombrarlo en el seguimiento, util para analisis post-partido.
- Analisis de posesion y trayectorias de balones: la clase `fuel_ball` permite contar y seguir balones de combustible para evaluar estrategias de recogida y lanzamiento.
- Deteccion de oportunidades de anotacion: la clase `hub_opening` localiza las aperturas de hub, lo que permite estimar alineaciones y momentos de tiro.
- Revision de partidos con casos dificiles: los pesos v5 estan pensados para partidos con robots rapidos y oclusiones, de modo que el tracking no se rompa en retransmisiones reales con desenfoque.
- Despliegue en pipelines de vision en tiempo real: al ser pesos Ultralytics `.pt`, se integran en scripts Python con inferencia por fotograma y umbral de confianza configurable (por ejemplo, `conf=0.25`).
- Reentrenamiento y adaptacion a otras temporadas: los scripts de construccion y entrenamiento permiten reconstruir el dataset y afinar los detectores para nuevos juegos FRC.

## Benchmarks y rendimiento

Datos publicados en la model card. Split de validacion compartido de 1.065 imagenes (el mismo que det_v4):

| Metrica | det_v4 | det_v5 |
|---|---|---|
| mAP50-95 camara principal | 0,729 | 0,691 |
| mAP50-95 camaras de esquina | 0,693 | 0,688 |

Casos dificiles reservados (cuatro partidos de 2026 Curie con el equipo 254, nunca usados en entrenamiento):

| Prueba | det_v4 | det_v5 |
|---|---|---|
| 8 fotogramas dificiles de camara principal con robot encontrado a conf >= 0,35 | 4/8 | 7/8 |
| Confianza media en esos fotogramas | 0,34 | 0,61 |
| Robots por fotograma de camara principal (60 fotogramas por partido) | 4,16 | 4,44 |
| Sprint desenfocado en camara de esquina, mejor confianza de robot | 0,17 | 0,77 |

Los desgloses por clase estan en los ficheros `*_summary.json` del repositorio.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repositorio (0,1 GB) y las arquitecturas (YOLO26l y RT-DETR-L), la inferencia en FP32 cabe holgadamente en GPUs consumer de 8 GB o mas, aunque la cifra exacta no se documenta.
- GPU recomendadas: no disponible en la informacion proporcionada. Por las resoluciones de inferencia (960 y 1024 px) y el caracter de tiempo real del caso de uso, se espera que una GPU consumer moderna sea suficiente, pero no hay datos publicados de latencia ni throughput.
- Cabe en GPU consumer: si, segun el tamano de los pesos, aunque no se especifica el modelo concreto.
- Opciones de despliegue: libreria Ultralytics (`YOLO` y `RTDETR`) en Python; exportacion a otros formatos (ONNX, TensorRT, etc.) no documentada en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Parallax det_v5 | YOLO26l + RT-DETR-L | 960 / 1024 px | mAP50-95 0,691 (main), 0,688 (corner) | AGPL-3.0 | Hugging Face y repo Parallax |
| Parallax det_v4 | no disponible | no disponible | mAP50-95 0,729 (main), 0,693 (corner) | AGPL-3.0 | Repo Parallax |
| YOLO26l generico (Ultralytics) | YOLO26l | configurable | no disponible para este dominio | AGPL-3.0 | Ultralytics |
| RT-DETR-L generico | RT-DETR-L | configurable | no disponible para este dominio | AGPL-3.0 | Ultralytics |

La comparativa con detectores genericos no es directa porque det_v5 esta afinado para el dominio FRC 2026 (cinco clases especificas y vistas de retransmision). No se dispone de resultados de benchmarks de los modelos genericos sobre este dataset.

## Limitaciones y advertencias

- En el split de validacion compartido, det_v5 no mejora a det_v4 e incluso empeora en mAP50-95 de la camara principal (0,691 frente a 0,729); la mejora se concentra en los casos dificiles.
- El modelo esta especializado en el juego FRC 2026 (REBUILT) y sus cinco clases; no es un detector de proposito general y su rendimiento fuera de ese dominio no esta documentado.
- Depende de las condiciones de las retransmisiones (angulos de camara, iluminacion, desenfoque); no se documentan evaluaciones en otros eventos o condiciones de grabacion.
- Riesgo de falsos positivos y negativos en oclusiones severas y objetos muy cercanos; los propios datos de casos dificiles muestran que no se detectan todos los robots (7/8 en el conjunto de prueba).
- Licencia AGPL-3.0 (Ultralytics): el uso comercial o la distribucion como servicio puede requerir cumplir obligaciones de copyleft o adquirir una licencia comercial de Ultralytics; conviene revisarlo antes de produccion.
- No se documentan sesgos demograficos ni de otro tipo, pero al ser un detector de objetos no aplican las consideraciones habituales de modelos de lenguaje; si aplica el sesgo de dominio hacia el juego y los equipos concretos del dataset.
- No se especifican requisitos de hardware, latencia ni cuantizaciones soportadas, lo que dificulta planificar un despliegue en produccion sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TeamParadox/parallax-det-v5
- Dataset: https://huggingface.co/datasets/TeamParadox/parallax-det-v5
- Repositorio Parallax (FRC Team 2102): https://github.com/Paradox2102/frc-vision-scorer
- Ultralytics (libreria y modelos YOLO/RT-DETR): https://github.com/ultralytics/ultralytics
