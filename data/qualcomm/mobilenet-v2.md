# qualcomm/MobileNet-v2

## Resumen

MobileNet-v2 es una red neuronal convolucional para clasificación de imágenes, originalmente publicada por Google en el paper "MobileNetV2: Inverted Residuals and Linear Bottlenecks" (arXiv:1801.04381). La versión aquí descrita es el repositorio `qualcomm/MobileNet-v2`, que redistribuye los pesos y artefactos pre-exportados y optimizados por Qualcomm para ejecutarse en dispositivos con sus aceleradores (NPU Hexagon, SoCs Snapdragon y Dragonwing). No es un modelo nuevo: es una reempaquetadura del checkpoint de ImageNet (implementación de referencia `tonylins/pytorch-mobilenet-v2`) con compilación para QAIRT, ONNX Runtime, QNN y TFLite.

El modelo clasifica imágenes de 224x224 píxeles en las 1.000 clases de ImageNet y también puede utilizarse como backbone en tareas de visión más complejas (detección, segmentación, embeddings visuales). Su interés actual reside en la eficiencia: 3,49 millones de parámetros, 13,3 MB en float y 4,39 MB en cuantización w8a16, con latencias inferiores al milisegundo en las NPU de Qualcomm (por ejemplo, 0,254 ms en Snapdragon 8 Elite Extreme Gen 6 Mobile).

La arquitectura es una CNN con bloques de residuales invertidos y cuellos de botella lineales, diseñada específicamente para inferencia en dispositivos móviles y embebidos. La licencia Apache 2.0 permite uso comercial sin restricciones significativas. Es relevante para desarrolladores que necesitan un clasificador de imágenes de bajo coste computacional desplegable en Android, IoT o plataformas Qualcomm, con artefactos ya compilados y perfiles de rendimiento publicados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CNN con bloques de residuales invertidos y cuellos de botella lineales (MobileNetV2) |
| Parámetros totales | 3,49 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, entrada 224x224 píxeles) |
| Tipos de cuantización | float, w8a16, w8a16_mixed_int16, w8a8 |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (pesos originales en PyTorch) |

## Arquitectura y entrenamiento

MobileNetV2 emplea una arquitectura convolucional con dos innovaciones principales descritas en el paper original: bloques de residuales invertidos, donde la expansión de canales ocurre antes de la convolución depthwise (a diferencia de los residuales clásicos), y cuellos de botella lineales, que eliminan la no linealidad en la salida de cada bloque para evitar la pérdida de información en dimensiones reducidas. La red usa convoluciones depthwise separables de forma extensiva, lo que reduce drásticamente el coste computacional frente a convoluciones estándar.

El checkpoint redistribuido por Qualcomm está entrenado sobre ImageNet (1.000 clases) y no se documentan en la model card detalles sobre el número exacto de tokens de entrenamiento, composición del dataset, ni si se aplicaron técnicas de RLHF o ajuste fino adicional. La model card indica que la implementación de referencia es `tonylins/pytorch-mobilenet-v2`. La aportación de Qualcomm no es el entrenamiento, sino la compilación y el perfilado para QAIRT 2.51, ONNX Runtime 1.30.0 y TFLite, incluyendo variantes cuantizadas w8a16 y w8a8 listas para desplegar en NPU.

## Capacidades

- Clasificación de imágenes de ImageNet: 1.000 clases, entrada 224x224, salida de logits por clase.
- Uso como backbone: puede servir como extractor de características para tareas de visión más complejas (detección, segmentación, clasificación fine-tuned).
- Inferencia en tiempo real: latencias por debajo de 1 ms en NPU de Qualcomm (0,254 ms en Snapdragon 8 Elite Extreme Gen 6 Mobile).
- Despliegue en múltiples runtimes: ONNX, QNN_DLC, TFLite, con variantes float y cuantizadas.
- Capacidades multilingües: no disponible (modelo puramente visual).
- Tool calling / function calling: no disponible (no es un modelo de lenguaje).
- Agentes y razonamiento multi-paso: no disponible.
- Capacidades especiales: cuantización w8a16 y w8a8 con precisión mixta int16, orientada a NPU.

## Casos de uso

- Clasificación de imágenes en aplicaciones Android: el modelo puede integrarse en apps móviles mediante TFLite u ONNX Runtime, clasificando fotos en tiempo real con latencias inferiores a 1 ms en NPU, lo que permite procesamiento continuo sin agotar la batería.
- Backbone para detección de objetos en dispositivos embebidos: al ser un extractor de características ligero (3,49 M parámetros), se puede combinar con cabezas de detección (por ejemplo, SSD o YOLO-lite) para sistemas de vigilancia o robótica con recursos limitados.
- Moderación de contenido visual en el borde: clasificación automática de imágenes en cámaras de seguridad o plataformas de usuario, ejecutando el modelo en el propio dispositivo para reducir latencia y preservar la privacidad.
- Preprocesamiento en pipelines de visión industrial: filtrado rápido de imágenes en líneas de producción (detección de defectos básicos) usando la variante w8a8 en NPU de SoCs Dragonwing, con memoria pico inferior a 5 MB.
- Aplicaciones de realidad aumentada: clasificación de escenas en tiempo real para superponer información contextual, aprovechando la latencia sub-milisegundo en Snapdragon 8 Gen 3 o superiores.
- Prototipado rápido en investigación: al ser un modelo pequeño y con licencia Apache 2.0, sirve como baseline para experimentos de eficiencia computacional o para validar pipelines de cuantización antes de escalar a modelos mayores.
- Clasificación de imágenes en drones o IoT: el bajo consumo de memoria (0-37 MB pico) y la disponibilidad de artefactos QNN_DLC permiten desplegarlo en plataformas Qualcomm QCS8550 o IQ-8275 con NPU dedicada.

## Benchmarks y rendimiento

La model card no incluye métricas de precisión (top-1, top-5) sobre ImageNet. Sí incluye una tabla de rendimiento de inferencia por dispositivo. Se reproduce un subconjunto representativo:

| Modelo | Runtime | Precisión | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de cómputo |
|---|---|---|---|---|---|---|
| MobileNet-v2 | ONNX | float | Snapdragon 8 Elite Extreme Gen 6 Mobile | 0,254 | 1 - 34 | NPU |
| MobileNet-v2 | ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 0,284 | 0 - 35 | NPU |
| MobileNet-v2 | ONNX | float | Snapdragon X2 Elite | 0,31 | 2 - 2 | NPU |
| MobileNet-v2 | ONNX | float | Snapdragon 8 Gen 3 Mobile | 0,42 | 0 - 55 | NPU |
| MobileNet-v2 | ONNX | float | Snapdragon 8 Gen 1 Mobile | 0,844 | 1 - 62 | NPU |
| MobileNet-v2 | ONNX | float | Qualcomm Dragonwing IQ-8275 | 0,777 | 0 - 5 | NPU |
| MobileNet-v2 | ONNX | float | Qualcomm QCS8450 | 0,844 | 1 - 62 | NPU |

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. Los datos de latencia corresponden a la variante float en ONNX; la model card menciona variantes w8a16 y w8a8 pero la tabla de rendimiento proporcionada se trunca antes de mostrar sus métricas.

## Requisitos de hardware

- VRAM estimada: 13,3 MB en float; 4,39 MB en w8a16. En la práctica, la memoria pico en NPU oscila entre 0 y 62 MB según el chipset.
- GPU recomendadas: no aplica de forma principal; el modelo está optimizado para NPU de Qualcomm (Hexagon). Puede ejecutarse en GPU convencional vía ONNX Runtime o PyTorch, pero sin las optimizaciones de QAIRT.
- Cabe en GPU consumer: sí, cualquier GPU con más de 100 MB de VRAM puede ejecutarlo, aunque no es su entorno objetivo.
- Opciones de despliegue: QAIRT 2.51 (QNN_DLC), ONNX Runtime 1.30.0, TFLite, PyTorch (pesos originales). Qualcomm AI Hub Workbench permite compilar y perfilar para dispositivos concretos.
- Latencia y throughput: latencias de 0,254 ms a 0,844 ms en NPU de SoCs Snapdragon y Dragonwing (ver tabla). No se proporciona throughput agregado (imágenes/segundo) en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MobileNet-v2 (este repo) | 3,49 M | 224x224 | Apache 2.0 | Hugging Face, artefactos ONNX/QNN/TFLite | Optimizado para NPU Qualcomm |
| MobileNet-v1 | 4,2 M | 224x224 | Apache 2.0 | Múltiples repositorios | Sin residuales invertidos; menor precisión típica |
| MobileNet-v3 | ~2,5-5,4 M (según variante) | 224x224 | Apache 2.0 | Múltiples repositorios | Búsqueda de arquitectura; mayor eficiencia |
| EfficientNet-B0 | 5,3 M | 224x224 | Apache 2.0 | Múltiples repositorios | Mayor precisión, mayor coste computacional |
| ResNet-18 | 11,7 M | 224x224 | BSD-3 | Múltiples repositorios | Mayor precisión, no optimizado para móvil |

No se dispone de datos de precisión comparativa en la información proporcionada; la comparación se limita a parámetros, licencia y disponibilidad.

## Limitaciones y advertencias

- Sesgos: al estar entrenado sobre ImageNet, hereda los sesgos de dicho dataset (representación desigual de clases, sesgos geográficos y culturales). No se documentan análisis de sesgo en la model card.
- Riesgo de alucinación: no aplica en el sentido lingüístico, pero el modelo puede producir clasificaciones erróneas con alta confianza en imágenes fuera de la distribución de ImageNet.
- Limitaciones de contexto o idioma: no es un modelo de lenguaje; no procesa texto. La entrada está restringida a imágenes de 224x224 (aunque se puede reexportar con otras formas de entrada).
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución, con obligación de incluir el aviso de licencia y la atribución correspondiente.
- Caveats para producción: los artefactos pre-exportados están vinculados a versiones específicas de QAIRT (2.51) y ONNX Runtime (1.30.0); cambios de versión pueden requerir recompilación. La precisión cuantizada w8a8 puede degradar ligeramente la exactitud frente a float, aunque no se documenta la magnitud de la degradación. El repositorio tiene solo 103 descargas y 10 likes, lo que sugiere una validación comunitaria limitada.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/MobileNet-v2
- Paper original: https://arxiv.org/abs/1801.04381
- Implementación de referencia: https://github.com/tonylins/pytorch-mobilenet-v2/tree/master
- Qualcomm AI Hub Models (repositorio): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/mobilenet_v2
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/mobilenet_v2
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm (sitio corporativo): https://www.qualcomm.com/
- Qualcomm en Wikipedia: https://en.wikipedia.org/wiki/Qualcomm
