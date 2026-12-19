# qualcomm/Swin-Tiny

## Resumen

Swin-Tiny es un modelo de clasificación de imágenes basado en la arquitectura Swin Transformer, publicado por Qualcomm en su repositorio `qualcomm/Swin-Tiny` dentro del ecosistema Qualcomm AI Hub Models. El modelo original procede de la implementación de referencia de Swin Transformer en `torchvision` y está entrenado sobre el conjunto de datos ImageNet. Qualcomm redistribuye aquí los pesos y artefactos pre-exportados optimizados para ejecutarse en dispositivos con aceleración NPU de Qualcomm (Snapdragon, Dragonwing y QCS).

El modelo tiene 28,8 millones de parámetros y opera sobre entradas de 224x224 píxeles. Su relevancia radica en que no es una publicación de investigación nueva, sino un paquete de despliegue listo para producción en el borde: incluye exportaciones en ONNX, QNN_DLC y TFLite, tanto en precisión float como en cuantización w8a16, con latencias medidas en decenas de chipsets. Esto lo convierte en una opción práctica para integrar clasificación de imágenes o como backbone de visión en aplicaciones móviles y embebidas.

La ficha describe el modelo tal como lo distribuye Qualcomm; los datos de entrenamiento originales, benchmarks de precisión y detalles de la arquitectura Swin provienen de la implementación de referencia de `torchvision` y del paper asociado (arXiv:2103.14030), no de una model card detallada en este repositorio.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Swin Transformer (vision transformer con atención por ventanas desplazadas) |
| Parámetros totales | 28,8 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantización | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLite |
| Resolución de entrada | 224x224 |
| Checkpoint | ImageNet |
| Tamaño del modelo (float) | 110 MB |
| Tamaño del modelo (w8a16) | 29,9 MB |
| Pipeline | image-classification |
| Librería | pytorch |

## Arquitectura y entrenamiento

Swin-Tiny es un vision transformer jerárquico que divide la imagen en parches y aplica atención por ventanas desplazadas (*shifted window attention*), lo que reduce el coste computacional respecto a la atención global de un ViT estándar y permite construir representaciones multiescala. La implementación de referencia se encuentra en `torchvision/models/swin_transformer.py` y el paper original es "Swin Transformer: Hierarchical Vision Transformer using Shifted Windows" (arXiv:2103.14030). El checkpoint distribuido aquí está entrenado sobre ImageNet para clasificación de 1000 clases.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset, ni si se aplicaron técnicas de ajuste como RLHF o DPO (no aplicables a un modelo de visión). Tampoco se documentan innovaciones adicionales más allá de las propias de la arquitectura Swin. La aportación específica de este repositorio es la exportación y optimización para el stack de Qualcomm: compilación con Qualcomm AI Hub Workbench, cuantización w8a16 y ejecución en NPU de chipsets Snapdragon y Dragonwing.

## Capacidades

- Clasificación de imágenes de 1000 clases del dataset ImageNet.
- Uso como backbone de visión para construir modelos más complejos (detección, segmentación, clasificación fine-tuned).
- Ejecución optimizada en NPU de dispositivos Qualcomm (Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing IQ-8275, QCS8550, QCS8450, entre otros).
- Exportación con configuraciones personalizadas: pesos fine-tuned, formas de entrada propias y configuraciones de dispositivo/runtime mediante la librería Qualcomm AI Hub Models.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües; es exclusivamente un modelo de visión.

## Casos de uso

- Clasificación de imágenes en aplicaciones móviles: el modelo se ejecuta en la NPU de un Snapdragon 8 Elite en torno a 3,5 ms por inferencia en float, lo que permite clasificar fotogramas de cámara en tiempo real sin salir del dispositivo.
- Backbone para modelos de visión personalizados: al ser un backbone estándar de `torchvision`, se puede fine-tunear con pesos propios y reexportar con Qualcomm AI Hub Models para tareas específicas (detección de defectos, clasificación de productos).
- Procesamiento en el borde en dispositivos IoT industriales: los chipsets Dragonwing (IQ-8275, IQ-9075, QCS8550) ejecutan el modelo en 6-9 ms con cuantización w8a16, adecuado para inspección visual en línea de producción.
- Clasificación offline en dispositivos sin conectividad: al ocupar 29,9 MB en w8a16, cabe en memoria de dispositivos embebidos y permite inferencia local sin depender de la nube.
- Filtrado y organización automática de imágenes en galerías locales: con latencias de milisegundos por imagen, se pueden etiquetar lotes de fotografías en el propio dispositivo.
- Prototipado rápido de pipelines de visión: las exportaciones ONNX y TFLite permiten integrar el modelo en frameworks estándar antes de pasar a la optimización específica con QNN_DLC.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. Sí se proporcionan métricas de latencia y memoria por chipset, resumidas a continuación para los casos más representativos:

| Chipset | Runtime | Precisión | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 3,455 | 0 - 189 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 4,011 | 1 - 178 | NPU |
| Snapdragon X2 Elite | ONNX | float | 3,636 | 2 - 2 | NPU |
| Snapdragon X Elite | ONNX | float | 8,875 | 58 - 58 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 8,195 | 1 - 5 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | float | 8,522 | 1 - 3 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 2,963 | 0 - 213 | NPU |
| Snapdragon X2 Elite | ONNX | w8a16 | 3,104 | 1 - 1 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a16 | 6,588 | 0 - 5 | NPU |
| Dragonwing QCS6490 | ONNX | w8a16 | 17,018 | 0 - 4 | NPU |

La cuantización w8a16 reduce el tiempo de inferencia entre un 10 % y un 30 % según el chipset y disminuye el tamaño del modelo de 110 MB a 29,9 MB.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo está pensado para NPU de dispositivos Qualcomm. En GPU/CPU convencional, el modelo float ocupa 110 MB de pesos más activaciones para entradas de 224x224.
- GPU recomendadas: no se documentan requisitos de GPU de escritorio; el destino son chipsets Snapdragon y Dragonwing con NPU.
- Cabe en dispositivos de consumo: sí, en móviles y portátiles con Snapdragon (8 Elite, 8 Gen 1, X Elite, X2 Elite) y en plataformas Dragonwing/QCS.
- Opciones de despliegue: ONNX Runtime (versión 1.30.0 documentada), QAIRT 2.51 para QNN_DLC, TFLite, y la librería Qualcomm AI Hub Models para exportación personalizada. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo de visión).
- Latencia y throughput estimados: entre 2,96 ms y 17,02 ms por inferencia según chipset y precisión (ver tabla de benchmarks); el throughput equivalente es de aproximadamente 59 a 338 inferencias por segundo en los casos medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Swin-Tiny (este repo) | 28,8 M | 224x224 | BSD-3-Clause | Hugging Face + Qualcomm AI Hub | Exportaciones ONNX/QNN_DLC/TFLite optimizadas para NPU Qualcomm |
| Swin-Tiny (torchvision) | 28,3 M | 224x224 | BSD-3-Clause | torchvision | Implementación de referencia sin optimización para dispositivo |
| ViT-Base/16 (torchvision) | ~86 M | 224x224 | BSD-3-Clause | torchvision | Más parámetros y atención global; mayor coste computacional |
| ResNet-50 (torchvision) | ~25,6 M | 224x224 | BSD-3-Clause | torchvision | CNN clásica, sin atención por ventanas |

No se dispone de datos de precisión comparada en la información proporcionada para establecer diferencias de rendimiento entre estas alternativas.

## Limitaciones y advertencias

- Es un modelo de clasificación de imágenes; no tiene capacidades de texto, razonamiento ni generación.
- No se documentan métricas de precisión (top-1/top-5) en este repositorio, por lo que el rendimiento real en ImageNet debe verificarse contra la implementación de referencia de `torchvision`.
- La cuantización w8a16 puede degradar ligeramente la precisión respecto a float; no se proporcionan datos de la caída de precisión.
- El modelo está optimizado para el stack de Qualcomm (QAIRT, QNN_DLC); su uso fuera de dispositivos Qualcomm requiere las exportaciones ONNX o TFLite y no aprovecha la NPU.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; revisar los términos completos antes de distribuir.
- Sesgos conocidos: no disponibles en la información proporcionada; al estar entrenado en ImageNet, hereda los sesgos de dicho dataset.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir clasificaciones erróneas en imágenes fuera de distribución.
- El tamaño del repositorio (10,6 GB) incluye múltiples artefactos exportados; no todos son necesarios para un despliegue concreto.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Swin-Tiny
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/swin_tiny
- Repositorio Qualcomm AI Hub Models (Swin-Tiny): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/swin_tiny
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/swin_transformer.py
- Paper Swin Transformer: https://arxiv.org/abs/2103.14030
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
