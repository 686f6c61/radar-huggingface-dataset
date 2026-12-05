# qualcomm/Swin-Base

## Resumen

Swin-Base es un modelo de visión por computador para clasificación de imágenes, originalmente publicado por Microsoft Research y empaquetado por Qualcomm para su despliegue optimizado en dispositivos con hardware Snapdragon y Dragonwing. Implementa la arquitectura Swin Transformer, un transformer jerárquico con atención por ventanas desplazadas que sustituye la atención global densa por atención local con solapamiento entre ventanas, lo que reduce el coste computacional de forma cuadrática a lineal respecto a la resolución de la imagen.

El repositorio de Qualcomm no contiene los pesos en formato PyTorch original, sino artefactos pre-exportados (ONNX, QNN_DLC y TFLite) compilados con Qualcomm AI Hub Workbench para ejecutarse en la NPU Hexagon de los chipsets de la compañía. El checkpoint corresponde a la variante base entrenada sobre ImageNet-1k, con 88,8 millones de parámetros y entrada fija de 224x224 píxeles.

Su relevancia actual radica en que permite ejecutar un backbone de visión moderno en el dispositivo (edge), sin depender de la nube, con latencias inferiores a 10 ms en los SoC de gama alta más recientes y un tamaño de 90,2 MB en cuantización w8a16. Es un componente pensado para integración como extractor de características en pipelines de clasificación, detección o segmentación sobre Android y Windows on Snapdragon.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Swin Transformer (transformer jerárquico con atención por ventanas desplazadas) |
| Parametros totales | 88,8 M |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada fija de 224x224 píxeles) |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLite (pre-exportados); exportación personalizada vía Qualcomm AI Hub Models |
| Resolucion de entrada | 224x224 |
| Checkpoint | ImageNet-1k |
| Tamano del modelo | 339 MB (float), 90,2 MB (w8a16) |
| Unidad de cómputo principal | NPU (Hexagon) en todos los chipsets listados |

## Arquitectura y entrenamiento

Swin Transformer introduce una jerarquía de representaciones mediante parches de tamaño creciente y una ventana de atención local que se desplaza entre capas consecutivas, permitiendo interacción cruzada entre ventanas sin atención global. Esta construcción produce mapas de características multiescala, lo que explica su uso habitual como backbone en tareas densas (detección, segmentación) además de la clasificación pura. La variante base emplea 12 bloques repartidos en cuatro etapas con anchos crecientes y cabezas de atención múltiple por etapa.

El entrenamiento original se realizó sobre ImageNet-1k con augmentación estándar y regularización específica para transformers de visión; el modelo card de Qualcomm no detalla el número de tokens, la composición del dataset ni si hubo fases de ajuste fino adicionales. Qualcomm no reentrena el modelo: parte de la implementación de `torchvision` (`swin_transformer.py`) y aplica un proceso de exportación y compilación para la NPU, con soporte para pesos personalizados y formas de entrada alternativas a través de la librería `ai-hub-models`.

## Capacidades

- Clasificación de imágenes sobre las 1000 clases de ImageNet-1k.
- Extracción de características multiescala como backbone para modelos de detección, segmentación o recuperación visual.
- Ejecución en NPU de Qualcomm con cuantización w8a16 y float.
- Exportación a ONNX, QNN_DLC y TFLite mediante Qualcomm AI Hub Workbench.
- Soporte de pesos personalizados (checkpoints afinados) y formas de entrada configurables en el flujo de exportación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Clasificación de imágenes en aplicaciones Android: el modelo se integra como módulo ONNX o QNN_DLC y se ejecuta en la NPU Hexagon, con latencias de 6-27 ms según el chipset, lo que permite clasificación en tiempo real dentro de la app sin llamadas a servidor.
- Preprocesado en pipelines de cámara: usar Swin-Base como extractor de embeddings para búsqueda visual o agrupación de fotos en el dispositivo, aprovechando el tamaño de 90,2 MB en w8a16 para mantener el binario de la app reducido.
- Backbone en modelos de detección u OCR: al ser un transformer jerárquico, sus mapas multiescala sirven de base para cabezas de detección ligeras desplegadas en el mismo SoC.
- Control de calidad industrial en dispositivos Dragonwing (QCS8550, IQ-8275, IQ-9075): clasificación de defectos en línea de producción con latencias de 14-21 ms en w8a16 y consumo acotado al ejecutarse en NPU.
- Moderación de contenido visual en el borde: filtrado previo de imágenes sensibles en el dispositivo antes de enviarlas a un servicio central, reduciendo ancho de banda y cumpliendo requisitos de privacidad.
- Prototipado rápido con AI Hub Workbench: compilar y perfilar el modelo en dispositivos alojados para validar latencia y memoria antes de comprometerse con un SoC concreto.
- Investigación en eficiencia de transformers de visión: servir de referencia para comparar variantes cuantizadas frente a float en hardware móvil real.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. La model card solo aporta métricas de latencia y memoria en hardware Qualcomm.

| Chipset | Runtime | Precision | Latencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | float | 6,731 | 1 - 380 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 7,396 | 0 - 390 |
| Snapdragon X2 Elite | ONNX | float | 7,611 | 2 - 2 |
| Snapdragon 8 Elite Gen 6 | ONNX | float | 8,526 | 1 - 378 |
| Snapdragon 8 Elite For Galaxy | ONNX | float | 9,126 | 1 - 374 |
| Snapdragon 8 Gen 3 | ONNX | float | 12,56 | 0 - 528 |
| Snapdragon X Elite | ONNX | float | 18,313 | 176 - 176 |
| Snapdragon 8 Gen 1 | ONNX | float | 27,417 | 1 - 518 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a16 | 5,963 | 0 - 414 |
| Snapdragon 8 Elite For Galaxy | ONNX | w8a16 | 7,71 | 0 - 404 |
| Snapdragon 8 Gen 3 | ONNX | w8a16 | 10,723 | 0 - 538 |
| Snapdragon 8 Gen 1 | ONNX | w8a16 | 19,675 | 1 - 540 |
| Dragonwing IQ-8275 | ONNX | w8a16 | 13,998 | 1 - 5 |
| Dragonwing QCS8550 (Proxy) | ONNX | w8a16 | 15,202 | 0 - 194 |
| Dragonwing IQ-9075 | ONNX | w8a16 | 15,844 | 1 - 5 |

La cuantización w8a16 reduce la latencia entre un 17 % y un 28 % respecto a float en los chipsets comparables, con un incremento de memoria pico de en torno al 5-10 %.

## Requisitos de hardware

- Inferencia en NPU Hexagon de Qualcomm; no se documenta ejecución en GPU de escritorio en la información disponible.
- VRAM estimada: no aplica en el sentido tradicional; el modelo ocupa 339 MB en float y 90,2 MB en w8a16 en almacenamiento, con memoria pico de trabajo entre 1 y 540 MB según chipset y precisión.
- Chipsets soportados: Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, X Elite, X2 Elite, Dragonwing QCS6490, QCS8550, QCS8450, IQ-8275, IQ-9075, IQ-X7181, Q-8750.
- No cabe en GPU consumer convencional mediante este paquete: los artefactos están compilados para QAIRT 2.51 y ONNX Runtime 1.30.0 sobre hardware Qualcomm.
- Despliegue: ONNX Runtime, Qualcomm AI Engine Direct (QNN), TFLite; exportación personalizada mediante la librería `ai-hub-models` y AI Hub Workbench.
- Throughput estimado: a partir de las latencias medidas, entre 37 y 167 imágenes por segundo en los SoC de gama alta en float, y entre 50 y 168 imágenes por segundo en w8a16, dependiendo del chipset.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swin-Base (Qualcomm) | 88,8 M | 224x224 | no aplica | BSD-3-Clause | ONNX, QNN_DLC, TFLite optimizados para NPU Qualcomm |
| Swin-Base (torchvision) | 88,8 M | 224x224 | no aplica | BSD-3-Clause | Pesos PyTorch originales, sin optimización para edge |
| ViT-Base | 86 M | 224x224 | no aplica | Apache-2.0 (según checkpoint) | Pesos PyTorch, ONNX; atención global densa |
| ResNet-50 | 25,6 M | 224x224 | no aplica | BSD-3-Clause | Amplia disponibilidad, latencias muy bajas en edge |

La comparación de precisión frente a ViT-Base o ResNet-50 no está disponible en la información proporcionada. La ventaja diferencial de esta ficha es la compilación para NPU Qualcomm, no una mejora de exactitud respecto al Swin-Base original.

## Limitaciones y advertencias

- Modelo puramente visual: no procesa texto, audio ni secuencias; no admite tool calling ni razonamiento multi-paso.
- Entrada fija de 224x224 en los artefactos pre-exportados; para otras resoluciones hay que reexportar con la librería de Qualcomm.
- Solo clasifica las 1000 clases de ImageNet-1k; para dominios específicos requiere ajuste fino y reexportación.
- Riesgo de sesgo heredado del dataset ImageNet y de la distribución de sus anotaciones; no se documentan evaluaciones de sesgo en la model card.
- La cuantización w8a16 puede degradar la precisión respecto a float; no se publican métricas de dicha degradación.
- Dependencia de hardware Qualcomm y de versiones concretas de QAIRT y ONNX Runtime; no es portable a GPU de escritorio sin reexportación.
- Licencia BSD-3-Clause permite uso comercial con atribución; conviene revisar los términos del checkpoint original de torchvision y de las herramientas de Qualcomm AI Hub.
- El repositorio ocupa 33 GB por incluir múltiples artefactos; descargar solo el runtime necesario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/Swin-Base
- Página en Qualcomm AI Hub: https://aihub.qualcomm.com/models/swin_base
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/swin_base
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/swin_transformer.py
- Paper Swin Transformer (arXiv:2103.14030): https://arxiv.org/abs/2103.14030
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Sitio corporativo de Qualcomm: https://www.qualcomm.com/
