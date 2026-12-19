# qualcomm/MediaPipe-Pose-Estimation

## Resumen

MediaPipe-Pose-Estimation (optimizado para dispositivos Qualcomm) es una pipeline de estimacion de pose humana y de puntos clave faciales y de manos, empaquetada por Qualcomm a partir de la implementacion en PyTorch de MediaPipe Pose. No es un modelo generativo ni un LLM: es un detector de keypoints en tiempo real que predice cajas delimitadoras y esqueletos de cara, manos y torso sobre una imagen de entrada de 256x256 pixeles.

La pipeline se compone de dos submodelos: un `pose_detector` de 815K parametros (3,14 MB en float) y un `pose_landmark_detector` de 3,36M parametros (12,9 MB en float). Qualcomm distribuye los pesos ya compilados y optimizados para sus NPU (Hexagon) en formatos ONNX, QNN_DLC y TFLITE, tanto en precision float como cuantizados w8a8, con tiempos de inferencia inferiores al milisegundo en chipsets Snapdragon de gama alta.

Su relevancia actual radica en que permite desplegar estimacion de pose en movil, AR/VR, wearables y dispositivos IoT con aceleracion NPU, sin necesidad de reentrenar ni reexportar el modelo. La licencia Apache 2.0 facilita su integracion comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN de deteccion de keypoints (pipeline de dos etapas: detector + landmark detector) |
| Parametros totales | 4,175M (815K pose_detector + 3,36M pose_landmark_detector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 256x256) |
| Tipos de cuantizacion | float y w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (modelo de vision, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLITE; repo en PyTorch (1,6 GB) |

## Arquitectura y entrenamiento

La pipeline sigue el esquema clasico de MediaPipe Pose en dos etapas. Primero, el `pose_detector` localiza la region de interes (ROI) de la persona en la imagen de 256x256 y predice una caja delimitadora. Despues, el `pose_landmark_detector` opera sobre el recorte y estima los puntos clave del esqueleto (cara, manos y torso). Ambos son redes convolucionales ligeras, disenadas para baja latencia en hardware movil.

Qualcomm no entrena el modelo desde cero: toma la implementacion de referencia de MediaPipePyTorch (zmurez) y la compila, perfil y evalua con Qualcomm AI Hub Workbench para generar artefactos optimizados para sus NPU. No se dispone de informacion sobre el dataset de entrenamiento original, numero de tokens (no aplica) ni tecnicas de alineacion como RLHF/DPO, al tratarse de un modelo discriminativo de vision. La innovacion destacable es la exportacion multi-runtime (ONNX Runtime, QNN, TFLite) con cuantizacion w8a8 que reduce la latencia entre 2x y 4x respecto a float en NPU.

## Capacidades

- Deteccion de pose humana en tiempo real: prediccion de cajas delimitadoras y esqueletos de cara, manos y torso.
- Estimacion de keypoints faciales, de manos y corporales sobre imagenes de 256x256.
- Inferencia acelerada en NPU de chipsets Qualcomm (Snapdragon, Dragonwing, QCS).
- Ejecucion en movil, Android, wearables y dispositivos edge.
- Soporte de cuantizacion w8a8 para reducir memoria y latencia.
- Exportacion configurable con pesos personalizados y formas de entrada propias mediante la libreria Qualcomm AI Hub Models.
- No soporta generacion de texto, tool calling, agentes ni capacidades multilingues (no es un modelo de lenguaje).

## Casos de uso

- Monitorizacion de ejercicio en movil: el modelo estima keypoints corporales en cada frame y permite contar repeticiones y corregir postura en apps de fitness, con latencia sub-milisegundo en NPU de gama alta.
- Realidad aumentada y filtros: el `pose_landmark_detector` proporciona puntos de cara y manos para anclar overlays en apps de AR, aprovechando la precision w8a8 y el bajo consumo.
- Control gestual en wearables y IoT: la deteccion de keypoints de manos permite interfaces sin contacto en dispositivos Dragonwing o QCS con NPU integrada.
- Analisis de ergonomia en entornos industriales: camaras edge con Snapdragon X Elite o IQ-9075 ejecutan la pipeline para detectar posturas de riesgo en tiempo real.
- Rehabilitacion y telemedicina: seguimiento de rangos de movimiento articulares con inferencia local, evitando enviar video a la nube.
- Animacion y captura de movimiento: extraccion de esqueletos para avatares o personajes en pipelines de produccion creativa.
- Robotica y drones: estimacion de pose de operarios o personas para navegacion segura en plataformas con Qualcomm Robotics RB.

## Benchmarks y rendimiento

Los datos publicados corresponden a latencia de inferencia del `pose_detector` por chipset y runtime (no hay benchmarks de precision como MMLU o HumanEval, al no ser un modelo de lenguaje).

| Chipset | Runtime | Precision | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 0,441 | 0-39 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | float | 0,533 | 0-37 | NPU |
| Snapdragon X2 Elite | ONNX | float | 0,511 | 1-1 | NPU |
| Snapdragon X Elite | ONNX | float | 0,922 | 0-0 | NPU |
| Snapdragon 8 Gen 1 | ONNX | float | 2,215 | 0-55 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 1,637 | 0-4 | NPU |
| QCS8550 (Proxy) | ONNX | float | 0,892 | 0-4 | NPU |
| QCS8450 | ONNX | float | 2,215 | 0-55 | NPU |
| Dragonwing IQ-9075 | ONNX | float | 1,428 | 0-4 | NPU |
| Dragonwing Q-8750 | ONNX | float | 0,533 | 0-37 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a8 | 0,177 | 0-39 | NPU |
| Snapdragon 8 Elite For Galaxy | ONNX | w8a8 | 0,206 | 0-38 | NPU |
| Snapdragon X2 Elite | ONNX | w8a8 | 0,192 | 1-1 | NPU |
| Snapdragon X Elite | ONNX | w8a8 | 0,327 | 0-0 | NPU |
| Snapdragon 8 Gen 1 | ONNX | w8a8 | 0,542 | 0-60 | NPU |
| Dragonwing QCS6490 | ONNX | w8a8 | 1,589 | 0-3 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a8 | 0,519 | 0-4 | NPU |
| QCS8550 (Proxy) | ONNX | w8a8 | 0,331 | 0-3 | NPU |

La cuantizacion w8a8 reduce la latencia del `pose_detector` entre 2x y 4x respecto a float en los chipsets medidos. No se han publicado resultados de benchmarks de precision (mAP, PCK) en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM: el modelo es muy ligero; el `pose_detector` ocupa 3,14 MB y el `pose_landmark_detector` 12,9 MB en float, con memoria pico medida entre 0 y 60 MB segun chipset.
- GPU/NPU recomendadas: NPU Hexagon de Snapdragon 8 Elite, Snapdragon X Elite/X2 Elite, Dragonwing IQ-8275, IQ-9075, QCS8550, QCS8450 y QCS6490.
- Cabe en cualquier dispositivo edge con NPU Qualcomm; en consumer GPU tambien puede ejecutarse via ONNX Runtime en CPU/GPU, aunque no es el objetivo.
- Opciones de despliegue: ONNX Runtime 1.30.0, Qualcomm AI Engine Direct (QAIRT 2.51), TFLite, QNN_DLC; exportacion personalizada con la libreria `qai-hub-models` v0.70.0.
- Latencia: 0,177-2,215 ms para el `pose_detector` segun chipset y precision; throughput estimado superior a 450 FPS en NPU de gama alta (w8a8), sin dato oficial de throughput del landmark detector.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MediaPipe-Pose-Estimation (Qualcomm) | 4,175M | 256x256 | no aplica | Apache 2.0 | ONNX, QNN, TFLite |
| MediaPipe Pose (Google, referencia) | no disponible | 256x256 | no aplica | Apache 2.0 | TFLite, PyTorch |
| MediaPipePyTorch (zmurez) | no disponible | 256x256 | no aplica | no disponible | PyTorch |
| YOLOv8-pose | no disponible | configurable | no aplica | AGPL-3.0 | ONNX, PyTorch |

La version de Qualcomm se diferencia de la referencia de Google por la optimizacion especifica para NPU Hexagon y la disponibilidad de artefactos QNN_DLC y w8a8 con metricas de latencia por chipset.

## Limitaciones y advertencias

- Modelo de vision discriminativo: no genera texto ni razona; no debe evaluarse con benchmarks de LLM.
- La precision de keypoints (mAP/PCK) no esta publicada en la informacion disponible; no se puede garantizar exactitud mas alla de la referencia de MediaPipe Pose.
- Rendimiento optimizado para chipsets Qualcomm; en otras plataformas se depende de ONNX Runtime o TFLite sin aceleracion NPU especifica.
- Entrada fija de 256x256: puede perder precision en personas pequenas o muy alejadas de la camara.
- Licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los modelos base de MediaPipe y de los artefactos descargados desde S3 de Qualcomm.
- Requiere QAIRT 2.51 y ONNX Runtime 1.30.0 para los artefactos preexportados; versiones distintas pueden no ser compatibles.
- El repo de 1,6 GB incluye multiples artefactos; el despliegue real solo necesita los archivos del runtime objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MediaPipe-Pose-Estimation
- Qualcomm AI Hub: https://aihub.qualcomm.com/models/mediapipe_pose
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/mediapipe_pose
- Implementacion de referencia MediaPipePyTorch: https://github.com/zmurez/MediaPipePyTorch/
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de referencia (arXiv:2006.10204): https://arxiv.org/abs/2006.10204
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
