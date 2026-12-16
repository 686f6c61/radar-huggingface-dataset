# qualcomm/YOLOv8-OBB

## Resumen

YOLOv8-OBB es una exportación optimizada para dispositivos Qualcomm del detector de objetos Ultralytics YOLOv8 en su variante OBB (oriented bounding boxes), que predice cajas delimitadoras orientadas y clases de objetos en una imagen. El modelo está pensado para detectar objetos que no están alineados con los ejes de la imagen, como imagery aérea, texto inclinado o vehículos en vistas cenitales. Lo publica Qualcomm dentro de su iniciativa Qualcomm AI Hub Models, que compila, perfila y evalúa modelos para ejecutarse en la NPU de chips Snapdragon y Dragonwing.

El repositorio no contiene pesos pre-exportados: por restricciones de licencia, el autor distribuye únicamente la configuración y las herramientas para que el usuario compile y exporte el modelo con sus propios pesos, formas de entrada y dispositivo objetivo mediante la librería Python `qai-hub-models`. El checkpoint de referencia es YOLOv8-N-OBB (variante nano), con una resolución de entrada de 640x640 y un tamaño en float de 12,1 MB, que baja a unos 3,5 MB en cuantizaciones de 8 bits.

Su relevancia actual radica en que demuestra el flujo de despliegue de detección orientada en el borde (edge): inferencias de 0,65 a 3,8 ms en NPU según chipset y precisión, con consumo de memoria en el rango de decenas a ~200 MB, lo que habilita aplicaciones de visión en tiempo real en móviles, IoT industrial y plataformas embebidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8 (detector de una etapa basado en CNN), variante OBB con cabeza de cajas orientadas |
| Parametros totales | no disponible (checkpoint YOLOv8-N-OBB, tamaño en float 12,1 MB) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 640x640) |
| Tipos de cuantizacion | float, w8a16, w8a8, w8a8_mixed_int16 |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | no se distribuyen pesos pre-exportados; exportación vía Qualcomm AI Hub Models (runtime ONNX en los perfiles publicados) |

## Arquitectura y entrenamiento

YOLOv8-OBB es un detector de objetos de una etapa de la familia Ultralytics YOLOv8, adaptado para predecir cajas delimitadoras orientadas (OBB) en lugar de cajas alineadas con los ejes. La arquitectura sigue el esquema backbone-neck-head de YOLOv8, con una cabeza específica que regresa el ángulo de orientación además de las coordenadas y la clase. La implementación de referencia está en el repositorio de Ultralytics (`ultralytics/models/yolo/obb`).

No se dispone de información sobre el número de tokens, la composición del dataset de entrenamiento ni sobre si se aplicaron técnicas de ajuste como RLHF o DPO, ya que no son aplicables a un detector de visión y la model card no los detalla. La innovación destacable de este repositorio no está en el entrenamiento, sino en el pipeline de despliegue: Qualcomm AI Hub Workbench compila, perfila y evalúa el modelo para NPU de chips Snapdragon y Dragonwing, con soporte de cuantización w8a16, w8a8 y w8a8_mixed_int16, y permite exportar con pesos propios, formas de entrada personalizadas y configuraciones de dispositivo y runtime a medida.

## Capacidades

- Detección de objetos con cajas delimitadoras orientadas (OBB) y clasificación de clase en imágenes.
- Diseñado específicamente para objetos no alineados con los ejes: imagery aérea, texto inclinado, vehículos en vistas cenitales.
- Inferencia en tiempo real en NPU de dispositivos Qualcomm (móvil, IoT industrial, plataformas Dragonwing).
- Soporte de múltiples precisiones de cuantización (float, w8a16, w8a8, w8a8_mixed_int16) para equilibrar latencia y memoria.
- Exportación personalizable: pesos fine-tuned, formas de entrada propias y configuración de dispositivo/runtime.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni multilingües.

## Casos de uso

- Detección de vehículos y embarcaciones en imagery aérea o de dron: el modelo predice cajas orientadas, lo que permite estimar rumbo y dimensiones reales de objetos que aparecen rotados en la imagen; su latencia de milisegundos en NPU lo hace apto para procesado a bordo.
- Lectura de texto inclinado en escenas reales: la cabeza OBB delimita líneas de texto rotadas, útil como etapa previa a un OCR en aplicaciones de captura documental en móvil.
- Inspección industrial en el borde: detección de piezas o defectos orientados en cadenas de producción con cámaras fijas, ejecutando el modelo en plataformas Dragonwing o Snapdragon con consumo de memoria inferior a 200 MB.
- Robótica móvil y AGVs: localización de objetos y obstáculos con orientación para planificación de agarre o navegación, aprovechando la inferencia de 1-4 ms en chips Snapdragon 8 Gen 3 o superiores.
- Analítica de retail y aforo: conteo y seguimiento de personas u objetos en vistas cenitales de cámaras de techo, donde las cajas alineadas pierden precisión.
- Visión embebida en IoT (tag `bu_iot`): despliegue en dispositivos Qualcomm QCS6490, QCS8450 o IQ-8275 para monitorización continua con presupuesto de memoria muy reducido (5-10 MB en varios chipsets).
- Prototipado y ajuste fino: uso de la librería `qai-hub-models` para exportar checkpoints propios fine-tuned con YOLOv8-OBB y perfilar su rendimiento antes de llevarlos a producción.

## Benchmarks y rendimiento

La model card no publica métricas de precisión (mAP u otras) sobre datasets de detección. Sí publica tiempos de inferencia y rangos de memoria pico por chipset y precisión en runtime ONNX sobre NPU. Extracto representativo:

| Chipset | Precision | Inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | float | 3,233 | 0 - 172 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | w8a16 | 2,035 | 1 - 81 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | w8a8 | 0,65 | 5 - 60 |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | w8a16 | 1,219 | 2 - 78 |
| Snapdragon 8 Gen 3 Mobile | float | 4,141 | 1 - 191 |
| Snapdragon 8 Gen 3 Mobile | w8a8 | 1,037 | 0 - 73 |
| Snapdragon X Elite | float | 6,206 | 5 - 5 |
| Snapdragon X Elite | w8a8 | 1,611 | 1 - 1 |
| Dragonwing IQ-8275 | w8a8 | 1,457 | 1 - 6 |
| Dragonwing QCS6490 | w8a8 | 4,851 | 5 - 9 |

No se han publicado resultados de benchmarks de precisión (mAP, recall, etc.) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el modelo en float ocupa 12,1 MB de pesos; en w8a16, 3,55 MB; en w8a8, 3,53 MB; en w8a8_mixed_int16, 3,62 MB. Los rangos de memoria pico medidos en NPU van de 1 MB a ~202 MB según chipset y precisión.
- GPU recomendadas: el repositorio está orientado a NPU de Qualcomm (Snapdragon 8 Gen 1/3/4/6/Elite, Snapdragon X Elite/X2 Elite, Dragonwing QCS6490/QCS8550/QCS8450, IQ-8275/IQ-9075/IQ-X7181, Q-6690/Q-7790/Q-8750). No se publican perfiles para GPU NVIDIA/AMD.
- Cabe en hardware de consumo: sí, en móviles y portátiles con Snapdragon; no hay datos para GPUs de consumo estándar.
- Opciones de despliegue: Qualcomm AI Hub Models (`qai-hub-models`) para compilar y exportar; runtime ONNX en los perfiles publicados; Qualcomm AI Hub Workbench para perfilado en dispositivo alojado. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un detector de visión).
- Latencia y throughput: inferencias de 0,65-3,8 ms en chipsets de gama alta con cuantización de 8 bits; hasta ~27,7 ms en chipsets de gama baja (Dragonwing Q-6690 en w8a16). No se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Tipo | Entrada | Licencia | Distribución | Notas |
|---|---|---|---|---|---|
| YOLOv8-OBB (Qualcomm) | Detector OBB, YOLOv8-N | 640x640 | AGPL-3.0 | Sin pesos pre-exportados; exportación vía qai-hub-models | Optimizado para NPU Qualcomm |
| Ultralytics YOLOv8-OBB (original) | Detector OBB, YOLOv8-N/S/M/L/X | Configurable | AGPL-3.0 | Pesos disponibles en Ultralytics | Referencia de la implementación |
| YOLOv8 (detección estándar) | Detector de cajas alineadas | 640x640 | AGPL-3.0 | Pesos disponibles | No predice orientación |
| YOLO11-OBB (Ultralytics) | Detector OBB, generación posterior | Configurable | AGPL-3.0 | Pesos disponibles | Alternativa más reciente de la misma familia |

No se dispone de datos de benchmarks de precisión para comparar numéricamente el rendimiento entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso en productos propietarios o servicios en red requiere revisión legal y, en muchos casos, liberar el código derivado.
- No se distribuyen pesos pre-exportados por restricciones de licencia; es necesario compilar y exportar con la librería de Qualcomm, lo que añade fricción al despliegue.
- Modelo de visión sin capacidades de lenguaje: no sirve para tareas de texto, razonamiento o agentes.
- No hay métricas de precisión publicadas (mAP, recall) en la ficha; el rendimiento en una aplicación concreta debe validarse con datos propios.
- Los perfiles de rendimiento están atados a chipsets Qualcomm y runtime ONNX; el rendimiento en GPU de otro fabricante no está caracterizado.
- El checkpoint de referencia es la variante nano (YOLOv8-N-OBB), con menor capacidad que las variantes S/M/L/X de YOLOv8; para escenas complejas puede requerir fine-tuning o una variante mayor.
- El modelo está entrenado para detección OBB; su comportamiento en objetos alineados o en dominios muy distintos al de entrenamiento no está documentado.
- Riesgo de alucinación de detecciones en escenas fuera de distribución: como todo detector, puede producir falsos positivos y cajas mal orientadas sin datos de calibración publicados.
- Los tiempos de inferencia publicados corresponden a entradas de 640x640; formas de entrada personalizadas requieren recompilación y reprofilado.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/YOLOv8-OBB
- Repositorio Qualcomm AI Hub Models (YOLOv8-OBB): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/yolov8_obb
- Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación original Ultralytics YOLOv8-OBB: https://github.com/ultralytics/ultralytics/tree/main/ultralytics/models/yolo/obb
- Qualcomm (empresa): https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
