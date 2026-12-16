# qualcomm/YOLOv10-Detection

## Resumen

YOLOv10-Detection es una exportación optimizada del detector de objetos YOLOv10 de Ultralytics, preparada por Qualcomm para su despliegue en dispositivos con chipsets Snapdragon y Dragonwing. El modelo predice cajas delimitadoras y clases de objetos sobre imágenes de entrada de 640x640 píxeles, y se distribuye como parte del catálogo Qualcomm AI Hub Models, que compila, perfila y evalúa los modelos mediante Qualcomm AI Hub Workbench.

La variante concreta incluida en este repositorio es YOLOv10-N (la versión nano), con 2,33 millones de parámetros y un tamaño de pesos en coma flotante de 8,95 MB. El paquete ofrece versiones cuantizadas w8a16 (3,04 MB) y w8a8 (2,55 MB) pensadas para ejecución en NPU. El modelo está etiquetado como `real_time`, `android` y `object-detection`, y su relevancia radica en que permite llevar detección de objetos en tiempo real a móviles, portátiles y plataformas IoT con aceleración NPU, con latencias inferiores a 3 ms en los chipsets más recientes.

Es importante señalar que, por restricciones de licencia (AGPL-3.0), Qualcomm no distribuye los assets pre-exportados: el usuario debe compilar y exportar el modelo con la librería Python Qualcomm AI Hub Models usando sus propios pesos, formas de entrada y configuración de dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv10 (detector de objetos de una etapa basado en CNN, variante N) |
| Parametros totales | 2,33 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 640x640) |
| Tipos de cuantizacion | float, w8a16, w8a8_mixed_int16, w8a8 |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (librería `pytorch`); exportación a ONNX para ejecución en NPU vía Qualcomm AI Hub |

## Arquitectura y entrenamiento

YOLOv10 es un detector de objetos de una etapa (single-stage) de la familia YOLO, desarrollado por Ultralytics. La variante YOLOv10-N aquí incluida emplea la implementación de detección disponible en el repositorio de Ultralytics (`ultralytics/models/yolo/detect`). El modelo opera sobre imágenes de 640x640 píxeles y produce cajas delimitadoras con sus clases asociadas. La información disponible no detalla la composición del dataset de entrenamiento, el número de tokens (no aplica) ni si se emplearon técnicas de ajuste fino específicas más allá de la implementación estándar de Ultralytics.

La innovación principal de YOLOv10 frente a versiones anteriores es la eliminación de la supresión no máxima (NMS) en la inferencia mediante un entrenamiento consistente dual (dual label assignment), lo que reduce la latencia de post-procesado. En esta exportación de Qualcomm, el modelo se compila para ejecutarse en la NPU de los chipsets Snapdragon y Dragonwing mediante ONNX, con soporte para cuantización w8a16 y w8a8_mixed_int16. No se dispone de información sobre el proceso exacto de compilación ni sobre el dataset de calibración usado para las versiones cuantizadas.

## Capacidades

- Detección de objetos en imágenes: predicción de cajas delimitadoras y clases sobre entradas de 640x640 píxeles.
- Inferencia en tiempo real: latencias de 1,48 ms a 22,66 ms según chipset y precisión (ver tabla de rendimiento).
- Ejecución en NPU: optimizado para los aceleradores neurales de Qualcomm (Snapdragon y Dragonwing).
- Soporte de cuantización: versiones float, w8a16 y w8a8_mixed_int16 para reducir el tamaño y acelerar la inferencia.
- Exportación personalizable: la librería Qualcomm AI Hub Models permite compilar con pesos ajustados, formas de entrada personalizadas y configuraciones de dispositivo/runtime.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión multimodal, tool calling ni agentes: es exclusivamente un detector de objetos.

## Casos de uso

- Detección de objetos en aplicaciones móviles Android: el modelo está etiquetado como `android` y optimizado para NPU de Snapdragon, por lo que puede integrarse en apps de cámara para reconocimiento de escenas, objetos o productos en tiempo real con latencias de pocos milisegundos.
- Videovigilancia y análisis de vídeo en dispositivos edge: con inferencias de 2-10 ms por fotograma en chipsets Snapdragon 8 Gen 1 a 8 Elite, el modelo puede procesar flujos de vídeo a 30-60 fps en el propio dispositivo sin enviar datos a la nube.
- Automatización industrial con visión artificial: en plataformas Dragonwing (QCS8550, IQ-8275, IQ-9075), el modelo permite inspección de piezas o detección de defectos en líneas de producción con latencias de 4-10 ms.
- Robótica y drones: la variante nano (2,33 M de parámetros, 2,55-8,95 MB) cabe en sistemas embebidos con recursos limitados, permitiendo detección de obstáculos o seguimiento de objetos a bordo.
- Aplicaciones de realidad aumentada: la detección en tiempo real en NPU con consumo de memoria reducido (5-220 MB según chipset y precisión) facilita superponer información sobre objetos detectados en la escena.
- Sistemas de conteo y aforo: el modelo puede desplegarse en cámaras inteligentes con Snapdragon para contar personas u objetos en espacios comerciales o de transporte, ejecutando la inferencia localmente por privacidad y latencia.
- Prototipado con pesos personalizados: mediante la librería Qualcomm AI Hub Models, un equipo puede reentrenar YOLOv10-N con sus propias clases y exportarlo para el chipset objetivo sin depender de assets precompilados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, por ejemplo) en la información disponible. La model card sí incluye una tabla de rendimiento de inferencia por chipset y precisión, de la que se extraen los siguientes datos representativos:

| Chipset | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|
| Snapdragon 8 Elite Gen 6 Mobile | w8a16 | 2,64 | 2 - 188 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | w8a16 | 2,202 | 2 - 85 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | float | 2,903 | 0 - 183 | NPU |
| Snapdragon X2 Elite | w8a16 | 2,346 | 2 - 2 | NPU |
| Snapdragon X Elite | w8a16 | 5,492 | 2 - 2 | NPU |
| Snapdragon 8 Gen 3 Mobile | w8a16 | 3,291 | 2 - 105 | NPU |
| Snapdragon 8 Gen 1 Mobile | w8a16 | 6,327 | 3 - 106 | NPU |
| Dragonwing IQ-8275 | w8a16 | 4,423 | 5 - 11 | NPU |
| Dragonwing QCS8550 (Proxy) | w8a16 | 5,188 | 5 - 13 | NPU |
| Dragonwing Q-6690 | w8a16 | 22,659 | 3 - 191 | NPU |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | w8a16 | 1,48 | 2 - 196 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | w8a8_mixed_int16 | 5,536 | 6 - 290 | NPU |

En general, la cuantización w8a16 reduce el tiempo de inferencia entre un 15 % y un 40 % respecto a float en los chipsets comparables, a costa de una ligera variación en la memoria pico. La precisión w8a8_mixed_int16 resulta más lenta que w8a16 en los datos disponibles.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo está pensado para NPU de dispositivos móviles y edge. El consumo de memoria pico medido oscila entre 2 MB y 290 MB según chipset y precisión.
- GPU recomendadas: no se especifican GPU de escritorio; el objetivo son los chipsets Qualcomm Snapdragon (8 Gen 1, 8 Gen 3, 8 Elite, X Elite, X2 Elite) y Dragonwing (QCS8550, QCS8450, QCS6490, IQ-8275, IQ-9075, IQ-X7181, Q-8750, Q-6690, Q-7790).
- Cabe en consumer GPU: no disponible; el modelo está optimizado para NPU móvil, no para GPU de consumo. Su tamaño (2,55-8,95 MB) permitiría ejecutarlo en cualquier GPU convencional, pero no hay datos de rendimiento publicados en ese escenario.
- Opciones de despliegue: Qualcomm AI Hub Workbench (compilación, perfilado y evaluación en dispositivo remoto), librería Python Qualcomm AI Hub Models, exportación a ONNX para runtime en NPU.
- Latencia y throughput estimados: latencias de 1,48 ms a 22,66 ms por inferencia en NPU según chipset y precisión (ver tabla). No se proporciona throughput agregado ni latencia en CPU/GPU.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la información proporcionada frente a otros detectores (por ejemplo, YOLOv8, YOLOv9, YOLO11 o RT-DETR). La comparativa se limita a las variantes de precisión del propio modelo:

| Variante | Tamano de pesos | Chipset de referencia | Tiempo de inferencia (ms) |
|---|---|---|---|
| YOLOv10-N float | 8,95 MB | Snapdragon 8 Elite Gen 5 For Galaxy | 2,903 |
| YOLOv10-N w8a16 | 3,04 MB | Snapdragon 8 Elite Gen 5 For Galaxy | 2,202 |
| YOLOv10-N w8a8 | 2,55 MB | no disponible en la tabla | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos propietarios requiere evaluar cuidadosamente el cumplimiento o contactar con el titular de los derechos.
- No se distribuyen assets pre-exportados: el usuario debe compilar y exportar el modelo por su cuenta con la librería Qualcomm AI Hub Models, lo que añade complejidad al despliegue.
- Solo variante nano: el repositorio incluye únicamente YOLOv10-N (2,33 M de parámetros); no se ofrecen las variantes S, M, B, L o X, por lo que la precisión máxima alcanzable puede ser inferior a la de modelos más grandes.
- Sin datos de precisión: no se publican métricas como mAP o recall en la información disponible, lo que dificulta evaluar la calidad de detección frente a alternativas.
- Dependencia de hardware Qualcomm: el rendimiento reportado corresponde a NPU de chipsets Snapdragon y Dragonwing; no hay datos de latencia en CPU, GPU de escritorio u otros aceleradores.
- Riesgo de alucinación en detección: como todo detector de objetos, puede producir falsos positivos y falsos negativos, especialmente en condiciones de poca luz, oclusión o clases poco representadas en el entrenamiento.
- Sesgos del dataset: no se detalla la composición del dataset de entrenamiento de YOLOv10, por lo que no es posible evaluar sesgos demográficos, geográficos o de dominio.
- Entrada fija de 640x640: el modelo está configurado para esa resolución; aunque la librería permite exportar con formas personalizadas, no se documentan los efectos en precisión o latencia.
- Sin capacidades lingüísticas: no es un modelo de lenguaje; no debe evaluarse con métricas de texto ni usarse para tareas de NLP.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/YOLOv10-Detection
- Repositorio Qualcomm AI Hub Models (YOLOv10-Detection): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/yolov10_det
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de YOLOv10 en Ultralytics: https://github.com/ultralytics/ultralytics/tree/main/ultralytics/models/yolo/detect
- Paper YOLOv10 (arXiv:2405.14458): https://arxiv.org/abs/2405.14458
- Sitio corporativo de Qualcomm: https://www.qualcomm.com/
- Página de registro en Qualcomm AI Hub: https://myaccount.qualcomm.com/signup
