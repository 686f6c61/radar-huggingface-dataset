# qualcomm/YOLOE-Segmentation

## Resumen

YOLOE-Segmentation es la exportación optimizada para dispositivos Qualcomm del modelo Ultralytics YOLOE-v8L-SEG, un modelo de segmentación de instancias en tiempo real que predice cajas delimitadoras, máscaras de segmentación y clases de objetos sobre una imagen. Qualcomm publica en este repositorio los ficheros pre-exportados y compilados para ejecutarse en la NPU de sus chips Snapdragon y Dragonwing, apoyándose en la librería Qualcomm AI Hub Models y en la herramienta Qualcomm AI Hub Workbench para compilación, perfilado y evaluación.

El modelo base procede de la implementación THU-MIG/yoloe y se distribuye bajo licencia AGPL-3.0. Tiene 53,47 millones de parámetros y un tamaño en coma flotante de 103 MB, con una resolución de entrada de 640x640. La relevancia actual radica en que permite desplegar segmentación de objetos de calidad producción en móviles, portátiles ARM y plataformas IoT de Qualcomm con latencias de entre 4 y 60 milisegundos según chipset y precisión, sin necesidad de GPU dedicada.

Conviene señalar un caveat importante: por restricciones de licencia, el repositorio no distribuye los assets pre-exportados. El usuario debe compilar y exportar el modelo por su cuenta con la librería Qualcomm AI Hub Models, aportando sus propios pesos, formas de entrada y configuración de dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (familia YOLOe, YOLOE-v8L-SEG), red de detección y segmentación de instancias en tiempo real |
| Parametros totales | 53,47 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; resolución de entrada 640x640) |
| Tipos de cuantizacion | float (ONNX), w8a16, w8a8 |
| Idiomas soportados | No disponible (modelo de visión; las clases de objeto dependen del conjunto de entrenamiento de YOLOE) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (compilado para runtime de Qualcomm); el repositorio no distribuye los assets pre-exportados |
| Tipo de modelo | semantic_segmentation (etiqueta del pipeline); en la práctica segmentación de instancias con cajas y clases |
| Tamano del checkpoint (float) | 103 MB |
| Entrada | Imagen 640x640 |
| Libreria | PyTorch / Qualcomm AI Hub Models |
| Dispositivos objetivo | NPU de Snapdragon y Dragonwing (Android, portátiles ARM) |
| Fecha de creacion | 2026-06-16 |
| Ultima actualizacion | 2026-12-18 |

## Arquitectura y entrenamiento

El modelo es YOLOE-v8L-SEG, una variante de la familia YOLO de Ultralytics con capacidad de segmentación de instancias. La arquitectura sigue el patrón de detector one-stage de YOLO extendido con una rama de máscaras que produce segmentación por instancia, además de las cajas y la clasificación de clase. La implementación de referencia es la de THU-MIG/yoloe, sobre la que Qualcomm realiza la exportación y compilación para su NPU.

Qualcomm no entrena el modelo desde cero: toma el checkpoint YOLOE-v8L-SEG y lo exporta a ONNX con configuraciones de precisión float, w8a16 y w8a8, y lo compila para distintos chipsets mediante Qualcomm AI Hub Workbench. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de ajuste fino con RLHF o DPO, que por otra parte no son habituales en modelos de visión como este.

## Capacidades

- Detección de objetos: predicción de cajas delimitadoras con clase asociada sobre imágenes de 640x640.
- Segmentación de instancias: generación de máscaras por objeto, además de la clasificación.
- Inferencia en tiempo real: latencias de entre 4 y 60 ms según chipset y precisión, ejecutando en la NPU de Qualcomm.
- Ejecución en dispositivos de borde: móviles Android, portátiles con Snapdragon X y plataformas IoT Dragonwing.
- Cuantización integrada: soporte de precisión float, w8a16 y w8a8 para reducir memoria y latencia en NPU.
- Personalización: posibilidad de exportar con pesos propios (fine-tuned checkpoints) y formas de entrada personalizadas mediante Qualcomm AI Hub Models.
- Generación de texto, razonamiento, código, matemáticas y audio: no aplica; es un modelo exclusivamente de visión.
- Tool calling / function calling: no disponible; no es un modelo de lenguaje.
- Idiomas: no disponible; las clases de objeto dependen del vocabulario del modelo YOLOE base.

## Casos de uso

- Segmentación en aplicaciones móviles Android: integrando el modelo compilado para NPU de Snapdragon, se puede segmentar en tiempo real en la cámara (por ejemplo, para efectos de fondo, recorte de personas u objetos) con latencias de 4 a 18 ms en chips de gama alta.
- Inspección visual en dispositivos industriales de borde: plataformas Dragonwing como QCS8550 o IQ-8275 permiten ejecutar segmentación de piezas y defectos en la propia línea de producción, con latencias de 8 a 50 ms y consumo reducido al usar la NPU.
- Videovigilancia y análisis de escenas en cámaras inteligentes: la combinación de detección y segmentación por instancia permite contar personas, localizar objetos y generar máscaras sin enviar vídeo a la nube, con precisiones w8a8 para minimizar memoria.
- Robótica y vehículos autónomos de baja potencia: la segmentación de obstáculos con baja latencia y precisión cuantizada encaja en plataformas embebidas con NPU Qualcomm, reduciendo la dependencia de GPU.
- Realidad aumentada en portátiles con Snapdragon X Elite/X2 Elite: el modelo permite recorte y segmentación de objetos en tiempo real para experiencias AR/VR en dispositivos ligeros, con latencias de 4 a 22 ms según precisión.
- Automatización de procesos de imagen en IoT: en dispositivos Dragonwing Q-6690, Q-7790 o Q-8750, el modelo puede clasificar y segmentar productos en cadenas logísticas o agrícolas, ejecutando en NPU con bajo consumo.
- Prototipado y evaluación en Qualcomm AI Hub Workbench: el flujo permite compilar y perfilar el modelo en dispositivos alojados antes de integrarlo en producción, útil para developers que necesitan medir memoria y latencia reales por chipset.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, IoU u similares) en la información disponible. Sí se publican tiempos de inferencia y rangos de memoria pico por chipset y precisión en el resumen de rendimiento de la model card. La tabla siguiente recoge una selección representativa de esos datos (runtime ONNX, unidad de cómputo NPU):

| Chipset | Precision | Inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | w8a16 | 5,988 | 9 - 333 |
| Snapdragon 8 Elite Gen 6 Mobile | w8a16 | 7,608 | 8 - 319 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | w8a8 | 4,336 | 1 - 251 |
| Snapdragon 8 Elite For Galaxy Mobile | w8a8 | 5,326 | 0 - 243 |
| Snapdragon X2 Elite | w8a8 | 4,363 | 1 - 1 |
| Snapdragon X Elite | w8a8 | 9,727 | 40 - 40 |
| Snapdragon 8 Gen 1 Mobile | w8a8 | 12,115 | 3 - 329 |
| Snapdragon 7 Gen 4 Mobile | w8a16 | 35,061 | 8 - 339 |
| Dragonwing IQ-8275 | w8a8 | 8,714 | 6 - 10 |
| Dragonwing QCS8550 (Proxy) | w8a8 | 9,287 | 0 - 49 |
| Dragonwing IQ-9075 | w8a16 | 22,04 | 8 - 12 |
| Dragonwing Q-8750 | w8a16 | 12,064 | 33 - 346 |
| Dragonwing QCS6490 | w8a8 | 36,325 | 6 - 9 |
| Dragonwing Q-6690 | w8a16 | 337,699 | 9 - 381 |
| QCS8450 | w8a8 | 12,115 | 3 - 329 |

En float, las latencias van de 10,709 ms (Snapdragon 8 Elite Extreme Gen 6) a 57,16 ms (Snapdragon 8 Gen 1 y QCS8450). La cuantización w8a8 reduce las latencias aproximadamente a la mitad o a un tercio respecto a float según chipset. No se proporcionan cifras de precisión tras cuantizar.

## Requisitos de hardware

- VRAM/ memoria de trabajo: el checkpoint en float ocupa 103 MB; los rangos de memoria pico medidos en la model card van de 0 MB a 419 MB según chipset y precisión (w8a16 y w8a8 en QCS8450 alcanzan 419 MB de pico).
- GPU recomendadas: no aplica directamente; el modelo está compilado para NPU de Qualcomm. Para ejecución fuera de NPU, puede exportarse a ONNX y ejecutarse en GPU o CPU mediante runtimes genéricos (no se detalla en la información disponible).
- Cabe en consumo: sí, orientado a móviles Android, portátiles ARM y plataformas IoT de bajo consumo.
- Chipsets objetivo: Snapdragon 8 Elite Gen 5/Gen 6, Snapdragon 8 Elite, Snapdragon 8 Gen 1, Snapdragon X Elite/X2 Elite, Snapdragon 7 Gen 4, Dragonwing IQ-8275, IQ-9075, IQ-X7181, QCS6490, QCS8550, QCS8450, Q-6690, Q-7790, Q-8750.
- Despliegue: mediante Qualcomm AI Hub Models (compilación y exportación) y ejecución en ONNX Runtime con runtime de Qualcomm; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: 4,3 - 57 ms por inferencia en float y w8a8 en gama alta; hasta 337,7 ms en Dragonwing Q-6690 con w8a16. No se informa throughput en imágenes por segundo.
- Nota de disponibilidad: los assets pre-exportados no se distribuyen por restricciones de licencia; es necesario compilarlos con la librería Qualcomm AI Hub Models.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precisión en la información proporcionada para comparar contra YOLOv8-Seg, YOLOv11-Seg, SAM 2 u otros modelos de segmentación de instancias. La tabla siguiente resume únicamente atributos disponibles del modelo frente a referencias cualitativas de la familia YOLO; los valores de los comparadores no provienen de la información suministrada y se marcan como no disponibles.

| Aspecto | YOLOE-Segmentation (Qualcomm) | YOLOv8-Seg / YOLO11-Seg (Ultralytics) | SAM 2 | YOLOE-Segmentation (THU-MIG) |
|---|---|---|---|---|
| Parametros | 53,47 M | No disponible | No disponible | No disponible |
| Resolucion entrada | 640x640 | No disponible | No disponible | No disponible |
| Licencia | AGPL-3.0 | AGPL-3.0 (Ultralytics) | No disponible | AGPL-3.0 |
| Optimizado para NPU Qualcomm | Si | No distribuido asi | No | No |
| Precisión cuantizada | float, w8a16, w8a8 | No disponible | No disponible | No disponible |
| Mapa de benchmarks | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso en productos comerciales cerrados puede obligar a liberar el código fuente del producto que integre el modelo. Es una advertencia relevante para producción.
- Distribución restringida: Qualcomm no publica los assets pre-exportados por restricciones de licencia; es necesario compilarlos localmente con Qualcomm AI Hub Models. Esto condiciona el tiempo de integración y la reproducibilidad.
- Sesgos: no se informa sobre sesgos del modelo base YOLOE-v8L-SEG; como todo detector entrenado con datos de visión, puede heredar sesgos de las clases y datasets empleados en su entrenamiento (no detallados).
- Alucinación: en modelos de visión se manifiesta como detecciones falsas, clasificaciones erróneas o máscaras incompletas en escenas con oclusión, baja iluminación u objetos fuera de distribución. No se publican cifras de fiabilidad.
- Cuantización: no se informan métricas de precisión para w8a16 y w8a8, por lo que debe validarse la degradación antes de adoptarlas en producción.
- Resolución fija de 640x640: objetos muy pequeños o escenas de alta resolución pueden requerir tiling o entradas personalizadas.
- Idiomas y vocabulario: no se detallan idiomas ni conjunto de clases; las etiquetas dependen del checkpoint YOLOE base y de los pesos propios que use el integrador.
- Benchmarks: no hay resultados publicados de mAP o IoU en la información disponible, lo cual limita la comparación directa con otros detectores.
- Entorno de ejecución: el rendimiento medido corresponde a runtimes ONNX y NPU de Qualcomm; extrapolar esas cifras a GPU o CPU genéricas no es válido sin medir.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/YOLOE-Segmentation
- Repositorio Qualcomm AI Hub Models (YOLOE-Segmentation): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/yoloe_seg
- Repositorio general de Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación original THU-MIG YOLOE: https://github.com/THU-MIG/yoloe
- Paper referenciado en las tags: https://arxiv.org/abs/2503.07465
- Demo visual del modelo: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/yoloe_seg/web-assets/model_demo.png
- Web corporativa de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
- Acerca de Qualcomm: https://www.qualcomm.com/company
