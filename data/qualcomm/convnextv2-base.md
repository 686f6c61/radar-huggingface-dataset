# qualcomm/ConvNextV2-Base

## Resumen

ConvNextV2-Base es un modelo de visión por computador para clasificación de imágenes y uso como backbone, distribuido por Qualcomm en su catálogo Qualcomm AI Hub Models. No es un modelo entrenado por Qualcomm: se trata de la implementación de ConvNeXt V2-Base de la librería Transformers de Hugging Face, con checkpoints de ImageNet, reexportada y optimizada para ejecutarse en dispositivos con aceleración NPU de Qualcomm (Snapdragon, Dragonwing y QCS).

El modelo resuelve la necesidad de desplegar un backbone convolucional moderno en entornos de borde (móvil, PC con Snapdragon, IoT industrial) con artefactos listos para producción en ONNX, QNN_DLC y TFLite, además de cuantización w8a16. Con 88,7 M de parámetros y entrada de 224x224, ocupa 339 MB en float y 91,7 MB en w8a16, lo que lo hace viable en memoria de dispositivos móviles.

Su relevancia actual radica en que permite inferencia en NPU con latencias de 5,6 a 28,6 ms según el chipset, evitando la dependencia de GPU o nube en aplicaciones de visión en tiempo real. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt V2 (red convolucional pura, backbone de clasificación de imágenes) |
| Parametros totales | 88,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada de imagen 224x224) |
| Tipos de cuantizacion | float (FP32/FP16 según runtime) y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (librería), ONNX (float, w8a16), QNN_DLC (float, w8a16), TFLite (float) |

## Arquitectura y entrenamiento

ConvNeXt V2 es una red neuronal convolucional pura que moderniza el diseño de ResNet incorporando elementos propios de los transformers (convoluciones depthwise de gran kernel, normalización LayerNorm y activación GELU). La innovación principal de la versión V2 es el Fully Convolutional Masked Autoencoder (FCMAE), un preentrenamiento auto-supervisado con enmascaramiento que mejora la representación aprendida, junto con la capa Global Response Normalization (GRN) que evita la colapso de características. El paper de referencia es arXiv:2301.00808.

El checkpoint distribuido en este repositorio está entrenado para clasificación en ImageNet (1000 clases) y puede emplearse como extractor de características para tareas downstream (detección, segmentación, clasificación fine-tuned). Qualcomm no aporta detalles sobre el dataset de entrenamiento ni sobre el proceso de ajuste; el modelo base proviene de la implementación de Hugging Face Transformers. La aportación de Qualcomm es la exportación y compilación para el runtime QAIRT 2.51 y el perfilado en dispositivos concretos.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet.
- Extracción de características como backbone para modelos de visión personalizados (detección, segmentación, clasificación fine-tuned).
- Ejecución en NPU de Qualcomm con los runtimes ONNX Runtime 1.30.0 y QAIRT 2.51.
- Soporte de cuantización w8a16 para reducir huella de memoria (91,7 MB frente a 339 MB en float).
- Exportación con formas de entrada personalizadas y pesos fine-tuned mediante la librería Qualcomm AI Hub Models.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.

## Casos de uso

- Clasificación de imágenes en tiempo real en móviles: con latencias de 5,6 a 13 ms en Snapdragon 8 Elite/8 Gen 3, el modelo puede procesar fotogramas de cámara en streaming para categorización de escenas o filtrado de contenido.
- Inspección visual en dispositivos industriales: sobre Qualcomm Dragonwing IQ-8275 o QCS8550, con 13-21 ms por inferencia, se puede integrar en líneas de producción para detección de defectos por clasificación de recortes.
- Backbone para modelos de visión en el borde: al ser un extractor de características genérico, se puede fine-tunear y exportar con formas personalizadas para tareas específicas (por ejemplo, clasificación de cultivos o señalización) manteniendo la aceleración NPU.
- Aplicaciones de accesibilidad en PC con Snapdragon X Elite: con 14-18 ms por imagen, se puede usar en herramientas de descripción de escenas o reconocimiento de objetos en tiempo real.
- Preprocesado en pipelines de visión en cámaras IP o domótica: la versión w8a16 (91,7 MB) cabe en memoria de dispositivos con recursos limitados y permite clasificación continua con bajo consumo.
- Prototipado y validación en Qualcomm AI Hub Workbench: el flujo de compilación, perfilado y evaluación permite comparar latencias entre chipsets antes de comprometerse con un despliegue, útil para selección de hardware.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 en ImageNet) en la información disponible. La model card solo proporciona métricas de rendimiento de inferencia por chipset y precisión:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 7,095 | 1 - 374 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 7,469 | 0 - 378 |
| Snapdragon X2 Elite | ONNX | float | 7,873 | 2 - 2 |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 8,529 | 0 - 384 |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 11,985 | 1 - 374 |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 13,038 | 0 - 552 |
| Snapdragon X Elite | ONNX | float | 17,794 | 183 - 183 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 28,567 | 1 - 358 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 5,649 | 0 - 288 |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | w8a16 | 9,573 | 0 - 262 |
| Snapdragon X2 Elite | ONNX | w8a16 | 6,045 | 1 - 1 |
| Snapdragon X Elite | ONNX | w8a16 | 14,256 | 91 - 91 |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a16 | 9,801 | 0 - 336 |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 17,908 | 0 - 333 |

En todos los casos la unidad de cómputo principal es la NPU. La cuantización w8a16 reduce el tiempo de inferencia entre un 15 % y un 38 % según el chipset y recorta la memoria pico de forma notable (por ejemplo, de 183 MB a 91 MB en Snapdragon X Elite).

## Requisitos de hardware

- VRAM/memoria: 339 MB en float y 91,7 MB en w8a16 para los pesos; la memoria pico de ejecución medida varía entre 1 MB y 552 MB según chipset y precisión.
- GPU recomendadas: no aplica; el modelo está optimizado para NPU de Qualcomm. Para ejecución en GPU convencional se puede usar el checkpoint original de Hugging Face Transformers (PyTorch).
- Cabe en dispositivos móviles y de borde con Snapdragon 8 Gen 1 o superior, Snapdragon X Elite/X2 Elite y la familia Dragonwing/QCS.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLite; exportación personalizada con la librería Qualcomm AI Hub Models.
- Latencia: 5,6-28,6 ms por imagen de 224x224 en NPU según chipset y precisión; throughput aproximado de 35 a 175 imágenes por segundo en los chipsets más rápidos (cálculo derivado de la latencia publicada).

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| ConvNextV2-Base (Qualcomm) | 88,7 M | 224x224 | Apache 2.0 | Clasificación/backbone optimizado para NPU Qualcomm | ONNX, QNN_DLC, TFLite |
| ConvNeXt V2-Base (Hugging Face) | 88,7 M | 224x224 | Apache 2.0 | Modelo original en PyTorch | PyTorch/safetensors |
| ResNet-50 | 25,6 M | 224x224 | Apache 2.0 | Clasificación CNN clásica | PyTorch, ONNX |
| ViT-Base/16 | 86 M | 224x224 | Apache 2.0 | Clasificación transformer | PyTorch, ONNX |

La ventaja diferencial de esta ficha frente al checkpoint original de Hugging Face es la disponibilidad de artefactos compilados y perfilados para NPU de Qualcomm, con métricas de latencia por chipset. Frente a ResNet-50 ofrece mayor capacidad de representación (88,7 M frente a 25,6 M de parámetros) a costa de mayor huella; frente a ViT-Base mantiene la eficiencia de las convoluciones en dispositivos de borde.

## Limitaciones y advertencias

- Es un modelo de clasificación de imágenes: no procesa texto, audio ni vídeo de forma nativa.
- No se publican métricas de precisión (top-1/top-5) en la información disponible; no se puede verificar el rendimiento real en ImageNet sin evaluarlo.
- El checkpoint está entrenado en ImageNet; el rendimiento en dominios muy distintos (imágenes médicas, satelitales, industriales) requerirá fine-tuning.
- La cuantización w8a16 puede degradar ligeramente la precisión frente a float; no se documenta la caída exacta.
- Los artefactos están optimizados para chipsets Qualcomm; en GPU o CPU convencionales el rendimiento no está garantizado y conviene usar el checkpoint original.
- La model card no detalla sesgos del dataset de entrenamiento (ImageNet tiene sesgos conocidos de representación y etiquetado).
- Aunque la licencia Apache 2.0 permite uso comercial, el uso de los runtimes QAIRT y QNN_DLC puede estar sujeto a los términos de Qualcomm.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; conviene validar la versión y el mantenimiento antes de adoptarlo en producción.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/ConvNextV2-Base
- Página del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/convnext_v2_base
- Librería Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/convnext_v2_base
- Implementación de referencia en Transformers: https://github.com/huggingface/transformers/blob/main/src/transformers/models/convnextv2/modeling_convnextv2.py
- Paper ConvNeXt V2 (arXiv:2301.00808): https://arxiv.org/abs/2301.00808
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
