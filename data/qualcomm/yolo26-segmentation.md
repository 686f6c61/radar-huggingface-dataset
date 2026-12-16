# qualcomm/YOLO26-Segmentation

## Resumen

YOLO26-Segmentation es un modelo de segmentación de instancias en tiempo real derivado de Ultralytics YOLO26, empaquetado y optimizado por Qualcomm para su despliegue en dispositivos con aceleración NPU de la gama Snapdragon y Dragonwing. El modelo predice simultáneamente cajas delimitadoras, máscaras de segmentación y clases de objeto sobre imágenes de entrada de 640x640 píxeles, con 80 clases de salida y un checkpoint base YOLO26N-Seg de 2,7 millones de parámetros.

Qualcomm no distribuye los pesos pre-exportados en el repositorio por restricciones de licencia; en su lugar ofrece la librería `ai-hub-models`, que permite compilar y exportar el modelo con pesos propios, formas de entrada personalizadas y configuraciones de runtime específicas para cada chipset. La relevancia de esta ficha radica en que documenta un caso de despliegue edge de segmentación en tiempo real con latencias inferiores a 4 ms en NPU de gama alta, algo crítico para aplicaciones móviles, automoción y robótica donde no es viable enviar vídeo a la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector/segmentador de una etapa, familia Ultralytics); variante YOLO26N-Seg |
| Parametros totales | 2,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | float (FP), w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de visión; las clases son las 80 de COCO, sin datos de idioma) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (checkpoint), exportación a ONNX y QNN_DLC para runtime Qualcomm |
| Resolucion de entrada | 640x640 |
| Clases de salida | 80 |
| Tamano del modelo | 9,29 MB (float), 5,25 MB (w8a16) |
| Tarea | Segmentación de instancias (cajas + máscaras + clases) |

## Arquitectura y entrenamiento

El modelo pertenece a la familia YOLO26 de Ultralytics, una arquitectura de detección y segmentación de una etapa que produce en una sola pasada cajas delimitadoras, máscaras por instancia y etiquetas de clase. La variante empaquetada aquí es YOLO26N-Seg, la de menor tamaño de la familia (2,7 M de parámetros), pensada para inferencia de baja latencia en dispositivos con recursos limitados. Qualcomm no entrena el modelo desde cero: toma la implementación de referencia de Ultralytics y la compila, perfila y evalúa con Qualcomm AI Hub Workbench para distintos chipsets.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento (número de tokens o imágenes, composición, técnicas de aumento de datos) ni sobre si hubo ajuste fino posterior, RLHF o destilación. Tampoco se documentan innovaciones técnicas específicas de la arquitectura más allá de las propias de la familia YOLO26. La contribución de Qualcomm se centra en la optimización para NPU: exportación a ONNX y QNN_DLC, cuantización w8a16 y perfiles de memoria y latencia por chipset.

## Capacidades

- Segmentación de instancias en tiempo real: devuelve máscaras por objeto además de cajas delimitadoras y clases.
- Detección de objetos con 80 clases (conjunto estándar de COCO, según el número de clases indicado).
- Inferencia de baja latencia en NPU de Qualcomm: entre 1,5 ms y 31,9 ms según chipset y precisión.
- Ejecución en dispositivos móviles y edge (Snapdragon 8 Gen 1 a 8 Elite Gen 6, Dragonwing QCS/IQ).
- Soporte de dos precisiones: float y w8a16, con reducción de tamaño de 9,29 MB a 5,25 MB.
- Exportación configurable: pesos personalizados, formas de entrada personalizadas y selección de dispositivo/runtime mediante `ai-hub-models`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Segmentación en tiempo real en móvil: integración en aplicaciones Android que procesan fotogramas de cámara a 640x640 y necesitan máscaras por objeto con latencias de 2 a 4 ms en NPU de gama alta (Snapdragon 8 Elite Gen 5/6), lo que permite procesar vídeo a 30 fps o más sin saturar la CPU.
- Automoción y ADAS en edge: detección y segmentación de peatones, vehículos y señalización en unidades de cómputo a bordo con chipset Dragonwing; la variante w8a16 reduce el uso de memoria a rangos de 2 a 215 MB según plataforma, adecuado para ECUs con presupuesto de memoria ajustado.
- Robótica y drones: percepción embarcada para evitar obstáculos y delimitar superficies transitables, aprovechando la inferencia sub-10 ms en Snapdragon X Elite/X2 Elite y Dragonwing IQ-8275/IQ-9075.
- Realidad aumentada y vídeo computacional: generación de máscaras de persona y objetos para efectos en tiempo real en gafas o dispositivos XR equipados con Snapdragon X2 Elite, donde la latencia de 2,8 ms en QNN_DLC float deja margen para el resto del pipeline gráfico.
- Control de calidad industrial en edge: inspección visual de piezas en líneas de producción con cámaras conectadas a módulos Dragonwing Q-8750 o Q-7790, usando la máscara para medir áreas y detectar defectos de forma.
- Segmentación en dispositivos IoT de bajo consumo: despliegue en plataformas QCS6490 o Q-6690 con latencias de 23 a 32 ms en w8a16, suficiente para aplicaciones de vigilancia o conteo con cámaras de baja cadencia.
- Ajuste fino y despliegue propio: equipos que necesiten clases específicas pueden reentrenar el checkpoint YOLO26N-Seg y exportarlo con `ai-hub-models` para su chipset objetivo, sin depender de pesos precompilados de Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, mask mAP) en la información disponible. Sí se proporcionan métricas de latencia y memoria por chipset en la model card. Se resumen los casos más representativos:

| Chipset | Runtime | Precisión | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | w8a16 | 1,521 | 2 - 101 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a16 | 2,383 | 6 - 105 |
| Snapdragon 8 Elite Gen 5 For Galaxy | QNN_DLC | float | 1,979 | 0 - 72 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 3,429 | 0 - 170 |
| Snapdragon X2 Elite | ONNX | w8a16 | 2,586 | 3 - 3 |
| Snapdragon X2 Elite | QNN_DLC | float | 2,848 | 0 - 0 |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a16 | 3,749 | 8 - 237 |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 7,63 | 8 - 238 |
| Dragonwing IQ-8275 | ONNX | w8a16 | 5,165 | 6 - 13 |
| Dragonwing QCS6490 | ONNX | w8a16 | 23,23 | 6 - 12 |
| Dragonwing Q-6690 | ONNX | w8a16 | 31,94 | 9 - 211 |

En todos los casos la unidad de cómputo principal es la NPU. La cuantización w8a16 reduce la latencia entre un 15 % y un 45 % respecto a float en los chipsets comparables, y el runtime QNN_DLC ofrece latencias ligeramente menores que ONNX en float.

## Requisitos de hardware

- VRAM/memoria: el modelo ocupa 9,29 MB en float y 5,25 MB en w8a16; la memoria pico durante la inferencia oscila entre 0 y 238 MB según chipset y precisión (rango típico 2-215 MB en w8a16).
- GPU recomendadas: no aplica GPU de escritorio; el modelo está optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1 a 8 Elite Gen 6, Snapdragon X Elite/X2 Elite, Dragonwing QCS6490/QCS8450/QCS8550, IQ-8275/IQ-9075/IQ-X7181, Q-6690/Q-7790/Q-8750).
- Cabe en cualquier dispositivo Qualcomm moderno con NPU; no se documenta soporte para GPU consumer (RTX, etc.) en la información disponible.
- Opciones de despliegue: runtime ONNX y QNN_DLC mediante Qualcomm AI Hub Workbench y la librería `ai-hub-models`; exportación configurable a ONNX y DLC. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un modelo de visión).
- Latencia y throughput: 1,5-4 ms en chipsets de gama alta (Snapdragon 8 Elite Gen 5/6, X2 Elite), 4-8 ms en gama media-alta (8 Gen 3, X Elite, Dragonwing IQ-8275/IQ-9075), y 23-32 ms en plataformas de bajo consumo (QCS6490, Q-6690). El throughput no se publica explícitamente, pero a 1,5 ms por inferencia se superan los 600 fps teóricos en el chipset más rápido.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución | Clases | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO26-Segmentation (Qualcomm) | 2,7 M | 640x640 | 80 | AGPL-3.0 | Pesos no distribuidos; exportación vía `ai-hub-models` |
| YOLOv8-Seg (Ultralytics) | ~3,2 M (n) a ~62 M (x) | 640x640 | 80 | AGPL-3.0 | Pesos públicos en Ultralytics y Hugging Face |
| YOLO11-Seg (Ultralytics) | ~2,6 M (n) a ~62 M (x) | 640x640 | 80 | AGPL-3.0 | Pesos públicos en Ultralytics y Hugging Face |
| Mask R-CNN (detectron2) | ~44 M (ResNet-50 FPN) | variable | 80 | Apache 2.0 / MIT (según implementación) | Pesos públicos |

La ventaja diferencial de la versión de Qualcomm no está en parámetros ni precisión, sino en la optimización para NPU: ofrece perfiles de latencia y memoria medidos en más de 15 chipsets, algo que las versiones genéricas de Ultralytics no incluyen. La contrapartida es que los pesos no se distribuyen y el usuario debe compilarlos con `ai-hub-models`.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos propietarios requiere evaluar cuidadosamente el cumplimiento o negociar una licencia alternativa con Ultralytics.
- Los pesos pre-exportados no se distribuyen en el repositorio por restricciones de licencia; es obligatorio compilar y exportar con `ai-hub-models` antes de usar el modelo.
- Es un modelo de visión sin capacidades de lenguaje, razonamiento, tool calling ni agentes; no debe evaluarse con criterios de LLM.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible, pero al entrenarse sobre clases tipo COCO hereda los sesgos de ese conjunto (predominio de escenas urbanas occidentales, clases desbalanceadas).
- Riesgo de alucinación: no aplica en el sentido de LLM, pero sí existe riesgo de falsos positivos y máscaras imprecisas en objetos ocluidos o de pequeño tamaño, habitual en detectores de una etapa.
- Limitaciones de contexto: la entrada está fijada a 640x640; objetos muy pequeños o escenas de muy alta resolución requerirán redimensionado y pueden perder detalle.
- Restricción de hardware: el rendimiento reportado se ha medido en NPU Qualcomm; en CPU o GPU genéricas las latencias y el consumo serán sustancialmente peores y no están documentados.
- Caveat de producción: los datos de latencia corresponden a perfiles de Qualcomm AI Hub Workbench y pueden variar según versión de runtime, sistema operativo y condiciones térmicas del dispositivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/YOLO26-Segmentation
- Librería Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models
- Implementación de YOLO26-Segmentation en Ultralytics: https://github.com/ultralytics/ultralytics/tree/main/ultralytics/models/yolo/segment
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm (web corporativa): https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
