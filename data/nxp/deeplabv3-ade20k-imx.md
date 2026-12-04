# nxp/deeplabv3-ade20k-imx

## Resumen

DeepLabV3+ con backbone MobileNetEdgeTPUV2-XS es una red de segmentacion semantica que, dada una imagen RGB, predice para cada pixel a cual de las 32 clases de ADE20K pertenece. Este repositorio, publicado por NXP, contiene una version pre-cuantizada a int8 en formato TFLite con el grafo de "argmax fusionado": el calculo del indice de clase (redimensionado bilineal mas argmax) esta integrado en el propio grafo, de modo que el modelo devuelve directamente un mapa de indices de clase sin post-procesado adicional.

El modelo original procede del proyecto TensorFlow Models EdgeTPU vision de Google (licencia Apache 2.0) y NXP lo redistribuye compilado para sus plataformas i.MX: i.MX 8M Plus (NPU VeriSilicon via delegado VX de LiteRT), i.MX 93 (NPU Arm Ethos-U65 mediante Vela) e i.MX 95/i.MX 952 (NPU Neutron mediante el SDK eIQ Neutron). No se ha realizado cuantizacion nueva por parte de NXP; el artefacto int8 se toma tal cual del release original.

Con 3,6 millones de parametros y un fichero de 3,75 MB, el interes practico esta en el despliegue en el borde: segmentacion densa a 512x512 sobre hardware embebido de bajo consumo, con un pipeline de inferencia que cabe holgadamente en memoria y que se integra en el runtime eIQ LiteRT que NXP distribuye con sus BSP.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeepLabV3+ con backbone MobileNetEdgeTPUV2-XS (bloques inverted bottleneck con convolucion agrupada) y decoder con ASPP y convoluciones separables |
| Parametros totales | 3,6 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada fija de 512x512x3) |
| Tipos de cuantizacion | int8 (cuantizacion post-entrenamiento de TensorFlow, realizada por los autores originales) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT (derivado de un original Apache 2.0) |
| Formato de pesos | TFLite (LiteRT), int8; variantes compiladas con Vela y eIQ Neutron SDK |
| Entrada | tensor (1, 512, 512, 3) int8 en rango [-128, 127] (restar 128 al RGB uint8) |
| Salida | tensor (1, 512, 512) float32 con indices de clase 0-31 |
| FLOPs | no publicado por los autores originales |
| Tamano del fichero | 3,75 MB (3.934.592 bytes) |
| Numero de clases | 32 (ADE20K) |
| Plataformas objetivo | i.MX 8M Plus, i.MX 93, i.MX 95, i.MX 952 |

## Arquitectura y entrenamiento

La red sigue el esquema clasico de DeepLabV3+: un codificador convolutional que extrae caracteristicas multiescala y un decoder que combina caracteristicas de bajo nivel con la salida del modulo ASPP (Atrous Spatial Pyramid Pooling) para refinar los bordes de la segmentacion. El backbone es MobileNetEdgeTPUV2-XS, una variante disenada especificamente para aceleradores Edge TPU, basada en bloques inverted bottleneck con convoluciones agrupadas que reducen el coste computacional manteniendo capacidad de representacion. El decoder emplea convoluciones separables en profundidad para aligerar el coste.

La innovacion practica de esta variante es el argmax fusionado: el argmax se calcula sobre el mapa de caracteristicas de 256x256 y el mapa de indices resultante se reescala a 512x512 con interpolacion de vecino mas cercano, todo dentro del grafo TFLite. Esto elimina una etapa de post-procesado en el host y reduce la transferencia de datos entre NPU y CPU. No se dispone de informacion sobre el numero de tokens o imagenes de entrenamiento, la composicion exacta del dataset ADE20K empleado ni si hubo ajuste fino adicional; la model card solo indica que la cuantizacion int8 es post-entrenamiento y que el modelo se toma sin modificaciones del release de TensorFlow.

## Capacidades

- Segmentacion semantica densa por pixel sobre 32 clases de ADE20K (cielo, edificio, vegetacion, personas, vehiculos, mobiliario, etc.).
- Salida directa de mapa de indices de clase, sin necesidad de argmax en el host.
- Inferencia cuantizada int8 optimizada para NPU, con delegados especificos por plataforma (VX, Ethos-U, Neutron).
- Entrada de resolucion fija 512x512, adecuada para vision embebida en tiempo real.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo.
- No tiene capacidades multilingues ni de generacion de texto.
- No dispone de modo thinking ni de procesamiento de audio.

## Casos de uso

- Segmentacion de escenas en camaras de vigilancia embebidas: el modelo procesa fotogramas de 512x512 en la NPU del i.MX 8M Plus o i.MX 95, permitiendo separar personas, vehiculos y fondo sin enviar video a la nube.
- Robotica de bajo consumo: un robot movil con SoC i.MX 93 puede usar el mapa de clases para distinguir suelo transitable, obstaculos y personas, alimentando un modulo de navegacion reactiva con la salida a 512x512.
- Agricultura de precision: segmentacion de vegetacion, suelo y cielo en imagenes de dron o camara fija para estimar cobertura vegetal o detectar malas hierbas, aprovechando el bajo coste energetico del int8.
- Asistencia a la conduccion en vehiculos ligeros: separacion de carretera, acera, arboles y edificios en el pipeline de percepcion de un sistema ADAS de gama baja, donde el presupuesto de computo es muy limitado.
- Preprocesado para otros modelos: generar mascaras de region (por ejemplo, recortar el cielo o el fondo) antes de pasar la imagen a un detector o clasificador mas costoso, reduciendo el area a procesar.
- Control de calidad industrial: segmentacion de piezas, superficies y fondos en lineas de inspeccion con camaras fijas, usando el mapa de indices para verificar que la pieza ocupa la region esperada.
- Domotica y wearables: analisis de escenas en dispositivos alimentados por bateria donde el consumo del NPU integrado es el factor limitante.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye mIoU sobre ADE20K ni metricas de latencia o throughput por plataforma.

## Requisitos de hardware

- VRAM: no aplica; el modelo esta pensado para NPU integrada en SoC, no para GPU discreta.
- Memoria: el fichero int8 ocupa 3,75 MB, por lo que cabe en cualquier sistema con unos pocos MB de RAM libre para pesos y buffers de activacion.
- Plataformas recomendadas: NXP i.MX 8M Plus (NPU VeriSilicon via delegado VX de LiteRT), i.MX 93 (Ethos-U65 con Vela), i.MX 95 e i.MX 952 (Neutron NPU con eIQ Neutron SDK 3.1.3, 3.2.1 o 3.2.3).
- GPU de consumo: no es el objetivo del modelo; puede ejecutarse en CPU con el runtime LiteRT, pero sin aceleracion NPU el rendimiento sera limitado.
- Despliegue: runtime eIQ LiteRT (TensorFlow Lite) con el delegado correspondiente; los artefactos precompilados estan versionados por BSP (lf-6.18.20_2.0.0 y lf-6.18.37_2.1.0) en release_manifest.json.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Clases | Formato | Licencia | Plataforma |
|---|---|---|---|---|---|---|
| DeepLabV3+ MobileNetEdgeTPUV2-XS (este) | 3,6 M | 512x512 | 32 (ADE20K) | TFLite int8 | MIT | NPU i.MX |
| DeepLabV3+ MobileNetV2 (TensorFlow) | ~2,1 M | variable | 21 (Pascal VOC) | SavedModel/TFLite | Apache 2.0 | CPU/GPU/Edge TPU |
| SegFormer-B0 (ADE20K) | ~3,8 M | 512x512 | 150 (ADE20K) | PyTorch/safetensors | Apache 2.0 | GPU/CPU |
| MobileNetV3 + LR-ASPP (torchvision) | ~3,2 M | variable | 21 (VOC) | PyTorch | BSD-3 | CPU/GPU |

La comparacion directa es limitada: este modelo cubre 32 clases de ADE20K (subconjunto), mientras que SegFormer-B0 cubre las 150 clases completas con mayor coste computacional. La ventaja de la variante de NXP es el empaquetado precompilado para NPU concretas y el argmax fusionado, que simplifica la integracion.

## Limitaciones y advertencias

- Solo 32 clases de ADE20K: no cubre las 150 clases del dataset completo, por lo que clases no incluidas se asignaran a la etiqueta mas cercana del subconjunto.
- Resolucion de entrada fija a 512x512; imagenes de otra relacion de aspecto requieren redimensionado, lo que puede degradar la precision en objetos pequenos.
- Cuantizacion int8 post-entrenamiento: puede introducir perdida de precision en bordes finos y clases minoritarias frente al modelo en float.
- Dependencia fuerte del hardware: los artefactos compilados con Vela y Neutron SDK estan atados a versiones concretas de BSP y SDK; un cambio de BSP puede requerir recompilacion.
- Sin datos publicados de mIoU ni de latencia, lo que impide estimar el rendimiento real sin medirlo en la placa objetivo.
- Riesgo de sesgo heredado del dataset ADE20K (escenas interiores y exteriores de dominios limitados); el rendimiento puede caer en dominios no representados.
- Licencia MIT para este derivado, pero el modelo original es Apache 2.0; conviene conservar las atribuciones de TensorFlow Models y Google.
- No es un modelo generativo: no produce texto ni razonamiento, y no debe usarse para tareas fuera de la segmentacion semantica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nxp/deeplabv3-ade20k-imx
- Modelo original TensorFlow EdgeTPU vision: https://github.com/tensorflow/models/tree/master/official/projects/edgetpu/vision
- Mirror en Kaggle del modelo original: https://www.kaggle.com/models/google/deeplab-edgetpu
- Vela de NXP para Ethos-U: https://github.com/nxp-imx/ethos-u-vela
- Manifest de release: https://huggingface.co/nxp/deeplabv3-ade20k-imx/blob/main/release_manifest.json
