# qualcomm/ConvNext-Tiny

## Resumen

ConvNext-Tiny es un modelo de clasificacion de imagenes basado en la arquitectura ConvNeXt, publicado por Qualcomm en su repositorio de Hugging Face. Se trata de una exportacion optimizada del checkpoint ConvNext-Tiny original de torchvision, entrenado sobre ImageNet, y empaquetado en formatos listos para desplegar en dispositivos con aceleracion NPU de Qualcomm (Snapdragon, Dragonwing y QCS). El modelo resuelve la tarea de clasificacion de imagenes a 224x224 y tambien puede emplearse como backbone para tareas de vision mas complejas.

La relevancia de esta ficha no reside en una arquitectura novedosa (ConvNeXt es un diseno convolucional puro de 2022, descrito en el paper arXiv:2201.03545), sino en el trabajo de compilacion y cuantizacion que Qualcomm realiza para que el modelo funcione con latencias de milisegundos sobre NPU. Con 28,6 millones de parametros y un tamano de 109 MB en float, es un modelo pequeno y rapido, pensado para inferencia en el borde (edge) mas que para servidores.

El repositorio ocupa 11,5 GB porque incluye multiples artefactos pre-exportados (ONNX, QNN_DLC y TFLITE en precisiones float, w8a16 y w8a8), no porque el modelo en si sea grande. La licencia es BSD-3-Clause, lo que facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura, no transformer) |
| Parametros totales | 28,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 224x224) |
| Tipos de cuantizacion | float, w8a16, w8a8 |
| Idiomas soportados | no disponible (clasificacion de imagenes, sin componente linguistico) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (tambien checkpoints PyTorch via torchvision) |

## Arquitectura y entrenamiento

ConvNeXt es una red neuronal convolucional moderna que adopta decisiones de diseno inspiradas en los transformers (convoluciones depthwise de 7x7, normalizacion LayerNorm, activacion GELU, estructura de bloques tipo stage) manteniendo la simplicidad de una CNN. La variante Tiny tiene 28,6 M de parametros y procesa entradas de 224x224 pixeles. El checkpoint publicado por Qualcomm corresponde al modelo ConvNext-Tiny de torchvision, entrenado sobre ImageNet.

No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens/imagenes de entrenamiento, la composicion del dataset mas alla de ImageNet, ni si hubo etapas de ajuste fino adicionales por parte de Qualcomm. El trabajo de Qualcomm se centra en la exportacion, compilacion y perfilado mediante Qualcomm AI Hub Workbench (QAIRT 2.51), generando artefactos optimizados para NPU. No se mencionan innovaciones como decodificacion especulativa ni atencion lineal, ya que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion de imagenes de ImageNet a resolucion 224x224.
- Uso como backbone convolucional para modelos de vision mas complejos (deteccion, segmentacion, clasificacion multietiqueta) previo ajuste fino.
- Inferencia acelerada en NPU de Qualcomm con latencias de 1-9 ms segun chipset y precision.
- Soporte de cuantizacion w8a16 y w8a8 para reducir huella de memoria (de 109 MB float a 28,9 MB en w8a16).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual.
- No dispone de modo thinking, vision generativa, audio ni generacion de texto.

## Casos de uso

- Clasificacion de imagenes en tiempo real en movil: el modelo corre en NPU Snapdragon con latencias de 1,1-2,6 ms, adecuado para previsualizacion de camara o etiquetado instantaneo.
- Backbone para modelos de vision personalizados: se puede tomar el checkpoint y ajustar fino para deteccion de objetos o clasificacion de dominios especificos (por ejemplo, defectos en fabricacion).
- Moderacion de contenido visual en el dispositivo: clasificar imagenes localmente sin enviar datos a la nube, aprovechando la licencia BSD-3-Clause y la baja latencia.
- Clasificacion en dispositivos IoT y edge (Dragonwing IQ-8275, QCS8550): con 4-8 ms de inferencia y consumo de memoria de 5-17 MB, encaja en hardware embebido con NPU.
- Preprocesado en pipelines de vision: usar el modelo como extractor de caracteristicas o filtro previo antes de modelos mayores.
- Prototipado rapido con ONNX Runtime: los artefactos ONNX float permiten validar el modelo en cualquier plataforma antes de pasar a QNN_DLC en hardware Qualcomm.

## Benchmarks y rendimiento

La model card incluye una tabla de rendimiento por dispositivo (tiempo de inferencia y memoria pico). Se resume a continuacion una seleccion representativa:

| Chipset | Runtime | Precision | Tiempo inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 1,114 | 1-78 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 1,311 | 0-82 | NPU |
| Snapdragon X2 Elite | ONNX | float | 1,333 | 2-2 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 2,026 | 0-135 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 8,572 | 0-137 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 0,86 | 0-96 | NPU |
| Snapdragon X Elite | ONNX | w8a16 | 2,187 | 29-29 | NPU |

No se han publicado en la informacion disponible resultados de exactitud (top-1, top-5) sobre ImageNet ni comparaciones con otros modelos en terminos de precision.

## Requisitos de hardware

- VRAM estimada: el modelo float ocupa 109 MB de pesos; en w8a16 baja a 28,9 MB. La memoria pico reportada en NPU oscila entre 1 y 137 MB segun chipset.
- GPU recomendadas: no se proporcionan datos de GPU de escritorio; el modelo esta optimizado para NPU de Qualcomm (Snapdragon, Dragonwing, QCS).
- Cabe en GPU consumer: si, por su tamano (28,6 M de parametros) cabe en cualquier GPU consumer, aunque los artefactos publicados estan pensados para NPU movil.
- Opciones de despliegue: ONNX Runtime (1.30.0), QAIRT 2.51 (QNN_DLC), TFLITE; exportacion personalizada via Qualcomm AI Hub Models.
- Latencia y throughput: 1,1-8,6 ms por inferencia en NPU segun dispositivo; en w8a16 se observan mejoras (por ejemplo, 0,86 ms en Snapdragon 8 Elite Gen 5 frente a 1,311 ms en float).

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento (exactitud) de modelos comparables, por lo que la comparacion se limita a caracteristicas estructurales.

| Modelo | Parametros | Entrada | Licencia | Enfoque |
|---|---|---|---|---|
| ConvNext-Tiny (Qualcomm) | 28,6 M | 224x224 | BSD-3-Clause | Clasificacion, optimizado NPU Qualcomm |
| ConvNext-Tiny (torchvision original) | 28,6 M | 224x224 | BSD-3-Clause | Clasificacion, checkpoint de referencia |
| Otros backbones CNN ligeros | no disponible | no disponible | no disponible | no disponible |

No se dispone de comparaciones con alternativas como MobileNet, EfficientNet o ViT-Tiny en la informacion facilitada.

## Limitaciones y advertencias

- Modelo puramente de vision: no procesa texto, no soporta conversacion ni razonamiento.
- Entrenado sobre ImageNet: puede presentar sesgos de las clases y la distribucion de ImageNet; el rendimiento fuera de ese dominio no esta garantizado.
- Riesgo de clasificaciones erroneas en imagenes fuera de distribucion o con clases no representadas.
- No se han publicado metricas de exactitud en la informacion disponible, por lo que no se puede validar su calidad frente al checkpoint original.
- La licencia BSD-3-Clause permite uso comercial, pero conviene revisar las condiciones de los artefactos pre-exportados y de QAIRT.
- Los artefactos estan optimizados para NPU Qualcomm; en otras plataformas el rendimiento puede diferir.
- El repositorio ocupa 11,5 GB por los multiples formatos incluidos; no es un indicador del tamano real del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/ConvNext-Tiny
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/convnext_tiny
- Repositorio AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/convnext_tiny
- Implementacion de referencia en torchvision: https://github.com/pytorch/vision/blob/main/torchvision/models/convnext.py
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
