# qualcomm/Inception-v4

## Resumen

Inception-v4 es una red neuronal convolucional para clasificacion de imagenes, originalmente publicada por Google en 2016 (arXiv:1602.07261) y distribuida aqui por Qualcomm como paquete optimizado para sus dispositivos. El modelo clasifica imagenes del dataset ImageNet y puede emplearse como backbone en arquitecturas mas complejas. Esta version concreta parte de la implementacion de `timm/inception_v4.tf_in1k` y se redistribuye con pesos pre-exportados listos para desplegar en NPU de Qualcomm.

El repositorio incluye artefactos en ONNX, QNN_DLC y TFLite, tanto en precision float como en cuantizacion w8a8, con el objetivo de ejecutar inferencia de baja latencia en chipsets Snapdragon y Dragonwing. Con 42,6 millones de parametros y una entrada de 299x299, el modelo ocupa 163 MB en float y 41,6 MB en w8a8, lo que lo hace viable en dispositivos moviles y de borde.

Su relevancia actual radica en la disponibilidad de binarios ya compilados y perfilados con Qualcomm AI Hub Workbench, que permiten medir tiempos de inferencia reales por chipset (del orden de 1 a 8 ms segun dispositivo y precision) sin necesidad de recompilar el modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN (Inception-v4, familia Inception con modulos Inception y reduccion) |
| Parametros totales | 42,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 299x299) |
| Tipos de cuantizacion | float y w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (modelo de clasificacion de imagenes) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLite (float y w8a8); checkpoint original en PyTorch/timm |

## Arquitectura y entrenamiento

Inception-v4 es una red convolucional profunda que combina modulos Inception con conexiones residuales y bloques de reduccion que disminuyen la resolucion espacial mientras aumentan el numero de canales. La arquitectura original fue disenada para clasificacion de ImageNet y suele utilizarse como extractor de caracteristicas en tareas de vision por computador.

En esta ficha no se detallan los datos de entrenamiento ni el proceso de optimizacion (fine-tuning, destilacion o RLHF), ya que la model card no los documenta. El checkpoint declarado es el de ImageNet de `timm/inception_v4.tf_in1k`. La aportacion de Qualcomm no es el entrenamiento, sino la exportacion y compilacion para NPU mediante Qualcomm AI Hub Workbench, con variantes float y w8a8 y soporte de configuraciones personalizadas (pesos propios, formas de entrada y dispositivo objetivo) a traves de la libreria `qai-hub-models`.

## Capacidades

- Clasificacion de imagenes de ImageNet (1000 clases) a partir de entradas de 299x299.
- Uso como backbone para modelos de vision mas complejos (deteccion, segmentacion, clasificacion especifica).
- Inferencia acelerada en NPU de chipsets Qualcomm (Snapdragon y Dragonwing).
- Ejecucion en precision float y en cuantizacion w8a8.
- Soporte de exportacion a ONNX, QNN_DLC y TFLite.
- No dispone de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente de vision.

## Casos de uso

- Clasificacion de imagenes en dispositivos moviles: el modelo, con 42,6 M de parametros y 41,6 MB en w8a8, puede ejecutarse en la NPU de un Snapdragon 8 Gen 3 en menos de 1 ms por inferencia, lo que permite clasificacion en tiempo real en la camara.
- Preprocesado en aplicaciones de galeria: etiquetado automatico de fotos en el dispositivo sin enviar imagenes a la nube, con latencias de 0,6 a 1,7 ms segun chipset en w8a8.
- Backbone para modelos de deteccion o segmentacion: al ser una CNN de proposito general, se puede congelar y anadir cabezas especificas para tareas de inspeccion visual en fabrica o control de calidad.
- Sistemas de borde con requisitos de privacidad: clasificacion de imagenes medicas o industriales en dispositivo, evitando la transmision de datos sensibles.
- Filtrado y moderacion de contenido visual: clasificacion rapida de imagenes en pipelines de ingesta para descartar categorias no permitidas antes de un analisis mas profundo.
- Prototipado en Qualcomm AI Hub: usar los binarios pre-exportados para validar latencia y consumo de memoria en chipsets objetivo antes de integrar el modelo en produccion.
- Clasificacion en tiempo real en drones o robots: gracias a la baja latencia y al bajo consumo de memoria (rango de 0 a 143 MB segun dispositivo y precision), es adecuado para plataformas con recursos limitados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (top-1, top-5) en la informacion disponible. La model card solo incluye metricas de rendimiento de inferencia por chipset:

| Runtime | Precision | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 1,918 | 0 - 60 | NPU |
| ONNX | float | Snapdragon 8 Elite For Galaxy | 2,368 | 0 - 55 | NPU |
| ONNX | float | Snapdragon X2 Elite | 2,081 | 1 - 1 | NPU |
| ONNX | float | Snapdragon X Elite | 3,943 | 82 - 82 | NPU |
| ONNX | float | Snapdragon 8 Gen 3 | 2,963 | 0 - 103 | NPU |
| ONNX | float | Snapdragon 8 Gen 1 | 6,763 | 1 - 109 | NPU |
| ONNX | w8a8 | Snapdragon 8 Elite Gen 5 For Galaxy | 0,693 | 0 - 100 | NPU |
| ONNX | w8a8 | Snapdragon 8 Elite For Galaxy | 0,854 | 0 - 96 | NPU |
| ONNX | w8a8 | Snapdragon X2 Elite | 0,657 | 0 - 0 | NPU |
| ONNX | w8a8 | Snapdragon X Elite | 1,331 | 40 - 40 | NPU |
| ONNX | w8a8 | Snapdragon 8 Gen 3 | 0,946 | 0 - 139 | NPU |
| ONNX | w8a8 | Snapdragon 8 Gen 1 | 1,717 | 0 - 143 | NPU |
| ONNX | w8a8 | Dragonwing QCS6490 | 5,787 | 1 - 5 | NPU |
| ONNX | w8a8 | Dragonwing IQ-8275 | 1,478 | 1 - 5 | NPU |
| ONNX | w8a8 | Dragonwing QCS8550 (Proxy) | 1,38 | 0 - 50 | NPU |
| ONNX | w8a8 | QCS8450 | 1,717 | 0 - 143 | NPU |

## Requisitos de hardware

- VRAM/RAM estimada: 163 MB en float y 41,6 MB en w8a8 para los pesos; la memoria pico reportada en inferencia oscila entre 0 y 143 MB segun chipset y precision.
- GPU recomendadas: no se proporcionan recomendaciones para GPU de escritorio; el modelo esta orientado a NPU de Qualcomm.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: ONNX Runtime (version 1.30.0), QAIRT 2.51, QNN_DLC y TFLite; exportacion personalizada mediante la libreria Qualcomm AI Hub Models.
- Latencia y throughput: inferencias de 0,657 a 1,717 ms en w8a8 y de 1,636 a 7,903 ms en float, segun el chipset (ver tabla de benchmarks).

## Comparativa con modelos similares

No se dispone de datos de comparacion con otros modelos en la informacion proporcionada. Como referencia de categoria, Inception-v4 compite historicamente con otras CNN de clasificacion como ResNet-50 o Inception-ResNet-v2, pero no se incluyen aqui sus metricas para realizar una comparativa rigurosa.

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si existe riesgo de clasificaciones erroneas en imagenes fuera de la distribucion de ImageNet.
- El modelo esta entrenado para 1000 clases de ImageNet; no reconoce categorias fuera de ese conjunto sin reentrenamiento.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones de los artefactos compilados de Qualcomm y del checkpoint original de `timm`.
- Las metricas de rendimiento corresponden a chipsets Qualcomm concretos; en hardware distinto el comportamiento puede variar significativamente.
- La cuantizacion w8a8 reduce el tamano y la latencia, pero puede degradar la precision de clasificacion; no se reportan datos de dicha degradacion.
- No se especifican requisitos de version de SDK mas alla de QAIRT 2.51 y ONNX Runtime 1.30.0.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Inception-v4
- Modelo base en timm: https://huggingface.co/timm/inception_v4.tf_in1k
- Paper original: https://arxiv.org/abs/1602.07261
- Repositorio Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/inception_v4
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/inception_v4
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
