# qualcomm/Yolo-v4

## Resumen

Yolo-v4 (repositorio de Qualcomm AI Hub) es una exportación optimizada del detector de objetos YOLOv4 en su variante Tiny, preparada por Qualcomm para ejecutarse en dispositivos con aceleradores NPU Hexagon. El modelo predice cajas delimitadoras y clases de objetos sobre imágenes de entrada de 416x416 píxeles, y se distribuye como parte de la biblioteca Qualcomm AI Hub Models para compilar, perfilar y desplegar en hardware Qualcomm (Snapdragon y Dragonwing).

Con 6,06 millones de parámetros y un peso de 23,1 MB en coma flotante (6,07 MB en cuantización w8a16), está pensado para inferencia en tiempo real en el borde: los tiempos medidos en NPU van de 0,5 a 2,8 ms en chipsets de gama alta y de 4 a 17 ms en plataformas de gama media. La implementación base procede del repositorio yolov4-tiny-pytorch de bubbliiiing, y el paper de referencia es YOLOv4 (arXiv:2004.10934).

Es relevante ahora porque permite a desarrolladores de Android y sistemas embebidos desplegar detección de objetos con latencias sub-milisegundo en NPU sin entrenar desde cero, aunque la licencia impide redistribuir los pesos pre-exportados y obliga a compilar el modelo localmente con la librería de Qualcomm.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN detectora de una etapa (YOLOv4 Tiny) |
| Parametros totales | 6,06 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 416x416) |
| Tipos de cuantizacion | float (FP16/FP32 según runtime) y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint), exportable a ONNX y QNN_DLC |

## Arquitectura y entrenamiento

El modelo es una red convolucional de detección de una etapa basada en la variante Tiny de YOLOv4, una versión reducida del YOLOv4 original descrito en arXiv:2004.10934. La implementación de referencia empleada por Qualcomm es la de bubbliiiing (yolov4-tiny-pytorch). La entrada es una imagen RGB de 416x416 y la salida son cajas delimitadoras con puntuaciones de clase.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens (no aplica), el uso de RLHF/DPO (no aplica en un detector) ni innovaciones técnicas adicionales más allá de la compilación y perfilado con Qualcomm AI Hub Workbench. El modelo se ofrece en dos precisiones: float y w8a16, esta última con cuantización de pesos a 8 bits y activaciones a 16 bits para reducir el tamaño a 6,07 MB y acelerar la inferencia en NPU.

## Capacidades

- Detección de objetos en imágenes: predicción de cajas delimitadoras y clases sobre entradas de 416x416.
- Inferencia en tiempo real: latencias de 0,5 a 2,8 ms en NPU de gama alta y de 4 a 17 ms en plataformas de gama media.
- Ejecución en NPU Hexagon de chipsets Qualcomm (Snapdragon y Dragonwing).
- Compatible con exportación a ONNX y QNN_DLC.
- Soporte de compilación con formas de entrada personalizadas y pesos ajustados mediante Qualcomm AI Hub Models.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, agentes, capacidades multilingües ni visión generativa.

## Casos de uso

- Videovigilancia en el borde: el modelo procesa fotogramas de 416x416 en menos de 3 ms en NPU de gama alta, lo que permite analizar vídeo en tiempo real en cámaras IP o dispositivos Android sin enviar datos a la nube.
- Automoción y ADAS: con latencias de 0,7 a 2,5 ms en plataformas SA8295P, SA8650P y SA8775P, es adecuado para detección de obstáculos en sistemas de asistencia a la conducción embebidos.
- Robótica móvil: la inferencia sub-milisegundo en Snapdragon X Elite y X2 Elite permite bucle de percepción cerrado en robots y drones con presupuesto de cómputo limitado.
- Aplicaciones Android de realidad aumentada: la etiqueta "android" y el tamaño de 6,07 MB en w8a16 facilitan integrar detección de objetos en apps móviles con consumo de memoria inferior a 65 MB.
- Control de calidad industrial: el despliegue en Dragonwing IQ-8275 o IQ-9075 con latencias de 1,3 a 2,7 ms permite inspección visual en línea en cadenas de producción.
- Análisis de aforo y conteo de personas: la ventana de entrada fija de 416x416 y el bajo coste computacional permiten ejecutar el detector de forma continua en dispositivos de borde para conteo y monitorización.
- Preprocesado para pipelines de visión: el modelo puede actuar como primera etapa de detección que alimenta clasificadores o trackers posteriores en un pipeline embebido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos de rendimiento proporcionados son tiempos de inferencia y memoria pico por chipset:

| Runtime | Precision | Chipset | Inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 | 0,686 | 2-31 |
| ONNX | float | Snapdragon 8 Elite Gen 6 | 0,827 | 0-28 |
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 0,79 | 0-29 |
| ONNX | float | Snapdragon X2 Elite | 0,901 | 2-2 |
| ONNX | float | Snapdragon X Elite | 1,818 | 10-10 |
| ONNX | float | Snapdragon 8 Gen 1 | 2,787 | 2-52 |
| ONNX | w8a16 | Snapdragon 8 Elite Extreme Gen 6 | 0,506 | 1-38 |
| ONNX | w8a16 | Snapdragon 8 Elite Gen 6 | 0,586 | 0-36 |
| ONNX | w8a16 | Snapdragon X2 Elite | 0,675 | 1-1 |
| ONNX | w8a16 | Snapdragon 8 Gen 1 | 2,026 | 1-65 |
| ONNX | w8a16 | Dragonwing QCS6490 | 14,685 | 15-20 |
| ONNX | w8a16 | Dragonwing Q-6690 | 16,715 | 16-168 |
| QNN_DLC | float | Snapdragon 8 Elite Gen 5 For Galaxy | 0,694 | 0-33 |
| QNN_DLC | float | Snapdragon X2 Elite | 0,919 | 0-0 |
| QNN_DLC | float | Snapdragon X Elite | 1,682 | 1-1 |
| QNN_DLC | float | Snapdragon 8 Gen 1 | 2,229 | 0-44 |
| QNN_DLC | float | Dragonwing IQ-8275 | 2,47 | 0-3 |
| QNN_DLC | float | SA8295P | 2,622 | 0-27 |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido de GPU; en NPU el rango de memoria pico medido es de 0 a 168 MB según chipset y precisión (la mayoría de configuraciones por debajo de 65 MB).
- GPU recomendadas: no disponible. El modelo está optimizado para NPU Hexagon de Qualcomm, no para GPU NVIDIA o AMD.
- Cabe en hardware de consumo: sí, en dispositivos con Snapdragon 8 Gen 1 o superior y en plataformas Dragonwing; no se proporcionan datos para GPU de consumo.
- Opciones de despliegue: Qualcomm AI Hub Models (compilación y exportación), ONNX Runtime con ejecución en NPU, Qualcomm AI Hub Workbench para perfilado y ejecución en dispositivos alojados.
- Latencia y throughput estimados: 0,506 ms (mejor caso, ONNX w8a16 en Snapdragon 8 Elite Extreme Gen 6) a 16,715 ms (peor caso, ONNX w8a16 en Dragonwing Q-6690). No se proporciona throughput en imágenes por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Yolo-v4 Tiny (Qualcomm) | 6,06 M | 416x416 | no aplica | MIT | exportación mediante Qualcomm AI Hub Models |
| YOLOv4 (original) | no disponible en la información | no disponible | no aplica | no disponible | no disponible |
| YOLOv4 Tiny (bubbliiiing) | no disponible en la información | no disponible | no aplica | no disponible | repositorio GitHub |
| Alternativas de la misma categoría | no disponible | no disponible | no aplica | no disponible | no disponible |

No se dispone de datos comparativos de precisión ni de latencias de modelos equivalentes en la información proporcionada.

## Limitaciones y advertencias

- No se han publicado métricas de precisión (mAP) en la información disponible, por lo que no es posible evaluar la calidad de detección frente a otras variantes.
- La model card advierte de que, por restricciones de licencia, Qualcomm no puede distribuir los pesos pre-exportados: es obligatorio compilar y exportar el modelo localmente con la librería Qualcomm AI Hub Models.
- El rendimiento solo está medido en NPU de chipsets Qualcomm; no hay datos para GPU, CPU o aceleradores de otros fabricantes.
- La ventana de entrada es fija en 416x416, lo que limita la detección de objetos muy pequeños en imágenes de alta resolución sin preprocesado.
- No se detallan sesgos conocidos, riesgos de alucinación ni limitaciones de idioma (no disponible).
- Las latencias varían hasta en un orden de magnitud entre chipsets (de 0,5 ms a 16,7 ms), por lo que el rendimiento en producción depende críticamente del hardware objetivo.
- Aunque la licencia declarada es MIT, el uso comercial de los pesos concretos está sujeto a las restricciones de distribución indicadas por Qualcomm.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Yolo-v4
- Paper YOLOv4: https://arxiv.org/abs/2004.10934
- Repositorio Qualcomm AI Hub Models (Yolo-v4): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/yolov4
- Implementación base (yolov4-tiny-pytorch): https://github.com/bubbliiiing/yolov4-tiny-pytorch.git
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Registro para Qualcomm AI Hub: https://myaccount.qualcomm.com/signup
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
