# qualcomm/ResNet50

## Resumen

ResNet50 es una red neuronal convolucional (CNN) de 50 capas publicada originalmente en el artículo "Deep Residual Learning for Image Recognition" (arXiv:1512.03385) y distribuida en este repositorio por Qualcomm como checkpoint pre-exportado para dispositivos con aceleración NPU de Qualcomm. El modelo clasifica imágenes del dataset ImageNet (1.000 clases) y también puede emplearse como backbone para tareas de visión por computador más complejas.

Qualcomm mantiene esta versión optimizada dentro de su ecosistema Qualcomm AI Hub Models, con artefactos ya compilados en ONNX, QNN_DLC y TFLite, tanto en precisión float como cuantizados w8a8. El objetivo es facilitar el despliegue en chipsets Snapdragon y Dragonwing con latencias inferiores a 3 ms por inferencia en NPU.

Con 25,5 millones de parámetros y 97,4 MB en float (25,1 MB en w8a8), es un modelo ligero y maduro, adecuado como referencia para pipelines de clasificación en el borde y como componente base en arquitecturas de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN residual (ResNet50, 50 capas con conexiones residuales) |
| Parametros totales | 25,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada 224x224 RGB) |
| Tipos de cuantizacion | float y w8a8 (activaciones y pesos a 8 bits) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLite (float y w8a8); implementación de referencia en PyTorch/torchvision |

## Arquitectura y entrenamiento

ResNet50 es una red convolucional residual con 50 capas organizadas en bloques bottleneck (convoluciones 1x1, 3x3 y 1x1) y conexiones residuales que permiten entrenar redes profundas sin degradación del gradiente. La implementación de referencia procede de `torchvision.models.resnet`, y el checkpoint incluido está entrenado sobre ImageNet (1.000 clases).

Qualcomm no ha entrenado el modelo desde cero: parte de los pesos estándar de ResNet50 y genera artefactos optimizados para NPU de Qualcomm mediante Qualcomm AI Hub Workbench. Las variantes cuantizadas w8a8 aplican cuantización de 8 bits a pesos y activaciones, reduciendo el tamaño de 97,4 MB a 25,1 MB y aproximadamente duplicando la velocidad de inferencia en NPU. No se dispone de información detallada sobre el dataset exacto, número de épocas ni técnicas de aumentación empleadas en el entrenamiento original.

## Capacidades

- Clasificación de imágenes en las 1.000 clases de ImageNet con entrada 224x224 RGB.
- Uso como backbone convolucional para extracción de características en tareas de detección, segmentación o clasificación personalizada.
- Exportación y compilación para NPU de Qualcomm (Snapdragon y Dragonwing) mediante QNN_DLC, ONNX y TFLite.
- Ejecución en precisión float o cuantización w8a8.
- Personalización mediante reentrenamiento y exportación con formas de entrada personalizadas a través de la librería `qai-hub-models`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).

## Casos de uso

- Clasificación de imágenes en el borde: el modelo se ejecuta en NPU de Snapdragon con latencias de 0,4 a 2,9 ms por imagen, lo que permite clasificar fotogramas de vídeo en tiempo real en dispositivos móviles sin enviar datos a la nube.
- Backbone para modelos de visión personalizados: al ser una CNN bien conocida y con pesos preentrenados en ImageNet, se puede congelar o afinar para tareas específicas (detección de defectos, clasificación médica, reconocimiento de productos) y exportar de nuevo con `qai-hub-models`.
- Filtrado y organización de galerías en dispositivos: clasificar automáticamente fotos en categorías amplias (animales, vehículos, comida) en el propio teléfono, reduciendo coste de cómputo y mejorando la privacidad.
- Sistemas de vigilancia o control de calidad industrial: la inferencia sub-3 ms en NPU permite procesar líneas de producción o cámaras de seguridad a alta cadencia con hardware de bajo consumo.
- Prototipado en Android: los artefactos TFLite y ONNX permiten integrar el modelo en aplicaciones Android mediante NNAPI o QNN, sirviendo como línea base antes de adoptar modelos más grandes.
- Evaluación comparativa de hardware: las métricas publicadas por Qualcomm (latencia y memoria pico por chipset) permiten usar ResNet50 como benchmark estandarizado para medir el rendimiento de NPU en distintos SoC.
- Aplicaciones de accesibilidad: clasificación en tiempo real de escenas capturadas por la cámara para asistencia a personas con discapacidad visual, aprovechando la baja latencia en dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (top-1/top-5 en ImageNet) en la información disponible. La model card únicamente incluye métricas de inferencia en hardware Qualcomm:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,915 | 0 - 51 |
| Snapdragon X2 Elite | ONNX | float | 0,965 | 2 - 2 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | float | 1,075 | 0 - 52 |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 1,434 | 0 - 82 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 2,87 | 0 - 68 |
| Snapdragon X2 Elite | ONNX | w8a8 | 0,412 | 1 - 1 |
| Snapdragon 8 Elite Gen 5 For Galaxy | ONNX | w8a8 | 0,545 | 0 - 57 |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a8 | 0,674 | 0 - 89 |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a8 | 1,053 | 0 - 91 |

La cuantización w8a8 reduce aproximadamente a la mitad el tiempo de inferencia respecto a float en los mismos chipsets.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: 97,4 MB en float y 25,1 MB en w8a8 para los pesos; la memoria pico medida en NPU oscila entre 1 MB y 91 MB según chipset y precisión.
- GPU recomendadas: no aplica específicamente; el modelo está optimizado para NPU de Qualcomm. En GPU convencional puede ejecutarse vía ONNX Runtime o PyTorch sin optimizaciones específicas.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, etc.) y en dispositivos móviles de gama media-alta con NPU Snapdragon.
- Opciones de despliegue: Qualcomm AI Hub Workbench, QNN (QAIRT 2.51), ONNX Runtime 1.30.0, TFLite, y PyTorch/torchvision como implementación de referencia.
- Latencia y throughput: entre 0,4 ms y 2,9 ms por imagen en NPU de chipsets Snapdragon/Dragonwing; el throughput equivalente supera las 300 imágenes por segundo en los chipsets más rápidos en w8a8.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque |
|---|---|---|---|---|
| ResNet50 (Qualcomm) | 25,5 M | 224x224 | BSD-3-Clause | CNN residual, optimizado para NPU Qualcomm |
| ResNet18 | ~11,7 M | 224x224 | BSD-3-Clause | CNN residual más ligera, menor precisión |
| MobileNetV2 | ~3,5 M | 224x224 | Apache 2.0 | CNN ligera para móvil, menor precisión en ImageNet |
| EfficientNet-B0 | ~5,3 M | 224x224 | Apache 2.0 | CNN con escalado compuesto, mejor eficiencia parámetro/precisión |
| ViT-B/16 | ~86 M | 224x224 | Apache 2.0 | Transformer de visión, mayor coste computacional |

No se dispone de datos comparativos de precisión en la información proporcionada; la comparación se basa en arquitectura, tamaño y licencia.

## Limitaciones y advertencias

- El modelo está entrenado exclusivamente sobre ImageNet (1.000 clases); no reconoce categorías fuera de ese conjunto sin reentrenamiento.
- No es un modelo de lenguaje ni multimodal: no procesa texto, audio ni vídeo de forma nativa.
- La cuantización w8a8 puede introducir una ligera pérdida de precisión frente a float; conviene validar en el caso de uso concreto.
- Los artefactos pre-exportados están orientados a NPU de Qualcomm; en otros hardware las ventajas de rendimiento desaparecen y debe usarse la implementación de referencia de PyTorch.
- Licencia BSD-3-Clause: permite uso comercial con atribución y sin endoso; revisar los términos completos antes de distribuir.
- Como cualquier CNN entrenada en ImageNet, puede presentar sesgos en clases subrepresentadas y errores en condiciones de iluminación, oclusión o dominios muy distintos al de entrenamiento.
- No se han publicado métricas de precisión (top-1/top-5) en la información disponible; para aplicaciones críticas debe medirse el rendimiento real sobre el dataset objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/ResNet50
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/resnet50
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models
- Implementación específica de ResNet50 en el repositorio: https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/resnet50
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/resnet.py
- Artículo original ResNet: https://arxiv.org/abs/1512.03385
- Web de Qualcomm: https://www.qualcomm.com/
