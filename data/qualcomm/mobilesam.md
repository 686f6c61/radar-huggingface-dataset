# qualcomm/MobileSam

## Resumen

MobileSam es un modelo de segmentación de imágenes basado en prompts, desarrollado originalmente por Meta (Facebook Research) como una versión reducida de Segment Anything Model (SAM), y redistribuido por Qualcomm como artefactos preexportados y optimizados para dispositivos Snapdragon. El modelo sigue una arquitectura transformer encoder-decoder: un codificador de imágenes genera embeddings y un decodificador ligero opera sobre ellos para producir máscaras de segmentación a partir de prompts de punto o máscara, sin necesidad de entrenamiento adicional.

Qualcomm publica esta versión con ficheros exportados a ONNX, QNN_DLC y TFLITE, listos para ejecutarse en la NPU de chipsets Snapdragon y Dragonwing, con tiempos de inferencia del decodificador entre 2 y 9 ms según el chipset. Es relevante para desarrolladores que necesitan segmentación interactiva en el dispositivo (móvil, automoción, IoT) con un consumo de memoria reducido y sin depender de la nube.

El checkpoint base es `vit_t` (ViT tiny), con un codificador de 6,95 M de parámetros y un decodificador de 6,16 M de parámetros. La resolución de entrada indicada es 720p (720x1280).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (ViT tiny + decodificador ligero de máscaras) |
| Parametros totales | 13,11 M (6,95 M encoder + 6,16 M decoder) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de texto) |
| Tipos de cuantizacion | float (artefactos publicados en precisión float; no se listan variantes cuantizadas) |
| Idiomas soportados | no disponible (modelo de segmentación de imágenes, sin componente de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLITE |
| Resolucion de entrada | 720p (720x1280) |
| Tamano del repo | 2,3 GB |
| Tamano del checkpoint (float) | 26,6 MB encoder + 23,7 MB decoder |
| Pipeline | image-segmentation |

## Arquitectura y entrenamiento

MobileSam es un transformer encoder-decoder para segmentación de imágenes guiada por prompts. El codificador, un ViT tiny (`vit_t`), procesa la imagen de entrada y genera embeddings; el decodificador, ligero (6,16 M de parámetros), toma esos embeddings junto con el prompt (punto o máscara) y produce la máscara de segmentación. Este diseño separa el coste computacional pesado (codificación de la imagen) de la parte interactiva (decodificación), permitiendo múltiples consultas sobre la misma imagen sin recalcular el encoder.

La implementación original procede de Facebook Research (repositorio `segment-anything`, paper arXiv:2306.14289). Qualcomm no publica en esta model card detalles sobre el dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si se aplicó ajuste fino adicional respecto al checkpoint original de MobileSam. Tampoco se documentan innovaciones técnicas propias de Qualcomm más allá de la compilación y perfilado mediante Qualcomm AI Hub Workbench para su ejecución en NPU.

## Capacidades

- Segmentación de imágenes guiada por prompts de punto o de máscara, sin reentrenamiento.
- Segmentación interactiva: el decodificador puede ejecutarse repetidamente sobre los mismos embeddings para refinar la máscara.
- Generación de máscaras de segmentación de objetos en imágenes de resolución 720p.
- Ejecución en dispositivo (on-device) sobre NPU de chipsets Qualcomm Snapdragon y Dragonwing.
- Exportación a múltiples runtimes: ONNX Runtime, QNN (QAIRT) y TFLite.
- No dispone de capacidades de generación de texto, razonamiento, código, matemáticas, visión general (VQA), tool calling ni agentes.
- No se documentan capacidades multilingües ni modo de razonamiento (thinking).

## Casos de uso

- Segmentación interactiva en aplicaciones móviles de edición de fotos: el usuario toca un objeto y el decodificador genera la máscara en 2-9 ms en NPU, lo que permite selección en tiempo real con retroalimentación inmediata.
- Recorte automático de sujetos en apps de cámara: el codificador se ejecuta una vez por imagen y el decodificador responde a los prompts del usuario, reduciendo el coste frente a reejecutar un modelo de segmentación completo.
- Automoción (chipsets SA8650P, SA8255P, SA8295P): segmentación de objetos en flujos de cámara para funciones de asistencia a la conducción, con latencias de decodificador de 6-8 ms.
- Realidad aumentada en dispositivos Snapdragon: separación de primer plano y fondo para superponer elementos virtuales, aprovechando la NPU y el bajo consumo de memoria (hasta ~200 MB de pico según chipset).
- Herramientas de anotación de datasets: generación asistida de máscaras para etiquetado rápido de imágenes, donde el anotador aporta puntos y el modelo propone la máscara.
- Segmentación en dispositivos IoT y edge (Dragonwing IQ-8275, IQ-9075, Q-8750): procesamiento local de imágenes sin enviar datos a la nube, con tiempos de decodificador de 2,9-6,3 ms.
- Integración en pipelines de visión por computador con ONNX Runtime: uso del artefacto ONNX float en servidores o dispositivos con runtime compatible, sin necesidad de herramientas específicas de Qualcomm.

## Benchmarks y rendimiento

La model card no publica métricas de calidad de segmentación (mIoU, Dice, etc.) sobre datasets estándar. Sí publica tiempos de inferencia del decodificador y memoria pico por chipset y runtime. Se muestran los valores representativos:

| Runtime | Chipset | Tiempo inferencia decoder (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|
| ONNX | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 2,542 | 0-213 | NPU |
| ONNX | Snapdragon 8 Elite Extreme Gen 6 Mobile | 2,077 | 4-106 | NPU |
| ONNX | Snapdragon X2 Elite | 2,62 | 4-4 | NPU |
| ONNX | Snapdragon X Elite | 5,913 | 11-11 | NPU |
| QNN_DLC | Snapdragon 8 Elite Extreme Gen 6 Mobile | 2,047 | 0-87 | NPU |
| QNN_DLC | Snapdragon 8 Gen 1 Mobile | 8,938 | 0-210 | NPU |
| QNN_DLC | Qualcomm SA8295P | 8,406 | 0-185 | NPU |
| TFLITE | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 2,147 | 0-184 | NPU |
| TFLITE | Snapdragon 8 Gen 1 Mobile | 7,053 | 0-211 | NPU |

No se han publicado resultados de benchmarks de calidad (mIoU, precisión de máscara) en la información disponible. Los datos de la tabla corresponden únicamente al decodificador; no se incluyen tiempos del codificador en el extracto disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: los artefactos float ocupan 26,6 MB (encoder) y 23,7 MB (decoder); la memoria pico reportada en NPU varía entre 0 y 219 MB según chipset y runtime.
- GPU recomendadas: no aplica; el modelo está optimizado para NPU de Qualcomm. Para ejecución en GPU convencional sería necesario usar el checkpoint PyTorch original o el artefacto ONNX en un runtime compatible.
- Cabe en dispositivos móviles y edge con NPU Qualcomm; no se documenta su ejecución en GPU de consumo (RTX 4090, etc.) en esta model card.
- Opciones de despliegue: ONNX Runtime 1.28.0 (artefacto ONNX), QAIRT 2.51 (QNN_DLC y TFLITE), Qualcomm AI Hub Workbench y la librería `ai-hub-models` para exportación con configuraciones personalizadas.
- Latencia estimada: decodificador entre ~2,0 ms (Snapdragon 8 Elite Extreme Gen 6) y ~8,9 ms (Snapdragon 8 Gen 1) en NPU; no se proporciona throughput del codificador ni latencia extremo a extremo.
- Memoria pico: hasta ~219 MB en Snapdragon 8 Elite Gen 6 Mobile (ONNX) y ~211 MB en Snapdragon 8 Gen 1 (ONNX/TFLITE).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MobileSam (Qualcomm) | 13,11 M (6,95 M encoder + 6,16 M decoder) | 720p (720x1280) | Apache 2.0 | Hugging Face + Qualcomm AI Hub | Artefactos ONNX, QNN_DLC, TFLITE para NPU Qualcomm |
| SAM (Meta, ViT-B/L/H) | 91 M - 636 M (encoder ViT-B/L/H) | 1024x1024 típico | Apache 2.0 | Repositorio oficial de Meta | Mayor calidad y coste computacional; no orientado a móvil |
| MobileSam (original, Meta) | ~9,78 M (ViT tiny) | 1024x1024 típico | Apache 2.0 | GitHub facebookresearch/segment-anything | Checkpoint de referencia; sin artefactos NPU preexportados |

Los datos de parámetros de SAM y MobileSam original no aparecen en la información proporcionada; se indican como referencia de categoría y deben verificarse en sus respectivas fuentes. No se dispone de comparativas de calidad (mIoU) en la información disponible.

## Limitaciones y advertencias

- No se publican métricas de calidad de segmentación (mIoU, precisión) en la model card; no es posible evaluar su rendimiento frente a SAM completo sin pruebas propias.
- El modelo está optimizado para NPU Qualcomm; su uso en GPU o CPU convencional requiere exportación o conversión adicional.
- La resolución de entrada indicada es 720p (720x1280); no se documenta el comportamiento con otras resoluciones o relaciones de aspecto.
- No se documenta el dataset de entrenamiento ni posibles sesgos en la segmentación de determinadas categorías de objetos, demografías o escenas.
- Riesgo de máscaras imprecisas en objetos con bordes ambiguos, oclusiones o escenas de baja calidad, inherente a los modelos de segmentación guiada por prompts.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar las condiciones de los artefactos preexportados y de Qualcomm AI Hub para despliegue en producción.
- No dispone de capacidades de texto, razonamiento ni multilingües; no es adecuado para tareas fuera de la segmentación de imágenes.
- Los tiempos de inferencia publicados corresponden solo al decodificador; el coste del codificador no se detalla en el extracto disponible.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MobileSam
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/mobilesam
- Repositorio ai-hub-models (MobileSam): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/mobilesam
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación original de Segment Anything (Meta): https://github.com/facebookresearch/segment-anything
- Paper MobileSam: https://arxiv.org/abs/2306.14289
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/mobilesam/releases/v0.70.0/mobilesam-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/mobilesam/releases/v0.70.0/mobilesam-qnn_dlc-float.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/mobilesam/releases/v0.70.0/mobilesam-tflite-float.zip
