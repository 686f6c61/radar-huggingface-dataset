# qualcomm/YOLO26-Pose

## Resumen

YOLO26-Pose es un modelo de estimación de pose humana (detección de keypoints corporales y cajas delimitadoras) desarrollado por Ultralytics y empaquetado por Qualcomm para su despliegue optimizado en dispositivos con aceleración NPU. Se trata de la variante "N" (nano) de la familia YOLO26-Pose, con solo 2,97 millones de parámetros y un tamaño de pesos en coma flotante de 11,4 MB, lo que lo sitúa en la gama ultraligera orientada a inferencia en tiempo real en el borde.

El modelo resuelve la detección de personas y la localización de keypoints en imágenes de 640x640 píxeles, y su interés principal reside en el ecosistema de despliegue: Qualcomm AI Hub Models permite compilarlo y exportarlo para ejecutarse sobre la NPU de chipsets Snapdragon y Dragonwing, con tiempos de inferencia que van desde 1,7 ms hasta 40 ms según el chipset y la precisión. Esta ficha se centra en el paquete publicado en Hugging Face por qualcomm, que no distribuye pesos pre-exportados por restricciones de licencia y remite a la librería de AI Hub Models para la compilación.

Es relevante ahora porque representa un patrón habitual en el ecosistema open source: modelos de visión ligeros empaquetados para hardware específico con métricas de rendimiento por dispositivo. No obstante, conviene subrayar que este repositorio no contiene un modelo de lenguaje ni pesos listos para usar, sino una ficha de integración con el toolchain de Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26-Pose (familia Ultralytics YOLO, detección de keypoints y cajas) |
| Parametros totales | 2,97 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 640x640 píxeles) |
| Tipos de cuantizacion | float (FP32) y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no se distribuyen pesos en el repositorio; exportación vía Qualcomm AI Hub Models (ONNX, QNN_DLC) |

## Arquitectura y entrenamiento

YOLO26-Pose es un detector de un solo paso basado en la arquitectura YOLO de Ultralytics, especializado en estimación de pose: predice simultáneamente cajas delimitadoras de personas y un conjunto de keypoints corporales sobre una imagen de entrada de 640x640 píxeles. La variante empaquetada corresponde al checkpoint YOLO26-N-Pose, la más pequeña de la familia, con 2,97 M de parámetros y 11,4 MB en coma flotante.

La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens o imágenes, ni si se emplearon técnicas de ajuste fino adicionales. Qualcomm no entrena el modelo: parte de la implementación de referencia de Ultralytics y aplica un proceso de compilación, perfilado y evaluación mediante Qualcomm AI Hub Workbench para generar artefactos optimizados (ONNX y QNN_DLC) que se ejecutan sobre la NPU de los chipsets objetivo. La innovación destacable no está en la arquitectura del modelo sino en el pipeline de despliegue: exportación con formas de entrada personalizables, cuantización w8a16 y ejecución íntegra en NPU.

## Capacidades

- Detección de personas y cajas delimitadoras en imágenes de 640x640 píxeles.
- Estimación de keypoints corporales humanos (pose) sobre las personas detectadas.
- Inferencia en tiempo real sobre NPU de chipsets Qualcomm Snapdragon y Dragonwing.
- Soporte de dos precisiones de ejecución: float (FP32) y w8a16.
- Exportación con formas de entrada y pesos personalizados mediante Qualcomm AI Hub Models.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: no es un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades multimodales más allá de la propia entrada de imagen.

## Casos de uso

- Seguimiento de ejercicios y análisis de forma física en aplicaciones móviles: el modelo detecta keypoints corporales en tiempo real sobre la NPU del smartphone (por ejemplo, 4,2 ms en Snapdragon 8 Elite), lo que permite dar retroalimentación postural sin enviar vídeo a la nube.
- Monitorización de ergonomía en el puesto de trabajo: integrado en cámaras de portátiles o dispositivos IoT con chipset Snapdragon X Elite, estima la postura del usuario y alerta de malas posiciones con latencias inferiores a 10 ms.
- Control gestual y de movimiento en interfaces de realidad aumentada o videojuegos: la inferencia en NPU a 1,7-4 ms por fotograma permite procesar vídeo en directo con bajo consumo energético.
- Analítica de aforo y comportamiento en comercios: detección de personas y poses para estimar ocupación, orientación y flujos de clientes en cámaras de seguridad con procesamiento local en dispositivos Dragonwing.
- Rehabilitación y fisioterapia asistida: seguimiento de rangos de movimiento articulares en sesiones grabadas o en directo, ejecutando el modelo en hardware de bajo consumo para dispositivos portátiles.
- Robótica y drones: percepción de personas y poses a bordo de plataformas con QCS8550 o IQ-9075, donde la inferencia en NPU de 5-9 ms permite bucles de control reactivos.
- Aplicaciones de fitness en el borde sin conectividad: al caber en 11,4 MB en FP32 y ejecutarse en NPU, el modelo puede desplegarse en dispositivos móviles con requisitos mínimos de almacenamiento y memoria.

## Benchmarks y rendimiento

Los datos disponibles son tiempos de inferencia por dispositivo publicados por Qualcomm, no métricas de precisión (mAP, OKS) sobre datasets de referencia. Se muestran a continuación los resultados más representativos:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy | QNN_DLC | float | 1,854 | 0 - 85 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a16 | 2,656 | 6 - 105 |
| Snapdragon 8 Elite For Galaxy | QNN_DLC | float | 2,604 | 0 - 73 |
| Snapdragon X2 Elite | QNN_DLC | float | 2,626 | 0 - 0 |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | w8a16 | 2,688 | 2 - 195 |
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | w8a16 | 1,762 | 2 - 95 |
| Snapdragon X Elite | QNN_DLC | float | 4,651 | 0 - 0 |
| Snapdragon 8 Gen 3 Mobile | QNN_DLC | float | 4,089 | 5 - 190 |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 8,139 | 4 - 231 |
| Dragonwing QCS6490 | ONNX | w8a16 | 22,514 | 5 - 10 |
| Dragonwing Q-6690 | ONNX | w8a16 | 40,332 | 4 - 210 |

No se han publicado resultados de benchmarks de precisión (mAP de keypoints, OKS) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo está pensado para NPU de dispositivos Qualcomm. El tamaño de pesos en FP32 es de 11,4 MB y la memoria pico reportada oscila entre 0 y 231 MB según chipset y precisión.
- GPU recomendadas: no se documentan requisitos de GPU de escritorio; el objetivo son chipsets Snapdragon (8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite, 7 Gen 4) y Dragonwing (QCS6490, QCS8550, QCS8450, IQ-8275, IQ-9075, IQ-X7181, Q-6690, Q-7790, Q-8750).
- Cabe en consumer GPU: no disponible; el paquete está orientado a NPU móvil y de borde, no a GPU de consumo.
- Opciones de despliegue: Qualcomm AI Hub Models (compilación y exportación), runtimes ONNX y QNN_DLC sobre NPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: entre 1,762 ms (Snapdragon 8 Elite Extreme Gen 6, w8a16) y 40,332 ms (Dragonwing Q-6690, w8a16) por inferencia en los chipsets listados. El throughput no se publica explícitamente.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26-Pose (este) | 2,97 M | 640x640 | no aplica | AGPL-3.0 | Pesos no distribuidos; exportación vía AI Hub Models |
| Otras variantes YOLO26-Pose (S, M, L, X) | no disponible | 640x640 | no aplica | AGPL-3.0 | Según repositorio de Ultralytics |
| YOLO11-Pose de Ultralytics | no disponible | 640x640 | no aplica | AGPL-3.0 | Pesos públicos en Ultralytics |
| Otros detectores de pose ligeros (p. ej. MediaPipe Pose) | no disponible | variable | no aplica | según implementación | SDK propietario o repositorios públicos |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no distribuye pesos pre-exportados por restricciones de licencia; es necesario compilar y exportar el modelo con Qualcomm AI Hub Models y aportar los pesos propios.
- La licencia AGPL-3.0 impone obligaciones copyleft fuertes: el uso comercial en servicios en red puede requerir la publicación del código fuente derivado; conviene revisar el cumplimiento legal antes de producción.
- El modelo está especializado en pose humana; no detecta objetos genéricos ni realiza otras tareas de visión.
- No es un modelo de lenguaje: no soporta generación de texto, razonamiento, código, tool calling ni capacidades multilingües.
- Los tiempos de inferencia publicados corresponden a chipsets Qualcomm concretos y no son extrapolables a otras plataformas.
- No se han publicado métricas de precisión (mAP, OKS) en la información disponible, por lo que no es posible evaluar su exactitud frente a alternativas.
- La información sobre sesgos, robustez ante oclusiones o condiciones de iluminación adversas no está disponible en la documentación consultada.
- El modelo se actualizó por última vez en diciembre de 2026 según los metadatos; verificar la vigencia de la versión antes de integrarlo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/YOLO26-Pose
- Librería Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/yolo26_pose
- Implementación de referencia de Ultralytics YOLO26-Pose: https://github.com/ultralytics/ultralytics/tree/main/ultralytics/models/yolo/pose
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Registro en Qualcomm AI Hub: https://myaccount.qualcomm.com/signup
- Sitio corporativo de Qualcomm: https://www.qualcomm.com/
- Catálogo de productos y plataformas de Qualcomm: https://www.qualcomm.com/products
