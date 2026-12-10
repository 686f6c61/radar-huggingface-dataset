# qualcomm/Mobile-VIT

## Resumen

Mobile-VIT es un modelo de clasificación de imágenes basado en la arquitectura MobileViT, originalmente propuesta por Apple en el artículo "MobileViT: Light-weight, General-purpose, and Mobile-friendly Vision Transformer" (arXiv:2110.02178). Qualcomm distribuye esta variante en su repositorio de Hugging Face como un paquete de pesos pre-exportados y optimizados para ejecutarse en dispositivos con aceleración NPU de Qualcomm, incluyendo la gama Snapdragon y las plataformas Dragonwing.

El modelo resuelve el problema de la clasificación de imágenes eficiente en el borde (edge computing): con solo 5,57 millones de parámetros y un tamaño de 21,4 MB en precisión float, está diseñado para inferencia en tiempo real en móviles, portátiles ARM y dispositivos IoT. Se entrenó sobre ImageNet y puede emplearse tanto como clasificador directo como backbone para tareas más complejas (detección, segmentación, etc.).

Su relevancia actual radica en que Qualcomm proporciona artefactos listos para desplegar (ONNX, QNN_DLC, TFLite) con cuantización w8a16, junto con métricas de latencia medidas en hardware real. Esto elimina la fricción de exportar y optimizar manualmente el modelo para la NPU Hexagon, un paso habitualmente complejo en pipelines de visión embebida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileViT (Vision Transformer hibrido con convoluciones) |
| Parametros totales | 5,57 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224x224 px) |
| Tipos de cuantizacion | float, w8a16 |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLite (pesos originales PyTorch via apple/ml-cvnets) |

## Arquitectura y entrenamiento

MobileViT combina bloques convolucionales ligeros con bloques de atención tipo transformer (MobileViT blocks) que tratan parches de la imagen como tokens. Esta hibridación busca capturar dependencias globales propias de un transformer sin renunciar a la eficiencia de las convoluciones en dispositivos móviles. La variante publicada por Qualcomm corresponde al checkpoint entrenado sobre ImageNet, con resolución de entrada de 224x224 píxeles.

No se detalla en la información disponible el número exacto de tokens de entrenamiento, la composición del dataset más allá de ImageNet, ni si se aplicaron técnicas de RLHF o ajuste fino adicional. La model card tampoco especifica innovaciones de decodificación o atención lineal; el foco está en la exportación y optimización para NPU, no en modificaciones arquitectónicas respecto al MobileViT original de Apple.

## Capacidades

- Clasificación de imágenes de 224x224 píxeles sobre las 1.000 clases de ImageNet.
- Uso como backbone para modelos de visión más complejos (detección de objetos, segmentación, clasificación multitarea).
- Inferencia acelerada en NPU Hexagon de Qualcomm mediante artefactos QNN_DLC y ONNX Runtime.
- Ejecución en CPU/NPU universal mediante TFLite y ONNX.
- Soporte de cuantización w8a16 para reducir el tamaño del modelo de 21,4 MB a 6,56 MB.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Clasificación de imágenes en tiempo real en smartphones: con latencias de 1,6 a 6 ms en NPU Snapdragon según el chipset, es adecuado para etiquetado instantáneo en aplicaciones de cámara o galería.
- Filtrado y moderación de contenido visual en el dispositivo: el modelo puede clasificar imágenes localmente antes de subirlas a la nube, reduciendo costes de ancho de banda y preservando la privacidad.
- Backbone para detección de objetos en drones o cámaras IoT: su tamaño de 21,4 MB y su bajo consumo permiten integrarlo en pipelines de visión embebida con recursos limitados.
- Preprocesamiento en aplicaciones de realidad aumentada: clasificación rápida de la escena para activar capas o filtros según la categoría detectada.
- Automatización industrial en dispositivos Dragonwing: clasificación de piezas o defectos en líneas de producción con latencia inferior a 5 ms en plataformas IQ-8275 o QCS8550.
- Prototipado rápido de modelos de visión: al estar disponible en ONNX y TFLite, sirve como baseline ligero para comparar arquitecturas antes de escalar a modelos mayores.
- Aplicaciones de accesibilidad: descripción de categorías de imágenes en dispositivos de asistencia con NPU, sin depender de conectividad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1, top-5 en ImageNet) en la información disponible. La model card proporciona métricas de latencia y memoria en hardware Qualcomm:

| Chipset | Runtime | Precision | Latencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | ONNX | float | 1,645 | 1 - 65 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 1,869 | 0 - 68 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a16 | 1,675 | 0 - 93 |
| Snapdragon 8 Elite For Galaxy | ONNX | float | 2,238 | 0 - 64 |
| Snapdragon 8 Elite For Galaxy | ONNX | w8a16 | 1,980 | 0 - 92 |
| Snapdragon 8 Gen 3 | ONNX | float | 2,891 | 0 - 96 |
| Snapdragon 8 Gen 1 | ONNX | float | 6,164 | 1 - 105 |
| Snapdragon 8 Gen 1 | ONNX | w8a16 | 4,628 | 0 - 120 |
| Snapdragon X2 Elite | ONNX | float | 2,062 | 2 - 2 |
| Snapdragon X Elite | ONNX | float | 4,104 | 12 - 12 |
| Dragonwing IQ-8275 | ONNX | float | 4,187 | 1 - 5 |
| Dragonwing QCS8550 (Proxy) | ONNX | float | 3,932 | 0 - 74 |
| Dragonwing QCS6490 | ONNX | w8a16 | 10,312 | 0 - 4 |
| Dragonwing Q-6690 | ONNX | w8a16 | 22,035 | 0 - 203 |

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido tradicional; el modelo requiere entre 1 y 203 MB de memoria pico según chipset y precisión, según las mediciones de Qualcomm.
- GPU recomendadas: no se especifican GPU de escritorio; el modelo está optimizado para NPU Hexagon de Qualcomm (Snapdragon 8 Gen 1/3/Elite, Dragonwing IQ-8275, QCS8550, QCS6490, Q-6690, etc.).
- Cabe en GPU consumer: sí, por tamaño (21,4 MB en float), aunque no hay métricas publicadas para RTX 4090 o similares; puede ejecutarse vía ONNX Runtime en cualquier GPU compatible.
- Opciones de despliegue: ONNX Runtime (1.30.0), Qualcomm AI Engine Direct (QNN) con QAIRT 2.51, TFLite, y la librería `qai-hub-models` para exportación personalizada.
- Latencia: entre 1,6 ms y 22 ms según chipset y precisión; throughput no publicado explícitamente, pero la latencia sub-3 ms en chipsets de gama alta sugiere más de 300 inferencias por segundo en NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque |
|---|---|---|---|---|
| Mobile-VIT (Qualcomm) | 5,57 M | 224x224 | BSD-3-Clause | Clasificacion en NPU Qualcomm |
| MobileNetV3 | ~5,4 M (Large) | 224x224 | Apache 2.0 | Clasificacion movil, CNN pura |
| EfficientNet-B0 | ~5,3 M | 224x224 | Apache 2.0 | Clasificacion movil, CNN con scaling |
| MobileViT original (Apple) | ~5,6 M (XS) | 224x224 | BSD-3-Clause | Vision transformer hibrido |

La ventaja diferencial de la variante de Qualcomm es la disponibilidad de artefactos precompilados para NPU Hexagon y métricas de latencia en hardware real, algo que los checkpoints originales de MobileNetV3, EfficientNet o MobileViT no ofrecen de fábrica.

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto, audio ni secuencias; no es un LLM ni un modelo multimodal generativo.
- Entrenado solo sobre ImageNet (1.000 clases): el rendimiento en dominios fuera de distribución (imágenes médicas, satelitales, industriales) puede degradarse significativamente sin ajuste fino.
- Riesgo de sesgo heredado del dataset ImageNet, que presenta desequilibrios demográficos y geográficos conocidos.
- No se han publicado métricas de precisión (top-1/top-5) en la model card; no es posible evaluar la exactitud sin ejecutar el modelo.
- La cuantización w8a16 puede introducir una pérdida de precisión no cuantificada en la documentación.
- Licencia BSD-3-Clause permite uso comercial con atribución, pero conviene revisar los términos de los artefactos QNN_DLC y las dependencias de QAIRT.
- Las latencias publicadas corresponden a condiciones de laboratorio de Qualcomm; el rendimiento real puede variar según la carga del dispositivo y la versión del SDK.
- No se especifican idiomas porque no aplica, pero tampoco se documenta el soporte de etiquetas en otros idiomas más allá del inglés estándar de ImageNet.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Mobile-VIT
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/mobile_vit
- Repositorio GitHub de ai-hub-models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/mobile_vit
- Implementación original de MobileViT (Apple): https://github.com/apple/ml-cvnets
- Artículo MobileViT: https://arxiv.org/abs/2110.02178
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
