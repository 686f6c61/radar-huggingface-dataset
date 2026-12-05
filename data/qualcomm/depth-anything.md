# qualcomm/Depth-Anything

## Resumen

Depth-Anything es un modelo de estimacion de profundidad monoculo (depth estimation) que predice un mapa de profundidad denso para cada pixel de una imagen de entrada. La version publicada en este repositorio es la exportacion optimizada por Qualcomm para ejecutarse en dispositivos con hardware Qualcomm (Snapdragon y Dragonwing), basada en la implementacion original de Depth-Anything disponible en la libreria Transformers de Hugging Face. El checkpoint subyacente es DepthAnything_Small, con 24,7 millones de parametros y una resolucion de entrada fija de 518x518 pixeles.

El modelo resuelve el problema de estimar profundidad relativa a partir de una unica imagen RGB, una tarea fundamental para realidad aumentada, fotografia computacional, robotica y navegacion autonoma. Qualcomm lo distribuye como artefactos pre-exportados en ONNX, QNN_DLC y TFLITE, listos para desplegarse en la NPU de chipsets moviles con latencias que van desde los 10,5 ms (w8a16 en Snapdragon 8 Elite Gen 5 for Galaxy) hasta los 85,6 ms (w8a16 en Dragonwing QCS6490).

La relevancia actual de esta ficha radica en que demuestra el flujo de despliegue de un modelo de vision en el borde (edge AI): cuantizacion w8a16, compilacion para NPU y metricas de rendimiento por chipset. No es un modelo de lenguaje, sino un modelo de vision puro, por lo que varias de las secciones habituales de esta plantilla (contexto, tool calling, benchmarks de razonamiento) no aplican y se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de vision para estimacion de profundidad monoculo (DepthAnything_Small, implementacion de Transformers) |
| Parametros totales | 24,7 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision; entrada fija de 518x518 pixeles) |
| Tipos de cuantizacion | float (FP32/FP16 segun runtime) y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no aplica (modelo de vision, sin entrada de texto) |
| Licencia | MIT |
| Formato de pesos | ONNX, QNN_DLC (Qualcomm AI Engine Direct), TFLITE; checkpoint original en PyTorch |
| Tamano del modelo (float) | 94,3 MB |
| Tamano del repositorio | 5,7 GB (incluye todos los artefactos exportados) |
| Resolucion de entrada | 518x518 |
| Runtime evaluado | QAIRT 2.51, ONNX Runtime 1.30.0 |
| Unidad de computo principal | NPU |

## Arquitectura y entrenamiento

El checkpoint base es DepthAnything_Small, un transformer de vision encoder-only que produce un mapa de profundidad denso a partir de una imagen RGB. La implementacion de referencia se encuentra en la libreria Transformers de Hugging Face y el articulo asociado es arXiv:2401.10891 ("Depth Anything: Unleashing the Power of Large-Scale Unlabeled Data"). El modelo original se entrena con una combinacion de datos etiquetados y una gran cantidad de datos no etiquetados, lo que le permite generalizar mejor que los modelos entrenados solo con datasets de profundidad supervisados.

La contribucion de este repositorio de Qualcomm no es el entrenamiento, sino la optimizacion para hardware: exportacion a ONNX, QNN_DLC y TFLITE, y cuantizacion w8a16 para ejecucion en NPU. El repositorio permite reexportar con pesos personalizados (por ejemplo, checkpoints afinados), formas de entrada personalizadas y configuraciones de dispositivo y runtime propias mediante la libreria Qualcomm AI Hub Models. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF, DPO u otras tecnicas de alineacion, ya que el modelo no es generativo de texto.

## Capacidades

- Estimacion de profundidad relativa densa por pixel a partir de una unica imagen RGB.
- Salida de un mapa de profundidad con la misma resolucion espacial que la entrada (518x518).
- Ejecucion en NPU de chipsets Qualcomm Snapdragon y Dragonwing con latencias de decenas de milisegundos.
- Soporte de cuantizacion w8a16 para reducir latencia y memoria a costa de una pequena perdida de precision.
- Exportacion a multiples runtimes: ONNX, QNN_DLC y TFLITE.
- Posibilidad de reexportar con pesos personalizados y formas de entrada propias.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues, al no ser un modelo de lenguaje.
- No dispone de modo thinking, vision adicional, audio ni otras capacidades especiales mas alla de la estimacion de profundidad.

## Casos de uso

- Realidad aumentada en movil: el modelo genera mapas de profundidad en tiempo real (10-25 ms en Snapdragon 8 Elite) para colocar objetos virtuales con oclusion correcta sobre la camara del dispositivo.
- Fotografia computacional: permite aplicar efectos de desenfoque de fondo (bokeh) o reiluminacion basada en profundidad en aplicaciones de camara, ejecutando la inferencia en la NPU sin enviar la imagen a la nube.
- Robotica de bajo consumo: en plataformas Dragonwing (QCS6490, QCS8550, IQ-8275) el modelo aporta percepcion de profundidad a drones y robots moviles con presupuesto termico y energetico limitado.
- Navegacion asistida y deteccion de obstaculos: la profundidad densa sirve como senal auxiliar para sistemas de asistencia a la conduccion o sillas de ruedas electricas que operan con hardware embebido.
- Escaneo 3D y reconstruccion: combinando mapas de profundidad por fotograma con el movimiento de camara se pueden generar nubes de puntos para modelado de interiores o inventario.
- Segmentacion y edicion de imagenes: la profundidad se usa como mascara auxiliar para separar primer plano y fondo en herramientas de edicion en el dispositivo.
- Prototipado rapido en Python: la libreria Qualcomm AI Hub Models permite compilar y perfilar el modelo con configuraciones propias antes de integrarlo en una aplicacion Android o Linux embebida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad de profundidad (por ejemplo, RMSE o delta1 sobre NYUv2 o KITTI) en la informacion disponible. Si se publican metricas de latencia y memoria por chipset con el runtime ONNX:

| Chipset | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 | float | 13,911 | 5 - 379 | NPU |
| Snapdragon 8 Elite Gen 5 for Galaxy | float | 22,762 | 2 - 385 | NPU |
| Snapdragon X2 Elite | float | 19,957 | 5 - 5 | NPU |
| Snapdragon 8 Gen 3 | float | 34,463 | 5 - 495 | NPU |
| Snapdragon 8 Gen 1 | float | 73,276 | 0 - 504 | NPU |
| Snapdragon 8 Elite Gen 5 for Galaxy | w8a16 | 10,505 | 3 - 410 | NPU |
| Snapdragon 8 Elite for Galaxy | w8a16 | 13,05 | 16 - 417 | NPU |
| Snapdragon X2 Elite | w8a16 | 10,877 | 2 - 2 | NPU |
| Snapdragon 8 Gen 3 | w8a16 | 18,038 | 3 - 499 | NPU |
| Snapdragon 8 Gen 1 | w8a16 | 30,865 | 3 - 502 | NPU |
| Dragonwing QCS6490 | w8a16 | 85,567 | 2 - 8 | NPU |
| Dragonwing IQ-8275 | w8a16 | 23,399 | 2 - 9 | NPU |
| Dragonwing QCS8550 (proxy) | w8a16 | 25,451 | 0 - 34 | NPU |

La cuantizacion w8a16 reduce la latencia entre un 25 % y un 60 % respecto a float en los chipsets comparados, con un incremento moderado de memoria pico en algunos casos.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo pesa 94,3 MB en float y menos en w8a16, por lo que cabe holgadamente en la memoria de un movil.
- GPU recomendadas: no se evalua GPU de escritorio; el objetivo son las NPU Hexagon de Qualcomm (Snapdragon 8 Gen 1, 8 Gen 3, 8 Elite, X Elite, X2 Elite) y las plataformas Dragonwing (QCS6490, QCS8550, QCS8450, IQ-8275, IQ-9075, IQ-X7181, Q-8750).
- Cabe en GPU de consumo: si, en cualquier GPU consumer moderna con al menos 1 GB de VRAM si se ejecuta el checkpoint PyTorch original, aunque no es el escenario objetivo.
- Opciones de despliegue: ONNX Runtime (1.30.0), Qualcomm AI Engine Direct (QAIRT 2.51) con QNN_DLC, TensorFlow Lite, y la libreria Qualcomm AI Hub Models para reexportacion.
- Latencia y throughput estimados: entre 10,5 ms y 85,6 ms por inferencia segun chipset y precision (ver tabla de benchmarks); el throughput implicito es de aproximadamente 12 a 95 imagenes por segundo en el mejor y peor caso respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Depth-Anything (Qualcomm, este repo) | 24,7 M | 518x518 | MIT | Exportacion edge para NPU Qualcomm | Hugging Face + Qualcomm AI Hub |
| Depth-Anything (original, Transformers) | 24,7 M (variante Small) | 518x518 | MIT (segun repo original) | Implementacion de referencia en PyTorch | Hugging Face Transformers |
| Depth-Anything V2 | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |
| MiDaS | no disponible en la informacion | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- El modelo estima profundidad relativa, no profundidad metrica absoluta; para distancias en metros se requiere calibracion adicional.
- La entrada esta fijada a 518x518 pixeles; imagenes de otra relacion de aspecto deben redimensionarse, lo que puede distorsionar la geometria.
- La cuantizacion w8a16 puede degradar la precision del mapa de profundidad en bordes y regiones de bajo contraste; conviene validar con datos propios antes de produccion.
- No es un modelo de lenguaje: no admite prompts de texto, tool calling ni razonamiento; las secciones de la plantilla relativas a estas capacidades no aplican.
- No se han publicado en la informacion disponible datos sobre sesgos del dataset de entrenamiento ni evaluaciones de robustez ante condiciones adversas (lluvia, noche, oclusiones).
- La licencia MIT permite uso comercial, pero el modelo base Depth-Anything puede tener sus propias condiciones; conviene revisar el repositorio original antes de redistribuir.
- El rendimiento reportado se ha medido en chipsets Qualcomm concretos con QAIRT 2.51; en otros hardware o versiones de runtime las latencias pueden diferir.
- El repositorio ocupa 5,7 GB por incluir todos los artefactos exportados; para despliegue conviene descargar solo el runtime y la precision necesarios.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/Depth-Anything
- Pagina del modelo en Qualcomm AI Hub: https://aihub.qualcomm.ai/models/depth_anything
- Repositorio Qualcomm AI Hub Models (Depth-Anything): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/depth_anything
- Implementacion de referencia en Transformers: https://github.com/huggingface/transformers/tree/main/src/transformers/models/depth_anything
- Articulo Depth Anything (arXiv:2401.10891): https://arxiv.org/abs/2401.10891
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/depth_anything/releases/v0.68.0/depth_anything-onnx-float.zip
- Descarga ONNX w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/depth_anything/releases/v0.68.0/depth_anything-onnx-w8a16.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/depth_anything/releases/v0.68.0/depth_anything-qnn_dlc-float.zip
- Descarga QNN_DLC w8a16: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/depth_anything/releases/v0.68.0/depth_anything-qnn_dlc-w8a16.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/depth_anything/releases/v0.68.0/depth_anything-tflite-float.zip
