# qualcomm/SESR-M5

## Resumen

SESR-M5 es un modelo de superresolución de imágenes (image-to-image) desarrollado por Qualcomm y publicado en Hugging Face como parte de su catálogo Qualcomm AI Hub Models. Implementa la arquitectura SESR (Super Efficient Super Resolution, referencia arXiv:2103.09404) y está orientado a la mejora de resolución de imágenes en dispositivos Qualcomm (móviles con Snapdragon, plataformas Dragonwing y QCS). Con solo 343K parámetros y un checkpoint de 1,32 MB en float (395 KB en cuantización w8a8), está diseñado para ejecutarse en la NPU con latencias inferiores a 1 ms en los chipsets más recientes.

El modelo no es un LLM: es una red convolucional compacta de reescalado de imagen que recibe entradas de 128x128 píxeles y produce una imagen ampliada (el checkpoint se denomina `sesr_m5_3x_checkpoint`, lo que sugiere un factor de escala 3x, aunque el factor exacto no se detalla explícitamente en la información disponible). Su relevancia radica en que Qualcomm distribuye artefactos pre-exportados (ONNX, QNN_DLC y TFLITE, en precisión float y w8a8) listos para despliegue en NPU, junto con métricas de rendimiento por chipset.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SESR (red convolucional de superresolución, arXiv:2103.09404) |
| Parametros totales | 343K |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de imagen, entrada 128x128) |
| Tipos de cuantizacion | float y w8a8 (entero de 8 bits para pesos y activaciones) |
| Idiomas soportados | no disponible (modelo de imagen, no lingüístico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (checkpoint), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

SESR-M5 se basa en la arquitectura SESR (Super Efficient Super Resolution), una red convolucional ligera diseñada para superresolución de imágenes con un coste computacional muy reducido. El modelo cuenta con 343K parámetros y un tamaño de checkpoint de 1,32 MB en float, lo que lo sitúa en la categoría de modelos extremadamente compactos para despliegue en dispositivos con recursos limitados. La implementación de referencia se encuentra en el repositorio `quic/aimet-model-zoo` de Qualcomm.

No se dispone en la información proporcionada de detalles sobre el conjunto de datos de entrenamiento, el número de tokens o imágenes procesadas, ni sobre si se emplearon técnicas de ajuste como RLHF o DPO (no aplicables a un modelo de superresolución). Tampoco se detalla la innovación técnica concreta de SESR más allá de su eficiencia paramétrica y su optimización para NPU de Qualcomm mediante el flujo de compilación de Qualcomm AI Hub Workbench.

## Capacidades

- Superresolución de imágenes: ampliación de imágenes de entrada de 128x128 píxeles (checkpoint `sesr_m5_3x_checkpoint`).
- Procesamiento image-to-image optimizado para ejecución en NPU de chipsets Qualcomm.
- Ejecución en precisión float y cuantización w8a8 con artefactos pre-exportados.
- Compatibilidad con múltiples runtimes: ONNX Runtime, QNN_DLC (Qualcomm AI Runtime) y TFLite.
- Exportación con configuraciones personalizadas (pesos ajustados, formas de entrada personalizadas, dispositivo y runtime objetivo) mediante la librería Qualcomm AI Hub Models.
- No soporta generación de texto, razonamiento, código, tool calling, agentes ni capacidades multilingües (es un modelo exclusivamente de imagen).

## Casos de uso

- Mejora de miniaturas en galerías móviles: el modelo puede ampliar imágenes de 128x128 a mayor resolución en la NPU del dispositivo con latencias inferiores a 1 ms en Snapdragon 8 Elite Gen 6, lo que permite generar vistas previas nítidas sin coste perceptible para el usuario.
- Procesamiento de imágenes en cámaras de bajo coste: en plataformas Dragonwing o QCS con recursos limitados, SESR-M5 permite reescalar capturas de sensores de baja resolución antes de mostrarlas o almacenarlas, con un consumo de memoria de entre 2 y 47 MB según el chipset.
- Superresolución en aplicaciones de visión por computador en el borde: como preprocesado para modelos de detección o clasificación que requieren entradas de mayor resolución, ejecutándose en la NPU sin sobrecargar la CPU.
- Optimización de contenido en dispositivos IoT con Qualcomm QCS6490 o QCS8550: ampliación de imágenes de vigilancia o sensores industriales antes de su transmisión, reduciendo el ancho de banda necesario.
- Integración en pipelines de imagen en Android: mediante los artefactos TFLITE u ONNX, el modelo puede incorporarse a aplicaciones Android que necesiten reescalado eficiente sin depender de la nube.
- Prototipado y evaluación en Qualcomm AI Hub Workbench: los desarrolladores pueden compilar, perfilar y evaluar el modelo en dispositivos alojados para medir latencia y memoria antes de desplegarlo en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de imagen (PSNR, SSIM) en la información disponible. Sí se proporcionan métricas de rendimiento de inferencia por chipset:

| Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Gen 6 Mobile | 0,834 | 0 - 28 | NPU |
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 0,835 | 0 - 28 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 0,964 | 0 - 27 | NPU |
| ONNX | float | Snapdragon 8 Elite For Galaxy Mobile | 1,107 | 0 - 27 | NPU |
| ONNX | float | Snapdragon X2 Elite | 1,118 | 8 - 8 | NPU |
| ONNX | float | Snapdragon 8 Gen 3 Mobile | 1,383 | 0 - 40 | NPU |
| ONNX | float | Snapdragon X Elite | 1,977 | 8 - 8 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 Mobile | 2,899 | 0 - 45 | NPU |
| ONNX | w8a8 | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 0,363 | 0 - 29 | NPU |
| ONNX | w8a8 | Snapdragon 8 Elite For Galaxy Mobile | 0,409 | 0 - 28 | NPU |
| ONNX | w8a8 | Snapdragon X2 Elite | 0,382 | 3 - 3 | NPU |
| ONNX | w8a8 | Snapdragon 8 Gen 3 Mobile | 0,53 | 0 - 40 | NPU |
| ONNX | w8a8 | Snapdragon X Elite | 0,775 | 3 - 3 | NPU |
| ONNX | w8a8 | Snapdragon 8 Gen 1 Mobile | 1,001 | 1 - 47 | NPU |
| ONNX | w8a8 | Qualcomm Dragonwing QCS6490 | 2,866 | 0 - 3 | NPU |
| ONNX | w8a8 | Qualcomm Dragonwing Q-6690 | 7,609 | 2 - 140 | NPU |
| ONNX | w8a8 | Qualcomm Dragonwing Q-7790 | 0,986 | 0 - 135 | NPU |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo ocupa 1,32 MB en float y 395 KB en w8a8, con un pico de memoria en dispositivo de entre 2 y 140 MB según el chipset y la precisión.
- GPU recomendadas: no está orientado a GPU de escritorio; está optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, QCS6490, QCS8450, QCS8550, Q-6690, Q-7790, Q-8750).
- Cabe en dispositivos móviles y de borde con NPU Qualcomm; no se documenta ejecución en GPU consumer (RTX 4090, etc.).
- Opciones de despliegue: ONNX Runtime 1.30.0, Qualcomm AI Runtime (QAIRT 2.51) con QNN_DLC, TFLite, y la librería Qualcomm AI Hub Models para exportación personalizada.
- Latencia y throughput estimados: entre 0,363 ms (w8a8 en Snapdragon 8 Elite Gen 5) y 7,609 ms (w8a8 en Dragonwing Q-6690) por inferencia de 128x128, según los datos de la model card.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos sobre modelos comparables de superresolución ligera (como ESPCN, FSRCNN o EDSR) que permitan una comparativa cuantitativa fiable. Los datos disponibles se limitan a las métricas de rendimiento por chipset de SESR-M5 frente a sí mismo en distintas configuraciones de precisión y hardware.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| SESR-M5 (Qualcomm) | 343K | 128x128 | BSD-3-Clause | Hugging Face, Qualcomm AI Hub |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo exclusivamente de imagen: no procesa texto, código ni lenguaje natural; no tiene capacidades de razonamiento, tool calling ni agentes.
- Entrada fija de 128x128 píxeles según la model card; no se documenta soporte para resoluciones mayores sin configuración personalizada.
- El factor de escala exacto no se especifica de forma explícita en la información disponible (el checkpoint se denomina `sesr_m5_3x_checkpoint`).
- No se han publicado métricas de calidad de imagen (PSNR, SSIM) que permitan evaluar la fidelidad de la superresolución.
- Optimizado para NPU de Qualcomm: el rendimiento en GPU o CPU de propósito general no está documentado.
- Riesgo de artefactos propios de la superresolución en imágenes con texturas finas o texto, no cuantificado en la información disponible.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; revisar los términos completos antes de producción.
- La cuantización w8a8 reduce el tamaño a 395 KB y mejora la latencia, pero puede degradar la calidad de imagen respecto a float; no se documenta la magnitud de esa degradación.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/SESR-M5
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/sesr_m5
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio Qualcomm AI Hub Models (SESR-M5): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/sesr_m5
- Implementación de referencia en AIMET Model Zoo: https://github.com/quic/aimet-model-zoo/tree/develop/aimet_zoo_torch/sesr
- Paper de referencia (arXiv:2103.09404): https://arxiv.org/abs/2103.09404
- Web de Qualcomm: https://www.qualcomm.com/
