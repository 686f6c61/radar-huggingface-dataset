# qualcomm/MobileSam

## Resumen

MobileSam es una versión optimizada del modelo Segment Anything (SAM) para dispositivos Qualcomm, publicada por Qualcomm en su repositorio de Hugging Face. Se trata de un modelo de segmentación de imágenes basado en una arquitectura transformer encoder-decoder en la que un encoder ViT-Tiny genera embeddings de la imagen y un decoder ligero opera sobre esos embeddings para producir máscaras a partir de indicaciones (prompts) de puntos o cajas. Permite segmentar objetos sin entrenamiento adicional, lo que lo convierte en una herramienta de segmentación zero-shot.

La relevancia de esta ficha radica en que no es el modelo original de Meta, sino una exportación precompilada y optimizada por Qualcomm para ejecutarse en sus chips (Snapdragon, Dragonwing, SA/QCS), con formatos ONNX, QNN_DLC y TFLITE y ejecución en NPU. El encoder tiene 6,95 M de parámetros y el decoder 6,16 M, con una resolución de entrada de 720p (720x1280) y un tamaño total de pesos de aproximadamente 50 MB en precisión float. Es un modelo pensado para despliegue en el borde (edge), no para servidores de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ViT-Tiny en el encoder, decoder ligero basado en prompts) |
| Parametros totales | 13,11 M (6,95 M encoder + 6,16 M decoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica; resolución de entrada 720p (720x1280) |
| Tipos de cuantizacion | Float (los assets publicados son float; se puede exportar con configuraciones personalizadas) |
| Idiomas soportados | No disponible (modelo de visión, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

MobileSam sigue el esquema de Segment Anything: un encoder de imagen (ViT-Tiny, 6,95 M de parámetros) que produce embeddings de la imagen y un decoder (6,16 M de parámetros) que recibe indicaciones de punto o máscara y genera la segmentación. El checkpoint indicado en la model card es `vit_t`. La resolución de entrada es 720p (720x1280). El modelo base proviene de la implementación de MobileSam referenciada en el repositorio de Segment Anything de Facebook Research.

No se dispone en la información proporcionada de datos sobre el número de tokens o imágenes de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF/DPO (no aplicables a un modelo de segmentación). Tampoco se documentan innovaciones técnicas adicionales más allá de la optimización para NPU de Qualcomm y la exportación a formatos ONNX, QNN_DLC y TFLITE mediante Qualcomm AI Hub Models.

## Capacidades

- Segmentación de imágenes zero-shot mediante indicaciones de puntos o cajas, sin entrenamiento adicional.
- Generación de embeddings de imagen con el encoder y segmentación basada en máscaras con el decoder.
- Ejecución optimizada en NPU de chips Qualcomm (Snapdragon, Dragonwing, SA/QCS).
- Exportación a ONNX, QNN_DLC y TFLITE para despliegue en el borde.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión descriptiva, tool calling, agentes ni multilingüismo.
- No dispone de modo de razonamiento (thinking mode), audio ni otras modalidades.

## Casos de uso

- Segmentación interactiva en aplicaciones móviles: el usuario toca un punto sobre una foto y el modelo devuelve la máscara del objeto; el decoder tarda entre 2 y 9 ms en NPU según el chipset, lo que permite respuesta en tiempo real en el dispositivo.
- Edición de fotos en smartphones: recorte automático de sujetos u objetos para fondos, filtros o composiciones, aprovechando la ejecución en NPU sin enviar imágenes a la nube.
- Realidad aumentada: segmentación de objetos en el flujo de cámara para superponer elementos virtuales, con latencia de milisegundos en chips Snapdragon 8 Elite y X Elite.
- Automatización de inspección visual en el borde: segmentación de defectos o piezas en cámaras industriales conectadas a dispositivos Dragonwing o SA/QCS, con el modelo ejecutándose localmente.
- Segmentación en vehículos: separación de objetos en imágenes de cámara para sistemas de asistencia, aprovechando chips SA8295P o SA8650P con NPU.
- Prototipado de pipelines de visión en Python: uso de los assets ONNX o TFLITE para integrar segmentación por prompts en aplicaciones de escritorio o servidor ligero sin GPU dedicada.
- Investigación en segmentación zero-shot: comparación de resultados con SAM original usando el checkpoint `vit_t` y la resolución 720p como referencia reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (mIoU, Dice, etc.) en la información disponible. La model card solo incluye métricas de rendimiento de inferencia por chipset y runtime. Se muestran a continuación algunos valores representativos del decoder:

| Modelo | Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|---|
| decoder | ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 2,542 | 0 - 213 | NPU |
| decoder | ONNX | float | Snapdragon X2 Elite | 2,62 | 4 - 4 | NPU |
| decoder | ONNX | float | Snapdragon X Elite | 5,913 | 11 - 11 | NPU |
| decoder | QNN_DLC | float | Snapdragon 8 Elite Gen 5 For Galaxy | 2,526 | 0 - 204 | NPU |
| decoder | QNN_DLC | float | Snapdragon 8 Gen 3 Mobile | 3,702 | 4 - 221 | NPU |
| decoder | QNN_DLC | float | Snapdragon 8 Gen 1 Mobile | 8,938 | 0 - 210 | NPU |
| decoder | TFLITE | float | Snapdragon 8 Elite Gen 5 For Galaxy | 2,147 | 0 - 184 | NPU |

No se proporcionan métricas de rendimiento del encoder en el extracto disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; los pesos en float ocupan aproximadamente 50 MB (23,7 MB decoder + 26,6 MB encoder), por lo que cabe en memoria de dispositivos móviles y sistemas embebidos.
- GPU recomendadas: no se documentan GPU de escritorio; el modelo está optimizado para NPU de chips Qualcomm (Snapdragon 8 Elite, 8 Gen 3, 8 Gen 1, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, SA8650P, SA8255P, SA8295P, QCS8450, QCS8550).
- Cabe en GPU consumer: no se especifica; al ser un modelo de ~50 MB en float, podría ejecutarse en cualquier GPU consumer vía ONNX Runtime, aunque no es el objetivo declarado.
- Opciones de despliegue: ONNX Runtime 1.28.0, QAIRT 2.51 (QNN_DLC y TFLITE), Qualcomm AI Hub Models para exportación personalizada.
- Latencia y throughput estimados: decoder entre 2,047 ms y 8,938 ms según chipset y runtime (datos de la tabla de rendimiento); no se proporcionan cifras del encoder ni throughput.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MobileSam (Qualcomm) | 13,11 M (6,95 M + 6,16 M) | 720p (720x1280) | Inferencia decoder 2-9 ms en NPU Qualcomm | Apache 2.0 | Hugging Face, Qualcomm AI Hub |
| Segment Anything (SAM) original | No disponible en la información | No disponible | No disponible | No disponible | No disponible |
| MobileSam base (Facebook Research) | No disponible en la información | No disponible | No disponible | No disponible | GitHub facebookresearch/segment-anything |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto, rendimiento o licencia de las alternativas.

## Limitaciones y advertencias

- Modelo de segmentación de imágenes; no procesa texto, audio ni otras modalidades.
- No se documentan sesgos conocidos ni tasas de alucinación en la información disponible.
- La resolución de entrada está fijada en 720p (720x1280); no se especifican otras resoluciones soportadas por defecto.
- Los assets publicados están en precisión float; no se ofrecen variantes cuantizadas en el repositorio, aunque se permite exportar con configuraciones personalizadas.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base MobileSam y de Segment Anything de Facebook Research, ya que la model card no detalla la cadena de licencias.
- El modelo está optimizado para NPU de Qualcomm; el rendimiento en otras plataformas (GPU NVIDIA, CPU) no está documentado.
- No se proporcionan métricas de calidad de segmentación (mIoU, Dice) en la información disponible, por lo que no se puede evaluar su precisión frente a SAM original sin pruebas propias.
- El tamaño del repositorio (2,3 GB) es mucho mayor que los pesos float (~50 MB), probablemente por incluir assets adicionales; conviene revisar el contenido antes de descargarlo.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MobileSam
- Qualcomm AI Hub (MobileSam): https://aihub.qualcomm.com/models/mobilesam
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/mobilesam
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación base de Segment Anything (Facebook Research): https://github.com/facebookresearch/segment-anything
- Paper MobileSam (arXiv:2306.14289): https://arxiv.org/abs/2306.14289
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/mobilesam/releases/v0.69.0/mobilesam-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/mobilesam/releases/v0.69.0/mobilesam-qnn_dlc-float.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/mobilesam/releases/v0.69.0/mobilesam-tflite-float.zip
