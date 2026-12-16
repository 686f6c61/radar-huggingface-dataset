# qualcomm/3D-Deep-BOX

## Resumen

3D-Deep-BOX es un modelo de visión por computador para detección de objetos en 3D que predice cajas delimitadoras tridimensionales y la clase de cada objeto a partir de una imagen RGB. Qualcomm publica en su repositorio de Hugging Face una versión pre-exportada y optimizada para dispositivos con chipsets Snapdragon y Dragonwing, derivada de la implementación original de 3D-Deep-BOX (skhadem/3D-BoundingBox) y del paper arXiv:1612.00496.

El modelo combina un detector 2D (YOLOv3 preentrenado en COCO) con una cabeza de regresión 3D basada en VGG que estima orientación, dimensiones y posición en profundidad. Qualcomm distribuye artefactos compilados en ONNX, QNN_DLC y TFLite, con cuantización w8a16 opcional, para ejecución en NPU con latencias de entre 1,4 y 9,8 ms en los chipsets más recientes.

Es relevante para desarrolladores que necesitan percepción 3D en tiempo real en dispositivos móviles, automoción o robótica embebida, sin depender de GPU de servidor. La licencia Apache 2.0 facilita su integración comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector 2D YOLOv3 + cabeza 3D VGG (dos etapas) |
| Parametros totales | 46,1 M (vgg_3d_detection); 61,9 M (yolo_2d_detection) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantizacion | float y w8a16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLite (artefactos pre-exportados); PyTorch en el repo |
| Resolucion de entrada | 224x224 (VGG) y 416x416 (YOLO) |
| Tamano del modelo | 176 MB (vgg_3d_detection, float); 236 MB (yolo_2d_detection, float) |
| Pipeline | object-detection |
| Tamano del repositorio | 11,7 GB |

## Arquitectura y entrenamiento

El modelo sigue un esquema de dos etapas: un detector 2D (YOLOv3 preentrenado en COCO en esta versión de Qualcomm, frente al MS-CNN entrenado en KITTI del paper original) localiza objetos en la imagen y una cabeza 3D basada en VGG, con pesos idénticos a los del paper, regresa la caja 3D (dimensiones, orientación y posición). La resolución de entrada es de 224x224 para la rama VGG y 416x416 para la rama YOLO.

La precisión 2D reportada en la model card es de aproximadamente 73/59/45 (AP E/M/H) con YOLOv3 en COCO, frente a 92,98/89,04/77,17 del MS-CNN del paper. La propia model card atribuye la brecha únicamente al detector 2D, ya que la cabeza 3D VGG mantiene los pesos originales. No se detallan en la información disponible el número de tokens ni la composición del dataset de entrenamiento, ni si hubo etapas de refinamiento adicionales.

## Capacidades

- Detección de objetos en 2D con cajas delimitadoras y clases.
- Regresión de cajas delimitadoras 3D: dimensiones, orientación y posición en profundidad.
- Inferencia en tiempo real sobre NPU de Qualcomm (Snapdragon y Dragonwing).
- Ejecución en dispositivos móviles y embebidos con cuantización w8a16.
- Exportación a ONNX, QNN_DLC y TFLite para distintos runtimes.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No dispone de modo de razonamiento ni de procesamiento de audio.

## Casos de uso

- Percepción 3D en automoción embebida: el modelo estima orientación y dimensiones de vehículos y peatones a partir de una sola cámara RGB, con latencias de 2-3 ms en Snapdragon 8 Elite, adecuado para sistemas ADAS de bajo coste sin LiDAR.
- Robótica móvil en interiores: un robot con SoC Qualcomm puede localizar obstáculos y objetos en 3D en tiempo real para planificación de trayectorias, gracias a la ejecución en NPU con consumo reducido.
- Realidad aumentada en móvil: inserción de objetos virtuales coherentes con la escena requiere estimar la caja 3D de objetos reales; el modelo corre a más de 300 FPS en chipsets de gama alta.
- Logística y conteo de inventario: detección y localización 3D de paquetes en cintas transportadoras mediante cámaras fijas conectadas a dispositivos Dragonwing IQ-8275.
- Drones de inspección: estimación de distancia y orientación de estructuras en vuelo con presupuesto de cómputo y energía limitado.
- Wearables y gafas inteligentes: percepción 3D para asistencia visual o interacción gestual, aprovechando la cuantización w8a16 para reducir memoria a 44-63 MB en chipsets Snapdragon X Elite y 8 Elite.
- Análisis de aforo y tráfico urbano: conteo y seguimiento de vehículos con cajas 3D para estimar dirección y tamaño en cámaras de vigilancia.

## Benchmarks y rendimiento

La model card proporciona latencias de inferencia por chipset con runtime ONNX, precisión float y w8a16, unidad de cómputo NPU:

| Chipset | Precision | Inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | float | 2,169 | 0-90 |
| Snapdragon 8 Elite Gen 6 Mobile | float | 2,248 | 0-197 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | float | 2,534 | 0-198 |
| Snapdragon X2 Elite | float | 2,622 | 2-2 |
| Snapdragon 8 Elite For Galaxy Mobile | float | 3,075 | 0-196 |
| Snapdragon 8 Gen 3 Mobile | float | 3,692 | 0-274 |
| Snapdragon X Elite | float | 4,81 | 89-89 |
| Snapdragon 8 Gen 1 Mobile | float | 8,426 | 0-207 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | w8a16 | 1,379 | 0-63 |
| Snapdragon 8 Elite For Galaxy Mobile | w8a16 | 1,691 | 0-58 |
| Snapdragon X2 Elite | w8a16 | 1,642 | 1-1 |
| Snapdragon X Elite | w8a16 | 2,724 | 44-44 |
| Snapdragon 8 Gen 3 Mobile | w8a16 | 2,08 | 0-103 |
| Snapdragon 8 Gen 1 Mobile | w8a16 | 3,272 | 0-104 |
| Dragonwing IQ-8275 | w8a16 | 3,237 | 1-5 |
| Dragonwing QCS6490 | w8a16 | 1085,201 | 1-4 |

Precisión 2D reportada: AP E/M/H de aproximadamente 73/59/45 con YOLOv3 en COCO, frente a 92,98/89,04/77,17 del MS-CNN del paper. No se han publicado resultados de benchmarks 3D (por ejemplo, AP 3D en KITTI) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU de servidor; el modelo está pensado para NPU de Qualcomm. En memoria del dispositivo, el pico reportado va de 44 MB (w8a16 en Snapdragon X Elite) a 274 MB (float en Snapdragon 8 Gen 3).
- GPU recomendadas: no se indican GPU de escritorio; el despliegue objetivo son chipsets Snapdragon 8 Gen 1/3, 8 Elite, X Elite, X2 Elite y Dragonwing IQ-8275, IQ-9075, QCS6490, QCS8450, Q-8750, IQ-X7181.
- Cabe en consumer GPU: sí, por tamaño (176 MB en float la rama VGG, 236 MB la rama YOLO), aunque no es el escenario optimizado por Qualcomm.
- Opciones de despliegue: ONNX Runtime 1.30.0 con QAIRT 2.51, QNN_DLC con QAIRT 2.51, TFLite; exportación personalizada mediante la librería Qualcomm AI Hub Models.
- Latencia y throughput estimados: entre 1,4 y 3,7 ms por inferencia en chipsets de gama alta (w8a16 y float), lo que equivale a más de 250 FPS; en QCS6490 con w8a16 la latencia sube a 1085 ms, lo que descarta ese chipset para tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| 3D-Deep-BOX (Qualcomm) | 46,1 M + 61,9 M | 224x224 y 416x416 | Apache 2.0 | Hugging Face + AI Hub |
| 3D-Deep-BOX original (skhadem) | no disponible | no disponible | no disponible | GitHub |
| Detectores 3D basados en LiDAR (p. ej. PointPillars) | no disponible | nube de puntos | varía | múltiples repositorios |
| YOLOv3 (detector 2D) | 61,9 M | 416x416 | varía | múltiples repositorios |

La comparativa con alternativas de la misma categoría (detección 3D monocular optimizada para NPU) no está disponible en la información proporcionada. La ventaja diferencial de esta versión es la disponibilidad de artefactos precompilados para NPU de Qualcomm con métricas de latencia por chipset.

## Limitaciones y advertencias

- La precisión 2D es notablemente inferior a la del paper original (73/59/45 frente a 92,98/89,04/77,17) por el uso de YOLOv3 en lugar de MS-CNN; la precisión 3D depende directamente de la calidad del detector 2D.
- No se han publicado métricas de precisión 3D (AP 3D) en la información disponible; la evaluación debe hacerse en el dominio objetivo antes de producción.
- El modelo está optimizado para NPU de Qualcomm; en otros hardware el rendimiento puede degradarse o requerir conversión adicional.
- La latencia en Dragonwing QCS6490 (1085 ms en w8a16) lo hace inadecuado para aplicaciones en tiempo real en ese chipset.
- No se documentan sesgos conocidos, idiomas ni restricciones de uso comercial más allá de la licencia Apache 2.0, que permite uso comercial con atribución.
- Al ser un detector monocular, la estimación de profundidad y orientación puede ser imprecisa en oclusiones, objetos truncados o condiciones de iluminación adversas.
- El repositorio ocupa 11,7 GB, por lo que la descarga y el almacenamiento requieren planificación.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/3D-Deep-BOX
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/deepbox
- Repositorio GitHub de Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/deepbox
- Implementación original 3D-Deep-BOX: https://github.com/skhadem/3D-BoundingBox/
- Paper arXiv:1612.00496: https://arxiv.org/abs/1612.00496
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
