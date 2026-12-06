# qualcomm/Swin-Tiny

## Resumen

Swin-Tiny es un modelo de clasificación de imágenes basado en la arquitectura Swin Transformer, en su variante "tiny" (28,8 millones de parámetros). El modelo original fue desarrollado por Microsoft Research y presentado en el paper "Swin Transformer: Hierarchical Vision Transformer using Shifted Windows" (arXiv:2103.14030). Esta ficha concreta corresponde a la versión publicada por Qualcomm en Hugging Face, que no es un entrenamiento nuevo sino una exportación optimizada del checkpoint de Swin-Tiny de torchvision para su despliegue en dispositivos con chipsets Qualcomm (Snapdragon y Dragonwing), compilada mediante Qualcomm AI Hub Workbench.

El modelo clasifica imágenes de 224x224 píxeles en las 1000 clases de ImageNet y puede emplearse como backbone para tareas visuales más complejas (detección, segmentación, fine-tuning). Su relevancia actual radica en que Qualcomm distribuye artefactos ya exportados (ONNX, QNN_DLC, TFLITE) en precisión float y w8a16, listos para ejecutarse en la NPU de dispositivos móviles y de borde, con latencias medidas que van de aproximadamente 3 ms a 36 ms según el chipset.

La licencia es BSD-3-Clause, lo que facilita su uso comercial. El repositorio pesa 10,6 GB porque incluye múltiples artefactos exportados, aunque el modelo en sí ocupa 110 MB en float y 29,9 MB en w8a16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (vision transformer jerárquico con shifted windows) |
| Parametros totales | 28,8 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (checkpoint original), ONNX, QNN_DLC, TFLITE |

## Arquitectura y entrenamiento

Swin-Tiny es un vision transformer jerárquico que construye representaciones a múltiples escalas mediante parches no solapados y mecanismos de atención con ventanas desplazadas (shifted windows), lo que reduce el coste computacional de la atención respecto a un transformer ViT estándar y permite capturar dependencias locales y globales. La variante "tiny" emplea 28,8 M de parámetros y procesa entradas de 224x224 píxeles.

El checkpoint incluido en este repositorio es el de torchvision, preentrenado en ImageNet (1000 clases). Qualcomm no ha reentrenado el modelo: su aportación es la compilación y el perfilado mediante Qualcomm AI Hub Workbench, con exportaciones a ONNX, QNN_DLC y TFLITE en float y w8a16, y métricas de latencia y memoria pico medidas en NPU para distintos chipsets Snapdragon y Dragonwing. La información proporcionada no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicable en un modelo de clasificación visual).

## Capacidades

- Clasificación de imágenes de 224x224 en las 1000 clases de ImageNet.
- Uso como backbone para modelos visuales más complejos (detección, segmentación, clasificación especializada) mediante fine-tuning.
- Exportación a ONNX, QNN_DLC y TFLITE para despliegue en NPU de chipsets Qualcomm.
- Cuantización w8a16 para reducir el tamaño del modelo de 110 MB a 29,9 MB.
- Ejecución en dispositivos móviles y de borde con latencias en el rango de milisegundos.
- No soporta tool calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje: es exclusivamente un modelo de visión.
- No dispone de capacidades multilingües, de audio ni de modo "thinking".

## Casos de uso

- Clasificación de imágenes en aplicaciones móviles: el modelo puede integrarse en apps Android para etiquetar fotos en el dispositivo, con latencias de 3 a 13 ms en chipsets Snapdragon recientes y sin necesidad de conexión a la nube.
- Backbone para modelos de visión personalizados: partiendo del checkpoint de ImageNet, se puede hacer fine-tuning para detección de objetos, segmentación o clasificación de dominios específicos (por ejemplo, inspección industrial o imágenes médicas).
- Procesamiento en el borde (edge computing): su tamaño de 29,9 MB en w8a16 permite desplegarlo en dispositivos con memoria limitada como cámaras inteligentes o equipos IoT con chipsets Dragonwing.
- Preprocesado visual en pipelines de robótica o automoción: clasificación rápida de escenas o estados visuales en tiempo real sobre NPU, aprovechando las latencias medidas por debajo de 10 ms en varios chipsets.
- Filtrado y organización de galerías de imágenes: clasificación automática de grandes volúmenes de fotos por categoría en dispositivos de usuario final.
- Prototipado de soluciones de visión en Qualcomm AI Hub: uso de los artefactos preexportados y del workbench para evaluar rendimiento en distintos chipsets antes de comprometerse con un despliegue de producción.

## Benchmarks y rendimiento

La información proporcionada no incluye resultados de benchmarks de precisión (top-1/top-5 en ImageNet, MMLU, HumanEval, etc.). Sí se incluyen métricas de latencia y memoria pico medidas en NPU para distintos chipsets. Se muestran a continuación algunos ejemplos representativos:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 3,101 | 1 - 182 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 3,455 | 0 - 189 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 2,963 | 0 - 213 |
| Snapdragon X2 Elite | ONNX | w8a16 | 3,104 | 1 - 1 |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 5,867 | 0 - 252 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 13,191 | 0 - 245 |
| Dragonwing QCS6490 | ONNX | w8a16 | 17,018 | 0 - 4 |
| Dragonwing Q-6690 | ONNX | w8a16 | 35,852 | no disponible |

No se han publicado resultados de benchmarks de precisión en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional de GPU; el modelo está pensado para NPU de chipsets Qualcomm. El tamaño de pesos es de 110 MB en float y 29,9 MB en w8a16.
- GPU recomendadas: no se especifican GPU de escritorio; el objetivo son NPU integradas en Snapdragon 8 Elite, Snapdragon X Elite, Snapdragon 8 Gen 3/1 y chipsets Dragonwing (QCS6490, QCS8550, IQ-8275, IQ-9075, IQ-X7181, Q-8750, Q-6690, entre otros).
- ¿Cabe en GPU de consumo? El modelo es lo bastante pequeño (110 MB en float) como para ejecutarse en cualquier GPU de consumo moderna, aunque la documentación de Qualcomm no proporciona métricas para ese escenario.
- Opciones de despliegue: artefactos preexportados ONNX (con ONNX Runtime 1.30.0 y QAIRT 2.51), QNN_DLC y TFLITE; también es posible reexportar con configuraciones personalizadas mediante la librería Qualcomm AI Hub Models y el workbench.
- Latencia y throughput: latencias de inferencia de 3,101 ms a 35,852 ms según chipset y precisión (ver tabla de rendimiento). No se proporcionan cifras de throughput agregado.

## Comparativa con modelos similares

La información proporcionada no incluye comparativas con otros modelos. Como referencia de categoría, se puede situar frente a otros backbones ligeros de visión, pero no se dispone de datos de rendimiento comparables en la documentación consultada.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Swin-Tiny (esta ficha) | 28,8 M | 224x224 | BSD-3-Clause | Hugging Face (qualcomm/Swin-Tiny) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto, audio ni lenguaje natural; no admite tool calling ni razonamiento multi-paso.
- Entrenado en ImageNet: puede presentar sesgos hacia las 1000 clases de ese dataset y degradarse en dominios alejados de la distribución de entrenamiento.
- Riesgo de clasificación errónea en imágenes ambiguas, de baja resolución u oclusión; el modelo no ofrece calibración de incertidumbre por defecto.
- La entrada está fijada a 224x224 píxeles en la configuración exportada; otras resoluciones requieren reexportación.
- Las métricas de latencia y memoria corresponden a chipsets Qualcomm concretos y no son extrapolables a otras plataformas.
- Licencia BSD-3-Clause: permite uso comercial con atribución, pero conviene revisar los términos del checkpoint original de torchvision y del paper de Microsoft Research.
- El repositorio incluye artefactos de varios runtimes y precisiones; es necesario seleccionar el adecuado para el chipset y la versión de SDK (QAIRT 2.51, ONNX Runtime 1.30.0).
- No se han publicado métricas de precisión (top-1/top-5) en la información disponible, por lo que la validación en el dominio de destino es responsabilidad del integrador.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Swin-Tiny
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/swin_tiny
- Repositorio Qualcomm AI Hub Models (Swin-Tiny): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/swin_tiny
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/swin_transformer.py
- Paper Swin Transformer: https://arxiv.org/abs/2103.14030
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
