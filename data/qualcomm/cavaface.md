# qualcomm/CavaFace

## Resumen

CavaFace es un modelo de reconocimiento facial basado en PyTorch, empaquetado y optimizado por Qualcomm para su despliegue en dispositivos con chipsets Snapdragon y Dragonwing. No es un modelo de lenguaje, sino un extractor de embeddings faciales orientado a tareas de verificación e identificación de identidad. La implementación original procede del repositorio CavaFace de cavalleria, y esta versión ha sido compilada, perfilada y exportada mediante Qualcomm AI Hub Workbench para ejecutarse sobre la NPU de los SoC de la compañía.

El modelo trabaja con una resolución de entrada de 112x112 píxeles y cuenta con 65,5 millones de parámetros, con un checkpoint en precisión float de aproximadamente 250 MB. Se distribuye en tres formatos listos para producción (ONNX, QNN_DLC y TFLITE), todos en precisión float y compatibles con QAIRT 2.51.

Su relevancia actual radica en que ofrece latencias de inferencia del orden de 2 a 7 milisegundos en la NPU de dispositivos móviles y de borde, lo que lo hace adecuado para reconocimiento facial en tiempo real embebido. La licencia MIT facilita su integración comercial, aunque debe tenerse en cuenta que la ficha de Hugging Face lo etiqueta como `object-detection` cuando en realidad realiza reconocimiento facial mediante embeddings.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal profunda para reconocimiento facial (IR_SE_100, según el checkpoint) |
| Parámetros totales | 65,5 M |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | float (los assets publicados son float; no se listan variantes cuantizadas) |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC, TFLITE; checkpoint original `.pt` (PyTorch) |

## Arquitectura y entrenamiento

El modelo se basa en la implementación CavaFace, un framework de entrenamiento de reconocimiento facial. El checkpoint indicado en la model card es `IR_SE_100_Combined_Epoch_24.pt`, lo que sugiere una red de tipo ResNet con módulo SE (Squeeze-and-Excitation) y 100 capas, entrenada durante al menos 24 épocas sobre un conjunto combinado de datos faciales. La salida del modelo es un embedding facial que se compara mediante similitud (por ejemplo, distancia coseno) para verificación e identificación.

No se detalla en la información disponible el volumen de tokens ni la composición exacta del dataset de entrenamiento, ni si se aplicaron técnicas de RLHF o DPO (no aplicables a este tipo de modelo). La innovación principal de esta versión no está en la arquitectura, sino en el pipeline de exportación y optimización de Qualcomm AI Hub, que compila el modelo para ejecutarse en la NPU con latencias muy bajas y un consumo de memoria acotado.

## Capacidades

- Extracción de embeddings faciales para verificación (1:1) e identificación (1:N).
- Reconocimiento facial en tiempo real sobre imagen de entrada de 112x112.
- Ejecución acelerada en NPU de chipsets Snapdragon y Dragonwing.
- Exportación a ONNX, QNN_DLC y TFLITE para distintos runtimes.
- Personalización mediante reexportación con pesos ajustados, formas de entrada y configuraciones de dispositivo propias a través de la librería Qualcomm AI Hub Models.
- No soporta generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Desbloqueo facial en dispositivos móviles: el modelo genera un embedding en pocos milisegundos sobre la NPU (2,0-2,6 ms en Snapdragon 8 Elite Gen 5/6), lo que permite autenticación biométrica ágil y con bajo consumo.
- Control de acceso físico en edificios: se compara el embedding de la cámara con una base de identidades registradas; la latencia inferior a 8 ms en chipsets de borde (QCS8450, IQ-8275) hace viable un flujo continuo de verificación.
- Verificación de identidad en kioscos o terminales de punto de venta: la licencia MIT y los formatos TFLITE/ONNX permiten integrar el modelo en aplicaciones Android y Linux embebido sin restricciones comerciales.
- Sistemas de videovigilancia con identificación en el borde: al ejecutarse en NPU con rangos de memoria de 0 a 388 MB según chipset, se puede desplegar en cámaras inteligentes y gateways sin depender de la nube.
- Automoción y sistemas de acceso al vehículo: los chipsets SA7255P y SA8295P listados en la tabla de rendimiento están orientados a cabina, lo que permite reconocimiento del conductor o de ocupantes.
- Autenticación en aplicaciones de banca o servicios financieros móviles: el modelo puede embeberse en la app para verificación local, reduciendo el envío de datos biométricos a servidores.
- Reexportación para dominios específicos: equipos que necesiten ajustar el reconocimiento a un conjunto propio de identidades pueden recompilar con pesos personalizados usando la librería de Qualcomm AI Hub Models.

## Benchmarks y rendimiento

La model card proporciona latencias de inferencia por chipset y runtime (precisión float). Se muestran los valores más representativos:

| Chipset | Runtime | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | QNN_DLC | 1,978 | 0 - 86 | NPU |
| Snapdragon 8 Elite Gen 6 | QNN_DLC | 2,046 | 0 - 85 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy | QNN_DLC | 2,247 | 0 - 87 | NPU |
| Snapdragon X2 Elite | ONNX | 2,277 | 1 - 1 | NPU |
| Snapdragon 8 Gen 3 | ONNX | 3,194 | 0 - 145 | NPU |
| Snapdragon 8 Gen 1 | ONNX | 7,104 | 0 - 228 | NPU |
| Qualcomm QCS8450 | ONNX | 7,104 | 0 - 228 | NPU |
| Qualcomm Dragonwing IQ-9075 | QNN_DLC | 6,540 | 0 - 2 | NPU |
| Qualcomm SA7255P | QNN_DLC | 24,647 | 0 - 84 | NPU |
| Qualcomm SA8295P | QNN_DLC | 7,810 | 0 - 193 | NPU |

No se han publicado resultados de benchmarks de precisión (por ejemplo, accuracy en LFW o MegaFace) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo ocupa unos 250 MB en float y la memoria pico medida en NPU varía entre 0 y 388 MB según chipset.
- GPU recomendadas: no se indican GPU de escritorio; el modelo está optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1/3/Elite, Snapdragon X Elite/X2 Elite, Dragonwing IQ-8275/IQ-9075/IQ-X7181/Q-8750, QCS8450, SA7255P, SA8295P).
- Cabe en dispositivos de consumo: sí, en móviles y portátiles con los chipsets Snapdragon listados; no se documenta soporte para GPU de consumo tipo RTX.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLITE; exportación personalizada mediante la librería Qualcomm AI Hub Models.
- Latencia y throughput: latencias de 2,0 a 7,5 ms en la mayoría de chipsets modernos y de hasta 24,6 ms en el SA7255P; el throughput no se especifica explícitamente en la información disponible.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros modelos de reconocimiento facial (como ArcFace, CosFace o FaceNet) con parámetros, contexto y rendimiento comparables. Por tanto, la comparativa se indica como no disponible.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| CavaFace (Qualcomm) | 65,5 M | no aplica | MIT | Hugging Face + Qualcomm AI Hub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo está etiquetado en Hugging Face como `object-detection`, lo que puede inducir a error sobre su función real (reconocimiento facial mediante embeddings).
- No se documentan en la información disponible métricas de precisión, sesgos demográficos ni tasas de falsos positivos/negativos; es imprescindible validar el modelo con datos propios antes de usarlo en producción.
- El reconocimiento facial conlleva riesgos éticos y legales (privacidad, consentimiento, regulación biométrica); la licencia MIT no exime del cumplimiento normativo aplicable.
- El modelo está optimizado exclusivamente para hardware Qualcomm; su rendimiento en otras plataformas no está documentado.
- La resolución de entrada está fijada en 112x112, lo que limita el detalle disponible para rostros pequeños o muy lejanos en la imagen.
- No se especifican los idiomas ni la composición demográfica del dataset de entrenamiento, por lo que el sesgo es desconocido.
- Los assets publicados son únicamente en precisión float; no se listan variantes cuantizadas que reduzcan aún más el consumo de memoria.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/CavaFace
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/cavaface
- Repositorio Qualcomm AI Hub Models (CavaFace): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/cavaface
- Implementación original CavaFace: https://github.com/cavalleria/cavaface
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/cavaface/releases/v0.68.0/cavaface-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/cavaface/releases/v0.68.0/cavaface-qnn_dlc-float.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/cavaface/releases/v0.68.0/cavaface-tflite-float.zip
- Qualcomm (corporativo): https://www.qualcomm.com/
