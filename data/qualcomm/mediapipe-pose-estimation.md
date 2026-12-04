# qualcomm/MediaPipe-Pose-Estimation

## Resumen

MediaPipe-Pose-Estimation es un pipeline de estimacion de pose y deteccion de keypoints corporales, faciales y de manos, empaquetado y optimizado por Qualcomm para su despliegue en dispositivos con chipsets Snapdragon y Dragonwing. No es un modelo de lenguaje: es un modelo de vision por computador orientado a la deteccion de puntos clave (keypoint detection), distribuido a traves del repositorio qualcomm/MediaPipe-Pose-Estimation en Hugging Face con 705 descargas y 115 likes en el momento de la consulta.

El modelo se basa en la implementacion original de MediaPipe Pose disponible en el repositorio MediaPipePyTorch de zmurez, y Qualcomm lo redistribuye como artefactos pre-exportados y compilados con su herramienta Qualcomm AI Hub Workbench. El objetivo es ofrecer inferencia en tiempo real sobre hardware movil y de borde con aceleracion NPU (Hexagon), algo relevante para aplicaciones de realidad aumentada, fitness, telemedicina o interaccion gestual.

La relevancia actual radica en que permite desplegar estimacion de pose en el propio dispositivo (on-device) sin depender de la nube, con variantes en precision float y cuantizacion w8a8, y con artefactos precompilados para una lista concreta de SoCs. La licencia es Apache 2.0, lo que facilita su integracion en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de estimacion de pose basado en MediaPipe Pose (redes neuronales convolucionales para deteccion de region y prediccion de keypoints) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | float y w8a8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | no disponible (no aplica, modelo de vision) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (float y w8a8), PRECOMPILED_QNN_ONNX para chipsets Qualcomm |
| Tamano del repo | 1.6 GB |
| Pipeline | keypoint-detection |
| Libreria | pytorch |
| Runtime | ONNX Runtime 1.30.0, QAIRT 2.50 / 2.51 |

## Arquitectura y entrenamiento

La arquitectura corresponde al pipeline clasico de MediaPipe Pose: una primera etapa de deteccion de region de interes (person detector) seguida de un modelo de regresion de keypoints que predice la posicion de articulaciones y puntos faciales y de manos. La implementacion de referencia es la de MediaPipePyTorch, que reproduce en PyTorch el pipeline original de MediaPipe. Qualcomm no aporta detalles propios sobre la composicion del dataset de entrenamiento, el numero de tokens (no aplica) ni sobre si se aplicaron tecnicas de RLHF o DPO (no aplica a vision).

La innovacion principal del artefacto distribuido no esta en el entrenamiento, sino en la optimizacion para hardware: exportacion a ONNX, cuantizacion w8a8 y compilacion previa mediante Qualcomm AI Hub Workbench para una lista cerrada de chipsets (Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5, X Elite, X2 Elite, X Plus 8-Core, Dragonwing IQ-8275, QCS8550, IQ-9075). Esto permite ejecutar el pipeline sobre la NPU Hexagon con latencias reducidas frente a la ejecucion en CPU.

## Capacidades

- Deteccion de keypoints corporales (pose skeleton) sobre imagenes.
- Deteccion de keypoints faciales.
- Deteccion de keypoints de manos.
- Prediccion de bounding boxes de las regiones detectadas.
- Inferencia en tiempo real en dispositivos moviles y de borde.
- Ejecucion on-device con aceleracion NPU en chipsets Qualcomm compatibles.
- Soporte de cuantizacion w8a8 para reducir huella de memoria y latencia.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues: no aplica.

## Casos de uso

- Realidad aumentada y filtros corporales: el pipeline detecta esqueletos y puntos faciales en tiempo real sobre la camara del movil, lo que permite superponer avatares o efectos anclados a articulaciones concretas con baja latencia gracias a la NPU.
- Aplicaciones de fitness y correccion postural: se puede usar para estimar angulos articulares (rodilla, cadera, hombro) en tiempo real y compararlos con patrones correctos durante el ejercicio, ejecutandose completamente en el dispositivo.
- Telemedicina y rehabilitacion: seguimiento de rangos de movimiento en sesiones remotas sin enviar video a la nube, lo que reduce el riesgo de privacidad y el consumo de ancho de banda.
- Interaccion gestual: deteccion de manos y puntos clave para controlar interfaces sin contacto en entornos como automocion, carteleria digital o dispositivos IoT.
- Analisis deportivo en video: procesamiento por lotes de grabaciones para extraer trayectorias de keypoints y calcular metricas biomecanicas, aprovechando la variante ONNX universal en servidores o en el propio dispositivo.
- Animacion y motion capture de bajo coste: uso de los keypoints para dirigir rigs de personajes en herramientas de animacion o en pipelines de creacion de contenido.
- Seguridad y analisis de aforo: deteccion de personas y poses para estimar ocupacion o detectar caidas en entornos controlados, con inferencia local que evita transmitir imagenes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona una seccion de performance summary con datos por dispositivo, pero no se incluyen cifras concretas (latencia, throughput, mAP) en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Al ser un modelo de vision de pequeno tamano y orientado a movil, la huella de memoria es reducida, pero no se especifica.
- GPU recomendadas: no aplica en el sentido habitual; el objetivo son NPU Hexagon de Qualcomm. Para ejecucion en servidor se puede usar la variante ONNX universal en CPU o GPU convencional, sin cifras publicadas.
- Cabe en GPU consumer: si, mediante la variante ONNX float o w8a8 con ONNX Runtime, aunque no se documentan requisitos minimos.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.50/2.51, artefactos PRECOMPILED_QNN_ONNX para chipsets Qualcomm concretos; la libreria ai-hub-models permite reexportar con configuraciones personalizadas.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Despliegue | Notas |
|---|---|---|---|---|---|
| qualcomm/MediaPipe-Pose-Estimation | no disponible | no aplica | Apache 2.0 | ONNX, QNN, movil Qualcomm | Optimizado para NPU Snapdragon/Dragonwing |
| MediaPipe Pose (Google, original) | no disponible | no aplica | Apache 2.0 | TFLite, movil | Implementacion de referencia multiplataforma |
| MediaPipePyTorch (zmurez) | no disponible | no aplica | no disponible | PyTorch | Base de la que deriva este artefacto |
| YOLO-pose (Ultralytics) | no disponible | no aplica | AGPL-3.0 / comercial | ONNX, TensorRT, etc. | Deteccion de pose end-to-end, licencia mas restrictiva |

La comparativa se limita a alternativas de la misma categoria (estimacion de pose). No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona y no soporta agentes ni tool calling.
- Los artefactos PRECOMPILED_QNN_ONNX estan atados a chipsets concretos; fuera de esa lista hay que usar la variante ONNX universal o reexportar.
- La calidad de la estimacion depende de la implementacion original de MediaPipe y de MediaPipePyTorch; no se documentan metricas de precision propias.
- Riesgo de fallos en oclusiones, poses extremas, iluminacion adversa o personas parcialmente fuera de cuadro, comun en modelos de keypoint detection.
- Sesgos de dataset: no se documenta la composicion del dataset de entrenamiento, por lo que no se puede evaluar sesgo demografico.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las licencias de las dependencias (MediaPipe, ONNX Runtime, QAIRT) antes de distribuir.
- El tamano del repo (1.6 GB) incluye multiples artefactos; conviene descargar solo el que corresponda al chipset objetivo.
- No se publican cifras de latencia ni de consumo energetico en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MediaPipe-Pose-Estimation
- Repositorio base MediaPipePyTorch: https://github.com/zmurez/MediaPipePyTorch/
- Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/mediapipe_pose
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de referencia (arXiv:2006.10204): https://arxiv.org/abs/2006.10204
- Web de Qualcomm: https://www.qualcomm.com/
- Informacion corporativa: https://www.qualcomm.com/company
