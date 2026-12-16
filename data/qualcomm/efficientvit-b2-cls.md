# qualcomm/EfficientViT-b2-cls

## Resumen

EfficientViT-b2-cls es un modelo de clasificación de imágenes basado en la arquitectura EfficientViT, publicado por Qualcomm en su catálogo Qualcomm AI Hub Models. Clasifica imágenes del dataset ImageNet y también puede emplearse como backbone para construir modelos más complejos en tareas específicas. La versión alojada en Hugging Face no es un checkpoint entrenable en PyTorch sin más, sino un repositorio de artefactos pre-exportados y optimizados para ejecutarse en dispositivos Qualcomm (Snapdragon y Dragonwing), con runtimes ONNX, QNN_DLC y TFLite.

El modelo tiene 24,3 millones de parámetros y un checkpoint de 92,9 MB en precisión float, con una resolución de entrada de 224x224. Su relevancia radica en el despliegue en el borde: en NPU de Snapdragon 8 Elite Gen 5 la inferencia ronda los 2,3 ms en float y 2,0 ms en w8a16, lo que lo hace apto para clasificación en tiempo real en móviles y plataformas embebidas.

La licencia es BSD-3-Clause, permisiva para uso comercial, y el repositorio incluye pesos exportados listos para desplegar, además de la librería `ai-hub-models` para reexportar con configuraciones personalizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | EfficientViT (vision transformer eficiente), variante b2 |
| Parametros totales | 24,3 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (clasificación de imágenes, sin componente de texto) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLite (artefactos pre-exportados); checkpoint PyTorch en el repo |

## Arquitectura y entrenamiento

EfficientViT es una familia de vision transformers diseñada para reducir el coste computacional manteniendo precisión en clasificación. La variante b2 corresponde al checkpoint entrenado sobre ImageNet que se distribuye en este repositorio. La model card no detalla el número de tokens de entrenamiento, la composición del dataset más allá de ImageNet, ni si hubo fases de ajuste fino con RLHF/DPO (no aplica en un clasificador de imágenes).

La innovación relevante de este repositorio no está en el entrenamiento, sino en la cadena de exportación y perfilado de Qualcomm: los artefactos se compilan con Qualcomm AI Hub Workbench (QAIRT 2.51) para ejecutarse en NPU, y se ofrecen variantes float y w8a16 para distintos chipsets. La librería `ai-hub-models` permite reexportar con pesos ajustados, formas de entrada personalizadas y configuraciones de dispositivo/runtime.

## Capacidades

- Clasificación de imágenes de ImageNet (1.000 clases) a resolución 224x224.
- Uso como backbone de extracción de características para modelos de visión posteriores (detección, segmentación, clasificación fine-tuned).
- Ejecución en tiempo real en NPU de dispositivos Qualcomm, con latencias de 1,9 a 5,4 ms según chipset en float.
- Soporte de cuantización w8a16 para reducir huella de memoria y latencia en NPU.
- Exportación a ONNX, QNN_DLC y TFLite para distintos runtimes.
- No dispone de generación de texto, tool calling, agentes ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en tiempo real en móviles: el modelo se ejecuta en NPU de Snapdragon en torno a 2-5 ms por imagen, adecuado para previsualización de cámara o filtrado de fotos en el dispositivo.
- Backbone para modelos de visión personalizados: se puede reexportar con pesos fine-tuned usando `ai-hub-models` y usarlo como extractor de características en pipelines de detección o segmentación.
- Etiquetado automático en galerías locales: clasificación offline de fotos en el dispositivo sin enviar datos a la nube, aprovechando la licencia BSD-3-Clause para uso comercial.
- Control de calidad en líneas de producción embebidas: clasificación de piezas o productos en plataformas Dragonwing con latencias de 3-5 ms y memoria pico inferior a 200 MB.
- Filtrado previo en sistemas de visión por computador: descarte rápido de imágenes irrelevantes antes de pasar a modelos más pesados, reduciendo coste computacional en el borde.
- Prototipado en Qualcomm AI Hub: uso del modelo como referencia para validar el flujo de compilación, perfilado y despliegue en distintos chipsets antes de incorporar modelos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. La model card solo incluye métricas de rendimiento de inferencia por chipset y runtime:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 1,936 | 1 - 74 | NPU |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 2,014 | 0 - 73 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 2,366 | 0 - 75 | NPU |
| Snapdragon X2 Elite | ONNX | float | 2,461 | 2 - 2 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 2,609 | 0 - 74 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 3,224 | 0 - 150 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 5,426 | 0 - 146 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 2,024 | 0 - 122 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a16 | 3,004 | 0 - 163 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 5,205 | 0 - 174 | NPU |
| Dragonwing QCS6490 | ONNX | w8a16 | 10,33 | 1 - 4 | NPU |

## Requisitos de hardware

- VRAM/RAM de inferencia: el checkpoint float ocupa 92,9 MB; la memoria pico medida en NPU va de 1 MB a 174 MB según chipset y precisión.
- GPU recomendadas: no aplica; el modelo está optimizado para NPU de Qualcomm. No hay datos de rendimiento en A100, H100 ni RTX 4090.
- Cabe en hardware de consumo: sí, en móviles y plataformas con Snapdragon o Dragonwing; no hay datos para GPUs de escritorio.
- Opciones de despliegue: ONNX Runtime, Qualcomm QAIRT/QNN, TFLite, y la librería `ai-hub-models` para exportación personalizada. No se menciona soporte de vLLM, llama.cpp ni Ollama (no aplica a un clasificador de imágenes).
- Latencia y throughput: 1,9-5,4 ms por imagen en float y 2,0-10,3 ms en w8a16 según chipset, en NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| EfficientViT-b2-cls (este) | 24,3 M | imagen 224x224 | BSD-3-Clause | Hugging Face + Qualcomm AI Hub |
| EfficientViT (variantes b0-b3, CVHub520) | no disponible en la información | imagen 224x224 | no disponible en la información | GitHub CVHub520 |
| Otros clasificadores de ImageNet | no disponible | no disponible | no disponible | no disponible |

La información proporcionada solo permite comparar con la implementación de referencia de EfficientViT en CVHub520, sin datos de parámetros ni licencia de las otras variantes.

## Limitaciones y advertencias

- El repositorio contiene artefactos optimizados para dispositivos Qualcomm; no es un checkpoint PyTorch estándar listo para entrenamiento en GPU genérica.
- No se publican métricas de precisión (top-1/top-5) en la información disponible, por lo que no se puede evaluar su calidad frente a otros clasificadores.
- Entrada fija de 224x224; no se documentan resoluciones alternativas en la model card.
- Clasificación limitada a las 1.000 clases de ImageNet; para otras taxonomías requiere fine-tuning y reexportación.
- Riesgo de sesgos heredados del dataset ImageNet (representación de clases, sesgos de etiquetado).
- La cuantización w8a16 puede degradar ligeramente la precisión respecto a float; no se aportan datos de esa degradación.
- Licencia BSD-3-Clause permisiva para uso comercial, con obligación de mantener el aviso de copyright y la cláusula de no endoso.
- El tamaño del repo (5,2 GB) incluye múltiples artefactos exportados, no solo los pesos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/EfficientViT-b2-cls
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/efficientvit_b2_cls
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio ai-hub-models: https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/efficientvit_b2_cls
- Implementación de referencia EfficientViT: https://github.com/CVHub520/efficientvit
- Paper EfficientViT (arXiv): https://arxiv.org/abs/2205.14756
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/efficientvit_b2_cls/releases/v0.69.0/efficientvit_b2_cls-onnx-float.zip
- Descarga ONNX w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/efficientvit_b2_cls/releases/v0.69.0/efficientvit_b2_cls-onnx-w8a16.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/efficientvit_b2_cls/releases/v0.69.0/efficientvit_b2_cls-qnn_dlc-float.zip
- Descarga QNN_DLC w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/efficientvit_b2_cls/releases/v0.69.0/efficientvit_b2_cls-qnn_dlc-w8a16.zip
- Descarga TFLite float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/efficientvit_b2_cls/releases/v0.69.0/efficientvit_b2_cls-tflite-float.zip
- Qualcomm (web corporativa): https://www.qualcomm.com/
- Qualcomm (Wikipedia): https://en.wikipedia.org/wiki/Qualcomm
