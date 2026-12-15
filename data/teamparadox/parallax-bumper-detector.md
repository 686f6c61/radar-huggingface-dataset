# TeamParadox/parallax-bumper-detector

## Resumen

Parallax bumper detector es un conjunto de dos modelos de deteccion de objetos basados en YOLOv8m, desarrollados por TeamParadox (FRC Team 2102, Team Paradox) para su sistema de vision Parallax. El modelo detecta los parachoques (bumpers) de robots de la competicion FIRST Robotics Competition (FRC) y clasifica cada uno segun el color de alianza: `blue_bumper` (clase 0) y `red_bumper` (clase 1). Se entrenan a partir de un dataset base de 382 imagenes de Roboflow Universe y se refinan de forma iterativa anadiendo negativos duros extraidos de retransmisiones de la temporada 2026.

El modelo resuelve un subproblema concreto del pipeline de scouting de Parallax: localizar los parachoques para alimentar un lector de numeros de equipo y, en su caso, actuar como respaldo en una arquitectura de dos modelos cuando falta el detector unificado. Con entrada de 640 pixeles, los dos checkpoints publicados alcanzan un mAP50 de 0,975 y 0,967 respectivamente en sus respectivos conjuntos de validacion (no directamente comparables entre si). Su relevancia radica en que demuestra un flujo de trabajo de vision aplicada a robotica competitiva, con pesos abiertos bajo AGPL-3.0 y un dataset derivado publicado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8m (Ultralytics), deteccion de objetos |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision, entrada de imagen de 640 px) |
| Tipos de cuantizacion | no disponible (pesos PyTorch `.pt`; compatibles con exportacion de Ultralytics a otros formatos, no documentada en la model card) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (`.pt`), cargados via `ultralytics.YOLO` |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLOv8m de Ultralytics, un detector de una sola etapa con backbone CSP y cabeza de deteccion anclada libre, configurado para una resolucion de entrada de 640 pixeles y dos clases (`blue_bumper`, `red_bumper`). El repositorio contiene dos checkpoints: `frc_bumpers_2026cur_v3.pt`, orientado a localizar parachoques para el lector de numeros de equipo, y `frc_bumpers_equipment_hardneg.pt`, usado como mitad "bumper" del respaldo de dos modelos de Parallax.

El entrenamiento es incremental: parte del dataset `frc-bumpers` de Benjamin en Roboflow Universe (CC BY 4.0, 382 imagenes de entrenamiento); despues anade negativos duros de video de retransmision de 2026 (`frc_bumpers_hardneg`); a continuacion incorpora equipamiento de campo que se confundia con parachoques (`frc_bumpers_equipment_hardneg`); y finalmente suma negativos duros de la division Curie de 2026 (`frc_bumpers_2026cur_v3`). El script de entrenamiento es `scripts/train_bumper_model.py` y el dataset resultante se publica en `datasets/TeamParadox/parallax-bumper-detector`. No se documentan detalles de hiperparametros, aumentos de datos ni numero total de imagenes por etapa.

## Capacidades

- Deteccion de parachoques de robots FRC en imagenes y fotogramas de video.
- Clasificacion del color de alianza de cada parche detectado: `blue_bumper` (0) y `red_bumper` (1).
- Inferencia a 640 px de entrada, compatible con el pipeline de Ultralytics (`model(frame, conf=0.25)`).
- Integracion con el lector de numeros de equipo de Parallax para identificar robots por su numero.
- Funcion de respaldo en una arquitectura de dos modelos cuando el detector unificado no esta disponible.
- No dispone de tool calling, razonamiento multi-paso ni capacidades multilingues: es un detector de vision puro.

## Casos de uso

- Scouting automatizado de partidos FRC: el modelo localiza los parachoques en cada fotograma de la retransmision y entrega las cajas al lector de numeros de equipo, permitiendo atribuir cada robot a un numero y a una alianza sin anotacion manual.
- Respaldo en pipelines de vision con detector unificado ausente: como mitad "bumper" del sistema de dos modelos de Parallax, mantiene la localizacion de parachoques cuando el modelo unificado falla o no esta desplegado.
- Analisis post-partido de retransmisiones: procesar video archivado para reconstruir trayectorias y posiciones de robots por alianza a partir de las detecciones de parachoques.
- Control de calidad de anotaciones: usar las detecciones con umbral de confianza alto como preetiquetado para revisar o ampliar el dataset de parachoques.
- Deteccion de color de alianza en tiempo real sobre hardware de borde: al ser un YOLOv8m de 640 px, puede ejecutarse en GPU de consumo o en dispositivos con aceleracion, suficiente para el ritmo de fotogramas de una retransmision.
- Entrenamiento de modelos derivados: reutilizar los pesos como punto de partida para detectar otros elementos de campo (equipamiento, robots completos) aplicando el mismo esquema de negativos duros.
- Investigacion en vision para robotica competitiva: referencia reproducible de un flujo de refinamiento iterativo con negativos duros sobre un dataset pequeno (382 imagenes base).

## Benchmarks y rendimiento

| Checkpoint | Uso previsto | Val mAP50 | Val mAP50-95 |
|---|---|---|---|
| `frc_bumpers_2026cur_v3.pt` | Localizacion de parachoques para el lector de numeros de equipo | 0,975 | 0,763 |
| `frc_bumpers_equipment_hardneg.pt` | Mitad "bumper" del respaldo de dos modelos | 0,967 | 0,733 |

Los dos checkpoints se validaron en splits distintos, por lo que sus metricas no son directamente comparables segun la propia model card. No se han publicado resultados de benchmarks adicionales (por ejemplo, latencia o throughput) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB, lo que sugiere que los pesos caben holgadamente en GPU de consumo.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano de YOLOv8m y entrada de 640 px, es razonable esperar ejecucion en GPU de consumo (gama RTX) y en aceleradores de borde, aunque el autor no lo documenta.
- Cabe en GPU de consumo: si, por el tamano del checkpoint (0,1 GB en total para el repositorio), aunque no se especifica el modelo concreto.
- Opciones de despliegue: libreria `ultralytics` (carga directa con `YOLO(...)` y `hf_hub_download`); exportacion a otros formatos soportados por Ultralytics no documentada en la model card.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Parallax bumper detector (`frc_bumpers_2026cur_v3.pt`) | YOLOv8m | no disponible | Imagen 640 px | mAP50 0,975 / mAP50-95 0,763 | AGPL-3.0 | Hugging Face (TeamParadox) |
| Parallax bumper detector (`frc_bumpers_equipment_hardneg.pt`) | YOLOv8m | no disponible | Imagen 640 px | mAP50 0,967 / mAP50-95 0,733 | AGPL-3.0 | Hugging Face (TeamParadox) |
| YOLOv8m generico (Ultralytics, COCO) | YOLOv8m | no disponible | Imagen 640 px | no disponible en esta ficha | AGPL-3.0 | Ultralytics |
| Lector de numeros de equipo de Parallax (`TeamParadox/parallax-team-number-reader`) | no disponible | no disponible | no disponible | no disponible | no disponible | Hugging Face (TeamParadox) |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada; la comparativa se limita a categoria, licencia y disponibilidad.

## Limitaciones y advertencias

- Los parachoques fuera de paleta (verde azulado, azul marino muy oscuro) suelen no detectarse o recibir el color equivocado; Parallax anade una comprobacion de color en espacio HSV como mitigacion.
- Entrenado con angulos de retransmision de 2026; el rendimiento puede degradarse con otras perspectivas de camara, iluminacion o condiciones de campo.
- Las metricas de los dos checkpoints provienen de splits distintos y no son directamente comparables.
- Riesgo de falsos positivos con equipamiento de campo, mitigado parcialmente mediante negativos duros en las etapas de entrenamiento, pero no eliminado.
- Licencia AGPL-3.0 (heredada de Ultralytics): impone obligaciones de copyleft para uso en red y distribucion; revisar compatibilidad antes de integrarlo en productos propietarios. El dataset base es CC BY 4.0 y requiere atribucion a Benjamin (Roboflow Universe).
- No se documentan sesgos demograficos ni linguisticos por tratarse de un modelo de vision especifico de dominio; el riesgo principal es de dominio (condiciones de captura no vistas).
- No se publican datos de latencia, throughput ni requisitos de hardware verificados, por lo que la planificacion de produccion debe medirse en el entorno objetivo.

## Enlaces

- Hugging Face (modelo): https://huggingface.co/TeamParadox/parallax-bumper-detector
- Hugging Face (dataset): https://huggingface.co/datasets/TeamParadox/parallax-bumper-detector
- Lector de numeros de equipo de Parallax: https://huggingface.co/TeamParadox/parallax-team-number-reader
- Repositorio Parallax (GitHub): https://github.com/Paradox2102/frc-vision-scorer
- Dataset base en Roboflow Universe: https://universe.roboflow.com/benjamins-workspace-h5vao/frc-bumpers-h0p1g
