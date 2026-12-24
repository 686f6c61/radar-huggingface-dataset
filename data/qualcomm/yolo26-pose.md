# qualcomm/YOLO26-Pose

## Resumen
YOLO26-Pose es un modelo de estimacion de pose humana (deteccion de puntos clave y cajas delimitadoras) desarrollado por Ultralytics y empaquetado por Qualcomm para su despliegue optimizado en dispositivos con chipsets Snapdragon y Dragonwing. El modelo se basa en la implementacion YOLO26-Pose del repositorio de Ultralytics y se distribuye a traves de Qualcomm AI Hub Models, que proporciona utilidades para compilar, perfilar y exportar el modelo a formatos ejecutables en la NPU de dispositivos Qualcomm.

Con 2,97 millones de parametros y un checkpoint de 11,4 MB en precision float, se trata de un modelo compacto disenado para inferencia en tiempo real a 640x640 píxeles. Su relevancia radica en que permite ejecutar estimacion de pose en movil, automocion y dispositivos IoT con latencias inferiores a 5 ms en los chipsets de ultima generacion, gracias a la compilacion especifica para la NPU mediante QNN y ONNX Runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26-Pose (red convolucional de deteccion de keypoints, familia YOLO) |
| Parametros totales | 2,97 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 640x640) |
| Tipos de cuantizacion | float (FP32/FP16 segun runtime) y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no disponible para distribucion directa (requiere exportacion via Qualcomm AI Hub Models; runtimes ONNX y QNN_DLC) |

## Arquitectura y entrenamiento
YOLO26-Pose es un modelo de la familia YOLO orientado a la tarea de keypoint detection: predice simultaneamente cajas delimitadoras de personas y puntos clave corporales sobre una imagen de entrada de 640x640. La arquitectura sigue el diseno de la implementacion de Ultralytics para YOLO26-Pose, que emplea un backbone convolucional y cabezas de deteccion y regresion de keypoints. El checkpoint concreto empaquetado por Qualcomm corresponde a la variante YOLO26-N-Pose (la mas pequena de la familia), con 2,97 M de parametros y 11,4 MB en float.

No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens o imagenes, ni sobre el uso de tecnicas de ajuste como RLHF o DPO (no aplicables a un modelo de vision). La innovacion principal del paquete de Qualcomm no reside en la arquitectura sino en el flujo de compilacion y perfilado con Qualcomm AI Hub Workbench, que permite exportar el modelo con formas de entrada personalizadas y pesos ajustados, y ejecutarlo en la NPU de los chipsets Qualcomm con precision float o w8a16.

## Capacidades
- Deteccion de personas y cajas delimitadoras en imagenes.
- Estimacion de puntos clave del cuerpo humano (keypoint detection) a resolucion 640x640.
- Inferencia en tiempo real en dispositivos moviles y embebidos con NPU Qualcomm.
- Ejecucion con precision float y cuantizacion w8a16 para reducir latencia y memoria.
- Exportacion configurable mediante Qualcomm AI Hub Models (formas de entrada y pesos personalizados).
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al ser un modelo puramente de vision.

## Casos de uso
- Seguimiento de ejercicios y analisis biomecanico en aplicaciones moviles: el modelo estima keypoints corporales con latencias de 1,7 a 4 ms en chipsets Snapdragon 8 Elite, lo que permite retroalimentacion en tiempo real en apps de fitness.
- Control gestual y de postura en interfaces de realidad aumentada: la deteccion de keypoints a 640x640 y la ejecucion en NPU habilitan interaccion sin contacto en gafas o moviles.
- Analisis de postura en automocion: con chipsets como Qualcomm SA8295P (8,675 ms en QNN_DLC float) se puede monitorizar la postura de ocupantes para sistemas de seguridad y confort.
- Vigilancia y analitica de aforo en camaras IP: la inferencia rapida en dispositivos Dragonwing IQ-8275 (5,189 ms en QNN_DLC float) permite procesar multiples flujos de video en el borde.
- Rehabilitacion y telemedicina: la estimacion de pose en movil facilita el seguimiento remoto de ejercicios terapeuticos sin enviar video a la nube.
- Robotica y drones de bajo consumo: el modelo cabe en 11,4 MB y se ejecuta en NPU con memoria pico de 2 a 231 MB, adecuado para plataformas embebidas con recursos limitados.
- Deporte y analisis de rendimiento: la baja latencia (hasta 40,332 ms en el chipset mas modesto, Q-6690 con w8a16) permite analizar secuencias de video cuadro a cuadro en dispositivos de gama media.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de precision (mAP, OKS, etc.) en la informacion disponible. La model card proporciona unicamente tiempos de inferencia y memoria pico por chipset y runtime. A continuacion se muestran algunos de los datos destacados:

| Chipset | Runtime | Precision | Tiempo (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | w8a16 | 1,762 | 2 - 95 |
| Snapdragon 8 Elite Gen 5 For Galaxy | QNN_DLC | float | 1,854 | 0 - 85 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a16 | 2,656 | 6 - 105 |
| Snapdragon X2 Elite | QNN_DLC | float | 2,626 | 0 - 0 |
| Snapdragon 8 Gen 1 | QNN_DLC | float | 7,823 | 0 - 88 |
| Dragonwing IQ-8275 | QNN_DLC | float | 5,189 | 0 - 5 |
| Dragonwing Q-6690 | ONNX | w8a16 | 40,332 | 4 - 210 |

## Requisitos de hardware
- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo ocupa 11,4 MB en float y la memoria pico reportada en NPU oscila entre 0 y 231 MB segun chipset y runtime.
- GPU recomendadas: el modelo esta optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing IQ-8275, QCS8550, SA8295P, entre otros). No se proporcionan datos de ejecucion en GPU NVIDIA o AMD.
- Cabe en dispositivos consumer: si, esta disenado para moviles y embebidos; los tiempos mas bajos (1,7-4 ms) se alcanzan en Snapdragon 8 Elite Gen 5/Gen 6 y Snapdragon X2 Elite.
- Opciones de despliegue: Qualcomm AI Hub Models (compilacion y exportacion), ONNX Runtime y QNN_DLC para ejecucion en NPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: latencias de 1,762 ms a 40,332 ms por inferencia segun chipset, runtime y precision; el throughput no se reporta explicitamente, pero a 1,762 ms por inferencia el limite teorico supera las 500 inferencias por segundo en el chipset mas rapido.

## Comparativa con modelos similares
No se dispone en la informacion proporcionada de datos de modelos comparables (por ejemplo, otras variantes de YOLO-Pose o modelos de estimacion de pose como MediaPipe Pose o OpenPose) con los que contrastar parametros, contexto, rendimiento y licencia. Por tanto, la comparativa se indica como no disponible.

## Limitaciones y advertencias
- La licencia AGPL-3.0 es copyleft: el uso comercial en productos distribuidos puede obligar a liberar el codigo fuente derivado; es necesario revisar el cumplimiento legal antes de integrarlo en produccion.
- Debido a restricciones de licencia, Qualcomm no distribuye los assets pre-exportados; el usuario debe compilar y exportar el modelo con sus propios pesos y configuracion mediante Qualcomm AI Hub Models.
- No se han publicado metricas de precision (mAP, OKS) en la informacion disponible, por lo que no se puede evaluar su exactitud frente a alternativas sin realizar pruebas propias.
- El modelo esta orientado exclusivamente a vision (pose estimation); no soporta texto, codigo, tool calling ni capacidades multilingues.
- El rendimiento depende fuertemente del chipset y del runtime: en chipsets de gama baja como Dragonwing Q-6690 la latencia asciende a 40,332 ms con w8a16, lo que puede limitar aplicaciones en tiempo real.
- La cuantizacion w8a16 reduce latencia y memoria, pero puede degradar la precision de los keypoints; se recomienda validar el impacto en la aplicacion concreta.
- Posibles sesgos en la deteccion de pose segun edad, genero, tono de piel, vestimenta u oclusiones, dado que no se documenta la composicion del dataset de entrenamiento.

## Enlaces
- Hugging Face: https://huggingface.co/qualcomm/YOLO26-Pose
- Repositorio Qualcomm AI Hub Models (YOLO26-Pose): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/yolo26_pose
- Implementacion original en Ultralytics: https://github.com/ultralytics/ultralytics/tree/main/ultralytics/models/yolo/pose
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Demo visual: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/yolo26_pose/web-assets/model_demo.png
