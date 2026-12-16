# qualcomm/Beit

## Resumen

Beit (Bidirectional Encoder representation from Image Transformers) es un modelo de visión por computador para clasificación de imágenes y uso como backbone en tareas visuales más complejas. Esta ficha corresponde a la distribución de Qualcomm, que publica pesos pre-exportados y optimizados para dispositivos con chipsets Snapdragon y Dragonwing mediante su herramienta Qualcomm AI Hub Workbench.

La implementación original proviene de Microsoft (repositorio unilm) y se basa en el paper arXiv:2106.08254. Qualcomm redistribuye el modelo con 92,0 millones de parámetros, resolución de entrada de 224x224 y checkpoint entrenado sobre ImageNet, en formatos ONNX, QNN_DLC y TFLITE listos para ejecución en NPU.

Su relevancia radica en que permite desplegar un backbone de clasificación de imágenes con latencias de milisegundos en hardware móvil y de borde, con cuantización w8a16 que reduce el tiempo de inferencia aproximadamente a la mitad respecto a float, sin necesidad de compilar el modelo desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer bidireccional (Beit) |
| Parametros totales | 92,0 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch, ONNX, QNN_DLC, TFLITE |
| Tamano del checkpoint (float) | 351 MB |
| Resolucion de entrada | 224x224 |
| Dataset de clasificacion | ImageNet |
| Tamano del repositorio | 20,7 GB |

## Arquitectura y entrenamiento

Beit es un transformer de visión con atención bidireccional sobre parches de imagen, siguiendo el diseño descrito en el paper arXiv:2106.08254. A diferencia de los ViT clásicos, Beit emplea un objetivo de preentrenamiento de predicción de tokens visuales enmascarados (masked image modeling) con un tokenizador de imágenes discreto, lo que permite aprender representaciones visuales de forma auto-supervisada antes del ajuste fino.

El checkpoint distribuido por Qualcomm está ajustado para clasificación sobre ImageNet y se exporta con la librería Qualcomm AI Hub Models (versión v0.69.0). No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset ni si se aplicaron técnicas de RLHF o DPO (no aplicables a un modelo de visión). La innovación destacable en esta distribución es la compilación y perfilado mediante Qualcomm AI Hub Workbench para ejecución en NPU de chipsets Snapdragon y Dragonwing.

## Capacidades

- Clasificación de imágenes sobre las clases de ImageNet.
- Uso como backbone para modelos visuales más complejos (detección, segmentación, etc.) mediante ajuste fino.
- Extracción de representaciones visuales a partir de la salida del encoder.
- Ejecución optimizada en NPU de dispositivos Qualcomm con formatos ONNX, QNN_DLC y TFLITE.
- Soporte de cuantización w8a16 para reducir latencia y huella de memoria.
- Exportación con configuraciones personalizadas (pesos ajustados, formas de entrada, dispositivo y runtime objetivo) mediante la librería Qualcomm AI Hub Models.
- No dispone de capacidades de generación de texto, tool calling, agentes, razonamiento multi-paso ni multilingüismo.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles: el modelo puede ejecutarse en NPU de Snapdragon 8 Elite con latencias de 7,489 ms en float y 2,285 ms en w8a16, adecuado para aplicaciones de cámara en tiempo real.
- Etiquetado automático de fotos en galerías locales: con 351 MB en float y una huella de memoria de hasta 304 MB, cabe en dispositivos de gama alta sin depender de la nube.
- Backbone para modelos de visión personalizados: permite partir de un encoder preentrenado en ImageNet y ajustarlo para detección o segmentación en flujos de borde.
- Control de calidad industrial en dispositivos Dragonwing: la latencia de 6 a 18 ms en chipsets IQ-8275, IQ-9075 o QCS8550 permite inspección visual en línea de producción.
- Clasificación en cámaras inteligentes y wearables: la versión w8a16 reduce el consumo y la memoria (por ejemplo, 95 MB en Snapdragon X Elite) para dispositivos con recursos limitados.
- Prototipado y validación en Qualcomm AI Hub Workbench: permite compilar, perfilar y evaluar el modelo en dispositivos alojados antes de integrarlo en producción.
- Filtrado previo en pipelines de visión: usar el modelo como primera etapa de clasificación para descartar imágenes irrelevantes antes de modelos más costosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. Sí se incluyen métricas de latencia y memoria por dispositivo:

| Runtime | Precision | Chipset | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 7,489 | 0 - 304 | NPU |
| ONNX | float | Snapdragon 8 Elite | 8,402 | 1 - 301 | NPU |
| ONNX | float | Snapdragon X2 Elite | 7,398 | 2 - 2 | NPU |
| ONNX | float | Snapdragon X Elite | 15,258 | 184 - 184 | NPU |
| ONNX | float | Snapdragon 8 Gen 3 | 10,605 | 1 - 445 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 | 13,915 | 1 - 418 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite Gen 5 For Galaxy | 2,285 | 0 - 214 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite | 3,864 | 0 - 312 | NPU |
| ONNX | w8a16 | Snapdragon X2 Elite | 2,549 | 1 - 1 | NPU |
| ONNX | w8a16 | Snapdragon X Elite | 6,702 | 95 - 95 | NPU |
| ONNX | w8a16 | Snapdragon 8 Gen 3 | 4,566 | 0 - 417 | NPU |
| ONNX | w8a16 | Snapdragon 8 Gen 1 | 8,229 | 0 - 420 | NPU |
| ONNX | w8a16 | Dragonwing QCS6490 | 27,205 | 1 - 4 | NPU |
| ONNX | w8a16 | Dragonwing IQ-8275 | 6,011 | 1 - 5 | NPU |
| ONNX | w8a16 | Dragonwing QCS8550 (Proxy) | 6,535 | 0 - 98 | NPU |
| ONNX | w8a16 | Dragonwing IQ-9075 | 6,165 | 1 - 4 | NPU |
| ONNX | w8a16 | Dragonwing Q-8750 | 3,864 | 0 - 312 | NPU |
| ONNX | w8a16 | Dragonwing Q-6690 | 115,71 | 1 - 413 | NPU |

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 351 MB en float para los pesos; la memoria pico medida en dispositivo oscila entre 1 MB y 445 MB según chipset y precisión.
- GPU recomendadas: no aplica; el modelo está optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Gen 1/3, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, QCS8550, QCS8450, QCS6490, Q-8750, Q-6690).
- Cabe en dispositivos móviles y de borde con NPU Qualcomm; no se proporcionan requisitos para GPU de consumo (RTX 4090, etc.) en la información disponible.
- Opciones de despliegue: ONNX Runtime 1.30.0 con QAIRT 2.51, QNN_DLC con QAIRT 2.51, TFLITE con QAIRT 2.51, y la librería Qualcomm AI Hub Models para exportación personalizada.
- Latencia y throughput estimados: entre 2,285 ms (w8a16, Snapdragon 8 Elite Gen 5 For Galaxy) y 115,71 ms (w8a16, Dragonwing Q-6690) por inferencia; en float, entre 4,679 ms y 18,282 ms según dispositivo.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos comparativos con otros backbones de visión (por ejemplo, ViT, DeiT o Swin) en cuanto a precisión, parámetros o licencia. La comparativa se limita a las variantes de precisión del propio modelo:

| Variante | Precision | Parametros | Latencia (Snapdragon 8 Elite) | Memoria pico | Licencia |
|---|---|---|---|---|---|
| Beit ONNX float | float | 92,0 M | 8,402 ms | 1 - 301 MB | BSD-3-Clause |
| Beit ONNX w8a16 | w8a16 | 92,0 M | 3,864 ms | 0 - 312 MB | BSD-3-Clause |
| Beit QNN_DLC float | float | 92,0 M | no disponible | no disponible | BSD-3-Clause |
| Beit QNN_DLC w8a16 | w8a16 | 92,0 M | no disponible | no disponible | BSD-3-Clause |

## Limitaciones y advertencias

- Modelo de visión sin capacidades de lenguaje, razonamiento textual ni generación; no debe evaluarse con benchmarks de texto.
- La precisión de clasificación (top-1/top-5) no se reporta en la información disponible, por lo que no se puede verificar el rendimiento real frente a otros backbones.
- El checkpoint está ajustado a las clases de ImageNet; su uso fuera de ese dominio requiere ajuste fino.
- La cuantización w8a16 puede degradar ligeramente la precisión respecto a float; no se proporcionan métricas de dicha degradación.
- Los pesos están optimizados para NPU Qualcomm; el rendimiento en GPU o CPU de propósito general no está documentado.
- La licencia BSD-3-Clause permite uso comercial con atribución, pero conviene revisar las condiciones de la implementación original de Microsoft y de los assets de Qualcomm.
- El repositorio ocupa 20,7 GB, lo que puede ser un inconveniente para entornos con almacenamiento limitado.
- No se especifican sesgos conocidos ni riesgos de alucinación (no aplican a un clasificador), pero sí los sesgos inherentes al dataset ImageNet.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Beit
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/beit
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio Qualcomm AI Hub Models (Beit): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/beit
- Implementación original de Microsoft (unilm): https://github.com/microsoft/unilm/tree/master/beit
- Paper arXiv: https://arxiv.org/abs/2106.08254
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/beit/releases/v0.69.0/beit-onnx-float.zip
- Descarga ONNX w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/beit/releases/v0.69.0/beit-onnx-w8a16.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/beit/releases/v0.69.0/beit-qnn_dlc-float.zip
- Descarga QNN_DLC w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/beit/releases/v0.69.0/beit-qnn_dlc-w8a16.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/beit/releases/v0.69.0/beit-tflite-float.zip
- Web de Qualcomm: https://www.qualcomm.com/
