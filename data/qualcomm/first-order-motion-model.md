# qualcomm/First-Order-Motion-Model

## Resumen

First-Order-Motion-Model (FOMM) es un modelo de aprendizaje automatico desarrollado originalmente por Aliaksandr Siarohin y colaboradores que anima una imagen estatica para que reproduzca los movimientos de un video de referencia. Qualcomm distribuye en este repositorio una version del modelo reexportada y optimizada para ejecutarse en dispositivos con chipsets Snapdragon y Dragonwing, empaquetada como assets listos para desplegar en ONNX y TFLite. El modelo no es un modelo de lenguaje: es un sistema de image-to-video basado en un detector de keypoints y un generador de imagen, ambos ejecutados sobre la NPU del dispositivo.

La relevancia actual del repositorio esta en su caracter de artefacto de despliegue: Qualcomm AI Hub Workbench compila, perfila y evalua el modelo para decenas de chipsets concretos, con tiempos de inferencia medidos en milisegundos. Esto lo convierte en una referencia practica para quien necesite animacion facial o de retratos en tiempo real en movil, wearables o plataformas embebidas, sin depender de infraestructura en la nube.

El checkpoint base es vox-256, con resolucion de entrada de 256x256. El modelo se compone de dos subredes: un detector de aproximadamente 54,2 MB en float y un generador de aproximadamente 174 MB en float. La licencia es MIT y el repositorio ocupa 2,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de keypoints + generador de imagen (First-Order Motion Model) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje) |
| Tipos de cuantizacion | float (ONNX y TFLite); el repositorio no detalla otras precisiones |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | MIT |
| Formato de pesos | ONNX, TFLite; checkpoint original vox-256 en PyTorch |
| Resolucion de entrada | 256x256 |
| Tamano del detector (float) | 54,2 MB |
| Tamano del generador (float) | 174 MB |
| Tamano del repositorio | 2,7 GB |
| Pipeline declarado | image-to-video |
| Libreria | PyTorch |

## Arquitectura y entrenamiento

FOMM sigue el planteamiento del paper *First Order Motion Model for Image Animation* (arXiv:2003.00196). La arquitectura se divide en dos etapas: un detector que extrae keypoints de movimiento de la imagen fuente y del video conductor, y un generador que, a partir de esos keypoints y de un campo de transformacion, sintetiza cada fotograma animado. El modelo aprende representaciones de movimiento no supervisadas, de modo que no requiere anotaciones de pose para entrenar.

Qualcomm no publica en esta model card detalles sobre el dataset de entrenamiento, el numero de tokens o imagenes procesadas, ni sobre si hubo etapas de refinamiento posteriores. La informacion disponible se limita al checkpoint vox-256 y a la infraestructura de exportacion. La innovacion destacable en este repositorio no esta en el entrenamiento, sino en el proceso de optimizacion y compilacion para NPU mediante Qualcomm AI Hub Workbench, que genera binarios especificos por chipset y runtime (ONNX Runtime 1.30.0 con QAIRT 2.51, o TFLite).

## Capacidades

- Animacion de imagenes estaticas a partir de un video conductor: transfiere el movimiento facial o corporal de un clip a un retrato o fotografia.
- Transferencia de expresiones y gestos sin necesidad de malla facial ni datos de pose anotados.
- Ejecucion en NPU de dispositivos moviles y embebidos con latencia de milisegundos por fotograma.
- Exportacion a ONNX y TFLite con precision float para despliegue multiplataforma.
- Personalizacion mediante la libreria Qualcomm AI Hub Models: pesos propios, formas de entrada personalizadas y configuraciones de dispositivo y runtime.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades linguisticas: es exclusivamente un modelo de vision generativa.

## Casos de uso

- Animacion de avatares en aplicaciones de mensajeria: el modelo toma un retrato del usuario y lo anima con la expresion capturada por la camara frontal, con tiempos de generador de 10-13 ms en Snapdragon 8 Elite, adecuados para tiempo real.
- Filtros y efectos en redes sociales: permite generar clips cortos animados a partir de una sola foto en el propio dispositivo, sin subir imagenes a un servidor y reduciendo coste de infraestructura y latencia.
- Videollamadas con avatar: sustituir la camara por un avatar animado que replica los gestos del usuario, ejecutando el detector (2-3 ms) y el generador (10-13 ms) en la NPU del telefono.
- Reanimacion de fotografias historicas o familiares: animar retratos antiguos con movimientos sutiles para aplicaciones de memoria digital, aprovechando que el modelo funciona con una unica imagen de entrada.
- Contenido educativo y de animacion: generar clips de personajes a partir de ilustraciones, con el modelo corriendo en portatiles Snapdragon X Elite (generador en 22,3 ms) para edicion sin GPU dedicada.
- Sistemas embebidos y automocion: el modelo se ha perfilado en plataformas SA8775P, SA8650P y SA8255P, lo que permite integrarlo en paneles de infoentretenimiento o señalizacion digital para animar avatares de asistencia.
- Prototipado rapido de pipelines de video generativo: la exportacion con configuraciones personalizadas permite validar variantes del modelo antes de invertir en entrenamiento propio.

## Benchmarks y rendimiento

Los datos publicados son tiempos de inferencia y memoria pico por chipset, no metricas de calidad (FID, LPIPS, etc.). Se reproducen los valores mas representativos:

| Modelo | Runtime | Chipset | Tiempo (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| detector | ONNX | Snapdragon 8 Elite Gen 5 For Galaxy | 2,782 | 0-27 | NPU |
| detector | ONNX | Snapdragon 8 Elite | 2,932 | 0-30 | NPU |
| detector | ONNX | Snapdragon X Elite | 4,621 | 27-27 | NPU |
| detector | ONNX | Snapdragon 8 Gen 1 | 7,38 | 1-42 | NPU |
| detector | TFLITE | Snapdragon 8 Elite Gen 5 For Galaxy | 2,728 | 0-26 | NPU |
| detector | TFLITE | SA7255P | 20,053 | 1-15 | GPU |
| generador | ONNX | Snapdragon 8 Elite Gen 5 For Galaxy | 10,782 | 16-184 | NPU |
| generador | ONNX | Snapdragon 8 Elite | 13,349 | 16-180 | NPU |
| generador | ONNX | Snapdragon X Elite | 22,303 | 90-90 | NPU |
| generador | ONNX | Snapdragon 8 Gen 1 | 36,045 | 17-201 | NPU |
| generador | ONNX | Dragonwing IQ-8275 | 38,677 | 16-21 | NPU |

No se han publicado resultados de benchmarks de calidad en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido convencional; el modelo esta pensado para NPU. En float, el detector ocupa unos 54,2 MB y el generador unos 174 MB de pesos, con memoria pico medida de hasta 201 MB en el generador.
- GPU recomendadas: no se documentan GPU de escritorio; el perfilado se ha hecho sobre NPU de Snapdragon y Dragonwing y, en un caso (SA7255P con TFLite), sobre GPU integrada.
- Cabe en dispositivos moviles: si, es su objetivo principal. Chipsets validados incluyen Snapdragon 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, 8 Gen 3, 8 Gen 1, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450, SA8775P, SA8650P, SA8255P y SA7255P.
- Opciones de despliegue: ONNX Runtime 1.30.0 con QAIRT 2.51, TFLite, y exportacion mediante la libreria Qualcomm AI Hub Models en Python.
- Latencia y throughput: el generador tarda entre 10,8 ms (8 Elite Gen 5) y 36 ms (8 Gen 1) por fotograma en NPU; el detector entre 2,4 y 7,4 ms. En SA7255P con GPU el detector sube a 20 ms.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion | Parametros | Licencia | Despliegue |
|---|---|---|---|---|---|
| First-Order-Motion-Model (Qualcomm) | Keypoints + generador | 256x256 | no disponible (54,2 MB + 174 MB en float) | MIT | ONNX, TFLite, NPU Snapdragon |
| First-Order-Motion-Model (original, Siarohin et al.) | Keypoints + generador | 256x256 y otras | mismo checkpoint vox-256 | MIT | PyTorch, GPU de escritorio |
| Otros modelos de animacion facial (p. ej. LivePortrait, SadTalker) | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas contemporaneas de animacion facial no puede completarse con los datos disponibles; el repositorio solo documenta la variante de Qualcomm y su origen en el repositorio de Siarohin.

## Limitaciones y advertencias

- El modelo solo funciona con imagenes de 256x256; no se documentan variantes de mayor resolucion en este repositorio.
- Es un modelo de vision: no procesa texto, no tiene contexto linguistico y no soporta razonamiento ni tool calling.
- La calidad de la animacion depende de la similitud entre la imagen fuente y el video conductor; no se publican metricas de fidelidad en la model card.
- Riesgo de artefactos en zonas ocluidas o en movimientos grandes, inherente a los modelos de flujo optico de primer orden.
- No se documentan sesgos demograficos ni evaluaciones de equidad; al animar rostros, puede amplificar sesgos presentes en el checkpoint original.
- Licencia MIT: permite uso comercial, pero conviene revisar la licencia del checkpoint original de Siarohin y las condiciones de uso de los assets de Qualcomm AI Hub.
- Los assets preexportados son float; no se ofrecen variantes cuantizadas en el repositorio, lo que limita el ahorro de memoria en dispositivos de gama baja.
- La model card esta truncada en la seccion de rendimiento del generador; pueden faltar filas de la tabla original.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/First-Order-Motion-Model
- Modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/fomm
- Libreria Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/fomm
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementacion original de First-Order-Motion-Model: https://github.com/AliaksandrSiarohin/first-order-model/tree/master
- Paper: First Order Motion Model for Image Animation: https://arxiv.org/abs/2003.00196
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/fomm/releases/v0.68.0/fomm-onnx-float.zip
- Descarga TFLite float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/fomm/releases/v0.68.0/fomm-tflite-float.zip
