# qualcomm/PSPNet

## Resumen

PSPNet (Pyramid Scene Parsing Network) es un modelo de segmentación semántica de imágenes desarrollado originalmente para comprensión de escenas, y esta ficha corresponde a la versión optimizada y exportada por Qualcomm para su despliegue en dispositivos con chipsets Snapdragon y Dragonwing. El modelo aplica módulos de pyramid pooling para agregar contexto global a múltiples escalas, lo que mejora la delimitación de regiones en escenas complejas frente a arquitecturas de segmentación puramente locales.

El repositorio de Hugging Face `qualcomm/PSPNet` no contiene el modelo en formato de pesos estándar (safetensors o GGUF), sino artefactos pre-exportados (ONNX, QNN_DLC y TFLITE) listos para ejecutarse en la NPU de dispositivos Qualcomm mediante el runtime QAIRT. El checkpoint de referencia es `pspnet101_ade20k.pth`, con 65,7 millones de parámetros y una resolución de entrada de 473x473 píxeles.

Es relevante ahora porque permite desplegar segmentación semántica en el borde (móvil, automoción, IoT industrial) con latencias del orden de 300 a 1400 ms según el chipset, sin necesidad de GPU dedicada, y con licencia MIT para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | PSPNet (Pyramid Scene Parsing Network), red convolucional con modulo de pyramid pooling |
| Parametros totales | 65,7 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 1x3x473x473) |
| Tipos de cuantizacion | float (unica precision publicada en los artefactos pre-exportados) |
| Idiomas soportados | no disponible (modelo de vision, sin componente de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (artefactos pre-exportados); checkpoint original `pspnet101_ade20k.pth` |

## Arquitectura y entrenamiento

PSPNet es una red convolucional de segmentación semántica que introduce un módulo de pyramid pooling tras el backbone para capturar contexto global mediante pooling a varias escalas y posterior fusión de características. El checkpoint incluido, `pspnet101_ade20k.pth`, corresponde a un backbone ResNet-101 entrenado sobre el conjunto de datos ADE20K, orientado a segmentación de escenas con clases de interior y exterior.

La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de ajuste fino adicionales (RLHF/DPO no aplican a un modelo de visión). La innovación técnica destacable en esta distribución es la exportación optimizada para NPU de Qualcomm mediante Qualcomm AI Hub Workbench y el runtime QAIRT 2.51, con artefactos compilados para ejecución en chipsets Snapdragon y Dragonwing.

## Capacidades

- Segmentación semántica de imágenes a nivel de píxel sobre escenas (clases ADE20K).
- Comprensión de contexto global mediante pyramid pooling a múltiples escalas.
- Inferencia en NPU de dispositivos Qualcomm (móvil, automoción, IoT industrial).
- Exportación con configuraciones personalizadas (pesos ajustados, formas de entrada propias, dispositivo y runtime objetivo) mediante la librería `ai-hub-models`.
- Ejecución en tres runtimes: ONNX Runtime, QNN_DLC (QAIRT) y TFLITE.
- No dispone de generación de texto, tool calling, capacidades de agente, multilingüismo ni modos de razonamiento.

## Casos de uso

- Segmentación de escenas en automoción: el modelo puede clasificar píxeles de la imagen de cámara en clases de escena (carretera, vehículos, vegetación, edificios) con latencias de 329 a 961 ms en chipsets como Snapdragon 8 Elite Extreme Gen 6 o SA8295P, adecuado para asistencia a la conducción en el borde.
- Procesamiento de imagen en móvil: integración en aplicaciones Android mediante TFLITE u ONNX para segmentación de fondos, recorte de sujetos o mejora de fotografía, aprovechando la NPU del Snapdragon 8 Elite (554-667 ms).
- Visión industrial en IoT: uso en Qualcomm Dragonwing IQ-8275 o IQ-9075 (846-955 ms, con picos de memoria de 61-163 MB) para inspección de piezas o detección de defectos en línea de producción.
- Análisis de escenas en robótica y drones: segmentación de entorno con entrada de 473x473 píxeles para planificación de navegación en dispositivos embebidos con NPU Qualcomm.
- Prototipado y evaluación en Qualcomm AI Hub Workbench: perfilado de latencia y memoria en dispositivos alojados antes de decidir el despliegue en producción.
- Personalización con pesos ajustados: reentrenamiento del checkpoint sobre un dataset propio (por ejemplo, clases específicas de un dominio industrial) y exportación con formas de entrada y runtime a medida mediante `ai-hub-models`.
- Segmentación de imágenes médicas o agrícolas en dispositivos de borde: el modelo base ADE20K sirve como punto de partida para ajuste fino en dominios con requisitos de privacidad que impiden enviar imágenes a la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (mIoU, accuracy) en la información disponible. La model card únicamente proporciona métricas de rendimiento de inferencia por chipset y runtime:

| Runtime | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|
| QNN_DLC | Snapdragon 8 Elite Extreme Gen 6 Mobile | 328,984 | 0 - 1181 | NPU |
| QNN_DLC | Snapdragon X2 Elite | 345,18 | 0 - 0 | NPU |
| QNN_DLC | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 347,158 | 0 - 1142 | NPU |
| QNN_DLC | Snapdragon 8 Elite For Galaxy Mobile | 408,448 | 0 - 1075 | NPU |
| QNN_DLC | Qualcomm Dragonwing Q-8750 | 408,448 | 0 - 1075 | NPU |
| QNN_DLC | Snapdragon 8 Elite Gen 6 Mobile | 560,311 | 0 - 1124 | NPU |
| ONNX | Snapdragon 8 Elite Extreme Gen 6 Mobile | 372,308 | 275 - 1525 | NPU |
| ONNX | Snapdragon X2 Elite | 549,737 | 528 - 528 | NPU |
| ONNX | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 571,265 | 134 - 1778 | NPU |
| ONNX | Snapdragon 8 Gen 1 Mobile | 1266,165 | 116 - 769 | NPU |
| TFLITE | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 554,411 | 128 - 1821 | NPU |
| TFLITE | Snapdragon 8 Gen 1 Mobile | 1450,914 | 108 - 1032 | NPU |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido de GPU; el modelo ocupa 251 MB en float y los picos de memoria en dispositivo varían entre 0 y 1821 MB según chipset y runtime.
- GPU recomendadas: no aplica; el objetivo son NPU de Qualcomm (Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8450, QCS8550, SA8295P).
- Cabe en consumer GPU: no está orientado a GPU de escritorio; los artefactos publicados son para NPU Qualcomm. No se proporcionan datos de ejecución en RTX 4090, A100 o H100.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLITE; exportación personalizada con la librería `ai-hub-models` v0.70.0.
- Latencia y throughput estimados: 329-1451 ms por inferencia según chipset y runtime; el mejor caso es QNN_DLC en Snapdragon 8 Elite Extreme Gen 6 (328,984 ms). No se publica throughput por segundo.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de calidad del modelo en la información proporcionada, por lo que la comparación se limita a características estructurales frente a alternativas de segmentación semántica de propósito general.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| PSPNet (qualcomm/PSPNet) | 65,7 M | 473x473 | MIT | Artefactos ONNX, QNN_DLC, TFLITE para NPU Qualcomm |
| DeepLabV3+ | no disponible en la informacion | no disponible | no disponible | no disponible |
| SegFormer | no disponible en la informacion | no disponible | no disponible | no disponible |
| U-Net | no disponible en la informacion | no disponible | no disponible | no disponible |

No se han proporcionado datos comparativos de mIoU ni de latencia frente a estos modelos, por lo que no es posible establecer una comparación de rendimiento rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la model card; al estar entrenado sobre ADE20K, el modelo refleja la distribución de clases y escenas de ese dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto; en segmentación, el riesgo es la asignación errónea de clases en píxeles ambiguos o fuera de la distribución de entrenamiento.
- Limitaciones de contexto o idioma: entrada fija de 473x473 píxeles en la configuración por defecto; no hay componente lingüístico ni multilingüe.
- Restricciones de licencia: licencia MIT, permite uso comercial con atribución y sin garantía; el checkpoint original `pspnet101_ade20k.pth` procede de ADE20K, cuyos términos de uso deben verificarse por separado.
- Caveats para producción: los artefactos están compilados para QAIRT 2.51 y ONNX Runtime 1.30.0; versiones distintas de runtime pueden requerir reexportación. La precisión publicada es únicamente float, sin variantes cuantizadas (INT8/INT4) en los enlaces de descarga. Los picos de memoria en algunos chipsets alcanzan 1821 MB, lo que puede ser restrictivo en dispositivos con memoria limitada. El repositorio tiene un tamaño de 1,5 GB y solo 4 descargas y 1 like en el momento de la consulta, lo que indica una adopción muy baja y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/PSPNet
- Qualcomm AI Hub - PSPNet: https://aihub.qualcomm.com/models/pspnet
- Repositorio GitHub ai-hub-models (PSPNet): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/pspnet
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/pspnet/releases/v0.70.0/pspnet-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/pspnet/releases/v0.70.0/pspnet-qnn_dlc-float.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/pspnet/releases/v0.70.0/pspnet-tflite-float.zip
- Imagen de demostracion: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/pspnet/web-assets/model_demo.png
- Qualcomm (web corporativa): https://www.qualcomm.com/
- Qualcomm en Wikipedia: https://en.wikipedia.org/wiki/Qualcomm
