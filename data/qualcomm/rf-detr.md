# qualcomm/RF-DETR

## Resumen

RF-DETR es un modelo de deteccion de objetos basado en la arquitectura DETR (Detection Transformer) desarrollado originalmente por Roboflow y redistribuido por Qualcomm como paquete optimizado para dispositivos con chipsets Snapdragon y Dragonwing. El modelo esta entrenado sobre el dataset COCO y su proposito es la deteccion de objetos en imagenes con una unica pasada de inferencia (single-shot), sin necesidad de etapas de propuesta de regiones como en los detectores clasicos de dos etapas.

La version publicada por Qualcomm en Hugging Face corresponde al checkpoint RF-DETR-small con una resolucion de entrada de 512x512, 28,5 millones de parametros y un tamano en coma flotante de 110 MB (31,8 MB en cuantizacion w8a16). El repositorio incluye artefactos pre-exportados en formatos ONNX (float y w8a16) y QNN_DLC (float), listos para ejecutarse sobre la NPU de los chipsets Qualcomm mediante el runtime QAIRT 2.51.

Su relevancia actual radica en que ofrece un pipeline de deteccion de objetos de ultima generacion (DETR) ya compilado y perfilado para hardware movil y de borde, con tiempos de inferencia que van desde 10,754 ms hasta 320,881 ms segun el chipset y la precision, lo que facilita el despliegue en produccion sin necesidad de reexportar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DETR (Detection Transformer) |
| Parametros totales | 28,5 M (variante small) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | float, w8a16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (float, w8a16), QNN_DLC (float), PyTorch (repo) |

## Arquitectura y entrenamiento

RF-DETR emplea la arquitectura DETR (Detection Transformer), un enfoque de deteccion de objetos que combina un backbone de extraccion de caracteristicas con un decoder basado en mecanismos de atencion (attention) que predice directamente las cajas delimitadoras y las clases de los objetos en una sola pasada. A diferencia de los detectores tradicionales basados en anchors o en propuestas de regiones, DETR formula la deteccion como un problema de prediccion de conjuntos y utiliza matching bipartito durante el entrenamiento para asignar predicciones a objetos reales.

El modelo esta entrenado sobre el dataset COCO. La model card indica que esta basado en la implementacion de RF-DETR de Roboflow (github.com/roboflow/rf-detr). No se proporcionan en la informacion disponible detalles sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de ajuste fino adicionales como RLHF o DPO (no aplicables a un modelo de vision). Qualcomm ha realizado la optimizacion y exportacion del checkpoint para su ejecucion en NPU de chipsets Snapdragon y Dragonwing mediante Qualcomm AI Hub Workbench.

## Capacidades

- Deteccion de objetos en imagenes con una unica pasada de inferencia (single-shot detection).
- Prediccion de cajas delimitadoras y clases de objetos sobre las 80 categorias del dataset COCO.
- Entrada de imagen de 512x512 pixeles (variante small); variantes disponibles con resoluciones de 384x384 (nano), 576x576 (medium) y 560x560 (base).
- Ejecucion optimizada en NPU de chipsets Qualcomm (Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing IQ-8275, QCS8550, entre otros).
- Soporte de cuantizacion w8a16 para reducir el tamano del modelo de 110 MB a 31,8 MB.
- Exportacion a ONNX (float y w8a16) y QNN_DLC (float) para despliegue en dispositivos Qualcomm.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues (es un modelo exclusivamente de vision para deteccion de objetos).

## Casos de uso

- Deteccion de objetos en tiempo real en dispositivos moviles: el modelo se ejecuta en la NPU de chipsets Snapdragon 8 Elite con tiempos de inferencia de 17,947 ms en float y 15,171 ms en w8a16, lo que permite procesar video a mas de 50 FPS en un telefono de gama alta.
- Vision artificial en camaras de seguridad y vigilancia: con 28,5 M de parametros y 110 MB en float, el modelo cabe en dispositivos de borde con recursos limitados y puede detectar personas, vehiculos y objetos en flujos de video continuos.
- Automatizacion industrial y control de calidad: la deteccion de objetos sobre imagenes de 512x512 permite inspeccionar piezas en cadenas de produccion, identificando defectos o componentes fuera de posicion en tiempo real sobre hardware Dragonwing.
- Robotica y navegacion autonoma: el modelo puede integrarse en sistemas embebidos con NPU Qualcomm para la deteccion de obstaculos y objetos del entorno, con latencias inferiores a 50 ms en la mayoria de chipsets listados.
- Analisis de imagenes en aplicaciones de realidad aumentada: la baja latencia (10,754 ms en Snapdragon 8 Elite Extreme Gen 6 con w8a16) permite superponer informacion sobre objetos detectados en el mundo real sin retardo perceptible.
- Procesamiento en el borde sin conexion a la nube: al ejecutarse localmente en la NPU, el modelo permite aplicaciones de deteccion de objetos en entornos sin conectividad, como agricultura de precision o monitorizacion remota, manteniendo la privacidad de las imagenes.
- Integracion en pipelines de vision personalizados: mediante la libreria Qualcomm AI Hub Models, los desarrolladores pueden reexportar el modelo con pesos ajustados (fine-tuned), formas de entrada personalizadas y configuraciones de dispositivo especificas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (mAP, mAP@50, etc.) en la informacion disponible. La model card proporciona unicamente metricas de rendimiento de inferencia (tiempo en milisegundos y memoria pico en MB) por chipset y precision. A continuacion se muestran algunos de los datos disponibles:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | w8a16 | 10,754 | 7 - 389 | NPU |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 14,311 | 15 - 305 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 15,171 | 6 - 361 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 17,947 | 12 - 304 | NPU |
| Snapdragon X2 Elite | ONNX | w8a16 | 15,287 | 5 - 5 | NPU |
| Snapdragon X Elite | ONNX | w8a16 | 31,867 | 28 - 28 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 37,857 | 6 - 443 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a16 | 32,491 | 3 - 10 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | w8a16 | 31,067 | 7 - 13 | NPU |
| Dragonwing Q-6690 | ONNX | w8a16 | 320,881 | 8 - 491 | NPU |
| Dragonwing Q-8750 | ONNX | w8a16 | 17,447 | 8 - 355 | NPU |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en el sentido de GPU dedicada; el modelo esta disenado para ejecutarse en NPU de chipsets Qualcomm. El tamano del modelo es de 110 MB en float y 31,8 MB en w8a16, con un rango de memoria pico de 3 MB a 491 MB segun el chipset y la precision.
- GPU recomendadas: no aplica; el modelo esta optimizado para NPU de chipsets Snapdragon y Dragonwing. No se proporcionan requisitos para GPU NVIDIA o AMD.
- Cabe en consumer GPU: no disponible (el modelo esta orientado a hardware movil y de borde con NPU Qualcomm).
- Opciones de despliegue: ONNX Runtime 1.30.0 con QAIRT 2.51 (formatos ONNX float y w8a16), QNN_DLC float con QAIRT 2.51, y la libreria Qualcomm AI Hub Models para exportacion personalizada.
- Latencia y throughput estimados: tiempos de inferencia entre 10,754 ms (Snapdragon 8 Elite Extreme Gen 6, w8a16) y 320,881 ms (Dragonwing Q-6690, w8a16) segun el chipset. El throughput no se proporciona explicitamente, pero puede derivarse como el inverso del tiempo de inferencia (aproximadamente 93 FPS en el chipset mas rapido y 3,1 FPS en el mas lento).

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precision en la informacion proporcionada para comparar RF-DETR con otros detectores de objetos. A continuacion se comparan caracteristicas estructurales con alternativas conocidas de la misma categoria (deteccion de objetos basada en transformer o en una sola etapa):

| Modelo | Parametros | Resolucion de entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RF-DETR (small) | 28,5 M | 512x512 | Apache 2.0 | Hugging Face (qualcomm/RF-DETR), exportaciones ONNX y QNN_DLC |
| RF-DETR (nano) | no disponible | 384x384 | Apache 2.0 | Variante soportada, no publicada en este repo |
| RF-DETR (medium) | no disponible | 576x576 | Apache 2.0 | Variante soportada, no publicada en este repo |
| RF-DETR (base) | no disponible | 560x560 | Apache 2.0 | Variante soportada, no publicada en este repo |

No se dispone de informacion sobre otros modelos comparables (como DETR original, Deformable DETR, YOLO o RT-DETR) en la informacion proporcionada, por lo que no se puede realizar una comparativa de rendimiento con ellos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. El modelo esta entrenado sobre COCO, por lo que su rendimiento en clases no presentes en dicho dataset sera limitado.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; en deteccion de objetos, el riesgo se traduce en falsos positivos o falsos negativos en las predicciones, especialmente en condiciones de baja iluminacion, oclusion o clases poco representadas.
- Limitaciones de contexto o idioma: no aplica (modelo de vision). La resolucion de entrada esta fijada en 512x512 para la variante small, lo que limita la deteccion de objetos muy pequenos.
- Restricciones de licencia para uso comercial: la licencia Apache 2.0 permite uso comercial, modificacion y distribucion, siempre que se incluya el aviso de copyright y la licencia. No se identifican restricciones adicionales en la informacion disponible.
- Caveats para produccion: el modelo esta optimizado para NPU de chipsets Qualcomm; su despliegue en otros hardware requerira reexportacion. Los tiempos de inferencia varian significativamente entre chipsets (de 10,754 ms a 320,881 ms), por lo que es necesario validar el rendimiento en el dispositivo objetivo. La cuantizacion w8a16 reduce el tamano del modelo pero puede afectar la precision de deteccion, aunque no se proporcionan datos de mAP para cuantificar dicho impacto. No se proporcionan metricas de precision (mAP) en la model card, lo que impide evaluar la calidad de las detecciones sin realizar pruebas adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/RF-DETR
- RF-DETR en Qualcomm AI Hub: https://aihub.qualcomm.com/models/rf_detr
- Repositorio Qualcomm AI Hub Models (RF-DETR): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/rf_detr
- Implementacion original de RF-DETR (Roboflow): https://github.com/roboflow/rf-detr
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/rf_detr/releases/v0.70.0/rf_detr-onnx-float.zip
- Descarga ONNX w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/rf_detr/releases/v0.70.0/rf_detr-onnx-w8a16.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/rf_detr/releases/v0.70.0/rf_detr-qnn_dlc-float.zip
- Imagen de demostracion: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/rf_detr/web-assets/model_demo.png
