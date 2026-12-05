# qualcomm/EfficientNet-B0

## Resumen

EfficientNet-B0 es una red neuronal convolucional para clasificación de imágenes, originalmente publicada por Google Research en el paper "EfficientNet: Rethinking Model Scaling for Convolutional Neural Networks" (arXiv:1905.11946). La versión alojada en Hugging Face bajo el identificador `qualcomm/EfficientNet-B0` no es un modelo nuevo, sino un paquete de artefactos pre-exportados y optimizados por Qualcomm para su despliegue en dispositivos con chips Snapdragon y Dragonwing mediante Qualcomm AI Hub.

El modelo clasifica imágenes del dataset ImageNet en 1000 categorías y también puede emplearse como backbone en arquitecturas más complejas. Con 5,27 millones de parámetros y una resolución de entrada de 224x224 píxeles, es un modelo compacto pensado para inferencia en el borde (edge), no para generación de texto ni tareas lingüísticas. Su relevancia radica en que Qualcomm proporciona compilaciones listas para NPU en formatos ONNX, QNN_DLC y TFLite, con latencias inferiores a 1 ms en los chipsets más recientes.

Este repositorio no contiene pesos en formato PyTorch estándar para uso general, sino artefactos empaquetados para el runtime de Qualcomm. Quien busque el EfficientNet-B0 canónico de torchvision debe acudir a la implementación original; este paquete está orientado a despliegue en hardware Qualcomm.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN EfficientNet (compound scaling), implementación de torchvision |
| Parametros totales | 5,27 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 224x224 píxeles) |
| Tipos de cuantizacion | float, w8a16_mixed_int16 (INT8 pesos / INT16 activaciones mixtas) |
| Idiomas soportados | no aplica (clasificación de imágenes, sin capacidades lingüísticas) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLite (artefactos pre-exportados); checkpoint PyTorch vía torchvision |
| Resolucion de entrada | 224x224 |
| Numero de clases | 1000 (ImageNet) |
| Tamano del modelo | 20,1 MB (float); 6,99 MB (w8a16) |
| Runtime / SDK | QAIRT 2.51, ONNX Runtime 1.28.0–1.30.0 |
| Unidad de computo principal | NPU (Hexagon) en chipsets Qualcomm |

## Arquitectura y entrenamiento

EfficientNet-B0 es una red convolucional que aplica *compound scaling*: escala de forma conjunta la profundidad, la anchura y la resolución de entrada mediante un coeficiente compuesto, en lugar de escalar una sola dimensión. La arquitectura base se compone de bloques MBConv (Mobile Inverted Bottleneck Convolution) con conexiones residuales, squeeze-and-excitation y activaciones Swish. La implementación empaquetada por Qualcomm se basa en la de `torchvision.models.efficientnet`.

El checkpoint incluido corresponde a un modelo entrenado sobre ImageNet (1000 clases). La model card no detalla el número de tokens de entrenamiento (no aplica), la composición exacta del dataset ni si se emplearon técnicas de destilación o ajuste fino adicional. El trabajo original de EfficientNet sí documenta entrenamiento con AutoAugment y regularización, pero esos detalles no se reproducen en esta ficha porque la información proporcionada no los confirma para este paquete concreto.

La innovación relevante de este repositorio no está en el modelo en sí, sino en el pipeline de exportación: Qualcomm AI Hub Workbench compila el modelo para la NPU Hexagon de cada chipset, genera artefactos en ONNX, QNN_DLC y TFLite, y ofrece una variante cuantizada w8a16_mixed_int16 que reduce el tamaño de 20,1 MB a 6,99 MB con impacto mínimo en latencia.

## Capacidades

- Clasificación de imágenes en 1000 categorías de ImageNet.
- Uso como backbone convolucional para tareas downstream (detección, segmentación, clasificación fine-tuned).
- Inferencia en NPU de chipsets Qualcomm con latencias sub-milisegundo en gamas altas.
- Ejecución en formatos ONNX, QNN_DLC y TFLite, con variantes float y cuantizada.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües, de generación de texto, código, matemáticas, visión generativa, audio ni modo thinking.

## Casos de uso

- Clasificación de imágenes en tiempo real en dispositivos móviles: con latencias de 0,49–0,9 ms en Snapdragon 8 Elite y 8 Gen 3, el modelo permite clasificar fotogramas de cámara a más de 1000 FPS teóricos en la NPU, adecuado para preprocesado en aplicaciones de galería o cámara.
- Filtrado y etiquetado automático en aplicaciones de fotografía: el modelo puede etiquetar imágenes localmente sin enviar datos a la nube, reduciendo latencia y preservando privacidad.
- Backbone para modelos de visión personalizados: se puede fine-tunear el checkpoint de torchvision y reexportar con Qualcomm AI Hub Models para obtener artefactos optimizados para un chipset concreto.
- Detección de contenido en el borde: clasificación de imágenes en pipelines de moderación o control de calidad industrial, donde el modelo actúa como primer filtro antes de modelos más pesados.
- Prototipado en dispositivos IoT con Dragonwing: chipsets como IQ-8275 o QCS8550 ofrecen latencias de 1,2–1,5 ms, suficiente para clasificación continua en cámaras de vigilancia o sensores industriales.
- Evaluación de pipelines de cuantización: la variante w8a16_mixed_int16 permite medir el impacto de la cuantización en precisión y latencia antes de desplegar modelos mayores con la misma técnica.
- Educación y benchmarking de NPU: útil para comparar el rendimiento de la NPU Hexagon entre generaciones de Snapdragon con una carga de trabajo estándar y bien documentada.

## Benchmarks y rendimiento

La model card no publica métricas de precisión (top-1, top-5) sobre ImageNet para este paquete. Sí incluye una tabla de latencia de inferencia por chipset, de la que se extrae el siguiente resumen representativo:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,493 | 1–43 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 0,544 | 0–43 |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 0,603 | 0–43 |
| Snapdragon X2 Elite | ONNX | float | 0,654 | 2–2 |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 0,697 | 0–42 |
| Dragonwing Q-8750 | ONNX | float | 0,697 | 0–42 |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 0,901 | 0–69 |
| Dragonwing QCS8550 (Proxy) | ONNX | float | 1,253 | 0–15 |
| Snapdragon X Elite | ONNX | float | 1,309 | 13–13 |
| Dragonwing IQ-X7181 | ONNX | float | 1,309 | 13–13 |
| Dragonwing IQ-8275 | ONNX | float | 1,5 | 1–5 |
| Dragonwing IQ-9075 | ONNX | float | 1,535 | 0–4 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 2,749 | 1–84 |
| QCS8450 | ONNX | float | 2,749 | 1–84 |

En la variante w8a16_mixed_int16 las latencias son similares (por ejemplo, 0,569 ms en Snapdragon 8 Elite Gen 5 For Galaxy Mobile y 0,953 ms en Snapdragon 8 Gen 3), con ligeras variaciones según el chipset. No se han publicado resultados de benchmarks de precisión (MMLU, HumanEval, GSM8K u otros) en la información disponible, ya que no aplican a un modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo se ejecuta en NPU de dispositivos móviles y embebidos. El tamaño de pesos es de 20,1 MB en float y 6,99 MB en w8a16, por lo que cabe holgadamente en cualquier dispositivo con NPU Qualcomm.
- GPU recomendadas: no requiere GPU dedicada; está optimizado para NPU Hexagon de chipsets Snapdragon y Dragonwing. Para ejecución en servidor con ONNX Runtime se puede usar CPU o GPU convencional, pero no es el objetivo del paquete.
- Cabe en cualquier dispositivo Qualcomm listado, incluidos móviles de gama alta y plataformas IoT Dragonwing.
- Opciones de despliegue: ONNX Runtime (versiones 1.28.0–1.30.0), QAIRT 2.51 (QNN_DLC), TFLite. La librería `qai-hub-models` permite reexportar con configuraciones personalizadas.
- Latencia: entre 0,49 ms y 2,75 ms según chipset y precisión (ver tabla anterior). El throughput no se publica de forma explícita, pero a partir de las latencias se deduce un orden de magnitud de miles de inferencias por segundo en los chipsets más rápidos.
- Memoria pico: entre 1 MB y 84 MB según chipset y variante.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| EfficientNet-B0 (este paquete) | 5,27 M | 224x224 | BSD-3-Clause | Clasificación ImageNet, optimizado para NPU Qualcomm | Hugging Face + Qualcomm AI Hub |
| EfficientNet-B0 (torchvision) | 5,27 M | 224x224 | BSD-3-Clause | Clasificación ImageNet, checkpoint canónico | Repositorio torchvision |
| MobileNetV3-Small | ~2,5 M | 224x224 | BSD-3-Clause | Clasificación ImageNet, orientado a móvil | torchvision, TF Hub |
| ResNet-18 | ~11,7 M | 224x224 | BSD-3-Clause | Clasificación ImageNet, referencia clásica | torchvision |

La comparativa se limita a modelos de la misma categoría (clasificación de imágenes en el borde). No se dispone de datos de precisión comparada en la información proporcionada, por lo que no se incluyen cifras de top-1 ni top-5. La ventaja diferencial de este paquete frente al EfficientNet-B0 de torchvision es la disponibilidad de artefactos precompilados para NPU Qualcomm con latencias medidas.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre ImageNet (1000 clases); no reconoce categorías fuera de ese vocabulario sin fine-tuning.
- No es un modelo lingüístico ni multimodal generativo: no genera texto, código ni respuestas.
- Riesgo de sesgo heredado del dataset ImageNet, que contiene anotaciones con sesgos conocidos de género, raza y contexto cultural.
- La precisión top-1/top-5 no se documenta en la model card; no se puede verificar el rendimiento real sin evaluar el checkpoint.
- Los artefactos están atados a versiones concretas de QAIRT y ONNX Runtime; cambios de versión pueden requerir reexportación.
- La licencia BSD-3-Clause permite uso comercial, pero conviene revisar los términos del paper original y de torchvision si se redistribuye el modelo.
- El paquete está orientado a hardware Qualcomm; su uso en otras plataformas requiere exportación manual y puede no aprovechar las optimizaciones.
- No se garantiza compatibilidad con versiones futuras de los SDK de Qualcomm sin recompilación.
- El repositorio ocupa 2,2 GB, principalmente por los artefactos empaquetados, no por los pesos del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/EfficientNet-B0
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/efficientnet_b0
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio ai-hub-models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/efficientnet_b0
- Implementación torchvision de EfficientNet: https://github.com/pytorch/vision/blob/main/torchvision/models/efficientnet.py
- Paper EfficientNet (arXiv): https://arxiv.org/abs/1905.11946
- Qualcomm (sitio corporativo): https://www.qualcomm.com/
