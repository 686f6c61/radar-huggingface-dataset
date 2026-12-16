# ThanhNguyenVo/neuropilot-weights

## Resumen

NeuroPilot es un conjunto de checkpoints preentrenados publicados por ThanhNguyenVo para el proyecto [NeuroPilot](https://github.com/vtnguyen04/neuralPilot), una pila de conduccion autonoma orientada a competiciones de coches autonomos (BFMC) e integrable con ecosistemas como openpilot y VisionPilot. El repositorio agrupa 20 checkpoints en formato PyTorch (`.pt`) y ONNX Opset 17 que cubren tareas de planificacion de trayectorias (waypoints), deteccion de objetos, deteccion de carril, profundidad monoculo, segmentacion semantica, monitorizacion de conductor, tokenizacion VQ y un modelo de mundo (LatentDrive V-JEPA).

El modelo principal, `pilot_mhp_v2.pt`, es un planificador multi-tarea de 16,79 M de parametros que predice 33 waypoints y detecciones a partir de un fotograma BGR y un comando de navegacion (FOLLOW_LANE, TURN_LEFT, TURN_RIGHT, STRAIGHT). Se entrena y evalua sobre el dataset BFMC 33-Waypoint (`ThanhNguyenVo/bfmc-33wp`), con 4.295 fotogramas y un split sin fuga temporal ni de video.

Su relevancia radica en que ofrece una pila completa de conduccion autonoma lista para desplegar en hardware embebido: el checkpoint ONNX equivalente alcanza 65 FPS end-to-end en una Jetson Orin Nano con TensorRT en BF16, y todos los pesos se descargan y cachean automaticamente al primer uso desde la libreria `neuro_pilot`. La licencia es Apache-2.0 para los checkpoints propios y MIT para los derivados de openpilot.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal multi-tarea de vision (planificador de waypoints + deteccion); arquitectura interna no detallada en la model card |
| Parametros totales | 16,79 M (checkpoint principal `pilot_mhp_v2.pt`); rango de 3,62 M a 393,67 M segun checkpoint |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision por fotograma, no de texto) |
| Tipos de cuantizacion | FP32 (ONNX); BF16 en TensorRT; FP16 en `seg_l.pt`; otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache-2.0 (checkpoints propios); MIT (checkpoints derivados de openpilot y algunos de VisionPilot) |
| Formato de pesos | PyTorch `.pt` y ONNX Opset 17 |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de los planificadores `pilot_mhp*`; se describe como un "Multi-Task Planner" que recibe un fotograma BGR y un comando discreto de navegacion y devuelve waypoints y detecciones. Los checkpoints derivados de openpilot emplean backbones FastViT-T12 (`pilot_s.pt`, 34,30 M de parametros) y Chestnut Big (`pilot_l.pt`, 381,59 M), mientras que la segmentacion usa DDRNet-23-Slim (5,69 M) y EoMT-Large (319,03 M). El modelo de mundo `jepa.pt` corresponde a LatentDrive V-JEPA (310,02 M) y los tokenizadores `vq_enc.pt`/`vq_dec.pt` a CommaVQ.

El entrenamiento se realiza sobre el dataset BFMC 33-Waypoint (`ThanhNguyenVo/bfmc-33wp`): 4.295 fotogramas, 13 clases de deteccion, 4 comandos de navegacion y un split con cero fuga temporal y de video (dHash >= 7). La model card menciona un fine-tune sobre pista nueva ("BFMC new-track fine-tune") para `pilot_mhp_v2.pt`. No se especifican el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO (no aplica a un modelo de vision).

## Capacidades

- Planificacion de trayectorias: prediccion de 33 waypoints (version v2) o 10 waypoints (version legacy) a partir de un fotograma y un comando de navegacion.
- Deteccion de objetos multi-clase (13 clases en el dataset BFMC) con mAP@50 reportado.
- Deteccion de carril (`lane.pt`) y curvatura de conduccion (`drive.pt`).
- Estimacion de profundidad monoculo (`depth.pt`, VisionPilot Scene3D-Lite).
- Segmentacion semantica de 19 clases (`seg.pt` con DDRNet-23-Slim, `seg_l.pt` con EoMT-Large).
- Monitorizacion de conductor en cabina (`driver.pt`, derivado de openpilot).
- Planificacion con doble camara y navegacion (`pilot_s.pt`, `pilot_l.pt`, `pilot_nav.pt`).
- Modelo de mundo latente (`jepa.pt`, LatentDrive V-JEPA) y tokenizacion VQ (`vq_enc.pt`, `vq_dec.pt`).
- Exportacion a ONNX Opset 17 con paridad numerica respecto a PyTorch (3,58e-7 en waypoints para v2; 1e-6 para legacy).
- Soporte de comandos discretos de navegacion: FOLLOW_LANE, TURN_LEFT, TURN_RIGHT, STRAIGHT.
- No dispone de generacion de texto, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Competicion BFMC de coches autonomos: el planificador `pilot_mhp_v2.pt` predice 33 waypoints a partir de la camara frontal y el comando de navegacion, con un score de test de 81,63 y ADE de 18,4 px, adecuado para circuitos con giros, rectas y cambios de carril.
- Despliegue embebido en Jetson Orin Nano: el checkpoint ONNX `pilot_mhp_v2.onnx` ejecutado con TensorRT en BF16 alcanza 65 FPS end-to-end, suficiente para el bucle de control a 30-60 Hz de un vehiculo a escala.
- Deteccion de obstaculos en pista: `pilot_det.pt` (mAP@50 66,1 %, Car 76,8 %) y `cipo.pt` (VisionPilot AutoSpeed2) permiten identificar vehiculos y senales para modular la velocidad.
- Mantenimiento de carril: `lane.pt` (VisionPilot AutoSteer2) y `drive.pt` (CIPO + curvatura) alimentan el control lateral con la curvatura estimada de la trayectoria.
- Monitorizacion de cabina: `driver.pt` (3,62 M de parametros, derivado de openpilot) detecta distraccion o fatiga del conductor en un vehiculo real con una camara interior.
- Percepcion 3D y segmentacion para planificacion: `depth.pt` y `seg.pt`/`seg_l.pt` proporcionan mapa de profundidad y mascaras de 19 clases que se pueden fusionar con los waypoints para evitar obstaculos.
- Modelado de mundo para simulacion: `jepa.pt` (LatentDrive V-JEPA) y los tokenizadores CommaVQ permiten representar latentes de escenas de conduccion para entrenamiento o evaluacion offline.
- Integracion en openpilot: los checkpoints `pilot_s.pt`, `pilot_l.pt`, `pilot_nav.pt` y `driver.pt` son compatibles con la pila de openpilot y se pueden usar como sustitutos o referencia en pruebas de conduccion asistida.

## Benchmarks y rendimiento

| Checkpoint | Test Score | Test MSE | Test ADE | Test Lat | Test mAP@50 | Val Score | Val mAP@50 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `pilot_mhp_v2.pt` | 81,63 | 0,00079 | 18,4 px | 9,9 px | 87,3 % | 72,68 | 75,9 % |
| `pilot_mhp_v2.pt` (new-track) | 73,85 | no disponible | no disponible | 10,6 px | 74,0 % | no disponible | no disponible |
| `pilot_mhp_v2_traj.pt` | no disponible | 0,00079 | no disponible | no disponible | no disponible | no disponible | no disponible |
| `pilot_mhp.pt` (legacy 10-pt) | 54,46 | 0,00440 | no disponible | 18,5 px | 63,2 % | no disponible | no disponible |
| `pilot_mhp_traj.pt` (legacy) | no disponible | 0,00421 | 40,7 px | 18,3 px | no disponible | no disponible | no disponible |
| `pilot_det.pt` | no disponible | no disponible | no disponible | no disponible | 66,1 % | no disponible | no disponible |

Otros datos reportados: `pilot_mhp_v2_traj.pt` obtiene Val MSE 0,00180 y ADE 23,2 px; `minMSE@5` de 0,00055 en test. El ONNX `pilot_mhp_v2.onnx` mantiene una paridad de 3,58e-7 en waypoints frente a PyTorch. `pilot_mhp.onnx` mantiene 1e-6. En Jetson Orin Nano con TensorRT BF16 se miden 65 FPS end-to-end para `pilot_mhp_v2.onnx`. `pilot_mhp.pt` reporta Kink de 7,8 grados.

## Requisitos de hardware

- VRAM para `pilot_mhp_v2.pt` (16,79 M, 64,24 MB): menos de 1 GB en FP32; cabe holgadamente en cualquier GPU consumer (GTX 1650, RTX 3060, RTX 4090) y en Jetson Orin Nano.
- VRAM para `pilot_l.pt` (381,59 M, 1,46 GB) y `pilot_nav.pt` (393,67 M, 1,50 GB): aproximadamente 2-4 GB en FP32, apto para RTX 3060 12 GB, RTX 4090, A100, H100 y Jetson Orin con suficiente memoria unificada.
- VRAM para `jepa.pt` (310,02 M, 1,18 GB) y `seg_l.pt` (319,03 M, 608,6 MB): 2-4 GB en FP32; `seg_l.pt` se distribuye en FP16.
- Checkpoints pequenos (`driver.pt` 13,9 MB, `seg.pt` 21,7 MB, `depth.pt` 26,7 MB, `lane.pt` 31,4 MB, `cipo.pt` 35,5 MB, `drive.pt` 40,4 MB): caben en CPU o en cualquier GPU integrada.
- Opciones de despliegue: libreria `neuro_pilot` (carga automatica y cacheo), ONNX Runtime, TensorRT (BF16 en Jetson Orin Nano), PyTorch nativo. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a modelos de vision).
- Latencia y throughput: 65 FPS end-to-end en Jetson Orin Nano con TensorRT BF16 para `pilot_mhp_v2.onnx`; no se reportan latencias para el resto de checkpoints.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuroPilot `pilot_mhp_v2.pt` | 16,79 M | Fotograma BGR + comando | Test Score 81,63, mAP@50 87,3 % | Apache-2.0 | Hugging Face (repo `ThanhNguyenVo/neuropilot-weights`) |
| openpilot Small (FastViT-T12) | 34,30 M | Doble camara | No disponible en la model card | MIT | Incluido en este repo (`pilot_s.pt`) |
| openpilot Chestnut Big | 381,59 M | Doble camara | No disponible en la model card | MIT | Incluido en este repo (`pilot_l.pt`) |
| openpilot N16 Nav | 393,67 M | Doble camara + navegacion | No disponible en la model card | MIT | Incluido en este repo (`pilot_nav.pt`) |

La model card no incluye comparativas con modelos externos al repositorio (por ejemplo, planificadores de otras pilas de conduccion autonoma). Los checkpoints de openpilot incluidos en el repo sirven como referencia interna de tamano y licencia.

## Limitaciones y advertencias

- Modelo de vision especifico para conduccion; no procesa texto ni lenguaje natural, por lo que no tiene capacidades de generacion, tool calling ni agentes.
- El dataset de entrenamiento BFMC 33-Waypoint tiene solo 4.295 fotogramas y 13 clases, lo que limita la generalizacion fuera de pistas y condiciones similares a las de entrenamiento.
- El rendimiento cae en pista nueva: el Test Score pasa de 81,63 a 73,85 y el mAP@50 de 87,3 % a 74,0 %, lo que indica sensibilidad al dominio.
- Riesgo de alucinacion en deteccion y waypoints: no se reportan metricas de calibracion ni de falsos positivos/negativos en condiciones adversas (lluvia, baja luz, oclusion).
- Licencias mixtas: los checkpoints propios son Apache-2.0, pero los derivados de openpilot (`pilot_s.pt`, `pilot_l.pt`, `pilot_nav.pt`, `driver.pt`) y algunos de VisionPilot (`seg.pt`, `seg_l.pt`, `vq_enc.pt`, `vq_dec.pt`) son MIT; es necesario revisar `THIRD_PARTY_LICENSES.md` antes de uso comercial.
- No se detalla la arquitectura interna de los planificadores `pilot_mhp*`, lo que dificulta auditar el modelo o reproducir el entrenamiento.
- Uso en vehiculos reales: no se reportan certificaciones de seguridad funcional (ISO 26262 u equivalentes); el repo esta orientado a competicion e investigacion.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion por terceros.
- Los idiomas soportados no estan disponibles porque el modelo no procesa texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThanhNguyenVo/neuropilot-weights
- Dataset BFMC 33-Waypoint: https://huggingface.co/datasets/ThanhNguyenVo/bfmc-33wp
- Repositorio GitHub de NeuroPilot: https://github.com/vtnguyen04/neuralPilot
- Licencias de terceros: `THIRD_PARTY_LICENSES.md` (enlazado desde la model card del repositorio)
