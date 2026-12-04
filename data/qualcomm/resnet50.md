# qualcomm/ResNet50

## Resumen

ResNet50 es una red neuronal convolucional (CNN) de tipo residual presentada originalmente por Kaiming He et al. en 2015 (paper arXiv:1512.03385) para clasificación de imágenes sobre ImageNet. Esta ficha concreta corresponde a la versión publicada por Qualcomm en Hugging Face (`qualcomm/ResNet50`), que no es un modelo nuevo sino una reempaquetadura del ResNet50 de torchvision pre-exportada y optimizada para ejecutarse en la NPU de dispositivos con chipsets Qualcomm Snapdragon y Dragonwing.

El modelo clasifica imágenes de 224x224 píxeles en las 1000 clases de ImageNet y también puede emplearse como backbone convolucional para tareas downstream (detección, segmentación, embeddings visuales). Qualcomm distribuye pesos en varios formatos (ONNX float y w8a8, QNN_DLC, TFLITE) junto con métricas de latencia medidas en hardware real mediante Qualcomm AI Hub Workbench.

Su relevancia actual es práctica: demuestra el flujo de despliegue de un modelo clásico de visión en NPU móvil con cuantización entera de 8 bits, alcanzando latencias inferiores a 1 ms por inferencia en los chipsets más recientes. No es un modelo de lenguaje: no genera texto ni soporta contexto conversacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (ResNet50, 50 capas con bloques bottleneck) |
| Parametros totales | 25,5 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224) |
| Tipos de cuantizacion | float y w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (no procesa lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (float y w8a8) |

## Arquitectura y entrenamiento

ResNet50 es una red convolucional con 50 capas organizadas en cuatro etapas de bloques residuales tipo bottleneck (conexiones skip para mitigar el desvanecimiento del gradiente). Recibe tensores de 224x224x3 y produce un vector de 1000 logits correspondientes a las clases de ImageNet. El checkpoint incluido es el de ImageNet distribuido con torchvision; Qualcomm no ha reentrenado los pesos, solo los ha compilado y optimizado para sus runtimes.

La innovación de esta publicación no está en el entrenamiento sino en el pipeline de exportación: Qualcomm AI Hub Models compila el grafo a QNN (Qualcomm Neural Network), lo perfila y lo evalúa en dispositivos reales. Se ofrecen variantes en precisión float y en cuantización w8a8 (entera de 8 bits en pesos y activaciones), esta última reduciendo el tamaño de 97,4 MB a 25,1 MB y aproximadamente duplicando el throughput en NPU.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet a resolución 224x224.
- Uso como backbone convolucional para modelos downstream (extracción de features visuales).
- Ejecución en NPU de chipsets Qualcomm (Snapdragon 8 Gen 1/3, 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, QCS6490, QCS8450, QCS8550, entre otros).
- Inferencia en precisión float o cuantizada w8a8.
- Exportación personalizada con pesos fine-tuned o formas de entrada propias mediante la librería AI Hub Models.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües.

## Casos de uso

- Clasificación de imágenes en tiempo real en móvil: con latencias de 0,5-1,2 ms en NPU de Snapdragon 8 Elite, permite etiquetar fotogramas de cámara a decenas o cientos de FPS sin cargar la CPU.
- Preprocesado visual en asistentes de cámara: el modelo actúa como filtro rápido para decidir qué escenas requieren un modelo mayor, reduciendo consumo energético en el dispositivo.
- Backbone para detección o segmentación on-device: se puede recortar la cabeza de clasificación y añadir cabezas ligeras para tareas específicas, exportando el conjunto con AI Hub Models.
- Moderación de contenido visual en aplicaciones Android: clasificación de categorías genéricas de ImageNet como primera pasada antes de un clasificador especializado.
- Indexación y búsqueda de fotos en el dispositivo: extracción de embeddings visuales para agrupar o buscar imágenes sin enviar datos a la nube.
- Prototipado de pipelines de visión en hardware Qualcomm: usar los assets pre-exportados para validar latencia y consumo antes de invertir en un modelo propio.
- Benchmark de referencia en evaluación de NPU: comparar el rendimiento de distintos chipsets con una carga estándar y reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. La model card sí incluye métricas de latencia por dispositivo, de las que se resume una selección:

| Chipset | Runtime | Precision | Inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,915 | 0-51 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 1,075 | 0-52 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a8 | 0,545 | 0-57 |
| Snapdragon X2 Elite | ONNX | float | 0,965 | 2-2 |
| Snapdragon X2 Elite | ONNX | w8a8 | 0,412 | 1-1 |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 1,434 | 0-82 |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a8 | 0,674 | 0-89 |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a8 | 1,053 | 0-91 |
| Dragonwing IQ-8275 | ONNX | w8a8 | 0,897 | 0-5 |
| Dragonwing IQ-9075 | ONNX | float | 2,828 | 1-5 |

La cuantización w8a8 reduce la latencia aproximadamente a la mitad en la mayoría de plataformas, con un incremento moderado de memoria pico en algunos casos.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque |
|---|---|---|---|---|
| ResNet50 (qualcomm) | 25,5 M | 224x224 | BSD-3-Clause | Clasificación ImageNet optimizada para NPU Qualcomm |
| ResNet50 (torchvision) | 25,5 M | 224x224 | BSD-3-Clause | Pesos de referencia, sin optimización de despliegue |
| MobileNetV2 | ~3,4 M | 224x224 | Apache 2.0 | CNN ligera para móvil, menor precisión típica |
| EfficientNet-B0 | ~5,3 M | 224x224 | Apache 2.0 | CNN con mejor relación precisión/parámetros |

ResNet50 ofrece mayor capacidad que MobileNetV2 o EfficientNet-B0 a costa de más parámetros y cómputo; la versión de Qualcomm añade assets precompilados y métricas de NPU que las alternativas no incluyen. No se dispone de comparación de precisión en la información proporcionada.

## Limitaciones y advertencias

- Solo clasifica las 1000 clases de ImageNet; no es un modelo generalista ni de lenguaje.
- No se han publicado métricas de precisión (top-1/top-5) en esta ficha; conviene validar el rendimiento real en el dominio objetivo.
- La cuantización w8a8 puede degradar ligeramente la precisión respecto a float; Qualcomm no documenta aquí la caída exacta.
- El modelo está optimizado para hardware Qualcomm; en otras plataformas funcionará la variante ONNX/TFLITE pero sin las ventajas de la NPU.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso implícito; revisar los términos del checkpoint original de torchvision.
- Riesgo de sesgo heredado del dataset ImageNet (categorías y distribución desequilibradas).
- No incluye cabezas para detección, segmentación ni otras tareas; requiere trabajo adicional para esos usos.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/ResNet50
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/resnet50
- Repositorio AI Hub Models (ResNet50): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/resnet50
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper original ResNet: https://arxiv.org/abs/1512.03385
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/resnet.py
- Web de Qualcomm: https://www.qualcomm.com/
