# qualcomm/HFNet

## Resumen

HFNet es un modelo de visión por computador orientado a robótica que extrae simultáneamente puntos clave locales (keypoints), descriptores locales y un descriptor global a partir de una imagen en escala de grises de 640x480. Lo publica Qualcomm en su repositorio de Hugging Face como parte de Qualcomm AI Hub Models, y está basado en la implementación original de HFNet del ETH Zurich (arXiv:1812.03506).

El modelo resuelve el problema de emparejamiento de imágenes y localización visual en pipelines de robótica, realidad aumentada y navegación. Su relevancia radica en que Qualcomm distribuye versiones ya exportadas y optimizadas para ejecutarse en la NPU de chipsets Snapdragon y Dragonwing, con tiempos de inferencia medidos entre 56 y 128 ms según el dispositivo.

Con 33 millones de parámetros y un tamaño de 126 MB en precisión float, es un modelo compacto pensado para despliegue en el borde (edge), no para servidores GPU. La licencia BSD-3-Clause permite uso comercial sin restricciones significativas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional para extracción de características locales y globales (HFNet, basada en la implementación de ethz-asl) |
| Parámetros totales | 33,0 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | Float (ONNX, QNN_DLC, TFLITE); no se documentan variantes cuantizadas en la información disponible |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLITE; modelo fuente hfnet.onnx |
| Resolución de entrada | 640x480 en escala de grises, formato NHWC float32, rango 0..255 |
| Salidas | Descriptor global, keypoints, puntuaciones de keypoints y puntuaciones densas |
| Librería | PyTorch (exportación a ONNX, QNN_DLC y TFLITE) |
| Pipeline | robotics |

## Arquitectura y entrenamiento

HFNet es una red convolucional de doble propósito que, en una sola pasada, produce keypoints, descriptores locales y un descriptor global de la imagen. La implementación de referencia proviene del proyecto ethz-asl/hfnet (arXiv:1812.03506), orientado a sistemas de localización y emparejamiento visual. Qualcomm no documenta en esta ficha los detalles del dataset de entrenamiento, el número de tokens o imágenes, ni si hubo etapas de ajuste fino adicionales sobre el checkpoint original.

La innovación práctica de esta publicación no está en la arquitectura sino en la optimización para hardware Qualcomm: el modelo se compila y perfila con Qualcomm AI Hub Workbench y se distribuye en tres runtimes (ONNX, QNN_DLC y TFLITE) listos para ejecutarse en la NPU de chipsets Snapdragon y Dragonwing. El repositorio de Qualcomm AI Hub Models permite reexportar el modelo con pesos personalizados, formas de entrada distintas y configuraciones de dispositivo y runtime a medida.

## Capacidades

- Extracción de puntos clave locales (keypoints) y sus puntuaciones de confianza.
- Cálculo de descriptores locales por punto clave para emparejamiento entre imágenes.
- Generación de un descriptor global de la imagen para recuperación y localización.
- Producción de mapas de puntuaciones densas.
- Emparejamiento de imágenes y localización visual en pipelines de robótica y RA.
- Ejecución optimizada en NPU de chipsets Qualcomm (Snapdragon y Dragonwing).
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingües; es un modelo puramente de visión.

## Casos de uso

- Localización visual en robótica móvil: el modelo extrae keypoints, descriptores locales y un descriptor global en una sola pasada, lo que permite emparejar la imagen actual de la cámara con un mapa o base de datos de referencia para estimar la pose del robot con baja latencia (56-128 ms según chipset).
- Realidad aumentada en dispositivos móviles: al ejecutarse en la NPU de Snapdragon con tiempos de inferencia de 66-82 ms en gamas 8 Gen 3 y 8 Elite, es adecuado para anclaje visual de contenido AR en tiempo casi real.
- Reconstrucción 3D y SLAM: los keypoints y descriptores locales alimentan pipelines de odometría visual y SLAM, donde el descriptor global sirve para cierre de bucle y recuperación de lugar.
- Navegación de drones y robots de interior: el modelo cabe en 126 MB y se ejecuta en plataformas Dragonwing (IQ-8275, IQ-9075, QCS8550), pensadas para robótica y edge industrial, con consumo de memoria de entre 7 y 316 MB según runtime y chipset.
- Inspección industrial con cámaras fijas: el emparejamiento de imágenes permite detectar desplazamientos o cambios en piezas mediante comparación de descriptores, ejecutándose localmente en el dispositivo sin enviar imágenes a la nube.
- Automoción y sistemas embebidos: la variante QNN_DLC se ha perfilado en el chipset SA8295P (128 ms), orientado a cabina y sistemas de vehículo, lo que facilita integrar localización visual en plataformas automotrices.
- Despliegue en Android e IoT: los tags del modelo incluyen android y bu_iot, y los formatos TFLITE y ONNX permiten integrarlo en aplicaciones móviles y dispositivos IoT con NPU Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (por ejemplo, métricas de emparejamiento o localización) en la información disponible. Sí se publican métricas de rendimiento de inferencia por dispositivo y runtime:

| Runtime | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|
| ONNX | Snapdragon 8 Elite Extreme Gen 6 Mobile | 56,345 | 0 - 199 | NPU |
| ONNX | Snapdragon 8 Elite Gen 6 Mobile | 62,34 | 0 - 190 | NPU |
| ONNX | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 66,673 | 9 - 219 | NPU |
| ONNX | Snapdragon 8 Elite For Galaxy Mobile | 68,523 | 9 - 208 | NPU |
| ONNX | Snapdragon X2 Elite | 68,808 | 16 - 16 | NPU |
| ONNX | Snapdragon 8 Gen 3 Mobile | 81,859 | 0 - 316 | NPU |
| ONNX | Snapdragon 8 Gen 1 Mobile | 118,759 | 0 - 311 | NPU |
| ONNX | Snapdragon X Elite | 122,081 | 67 - 67 | NPU |
| ONNX | Dragonwing IQ-8275 | 101,734 | 8 - 13 | NPU |
| ONNX | Dragonwing IQ-9075 | 123,88 | 9 - 14 | NPU |
| ONNX | Dragonwing QCS8550 (Proxy) | 118,216 | 9 - 11 | NPU |
| ONNX | QCS8450 | 118,759 | 0 - 311 | NPU |
| QNN_DLC | Snapdragon 8 Elite Extreme Gen 6 Mobile | 56,404 | 0 - 197 | NPU |
| QNN_DLC | Snapdragon 8 Elite Gen 6 Mobile | 62,039 | 0 - 186 | NPU |
| QNN_DLC | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 66,799 | 0 - 205 | NPU |
| QNN_DLC | Snapdragon 8 Gen 3 Mobile | 81,774 | 0 - 313 | NPU |
| QNN_DLC | Snapdragon 8 Gen 1 Mobile | 118,176 | 0 - 309 | NPU |
| QNN_DLC | SA8295P | 128,179 | 0 - 197 | NPU |
| TFLITE | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 68,956 | 2 - 217 | NPU |
| TFLITE | Snapdragon 8 Gen 3 Mobile | 82,476 | 4 - 327 | NPU |

## Requisitos de hardware

- Tamaño del modelo en float: 126 MB, con 33,0 M de parámetros.
- Diseñado para ejecutarse en la NPU de chipsets Qualcomm; no se documentan requisitos de VRAM para GPU de servidor.
- Chipsets validados: Snapdragon 8 Elite Gen 5 y Gen 6 (incluidas variantes For Galaxy), Snapdragon 8 Elite, Snapdragon 8 Gen 3, Snapdragon 8 Gen 1, Snapdragon X Elite, Snapdragon X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450 y SA8295P.
- Memoria pico observada: entre 0 y 327 MB según runtime y chipset.
- Latencia observada: entre 56 y 128 ms por inferencia a 640x480 en escala de grises.
- Opciones de despliegue: ONNX Runtime (1.30.0), Qualcomm AI Runtime (QAIRT 2.51) con QNN_DLC, y TFLite.
- No se documenta despliegue en vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Exportación personalizada mediante la librería Qualcomm AI Hub Models (v0.68.0) para pesos ajustados, formas de entrada y configuraciones de dispositivo propias.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Salidas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HFNet (Qualcomm) | 33,0 M | 640x480 grayscale | Descriptor global, keypoints, scores | BSD-3-Clause | ONNX, QNN_DLC, TFLITE |
| HFNet (ethz-asl, referencia) | No disponible en la información | No disponible | Keypoints, descriptores locales y globales | No disponible en la información | Repositorio GitHub ethz-asl/hfnet |
| SuperPoint | No disponible en la información | No disponible | Keypoints y descriptores | No disponible en la información | No disponible en la información |
| D2-Net | No disponible en la información | No disponible | Keypoints y descriptores | No disponible en la información | No disponible en la información |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos alternativos en la información proporcionada, por lo que la comparativa se limita a la disponibilidad de formatos y licencia de HFNet.

## Limitaciones y advertencias

- Modelo de visión: no procesa texto ni lenguaje natural; no debe evaluarse con métricas de LLM.
- Entrada restringida a imágenes en escala de grises de 640x480; no se documenta soporte para otras resoluciones sin reexportar el modelo.
- Los datos de entrenamiento, composición del dataset y posibles sesgos no están documentados en la ficha.
- No se publican métricas de precisión (exactitud de emparejamiento, recall de localización) en la información disponible, solo tiempos de inferencia.
- El rendimiento medido corresponde a la NPU de chipsets Qualcomm; no hay datos de latencia en GPU de servidor ni en CPU.
- La licencia BSD-3-Clause permite uso comercial, pero exige mantener el aviso de copyright y la cláusula de no endorsement.
- El modelo se distribuye como artefactos preexportados; cambios de resolución o de pesos requieren usar la librería de Qualcomm AI Hub Models para reexportar.
- No se documenta cuantización a int8 u otros formatos reducidos; todas las variantes publicadas son float.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/HFNet
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/hfnet
- Repositorio Qualcomm AI Hub Models (HFNet): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/hfnet
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de referencia HFNet (ETH Zurich): https://github.com/ethz-asl/hfnet
- Paper de referencia: https://arxiv.org/abs/1812.03506
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/hfnet/releases/v0.68.0/hfnet-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/hfnet/releases/v0.68.0/hfnet-qnn_dlc-float.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/hfnet/releases/v0.68.0/hfnet-tflite-float.zip
