# qualcomm/ConvNext-Tiny

## Resumen

ConvNext-Tiny es un modelo de clasificación de imágenes basado en la arquitectura ConvNeXt, publicado por Qualcomm en su repositorio de Hugging Face (qualcomm/ConvNext-Tiny). Se trata de una exportación optimizada del modelo ConvNeXt-Tiny original de torchvision, preparada específicamente para su despliegue en dispositivos Qualcomm (Snapdragon, Dragonwing y plataformas QCS) mediante los runtimes ONNX, QNN_DLC y TFLite. El modelo clasifica imágenes del dataset ImageNet y también puede emplearse como backbone para modelos más complejos.

La relevancia de esta ficha radica en que no es un modelo entrenado desde cero por Qualcomm, sino un paquete de artefactos pre-exportados y perfilados para aceleración en NPU de Qualcomm. Incluye métricas de latencia y memoria medidas en hardware real con Qualcomm AI Hub Workbench, lo que facilita la evaluación de despliegue en borde. El modelo tiene 28,6 millones de parámetros, entrada de 224x224 y un tamaño en float de 109 MB (28,9 MB en w8a16).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN moderna basada en transformers, según torchvision) |
| Parametros totales | 28,6 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada de imagen 224x224) |
| Tipos de cuantizacion | float, w8a16, w8a8 |
| Idiomas soportados | no disponible (clasificación de imágenes, sin idioma textual) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (y checkpoint PyTorch original vía torchvision) |

## Arquitectura y entrenamiento

ConvNext-Tiny sigue la arquitectura ConvNeXt, una red convolucional modernizada que incorpora decisiones de diseño propias de los transformers (convoluciones depthwise de kernel grande, normalización LayerNorm, activación GELU y estructura de bloques tipo transformer). El checkpoint incluido corresponde a los pesos de ImageNet de la implementación de torchvision (`torchvision/models/convnext.py`). No se proporcionan en la información disponible detalles sobre el número de tokens, composición del dataset de entrenamiento, ni si hubo fases de RLHF o DPO (no aplica en un modelo de clasificación de imágenes).

La innovación destacable de este repositorio no está en la arquitectura, sino en el pipeline de exportación y perfilado de Qualcomm: los artefactos se compilan con QAIRT 2.51 y se ejecutan en la NPU de chipsets Snapdragon y Dragonwing, con métricas de latencia y memoria pico medidas por dispositivo. La librería Qualcomm AI Hub Models permite reexportar con pesos personalizados, formas de entrada personalizadas y configuraciones de dispositivo/runtime.

## Capacidades

- Clasificación de imágenes del dataset ImageNet (1.000 clases).
- Uso como backbone para modelos de visión más complejos (detección, segmentación, etc.).
- Inferencia optimizada en NPU de dispositivos Qualcomm (Snapdragon, Dragonwing, QCS).
- Ejecución en múltiples runtimes: ONNX Runtime, QNN_DLC (Qualcomm) y TFLite.
- Cuantización a w8a16 y w8a8 para reducir huella de memoria y latencia.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo de visión).
- No dispone de modo thinking ni capacidades de audio.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles: el modelo puede ejecutarse en la NPU de un Snapdragon 8 Elite en ~1,3 ms por inferencia en float, lo que permite clasificación en tiempo real en aplicaciones de cámara o galería.
- Procesamiento en el borde (edge) sin conexión: al ocupar 28,9 MB en w8a16, cabe en memoria de dispositivos con recursos limitados y permite clasificación local sin enviar imágenes a la nube.
- Backbone para modelos de visión personalizados: se puede reexportar con pesos fine-tuneados mediante Qualcomm AI Hub Models para tareas específicas (detección de defectos, clasificación médica, etc.).
- Filtrado y etiquetado automático de imágenes en pipelines de datos: con latencias de ~1-3 ms en NPU, es adecuado para preetiquetar grandes volúmenes de imágenes antes de un entrenamiento supervisado.
- Aplicaciones de realidad aumentada y visión por computador en móvil: la baja latencia permite integrar clasificación en flujos de cámara en vivo dentro de apps Android.
- Evaluación de despliegue en hardware Qualcomm: el repositorio incluye métricas por chipset que permiten comparar latencia y memoria pico antes de decidir el dispositivo objetivo.
- Prototipado de clasificación en IoT industrial: chipsets Dragonwing (QCS8550, IQ-8275, IQ-9075) con NPU permiten clasificación en cámaras industriales con consumo reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. Sí se incluyen métricas de rendimiento de inferencia medidas en hardware Qualcomm:

| Runtime | Precision | Chipset | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 1,311 | 0-82 | NPU |
| ONNX | float | Snapdragon 8 Elite For Galaxy | 1,538 | 0-81 | NPU |
| ONNX | float | Snapdragon X2 Elite | 1,333 | 2-2 | NPU |
| ONNX | float | Snapdragon X Elite | 2,647 | 57-57 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 | 8,572 | 0-137 | NPU |
| ONNX | float | Dragonwing IQ-8275 | 4,062 | 0-5 | NPU |
| ONNX | float | Dragonwing QCS8550 (Proxy) | 2,695 | 0-17 | NPU |
| ONNX | float | QCS8450 | 8,572 | 0-137 | NPU |
| ONNX | float | Dragonwing IQ-9075 | 3,682 | 1-5 | NPU |
| ONNX | float | Dragonwing IQ-X7181 | 2,647 | 57-57 | NPU |
| ONNX | float | Dragonwing Q-8750 | 1,538 | 0-81 | NPU |
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 | 1,114 | 1-78 | NPU |
| ONNX | float | Snapdragon 8 Elite Gen 6 | 1,266 | 0-78 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite Gen 5 For Galaxy | 0,86 | 0-96 | NPU |
| ONNX | w8a16 | Snapdragon 8 Elite For Galaxy | 1,083 | 0-98 | NPU |
| ONNX | w8a16 | Snapdragon X2 Elite | 0,883 | 1-1 | NPU |
| ONNX | w8a16 | Snapdragon X Elite | 2,187 | 29-29 | NPU |
| ONNX | w8a16 | Snapdragon 8 Gen 1 | 3,049 | 0-137 | NPU |

## Requisitos de hardware

- VRAM estimada para inferencia: 109 MB en float, 28,9 MB en w8a16; en w8a8 el tamaño es aún menor (no se indica cifra exacta).
- GPU recomendadas: no aplica GPU de escritorio; el modelo está optimizado para NPU de chipsets Qualcomm (Snapdragon 8 Elite, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450).
- Cabe en consumer GPU: sí, cualquier GPU con más de ~200 MB de VRAM puede ejecutar la versión float vía ONNX Runtime o PyTorch, aunque el objetivo del repositorio es el despliegue en NPU Qualcomm.
- Opciones de despliegue: ONNX Runtime (1.30.0), QAIRT 2.51, QNN_DLC, TFLite; exportación personalizada mediante Qualcomm AI Hub Models.
- Latencia y throughput estimados: latencias de 0,86 ms a 8,57 ms por inferencia según chipset y precisión (ver tabla de benchmarks); throughput no disponible explícitamente, pero a ~1 ms por inferencia en chipsets de gama alta se superan las 500 inferencias por segundo en condiciones ideales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/Entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvNext-Tiny (Qualcomm) | 28,6 M | Imagen 224x224 | Métricas de latencia en NPU Qualcomm; precisión no disponible | BSD-3-Clause | Hugging Face, Qualcomm AI Hub |
| ConvNeXt-Tiny (torchvision original) | ~28 M | Imagen 224x224 | Precisión ImageNet estándar en documentación de torchvision | BSD-3-Clause | torchvision |
| ResNet-50 | ~25,6 M | Imagen 224x224 | Precisión ImageNet estándar (top-1 ~76%) | BSD-3-Clause (torchvision) | torchvision, ONNX |
| EfficientNet-B0 | ~5,3 M | Imagen 224x224 | Precisión ImageNet estándar (top-1 ~77%) | Apache-2.0 (torchvision) | torchvision, ONNX |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos específicos en la información disponible; al estar entrenado en ImageNet, hereda los sesgos de ese dataset (clases limitadas a 1.000 categorías, posible sesgo de representación).
- Riesgo de alucinación: no aplica en el sentido de generación de texto; el riesgo es de clasificación errónea en imágenes fuera de la distribución de ImageNet.
- Limitaciones de contexto o idioma: no hay contexto textual ni capacidades multilingües; la entrada es una imagen de 224x224 y la salida es una etiqueta de clase.
- Restricciones de licencia: BSD-3-Clause permite uso comercial con atribución y sin garantía; revisar los términos de los runtimes y SDK de Qualcomm (QAIRT, QNN) que puedan tener licencias adicionales.
- Caveats para producción: el repositorio tiene 11,5 GB de tamaño (incluye múltiples artefactos exportados); las métricas de precisión no están publicadas en la información disponible, por lo que conviene validar la precisión en el dominio objetivo antes de desplegar. El modelo está optimizado para NPU Qualcomm; en otros hardware el rendimiento puede diferir.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/ConvNext-Tiny
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/convnext_tiny
- Repositorio GitHub Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/convnext_tiny
- Implementación torchvision ConvNeXt: https://github.com/pytorch/vision/blob/main/torchvision/models/convnext.py
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper ConvNeXt (arXiv:2201.03545): https://arxiv.org/abs/2201.03545
- Web Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
