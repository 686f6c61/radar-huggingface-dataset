# qualcomm/ConvNextV2-Base

## Resumen

ConvNextV2-Base es la exportación optimizada por Qualcomm del backbone ConvNeXt V2 en su variante Base, pensada para ejecutar clasificación de imágenes sobre dispositivos con aceleración NPU de Qualcomm (Snapdragon, Dragonwing). El modelo original es una red convolucional moderna publicada en el paper arXiv:2301.00808 por Meta AI y colaboradores; esta ficha corresponde a los artefactos precompilados y cuantizados que Qualcomm distribuye a través de Qualcomm AI Hub Models v0.70.0.

La variante Base cuenta con 88,7 millones de parámetros y opera sobre entradas de 224x224 píxeles para clasificar las 1000 clases de ImageNet. Además de la tarea de clasificación directa, puede emplearse como backbone de extracción de características en modelos de visión de mayor complejidad, con pesos ajustados o preentrenados.

Su relevancia práctica reside en el despliegue: Qualcomm ofrece pesos en ONNX, QNN_DLC y TFLite, en precisión float y w8a16, con tiempos de inferencia medidos en NPU de entre 7 y 29 ms según el chipset (por ejemplo, 5,649 ms en w8a16 sobre Snapdragon 8 Elite Gen 5 for Galaxy). Está bajo licencia Apache 2.0, lo que facilita su uso comercial en aplicaciones de visión embebida.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | ConvNeXt V2 (red convolucional con bloques residuales y normalización LayerNorm) |
| Parámetros totales | 88,7 M |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; resolución de entrada 224x224 píxeles) |
| Tipos de cuantización | Float (FP32/FP16 según runtime) y w8a16 (pesos int8, activaciones int16) |
| Idiomas soportados | No disponible (modelo de imágenes, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLite (PyTorch como librería base) |

## Arquitectura y entrenamiento

ConvNeXt V2 es una red convolucional puramente convolucional que moderniza la arquitectura ResNet adoptando decisiones de diseño propias de los transformers de visión: convoluciones depthwise de gran kernel, normalización LayerNorm en lugar de BatchNorm, activación GELU y estructura de bloques con escalado híbrido por canal y por espacio. En la versión V2 se introduce una arquitectura Fully Convolutional Masked Autoencoder (FCMAE) que combina enmascarado aleatorio de parches con una pérdida de reconstrucción, junto con una capa de normalización global (GRN, Global Response Normalization) que mitiga la colapso de canales en convoluciones quemadas.

El checkpoint publicado corresponde a un modelo preentrenado y ajustado en ImageNet, aunque la model card de Qualcomm no detalla el número exacto de tokens o imágenes de entrenamiento ni si se empleó RLHF/DPO (no aplica en visión). La innovación destacable en esta ficha no está en el modelo en sí, sino en la cadena de compilación de Qualcomm AI Hub Workbench, que genera artefactos optimizados para NPU con precisión float y w8a16, midiendo tiempos de inferencia y memoria pico en distintos SoCs. Existen variantes del modelo exportado con la misma arquitectura y pesos, solo cambiando el runtime y la precisión.

## Capacidades

- Clasificación de imágenes en las 1000 clases de ImageNet.
- Extracción de características como backbone para tareas de visión de mayor nivel (detección, segmentación, reidentificación, clasificación fine-tuned).
- Inferencia eficiente en NPU de Qualcomm (Snapdragon X Elite, X2 Elite, 8 Elite, 8 Gen 1, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450).
- Cuantización w8a16 con reducción de tamaño a 91,7 MB frente a 339 MB en float, manteniendo compatibilidad con QAIRT 2.51.
- Exportación con formas de entrada y pesos personalizados mediante la librería ai-hub-models v0.70.0.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües, por ser un modelo puramente de visión.

## Casos de uso

- Clasificación de imágenes en dispositivos móviles: permite etiquetar fotos capturadas por la cámara del terminal en la NPU en menos de 12 ms (Snapdragon 8 Elite / X Elite en float), sin enviar datos a la nube.
- Monitorización de vídeo en la periferia: integrado en cámaras IP o gateways con Snapdragon QCS8550/QCS8450 para detectar categorías de objetos en flujos continuos a 28 ms por fotograma (float) o 17,9 ms (w8a16).
- Backbone para modelos de visión custom: se puede recargar el checkpoint y fine-tunear la cabeza de clasificación para conjuntos propios (defectos industriales, especies de fauna, clases médicas) y reexportar con ai-hub-models.
- Reconocimiento visual en robótica industrial: Dragonwing IQ-9075 o IQ-8275 con latencias de 13-22 ms permiten clasificación en lazo cerrado de piezas fabricadas.
- Aplicaciones de realidad aumentada: la clasificación de escena en la NPU del Snapdragon 8 Elite Extreme Gen 6 (7,095 ms en float) permite activar overlays AR con latencia baja.
- Filtrado de contenido en clientes de mensajería: clasificación en local de imágenes salientes y entrantes con el modelo w8a16 (91,7 MB) para no depender de un servidor externo.
- Investigación en modelos de visión embebida: referencia para reproducir benchmarks de ConvNeXt V2 con cuantización w8a16 sobre una familia amplia de SoCs documentada por Qualcomm.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (top-1/top-5 ImageNet) en la información disponible. Qualcomm sí publica métricas de inferencia por dispositivo:

| Chipset | Runtime | Precisión | Tiempo (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 7,095 | 1 - 374 | NPU |
| Snapdragon 8 Elite Gen 5 for Galaxy Mobile | ONNX | float | 7,469 | 0 - 378 | NPU |
| Snapdragon X2 Elite | ONNX | float | 7,873 | 2 - 2 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 8,529 | 0 - 384 | NPU |
| Snapdragon 8 Elite for Galaxy Mobile | ONNX | float | 11,985 | 1 - 374 | NPU |
| Snapdragon X Elite | ONNX | float | 17,794 | 183 - 183 | NPU |
| Dragonwing QCS8550 (proxy) | ONNX | float | 17,679 | 1 - 3 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 21,238 | 1 - 5 | NPU |
| Dragonwing IQ-9075 | ONNX | float | 22,184 | 0 - 4 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 28,567 | 1 - 358 | NPU |
| QCS8450 | ONNX | float | 28,567 | 1 - 358 | NPU |
| Snapdragon 8 Elite Gen 5 for Galaxy Mobile | ONNX | w8a16 | 5,649 | 0 - 288 | NPU |
| Snapdragon X2 Elite | ONNX | w8a16 | 6,045 | 1 - 1 | NPU |
| Snapdragon 8 Elite for Galaxy Mobile | ONNX | w8a16 | 9,573 | 0 - 262 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a16 | 13,313 | 1 - 5 | NPU |
| Dragonwing QCS8550 (proxy) | ONNX | w8a16 | 13,537 | 0 - 98 | NPU |
| Snapdragon X Elite | ONNX | w8a16 | 14,256 | 91 - 91 | NPU |
| Dragonwing IQ-9075 | ONNX | w8a16 | 14,349 | 1 - 4 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 17,908 | 0 - 333 | NPU |
| QCS8450 | ONNX | w8a16 | 17,908 | 0 - 333 | NPU |

## Requisitos de hardware

- Tamaño en float: 339 MB; en w8a16: 91,7 MB. Adecuado para SoCs con NPU dedicada y memoria compartida.
- GPUs de escritorio o centro de datos (A100, H100, RTX 4090): no se han publicado métricas de Qualcomm para estas plataformas; el modelo puede ejecutarse en PyTorch/ONNX Runtime en cualquier GPU CUDA, pero sin datos de rendimiento en la ficha.
- Cabe en GPU de consumo por tamaño (88,7 M de parámetros, 339 MB en float), aunque el objetivo declarado es NPU Qualcomm; en RTX 4090 o similar sería trivial en memoria, pero el rendimiento no está documentado.
- Despliegue: ONNX Runtime 1.30.0 sobre QAIRT 2.51, QNN_DLC vía QAIRT 2.51, TFLite; exportación reproducible con la librería ai-hub-models v0.70.0.
- Latencia medida en NPU: entre 7,095 ms y 28,567 ms en float y entre 5,649 ms y 17,908 ms en w8a16 según chipset. Memoria pico observada entre 1 MB y 384 MB según dispositivo y precisión.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/Entrada | Rendimiento conocido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvNextV2-Base (esta ficha, Qualcomm) | 88,7 M | 224x224 | 7-29 ms en NPU Qualcomm | Apache 2.0 | Hugging Face y Qualcomm AI Hub |
| ConvNeXt V2 (Meta AI, checkpoint original) | 88,7 M | 224x224 | No disponible en la información | Apache 2.0 | Hugging Face (repo original) |
| Otras variantes ConvNeXt V2 (Tiny, Small, Large) | No disponible en la información | 224x224 | No disponible | Apache 2.0 | Hugging Face |
| Backbones comparables (p. ej., ResNet-50, EfficientNet-B4) | No disponible en la información | 224x224 | No disponible | Varias | Hugging Face y ONNX Model Zoo |

## Limitaciones y advertencias

- Sesgos heredados de ImageNet-1k: el espacio de etiquetas es fijo (1000 clases) y puede presentar sesgos por la composición del dataset de entrenamiento (representación geográfica y cultural desigual).
- Riesgo de alucinación: al ser un clasificador, no genera texto, pero puede producir confidencias altas incorrectas en clases visualmente próximas o en dominios fuera de distribución.
- Limitación de entrada: 224x224 píxeles; para resoluciones mayores o tareas de detección/segmentación hay que usarlo como backbone y añadir cabezas específicas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del checkpoint original de ConvNeXt V2 y de cualquier peso ajustado por terceros que se cargue sobre la arquitectura.
- Los tiempos publicados por Qualcomm son con QAIRT 2.51 y ONNX Runtime 1.30.0 sobre NPU; cualquier cambio de runtime o de versión puede alterar las latencias.
- Las métricas de memoria pico en la tabla presentan rangos amplios (hasta 384 MB) que dependen del chipset y de la carga del sistema; en producción conviene perfilar en el dispositivo objetivo.
- No hay idiomas ni capacidades de texto: no usar en tareas de NLP.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/ConvNextV2-Base
- Modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/convnext_v2_base
- Librería ai-hub-models (v0.70.0) en GitHub: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/convnext_v2_base
- Repositorio de Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models
- Implementación de referencia en transformers: https://github.com/huggingface/transformers/blob/main/src/transformers/models/convnextv2/modeling_convnextv2.py
- Paper ConvNeXt V2 (arXiv:2301.00808): https://arxiv.org/abs/2301.00808
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm Corporation: https://www.qualcomm.com/
