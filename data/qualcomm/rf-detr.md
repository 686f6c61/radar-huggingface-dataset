# qualcomm/RF-DETR

## Resumen

RF-DETR es un modelo de deteccion de objetos basado en la familia DETR (Detection Transformer), entrenado sobre el conjunto de datos COCO y publicado por Qualcomm en su repositorio de Hugging Face. No se trata de un modelo entrenado desde cero por Qualcomm, sino de una exportacion optimizada del RF-DETR original de Roboflow, empaquetada para su despliegue en dispositivos con aceleracion NPU de Qualcomm (Snapdragon, Dragonwing y QCS).

El checkpoint incluido en este repositorio corresponde a la variante RF-DETR-small con una resolucion de entrada de 512x512, 28,5 millones de parametros y un tamano en precision float de 110 MB (31,8 MB en cuantizacion w8a16). El repositorio ofrece artefactos pre-exportados en ONNX (float y w8a16) y QNN_DLC, listos para ejecutarse en el runtime de Qualcomm (QAIRT 2.51), asi como la posibilidad de reexportar con configuraciones personalizadas mediante la libreria Qualcomm AI Hub Models.

Su relevancia radica en que permite ejecutar un detector de objetos moderno en el borde (edge) con latencias del orden de 10-70 ms por inferencia en NPUs de movil y PC, sin necesidad de GPU dedicada, lo que facilita casos de uso de vision por computador en tiempo real sobre dispositivos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR (Detection Transformer), variante RF-DETR-small |
| Parametros totales | 28,5 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (float, w8a16) y QNN_DLC (float) |

## Arquitectura y entrenamiento

RF-DETR es un detector de objetos de la familia DETR, que emplea un backbone de extraccion de caracteristicas seguido de un transformer encoder-decoder que predice directamente las cajas delimitadoras y las clases sin necesidad de componentes post-procesado como NMS (Non-Maximum Suppression). La variante empaquetada en este repositorio es la small, con entrada de 512x512 y 28,5 M de parametros. El model card menciona tambien variantes nano (384x384), medium (576x576) y base (560x560), aunque no se detallan sus parametros.

El modelo fue entrenado sobre el dataset COCO para la tarea de deteccion de objetos. No se proporciona en la informacion disponible el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de ajuste como RLHF o DPO (no aplicables a un detector de vision). La innovacion principal de este repositorio no es el entrenamiento, sino la optimizacion y exportacion del modelo para NPUs de Qualcomm mediante Qualcomm AI Hub Workbench, con artefactos compilados para QAIRT 2.51 y ONNX Runtime 1.30.0.

## Capacidades

- Deteccion de objetos en imagenes con salida de cajas delimitadoras y clases (entrenado sobre las categorias de COCO).
- Inferencia sobre resolucion de entrada de 512x512 (variante small).
- Ejecucion acelerada en NPU de Qualcomm mediante ONNX Runtime o QNN_DLC.
- Cuantizacion w8a16 para reducir el tamano del modelo de 110 MB a 31,8 MB y mejorar la latencia.
- Exportacion con formas de entrada personalizadas y pesos ajustados (fine-tuned) mediante la libreria Qualcomm AI Hub Models.
- No soporta generacion de texto, razonamiento, codigo, matematicas, tool calling, agentes ni capacidades multilingues, al ser un modelo puramente de vision.

## Casos de uso

- Deteccion de objetos en tiempo real en moviles: el modelo puede ejecutarse en la NPU de un Snapdragon 8 Elite con latencias de 17-21 ms por inferencia en float y 15-17 ms en w8a16, adecuado para aplicaciones de camara que requieren procesamiento por debajo de 30 fps.
- Vision por computador en PC con Snapdragon X Elite: con 39 ms en float y 32 ms en w8a16, permite integrar deteccion de objetos en aplicaciones de escritorio o videoconferencia sin GPU dedicada.
- Automatizacion industrial en dispositivos Dragonwing: los chipsets IQ-8275, IQ-9075 y QCS8550 ofrecen latencias de 31-49 ms, utiles para inspeccion visual en camaras IP o robots de bajo consumo.
- Analisis de imagenes en el borde para retail: conteo de personas o productos en tiendas mediante dispositivos QCS6490 o Q-6690, donde la cuantizacion w8a16 reduce el uso de memoria a 8-12 MB.
- Pipelines de vision embebida en Android: el tag `android` y los artefactos ONNX permiten integrar el modelo en aplicaciones Android mediante ONNX Runtime, con soporte para QAIRT 2.51.
- Prototipado y ajuste fino: la opcion de exportar con pesos personalizados permite reentrenar RF-DETR-small sobre un dataset propio (por ejemplo, defectos de fabricacion) y compilarlo para un chipset Qualcomm concreto.
- Deteccion en drones o camaras de bajo consumo: los chipsets QCS8450 y QCS8550 (proxy) con latencias de 31-68 ms y memoria pico de 7-13 MB en w8a16 son adecuados para plataformas con restricciones termicas y de bateria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (mAP, recall, etc.) en la informacion disponible. El model card solo proporciona metricas de rendimiento de inferencia (tiempo y memoria pico) por chipset y runtime. A continuacion se muestran algunos de los datos disponibles:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 14,311 | 15 - 305 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 17,947 | 12 - 304 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 20,93 | 11 - 298 | NPU |
| Snapdragon X2 Elite | ONNX | float | 19,001 | 15 - 15 | NPU |
| Snapdragon X Elite | ONNX | float | 39,355 | 58 - 58 | NPU |
| Snapdragon 8 Gen 3 Mobile | ONNX | float | 28,956 | 0 - 391 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 68,307 | 13 - 423 | NPU |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | w8a16 | 10,754 | 7 - 389 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 15,171 | 6 - 361 | NPU |
| Snapdragon X Elite | ONNX | w8a16 | 31,867 | 28 - 28 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a16 | 32,491 | 3 - 10 | NPU |
| Dragonwing QCS6490 | ONNX | w8a16 | 145,061 | 8 - 12 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | QNN_DLC | float | 16,899 | 0 - 335 | NPU |

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional, ya que el modelo esta disenado para ejecutarse en NPU de dispositivos Qualcomm. El modelo en float ocupa 110 MB y en w8a16 31,8 MB; la memoria pico reportada en ejecucion oscila entre 0 y 491 MB segun el chipset y la precision.
- GPU recomendadas: no se proporcionan recomendaciones de GPU dedicada (A100, H100, RTX 4090, etc.) en la informacion disponible. El modelo esta optimizado para NPUs de Qualcomm.
- Cabe en consumer GPU: no disponible. El model card no menciona ejecucion en GPU de consumo; los artefactos son ONNX y QNN_DLC para NPU.
- Opciones de despliegue: ONNX Runtime 1.30.0 con QAIRT 2.51, QNN_DLC con QAIRT 2.51, y la libreria Qualcomm AI Hub Models para exportacion personalizada.
- Latencia y throughput estimados: latencias de 10,75 ms (w8a16, Snapdragon 8 Elite Extreme Gen 6) a 145 ms (w8a16, Dragonwing QCS6490) por inferencia. El throughput no se reporta explicitamente, pero a partir de las latencias se puede estimar entre aproximadamente 7 y 93 inferencias por segundo segun el chipset.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precision de RF-DETR en la informacion proporcionada, por lo que la comparativa se limita a caracteristicas estructurales. Como alternativas de la misma categoria (deteccion de objetos en el borde) se pueden considerar:

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RF-DETR-small (este repo) | 28,5 M | 512x512 | Apache 2.0 | ONNX, QNN_DLC; optimizado para NPU Qualcomm |
| RF-DETR (original, Roboflow) | no disponible | variantes nano/small/medium/base | no disponible en la informacion | GitHub de Roboflow |
| YOLO (familia) | no disponible en la informacion | no disponible | no disponible | no disponible |
| DETR clasico | no disponible en la informacion | no disponible | no disponible | no disponible |

No se han proporcionado datos comparativos de rendimiento (mAP, latencia) frente a estos modelos en la informacion disponible, por lo que no es posible establecer una comparativa cuantitativa rigurosa.

## Limitaciones y advertencias

- Sesgos conocidos: al estar entrenado sobre COCO, el modelo hereda los sesgos de ese dataset en cuanto a categorias, distribucion geografica y contextos representados; no se detallan en la informacion disponible.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto, pero si existe riesgo de falsos positivos y falsos negativos en la deteccion, especialmente con objetos o clases poco representadas en COCO.
- Limitaciones de contexto o idioma: no aplica (modelo de vision sin capacidades linguisticas). La resolucion de entrada esta fijada en 512x512 para la variante small, lo que puede limitar la deteccion de objetos muy pequenos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, siempre que se conserve el aviso de licencia y las atribuciones correspondientes. No se indican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el modelo esta optimizado especificamente para NPUs de Qualcomm; el rendimiento en otras plataformas (GPU NVIDIA, CPU x86) no se reporta. La cuantizacion w8a16 puede degradar la precision de deteccion respecto a float, aunque no se proporcionan datos de mAP para cuantificar la perdida. El numero de descargas (23) y likes (9) es bajo, lo que sugiere un ecosistema de usuarios reducido y poca validacion comunitaria.
- El model card esta parcialmente truncado en la informacion proporcionada (la tabla de rendimiento QNN_DLC aparece cortada), por lo que pueden faltar datos de algunos chipsets.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/RF-DETR
- Pagina del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/rf_detr
- Repositorio Qualcomm AI Hub Models (RF-DETR): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/rf_detr
- Implementacion original de RF-DETR (Roboflow): https://github.com/roboflow/rf-detr
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/rf_detr/releases/v0.69.0/rf_detr-onnx-float.zip
- Descarga ONNX w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/rf_detr/releases/v0.69.0/rf_detr-onnx-w8a16.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/rf_detr/releases/v0.69.0/rf_detr-qnn_dlc-float.zip
- Web de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
