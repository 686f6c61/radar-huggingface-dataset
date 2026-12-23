# qualcomm/Mobile-VIT

## Resumen

Mobile-VIT es un modelo de visión por computador de tipo backbone híbrido CNN-transformer, originalmente publicado por Apple (arXiv:2110.02178) y redistribuido por Qualcomm como paquete optimizado para sus dispositivos. Su tarea principal es la clasificación de imágenes del dataset ImageNet, aunque también puede emplearse como backbone en modelos más complejos. Con 5,57 millones de parámetros y una resolución de entrada de 224x224, está diseñado para inferencia en el borde (edge), no para servidores.

Qualcomm publica los pesos ya exportados en formatos ONNX, QNN_DLC y TFLITE, con precisión float y w8a16, junto con métricas de latencia medidas en NPU de chipsets Snapdragon y Dragonwing. El tamaño del modelo es de 21,4 MB en float y 6,56 MB en w8a16, lo que lo hace apto para móviles, cámaras inteligentes y dispositivos IoT con NPU.

La relevancia actual reside en que ofrece una alternativa lista para producción en hardware Qualcomm, con latencias por debajo de los 2 ms en los chipsets más recientes (Snapdragon 8 Elite Extreme Gen 6 Mobile: 1,645 ms en float; Snapdragon 8 Elite Gen 5 For Galaxy Mobile: 1,675 ms en w8a16), y con licencia BSD-3-Clause permisiva para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone híbrido CNN-transformer (MobileViT) |
| Parametros totales | 5,57 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada 224x224 píxeles) |
| Tipos de cuantizacion | float y w8a16 |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (repo), ONNX (float, w8a16), QNN_DLC (float, w8a16), TFLITE (float) |

## Arquitectura y entrenamiento

MobileViT combina convoluciones (CNN) con mecanismos de atención tipo transformer, de ahí su naturaleza híbrida. Está pensado para capturar dependencias globales de la imagen sin el coste computacional de un ViT puro, manteniendo un número reducido de parámetros (5,57 M) y una resolución de entrada de 224x224. El checkpoint publicado está entrenado sobre ImageNet para clasificación de imágenes.

El repositorio de Qualcomm no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset (más allá de ImageNet), ni si se aplicó RLHF/DPO (no aplica en un modelo de visión). La implementación base procede de `apple/ml-cvnets`, y Qualcomm añade el proceso de compilación, perfilado y evaluación mediante Qualcomm AI Hub Workbench. No se documentan innovaciones adicionales como decodificación especulativa o atención lineal en la información disponible.

## Capacidades

- Clasificación de imágenes del dataset ImageNet.
- Uso como backbone para construir modelos más complejos orientados a casos de uso específicos.
- Inferencia optimizada en NPU de dispositivos Qualcomm (Snapdragon y Dragonwing).
- Exportación con configuraciones personalizadas (pesos ajustados, formas de entrada, dispositivo y runtime objetivo) mediante la librería `ai-hub-models`.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo de pensamiento (thinking) ni de etiquetas think.

## Casos de uso

- Clasificación de imágenes en tiempo real en móviles: el modelo procesa una imagen de 224x224 en 1,6-2,3 ms en NPU de Snapdragon 8 Elite, lo que permite clasificar fotogramas de vídeo a más de 400 FPS en el dispositivo.
- Cámaras inteligentes y dispositivos IoT con NPU Qualcomm: con 6,56 MB en w8a16, cabe en memoria muy limitada y puede ejecutarse en chipsets Dragonwing (por ejemplo, QCS6490 a 10,3 ms o IQ-8275 a 3,576 ms).
- Filtrado y etiquetado automático en aplicaciones de galería: clasificación de fotos en el propio teléfono sin enviar datos a la nube, reduciendo latencia y preservando la privacidad.
- Backbone para modelos de detección o segmentación personalizados: al ser un backbone, se puede conectar a cabezas específicas y reentrenar para tareas concretas (por ejemplo, inspección visual en línea de producción).
- Control de calidad en fabricación: clasificación de piezas o defectos en cadenas de montaje con hardware embebido Qualcomm, aprovechando la latencia sub-5 ms en chipsets Dragonwing.
- Prototipado rápido en Qualcomm AI Hub: el flujo de exportación permite compilar y perfilar el modelo en dispositivos alojados antes de desplegarlo, útil para validar viabilidad en un chipset concreto.
- Clasificación offline en dispositivos sin conectividad: al ser un modelo de 6,56 MB en w8a16, puede desplegarse en equipos con recursos restringidos y sin acceso a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (por ejemplo, top-1/top-5 en ImageNet) en la información disponible. Sí se publican métricas de latencia y memoria en NPU para distintos chipsets:

| Chipset | Runtime | Precision | Inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 1,645 | 1 - 65 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 1,869 | 0 - 68 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 1,675 | 0 - 93 |
| Snapdragon X2 Elite | ONNX | float | 2,062 | 2 - 2 |
| Snapdragon X Elite | ONNX | float | 4,104 | 12 - 12 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 6,164 | 1 - 105 |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 4,628 | 0 - 120 |
| Dragonwing QCS6490 | ONNX | w8a16 | 10,312 | 0 - 4 |
| Dragonwing IQ-8275 | ONNX | w8a16 | 3,576 | 0 - 5 |
| Dragonwing Q-6690 | ONNX | w8a16 | 22,035 | 0 - 203 |

No se dispone de comparativas de precisión frente a otros modelos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo pesa 21,4 MB en float y 6,56 MB en w8a16, por lo que cabe en memoria de dispositivo móvil o embebido.
- GPU/NPU recomendadas: NPU de chipsets Qualcomm Snapdragon (8 Elite, 8 Gen 1, X Elite, X2 Elite) y Dragonwing (QCS6490, QCS8550, QCS8450, IQ-8275, IQ-9075, IQ-X7181, Q-8750, Q-6690, Q-7790).
- Cabe en GPU de consumo: sí, por tamaño, aunque la información no documenta ejecución en GPU de consumo; el foco es NPU Qualcomm.
- Opciones de despliegue: ONNX Runtime (versión 1.30.0 en los assets publicados), QAIRT 2.51 (QNN_DLC y TFLITE), y la librería `ai-hub-models` para exportación personalizada.
- Latencia y throughput: latencias de 1,6-2,3 ms en los chipsets más recientes y de hasta 22 ms en el Q-6690 en w8a16; el throughput no se publica de forma explícita, pero a 1,6 ms por imagen equivale a más de 600 inferencias por segundo en el mejor caso.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de modelos comparables en la información proporcionada. Como referencia estructural, MobileViT comparte categoría con otros backbones ligeros para visión (por ejemplo, MobileNet o EfficientNet), pero no se han incluido métricas de comparación en el material disponible.

| Modelo | Parametros | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| Mobile-VIT (Qualcomm) | 5,57 M | 224x224 | BSD-3-Clause | Hugging Face + Qualcomm AI Hub |
| Alternativas ligeras de visión | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo de visión sin capacidades de lenguaje: no sirve para tareas de texto, razonamiento ni agentes.
- No se publican métricas de precisión (top-1/top-5) en la información disponible, por lo que no se puede evaluar su rendimiento frente a otros backbones sin medirlo.
- Entrenado sobre ImageNet: puede presentar sesgos propios del dataset y degradarse en dominios muy distintos (imágenes médicas, satelitales, etc.) sin ajuste fino.
- Riesgo de clasificación errónea en clases ambiguas o fuera de distribución; no hay mecanismo de abstención documentado.
- La licencia BSD-3-Clause permite uso comercial, pero exige mantener el aviso de copyright y la cláusula de no endoso.
- Los assets publicados están orientados a hardware Qualcomm; el rendimiento en otras plataformas no está documentado.
- La versión w8a16 reduce el tamaño a 6,56 MB pero puede introducir pérdida de precisión no cuantificada en la información disponible.
- El repositorio tiene un tamaño de 0,8 GB, mayor que el peso del modelo, debido a los distintos formatos y assets incluidos.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Mobile-VIT
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/mobile_vit
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Repositorio ai-hub-models (Mobile-VIT): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/mobile_vit
- Implementación original de Apple: https://github.com/apple/ml-cvnets
- Paper arXiv:2110.02178: https://arxiv.org/abs/2110.02178
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/mobile_vit/releases/v0.70.0/mobile_vit-onnx-float.zip
- Descarga ONNX w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/mobile_vit/releases/v0.70.0/mobile_vit-onnx-w8a16.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/mobile_vit/releases/v0.70.0/mobile_vit-qnn_dlc-float.zip
- Descarga QNN_DLC w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/mobile_vit/releases/v0.70.0/mobile_vit-qnn_dlc-w8a16.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/mobile_vit/releases/v0.70.0/mobile_vit-tflite-float.zip
