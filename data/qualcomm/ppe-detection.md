# qualcomm/PPE-Detection

## Resumen

PPE-Detection (también conocido internamente como Gear Guard Net) es un modelo de detección de objetos en tiempo real desarrollado por Qualcomm para identificar si una persona lleva puesto equipo de protección individual (EPI/PPE) en imágenes. El modelo está diseñado específicamente para ejecutarse en dispositivos con hardware Qualcomm (Snapdragon, Dragonwing, QCS), aprovechando la NPU del chipset para lograr latencias inferiores al milisegundo en inferencia.

Con 6,19 millones de parámetros y una resolución de entrada de 320x192 píxeles, es un modelo compacto orientado a casos de uso de borde (edge) como cámaras de seguridad industrial, dispositivos Android y escenarios de IoT. Qualcomm ha entrenado el modelo sobre un dataset propietario y distribuye pesos pre-exportados en múltiples runtimes (ONNX, QNN_DLC, TFLITE) y precisiones (float, w8a16, w8a8).

Su relevancia radica en la combinación de licencia permisiva (BSD-3-Clause), tamaño reducido (6,23 MB en cuantización w8a8) y latencias sub-milisegundo en NPU, lo que lo hace adecuado para despliegue en producción en dispositivos móviles y embebidos sin necesidad de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal de detección de objetos (arquitectura propietaria de Qualcomm, tipo detector denso) |
| Parametros totales | 6,19 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen 320x192) |
| Tipos de cuantizacion | float, w8a16, w8a8 |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (pre-exportados); PyTorch para exportación personalizada |
| Resolucion de entrada | 320x192 |
| Clases de salida | 2 |
| Tamano del modelo (float) | 23,6 MB |
| Tamano del modelo (w8a16) | 6,65 MB |
| Tamano del modelo (w8a8) | 6,23 MB |
| Tamano del repositorio | 2,4 GB |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura de detección de objetos desarrollada internamente por Qualcomm, optimizada para ejecución en NPU de chipsets Snapdragon y Dragonwing. Con 6,19 millones de parámetros y una entrada de 320x192 píxeles, el diseño prioriza la eficiencia computacional sobre la precisión máxima, buscando inferencia en tiempo real en hardware de bajo consumo. La salida consta de 2 clases, lo que sugiere una tarea binaria de detección (por ejemplo, persona con EPI frente a persona sin EPI, o detección de la persona y del equipo).

El entrenamiento se realizó sobre un dataset propietario de Qualcomm, cuyos detalles (número de tokens, composición, técnicas de aumento de datos, uso de RLHF/DPO) no están disponibles en la información proporcionada. No se documentan innovaciones técnicas específicas como decodificación especulativa o atención lineal, ya que se trata de un modelo de visión y no de un modelo de lenguaje. La compilación y el perfilado del modelo se realizan mediante Qualcomm AI Hub Workbench, que permite exportar con configuraciones personalizadas (pesos ajustados, formas de entrada, dispositivos objetivo).

## Capacidades

- Detección de objetos en tiempo real sobre imágenes, con foco en la verificación de equipo de protección individual (EPI/PPE).
- Clasificación binaria en 2 clases de salida (la naturaleza exacta de las clases no está detallada en la información disponible).
- Inferencia optimizada para NPU de chipsets Qualcomm (Snapdragon 8 Gen 1/3, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, QCS8550, QCS8450, entre otros).
- Ejecución en dispositivos Android y entornos IoT de borde.
- Exportación con configuraciones personalizadas mediante la librería Qualcomm AI Hub Models (pesos ajustados, formas de entrada, runtimes).
- No dispone de soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento (thinking), visión generativa ni audio.

## Casos de uso

- **Monitorización de seguridad industrial en fábricas**: el modelo se integra en cámaras IP o dispositivos de borde para detectar en tiempo real si los operarios llevan casco, chaleco o gafas. Con latencias de 0,5-2 ms en NPU, permite alertas instantáneas sin enviar vídeo a la nube.
- **Control de acceso en obras y plantas**: desplegado en tablets o terminales Android con Snapdragon, verifica el cumplimiento de EPI antes de permitir el acceso a zonas restringidas, con procesamiento local que evita problemas de privacidad y latencia.
- **Vigilancia con drones o robots móviles**: al ser un modelo de 6,23 MB en w8a8, cabe en plataformas embebidas con NPU Qualcomm (Dragonwing, QCS), permitiendo inspección autónoma de infraestructuras.
- **Aplicaciones Android de seguridad laboral**: mediante los assets TFLITE u ONNX pre-exportados, se integra en apps móviles que realizan auditorías de EPI en campo con la cámara del teléfono.
- **Analítica de cumplimiento en vídeo grabado**: procesamiento por lotes de grabaciones de planta para generar informes de cumplimiento de EPI, aprovechando el bajo consumo del modelo en NPU.
- **Integración en pipelines de visión personalizados**: usando la librería Qualcomm AI Hub Models, se puede reentrenar o ajustar el modelo con pesos propios y exportarlo para un chipset concreto, adaptándolo a otras tareas de detección binaria.

## Benchmarks y rendimiento

La model card proporciona métricas de latencia de inferencia y memoria pico por dispositivo y precisión, no benchmarks de precisión (mAP, etc.). Se muestran los datos disponibles:

| Runtime | Precision | Chipset | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 0,553 | 0-54 | NPU |
| ONNX | float | Snapdragon 8 Elite For Galaxy | 0,681 | 0-57 | NPU |
| ONNX | float | Snapdragon X2 Elite | 0,588 | 2-2 | NPU |
| ONNX | float | Snapdragon X Elite | 1,274 | 12-12 | NPU |
| ONNX | float | Snapdragon 8 Gen 3 | 0,863 | 0-69 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 | 2,114 | 1-60 | NPU |
| ONNX | float | Dragonwing IQ-8275 | 1,823 | 1-5 | NPU |
| ONNX | float | Dragonwing QCS8550 (Proxy) | 1,251 | 0-15 | NPU |
| ONNX | float | QCS8450 | 2,114 | 1-60 | NPU |
| ONNX | float | Dragonwing IQ-9075 | 1,719 | 1-4 | NPU |
| ONNX | float | Dragonwing IQ-X7181 | 1,274 | 12-12 | NPU |
| ONNX | float | Dragonwing Q-8750 | 0,681 | 0-57 | NPU |
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 | 0,51 | 1-53 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 6 | 0,653 | 0-45 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite Gen 5 For Galaxy | 0,367 | 0-46 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite For Galaxy | 0,455 | 0-45 | NPU |
| ONNX | w8a16 | Snapdragon X2 Elite | 0,395 | 1-1 | NPU |
| ONNX | w8a16 | Snapdragon X Elite | 0,937 | 6-6 | NPU |
| ONNX | w8a16 | Snapdragon 8 Gen 3 | 0,579 | no disponible | NPU |

No se han publicado resultados de benchmarks de precisión (mAP, precisión/recall) en la información disponible.

## Requisitos de hardware

- **VRAM estimada para inferencia**: el modelo en float ocupa 23,6 MB y en w8a8 6,23 MB; la memoria pico medida en NPU varía entre 1 MB y 69 MB según chipset y precisión.
- **GPU recomendadas**: el modelo está optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, QCS8550, QCS8450, Q-8750). No se especifican GPUs NVIDIA/AMD porque el despliegue objetivo es Qualcomm.
- **¿Cabe en consumer GPU?**: sí, por tamaño (6-24 MB), pero los assets pre-exportados están orientados a NPU Qualcomm; para GPU convencional sería necesario exportar desde PyTorch/ONNX.
- **Opciones de despliegue**: ONNX Runtime (versión 1.30.0), Qualcomm AI Runtime (QAIRT 2.51), TFLite, QNN_DLC; exportación personalizada mediante la librería Qualcomm AI Hub Models.
- **Latencia y throughput**: 0,367-2,114 ms por inferencia en NPU según chipset y precisión (float vs w8a16), lo que equivale a cientos o miles de inferencias por segundo en los chipsets más potentes.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precisión ni de comparativas publicadas en la información proporcionada para establecer una comparación rigurosa con alternativas como YOLO, SSD o EfficientDet. Se ofrece una comparación cualitativa basada en los datos disponibles:

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| PPE-Detection (Qualcomm) | 6,19 M | 320x192 | BSD-3-Clause | Hugging Face + Qualcomm AI Hub | Optimizado para NPU Qualcomm; 2 clases; latencia sub-ms |
| YOLO (variantes) | no disponible en la informacion | variable | GPL/AGPL (según versión) | Amplia | No comparado en la informacion proporcionada |
| SSD MobileNet | no disponible en la informacion | variable | Apache 2.0 (según versión) | Amplia | No comparado en la informacion proporcionada |
| EfficientDet-Lite | no disponible en la informacion | variable | Apache 2.0 | TF Hub | No comparado en la informacion proporcionada |

No se han publicado métricas de precisión (mAP) que permitan una comparación cuantitativa con estos modelos.

## Limitaciones y advertencias

- **Sesgos conocidos**: no disponibles en la información proporcionada; el entrenamiento con dataset propietario puede introducir sesgos no documentados.
- **Riesgo de alucinación**: no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos/negativos en detección; no se publican métricas de precisión.
- **Limitaciones de contexto o idioma**: no aplica (modelo de visión); la resolución de entrada fija de 320x192 limita la detección de objetos pequeños o lejanos.
- **Restricciones de licencia**: BSD-3-Clause permite uso comercial, modificación y redistribución con atribución; no obstante, el dataset de entrenamiento es propietario y no se detalla si existen restricciones adicionales sobre los pesos.
- **Caveats para producción**: el modelo está optimizado para NPU Qualcomm; en otros hardware el rendimiento puede degradarse. Solo 2 clases de salida, lo que limita su aplicación a tareas binarias. No se documentan métricas de precisión ni protocolos de evaluación, lo que dificulta validar su idoneidad en producción sin pruebas propias. El tamaño del repositorio (2,4 GB) incluye múltiples assets exportados, no solo los pesos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/PPE-Detection
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/gear_guard_net
- Repositorio GitHub (Qualcomm AI Hub Models): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/gear_guard_net
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm (web corporativa): https://www.qualcomm.com/
- Qualcomm (Wikipedia): https://en.wikipedia.org/wiki/Qualcomm
