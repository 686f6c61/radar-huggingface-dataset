# qualcomm/OverlapTransformer

## Resumen

OverlapTransformer es una red neuronal ligera para reconocimiento de lugar (place recognition) a partir de nubes de puntos LiDAR, desarrollada originalmente por haomo-ai y redistribuida por Qualcomm dentro de su catalogo Qualcomm AI Hub Models con exportaciones optimizadas para dispositivos Snapdragon y Dragonwing. El modelo proyecta una nube de puntos 3D en una imagen de rango esferica y genera un descriptor global de 256 dimensiones invariante al angulo de guiñada (yaw), pensado para recuperacion de cierres de bucle (loop closure) mediante busqueda del vecino mas cercano.

La propuesta resuelve un problema clasico en SLAM y navegacion autonoma: detectar si el vehiculo o robot ha revisitado un lugar ya mapeado sin depender de la orientacion exacta ni de la densidad uniforme del LiDAR. Con 19,4 millones de parametros (74,2 MB en float y 18,7 MB en cuantizacion w8a8), el modelo cabe holgadamente en plataformas embebidas y se ejecuta en la NPU de chipsets moviles en tiempos de inferencia de entre 1,9 y 6,8 ms en la mayoria de configuraciones recogidas por Qualcomm.

Es relevante ahora porque permite llevar loop closure basado en LiDAR a robots de bajo consumo, vehiculos y dispositivos Android sin GPU dedicada, con latencias compatibles con pipelines de SLAM en tiempo real. Qualcomm no distribuye los pesos pre-exportados por restricciones de licencia: el usuario debe compilar y exportar el modelo con la libreria Qualcomm AI Hub Models a partir de checkpoints propios o del repositorio original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal convolucional sobre imagen de rango esferica derivada de nube de puntos LiDAR (transformer ligero segun la nomenclatura del modelo; detalles internos no disponibles) |
| Parametros totales | 19,4 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision/LiDAR, no de lenguaje) |
| Tipos de cuantizacion | float y w8a8 (pesos y activaciones a 8 bits) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch (libreria pytorch); exportaciones ONNX y QNN_DLC para runtime Qualcomm; no se distribuyen pesos pre-exportados |

## Arquitectura y entrenamiento

OverlapTransformer toma una nube de puntos LiDAR, la proyecta en una imagen de rango esferica y la procesa con una red neuronal que produce un descriptor global de 256 dimensiones invariante al angulo de guiñada. Esta invarianza permite comparar descriptores de la misma ubicacion capturados con orientaciones distintas mediante distancia en el espacio de embeddings, sin necesidad de estimar primero la pose relativa. El modelo es ligero (19,4 M de parametros) y esta disenado para inferencia en NPU.

Los datos de entrenamiento originales (numero de tokens o muestras, composicion del dataset, uso de tecnicas de aprendizaje contrastivo o pares positivos/negativos) no estan disponibles en la informacion proporcionada. El repositorio de Qualcomm es una redistribucion optimizada del modelo original de haomo-ai (referenciado en el articulo arXiv:2203.03397), con compilacion, perfilado y evaluacion mediante Qualcomm AI Hub Workbench para distintos chipsets. No se documentan innovaciones adicionales de entrenamiento en la model card distribuida.

## Capacidades

- Generacion de descriptores globales de 256 dimensiones a partir de nubes de puntos LiDAR.
- Invarianza al angulo de guiñada, lo que facilita la comparacion entre capturas de una misma ubicacion con orientaciones distintas.
- Recuperacion de vecino mas cercano para loop closure y reconocimiento de lugar.
- Ejecucion en la NPU de chipsets Qualcomm (Snapdragon, Dragonwing, series QCS y SA), con tiempos de inferencia de milisegundos.
- Compatibilidad con exportacion a ONNX y QNN_DLC mediante Qualcomm AI Hub Models.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes, razonamiento simbolico ni capacidades multilingues.

## Casos de uso

- Loop closure en SLAM LiDAR: el modelo genera un descriptor de 256 d por cada escaneo y permite detectar visitas repetidas a una ubicacion comparando contra una base de descriptores, gracias a la invarianza al yaw y a su baja latencia (1,9 a 6,8 ms en NPU).
- Robotica movil autonoma en interiores: robots de almacen o de servicio pueden ejecutar reconocimiento de lugar en la NPU de un SoC Snapdragon, con consumo y memoria compatibles con plataformas embebidas.
- Vehiculos y ADAS de bajo coste: la cuantizacion w8a8 reduce el modelo a 18,7 MB y permite integrar loop closure en unidades de computo de automocion (por ejemplo, Dragonwing QCS8550 o SA8650P), donde la inferencia ronda los 5 a 6,5 ms.
- Reconstruccion 3D y mapeo offline: el descriptor global sirve para emparejar escaneos LiDAR en post-procesado de mapas o en tareas de relocalizacion tras perdida de tracking.
- Sistemas Android de realidad aumentada o navegacion: al tratarse de un modelo exportable a ONNX/QNN_DLC para dispositivos Android, puede alimentar funciones de localizacion basadas en LiDAR en moviles y portatiles con chipset Snapdragon X Elite o X2 Elite.
- Investigacion en reconocimiento de lugar: al estar bajo GPL-3.0 y disponible el codigo original en GitHub, es util como baseline reproducible sobre el que comparar nuevos metodos de descripcion de nubes de puntos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (recall@N, AUC, F1) en la informacion disponible. Los datos de rendimiento que si se detallan son tiempos de inferencia y memoria pico por chipset (ONNX float y w8a8, QNN_DLC float, siempre en NPU):

| Chipset | Runtime / precision | Tiempo (ms) | Memoria pico (MB) |
|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX w8a8 | 1,891 | 0 - 132 |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX float | 1,957 | 0 - 156 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX w8a8 | 2,298 | 0 - 213 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX float | 3,24 | 0 - 157 |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX w8a8 | 2,731 | 0 - 196 |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX float | 3,669 | 0 - 158 |
| Snapdragon X2 Elite | ONNX w8a8 | 2,29 | 1 - 1 |
| Snapdragon X Elite | ONNX w8a8 | 5,531 | 19 - 19 |
| Snapdragon X Elite | ONNX float | 5,634 | 37 - 37 |
| Snapdragon 8 Gen 1 Mobile | ONNX w8a8 | 5,985 | 0 - 215 |
| Dragonwing IQ-8275 | ONNX w8a8 | 4,658 | 0 - 4 |
| Dragonwing IQ-9075 | ONNX w8a8 | 5,446 | 0 - 4 |
| Dragonwing QCS8550 (proxy) | ONNX w8a8 | 5,359 | 0 - 112 |
| Dragonwing Q-8750 | ONNX w8a8 | 2,731 | 0 - 196 |
| Dragonwing Q-6690 | ONNX w8a8 | 1165,395 | 5 - 202 |
| Dragonwing Q-7790 | ONNX w8a8 | 233,174 | 11 - 197 |
| Dragonwing QCS6490 | ONNX w8a8 | 704,463 | 11 - 14 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | QNN_DLC float | 3,242 | 0 - 155 |
| Snapdragon X2 Elite | QNN_DLC float | 3,433 | 0 - 0 |
| SA8775P | QNN_DLC float | 6,487 | 0 - 157 |

## Requisitos de hardware

- Memoria del modelo: 74,2 MB en float y 18,7 MB en w8a8; el pico de memoria medido por Qualcomm en los chipsets listados oscila entre 1 MB y 218 MB segun dispositivo y precision.
- Plataformas verificadas: Snapdragon 8 Elite Gen 5/Gen 6, Snapdragon 8 Elite Extreme Gen 6, Snapdragon 8 Elite, Snapdragon 8 Gen 1, Snapdragon 7 Gen 4, Snapdragon X Elite/X2 Elite, y las series Dragonwing y automotive QCS8550, QCS8450, QCS6490, SA8775P, SA8650P.
- GPUs de escritorio y datacenter: no disponible; Qualcomm no publica perfilado para A100, H100 ni RTX 4090.
- Cabida en hardware de consumo: si, en moviles y portatiles con chipset Snapdragon/Dragonwing, ya que el modelo pesa menos de 75 MB en float y menos de 19 MB en w8a8.
- Opciones de despliegue: runtime ONNX Runtime, QNN (DLC) y exportacion mediante la libreria Qualcomm AI Hub Models; para inferencia fuera de Qualcomm se puede usar PyTorch u ONNX de forma generica, sin perfilado publicado.
- Latencia: entre 1,891 y 6,813 ms en la mayoria de chipsets; excepciones notables en Dragonwing Q-6690 (1165 ms), QCS6490 (704 ms), Q-7790 y Snapdragon 7 Gen 4 (233 ms).
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OverlapTransformer (Qualcomm) | 19,4 M | Nube de puntos LiDAR proyectada a imagen de rango; descriptor de 256 d | 1,9 - 6,8 ms en NPU Qualcomm (mayoria de chipsets); sin metrics de calidad publicadas | GPL-3.0 | Exportable via Qualcomm AI Hub Models; pesos no distribuidos por restricciones de licencia |
| OverlapTransformer (haomo-ai, original) | 19,4 M aproximadamente (referencia) | Igual | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Codigo en GitHub (haomo-ai/OverlapTransformer) |
| Alternativas de place recognition LiDAR (p. ej. modelos tipo PointNetVLAD o MinkLoc3D) | No disponible | Nubes de puntos 3D | No disponible | No disponible | No disponible en la informacion proporcionada |

## Limitaciones y advertencias

- No se distribuyen pesos pre-exportados: es obligatorio compilar y exportar con la libreria Qualcomm AI Hub Models a partir de checkpoints propios o del repositorio original.
- Licencia GPL-3.0: impone obligaciones de copyleft si el modelo se integra en productos distribuidos; conviene revisar implicaciones antes de uso comercial cerrado.
- Las metricas de calidad (recall@N, precision de loop closure, robustez a cambios de estacion o entorno) no estan publicadas en la model card de Qualcomm.
- Es un modelo especifico de LiDAR; no procesa imagenes RGB ni texto y no soporta tareas generativas.
- La invarianza al yaw es una propiedad declarada por el autor; el comportamiento bajo cambios de altura de sensor, densidad de LiDAR o condiciones climaticas adversas no esta documentada en la informacion disponible.
- Algunos chipsets muestran latencias muy superiores (Dragonwing Q-6690, QCS6490, Q-7790, Snapdragon 7 Gen 4); conviene validar perfilado en el dispositivo objetivo antes de desplegar.
- El repositorio original es de haomo-ai y Qualcomm solo redistribuye y optimiza; los datos de entrenamiento y posibles sesgos heredados no estan documentados.
- La fecha de creacion del repositorio en Hugging Face es noviembre de 2026 y la ultima actualizacion diciembre de 2026, con 0 descargas y 0 likes: el ecosistema y soporte comunitario son todavia muy reducidos.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/OverlapTransformer
- Qualcomm AI Hub Models (implementacion de OverlapTransformer): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/overlap_transformer
- Repositorio original haomo-ai: https://github.com/haomo-ai/OverlapTransformer
- Articulo arXiv: https://arxiv.org/abs/2203.03397
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Documentacion Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models
- Qualcomm: https://www.qualcomm.com/
- Wikipedia Qualcomm: https://en.wikipedia.org/wiki/Qualcomm
