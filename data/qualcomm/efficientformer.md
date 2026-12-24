# qualcomm/EfficientFormer

## Resumen
EfficientFormer es un modelo de clasificacion de imagenes basado en vision transformer, publicado por Qualcomm en su repositorio `qualcomm/EfficientFormer`. Esta pensado para ejecutarse en dispositivos de Qualcomm (moviles Snapdragon, plataformas Dragonwing y QCS) mediante assets preexportados en ONNX, QNN_DLC y TFLite, y no como un modelo generalista de transformers de lenguaje.

La version distribuida corresponde al checkpoint `efficientformer_l1_300d`, con 12,3 millones de parametros y resolucion de entrada fija de 224x224. Su proposito es la clasificacion de imagenes de ImageNet en el dispositivo, con latencias sub-milisegundo en NPU de ultima generacion y apenas 46,9 MB en precision float (12,2 MB en w8a16).

Su relevancia actual radica en el despliegue en el borde: los pesos ya estan compilados y perfilados con Qualcomm AI Hub Workbench, lo que permite integrar un clasificador ligero en Android o en plataformas embebidas sin necesidad de conversiones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision transformer (EfficientFormer, checkpoint l1_300d) |
| Parametros totales | 12,3 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (clasificacion de imagenes, entrada 224x224) |
| Tipos de cuantizacion | float, w8a16 (ONNX y QNN_DLC); float tambien en TFLite |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLite (repositorio con libreria pytorch) |

## Arquitectura y entrenamiento
EfficientFormer es una familia de vision transformers disenada para ser eficiente tanto en calculo como en latencia, combinando bloques de atencion con dimensiones reducidas y un proceso de destilacion durante el entrenamiento para aproximar el comportamiento de redes convolucionales. El modelo base proviene de la implementacion de Snap Research (`snap-research/EfficientFormer`) y ha sido reempaquetado por Qualcomm con assets precompilados para su NPU.

Qualcomm no ha publicado en la model card detalles sobre el dataset de entrenamiento, numero de tokens ni uso de RLHF/DPO; el modelo se evalua sobre ImageNet segun la propia descripcion. Lo que si documenta es el pipeline de compilacion: los assets se generan con `qai-hub-models` y se perfilan con `Qualcomm AI Hub Workbench`, con targets de SDK QAIRT 2.51 y ONNX Runtime 1.30.0. La innovacion practica no esta en el entrenamiento, sino en el empaquetado y la verificacion de latencia en silicio real.

## Capacidades
- Clasificacion de imagenes de 224x224 sobre las clases de ImageNet.
- Inferencia en el dispositivo (on-device) sobre NPU de Qualcomm con latencias inferiores a 1 ms en varios chipsets.
- Exportacion con configuraciones personalizadas (pesos ajustados, formas de entrada, dispositivo y runtime) mediante la libreria `qai-hub-models`.
- Compatibilidad con varias rutas de despliegue: ONNX (float y w8a16), QNN_DLC (float y w8a16) y TFLite (float).
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso
- Clasificacion de imagenes en Android con NPU: usando el asset QNN_DLC en w8a16, el modelo cabe en 12,2 MB y se ejecuta en decimas de milisegundo en Snapdragon 8 Elite, lo que permite procesar fotogramas de camara en tiempo real sin descargar a la CPU.
- Filtrado previo en pipelines de vision: como clasificador ligero de bajo coste, se usa antes de un modelo mayor para descartar imagenes que no pertenecen a las clases de interes.
- Clasificacion en plataformas IoT (Dragonwing y QCS): con assets TFLite o ONNX, se puede integrar en dispositivos de vision industrial con presupuestos de memoria del orden de 4-92 MB.
- Etiquetado en el borde para privacidad: al ejecutar la inferencia en el dispositivo, las imagenes no salen del terminal, lo que encaja con escenarios de galerias fotograficas o camaras de seguridad.
- Prototipado rapido con el SDK de Qualcomm: el flujo preexportado evita conversion manual a QNN, por lo que sirve como baseline funcional para medir latencia y memoria en NPU antes de invertir en un modelo propio.
- Extraccion de caracteristicas para clasificadores posteriores: al ser un backbone pequeno (12,3 M de parametros) se puede usar como extractor congelado en tareas de clasificacion de dominio especifico.
- Demos en el navegador o en apps de escritorio con ONNX Runtime: el asset ONNX float (46,9 MB) permite ejecutar el modelo en CPU con una integracion directa.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de precision (top-1/top-5) en la informacion disponible. Los datos de rendimiento disponibles son de latencia y memoria en NPU de Qualcomm:

| Chipset | Runtime | Precision | Latencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 0,51 | 1-44 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 0,599 | 1-45 | NPU |
| Snapdragon 8 Elite Gen 5 for Galaxy | ONNX | float | 0,574 | 0-46 | NPU |
| Snapdragon X2 Elite | ONNX | float | 0,551 | 2-2 | NPU |
| Snapdragon X Elite | ONNX | float | 1,209 | 25-25 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 4,979 | 1-83 | NPU |
| Snapdragon 8 Elite Gen 5 for Galaxy | ONNX | w8a16 | 0,458 | 0-68 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 1,503 | 0-92 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 1,434 | 1-5 | NPU |
| Dragonwing IQ-9075 | ONNX | float | 1,446 | 1-4 | NPU |

## Requisitos de hardware
- VRAM/memoria: 46,9 MB en float y 12,2 MB en w8a16 para los pesos; memoria pico medida entre 1 MB y 92 MB segun chipset y precision.
- GPU recomendadas: no aplica GPU de escritorio; el modelo esta optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1 en adelante, Snapdragon X Elite/X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, Q-6690 y QCS8450/QCS8550).
- Cabe en consumer GPU: si, por tamano, pero los assets publicados no estan orientados a CUDA; la ruta natural es CPU via ONNX Runtime o NPU via QAIRT.
- Opciones de despliegue: ONNX Runtime (1.30.0), QAIRT 2.51 (QNN_DLC), TFLite, y la libreria `qai-hub-models` para exportaciones personalizadas.
- Latencia y throughput: 0,458-0,642 ms en chipsets de gama alta (8 Elite, X2 Elite, Q-8750), 1,2-1,5 ms en X Elite y Dragonwing IQ-8275/IQ-9075, y 1,5-5 ms en Snapdragon 8 Gen 1 y QCS6490/Q-6690. El throughput maximo aproximado es de 1.500-2.000 imagenes/segundo en los chipsets mas rapidos, solo con el modelo cargado.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Destino | Disponibilidad |
|---|---|---|---|---|---|
| EfficientFormer (Qualcomm) | 12,3 M | 224x224 | Apache 2.0 | NPU Qualcomm, CPU (ONNX/TFLite) | Repositorio Qualcomm AI Hub |
| EfficientFormerV2 (Snap) | No disponible en esta ficha | 224x224 | Apache 2.0 | GPU/CPU genericos | Repositorio oficial de Snap Research |
| MobileNetV3 | No disponible en esta ficha | 224x224 | Apache 2.0 | Movil, NPU y CPU | Ampliamente distribuido |
| DEIT-Tiny | No disponible en esta ficha | 224x224 | Apache 2.0 | GPU/CPU | Hugging Face y repositorios de vision |

Los datos de parametros, contexto y rendimiento de los modelos comparables no estan en la informacion proporcionada; las cifras de EfficientFormer son las unicas verificadas en la model card.

## Limitaciones y advertencias
- Solo cubre clasificacion de imagenes a 224x224; no es un modelo de lenguaje ni soporta generacion de texto.
- La model card no documenta sesgos conocidos, pero al estar entrenado sobre ImageNet hereda los sesgos de ese conjunto de datos.
- No se publican metricas de precision (top-1/top-5) ni de calibracion; no se puede garantizar el rendimiento en dominios distintos de ImageNet.
- La cuantizacion w8a16 puede degradar la precision respecto a float; no se proporcionan curvas de degradacion.
- Los assets estan optimizados para el ecosistema Qualcomm (QAIRT, NPU); usarlos en otras plataformas puede requerir recompilacion con ONNX Runtime o TFLite.
- Licencia Apache 2.0: permite uso comercial con obligacion de incluir la licencia y los avisos correspondientes; no hay restricciones adicionales documentadas.
- La libreria y los assets referencian la version v0.70.0 de `qai-hub-models`; versiones distintas pueden requerir ajustes de SDK.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/qualcomm/EfficientFormer
- Implementacion original de EfficientFormer (Snap Research): https://github.com/snap-research/EfficientFormer
- Libreria Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/efficientformer
- Pagina del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/efficientformer
- Articulo arXiv referenciado en las etiquetas: https://arxiv.org/abs/2212.08059
- Descarga de assets ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/efficientformer/releases/v0.70.0/efficientformer-onnx-float.zip
- Descarga de assets ONNX w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/efficientformer/releases/v0.70.0/efficientformer-onnx-w8a16.zip
- Descarga de assets QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/efficientformer/releases/v0.70.0/efficientformer-qnn_dlc-float.zip
- Descarga de assets QNN_DLC w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/efficientformer/releases/v0.70.0/efficientformer-qnn_dlc-w8a16.zip
- Descarga de assets TFLite float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/efficientformer/releases/v0.70.0/efficientformer-tflite-float.zip
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
