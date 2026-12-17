# qualcomm/OverlapTransformer

## Resumen

OverlapTransformer es una red neuronal ligera de reconocimiento de lugar (place recognition) sobre nubes de puntos LiDAR, desarrollada originalmente por haomo-ai y redistribuida por Qualcomm como parte de su catalogo Qualcomm AI Hub Models. El modelo proyecta una nube de puntos 3D en una imagen de rango esferica y genera un descriptor global de 256 dimensiones invariante al angulo de guiñada (yaw), pensado para recuperacion de lazos (loop closure) mediante busqueda de vecinos mas cercanos.

Con 19,4 millones de parametros y un tamano de 74,2 MB en precision float (18,7 MB en cuantizacion w8a8), OverlapTransformer esta disenado para ejecutarse en dispositivos Qualcomm (Snapdragon y Dragonwing) a traves de la NPU, con tiempos de inferencia que van de 1,9 ms a 6,8 ms en la mayoria de chipsets. Es relevante porque permite cerrar lazos en SLAM y localizacion de robots moviles directamente en el borde, sin depender de la nube.

Este repositorio no contiene pesos pre-exportados: por restricciones de licencia (GPL-3.0), Qualcomm distribuye solo la integracion en la libreria `ai-hub-models` para que el usuario compile y exporte el modelo con sus propios pesos y configuraciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal tipo transformer sobre imagen de rango esferica (proyeccion de nube de puntos LiDAR) |
| Parametros totales | 19,4 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; entrada = nube de puntos proyectada) |
| Tipos de cuantizacion | float (32 bits), w8a8 (pesos y activaciones de 8 bits) |
| Idiomas soportados | No aplica / no disponible |
| Licencia | GPL-3.0 |
| Formato de pesos | PyTorch (libreria `pytorch`), exportable a ONNX y QNN_DLC para dispositivos Qualcomm |

## Arquitectura y entrenamiento

OverlapTransformer es una red de vision para nubes de puntos. Proyecta la nube LiDAR 3D en una imagen de rango esferica y aplica un backbone tipo transformer con atencion para extraer un descriptor global de 256 dimensiones. El diseno busca invarianza al angulo de guiñada, de modo que dos observaciones del mismo lugar tomadas con orientaciones distintas produzcan descriptores cercanos en el espacio de embeddings. La recuperacion de lazo se realiza por vecino mas cercano sobre esos descriptores.

Los detalles concretos de entrenamiento (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada; el modelo original se describe en el paper arXiv:2203.03397 y en el repositorio de haomo-ai. La version de Qualcomm no reentrena el modelo: exporta y optimiza la implementacion para ejecucion en NPU de chipsets Qualcomm mediante Qualcomm AI Hub Workbench, con precision float y w8a8.

## Capacidades

- Generacion de descriptores globales de 256 dimensiones a partir de nubes de puntos LiDAR proyectadas en imagen de rango esferica.
- Reconocimiento de lugar invariante al angulo de guiñada.
- Recuperacion de lazos (loop closure) por busqueda de vecinos mas cercanos sobre descriptores.
- Ejecucion en NPU de dispositivos Qualcomm (Snapdragon y Dragonwing) con latencias de milisegundos.
- Exportacion configurable a ONNX y QNN_DLC mediante la libreria `ai-hub-models`.
- No es un modelo de lenguaje: no soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- SLAM en robots moviles: OverlapTransformer aporta el modulo de deteccion de lazos para corregir la deriva acumulada de la odometria, comparando el descriptor actual con los almacenados en un mapa de descriptores y cerrando el lazo cuando la distancia en el espacio de embeddings es minima.
- Localizacion global en vehiculos autonomos: dado un mapa previo de descriptores LiDAR, el modelo permite estimar la posicion aproximada del vehiculo en milisegundos, adecuado para inicializar la localizacion antes de refinar con ICP u otros metodos.
- Navegacion de robots de servicio en interiores: con 18,7 MB en w8a8 y latencias de 2 a 6 ms en NPU, el modelo cabe en robots con SoC Snapdragon o Dragonwing y permite loop closure en tiempo real sin conexion a la nube.
- Sistemas de reparto o logistica en almacenes: la recuperacion de lazos por descriptor permite reconocer pasillos y estaciones ya visitadas, util para AGVs que operan en entornos repetitivos.
- Fusion multisensor en plataformas moviles: el descriptor de 256 dimensiones se puede combinar con odometria visual o inercial en un pipeline de localizacion, usando el descriptor LiDAR como senal de verificacion de lugar.
- Prototipado en Qualcomm AI Hub Workbench: el modelo se puede compilar y perfilar en dispositivos alojados para validar latencia y memoria antes de desplegar en produccion, gracias a la integracion en `ai-hub-models`.
- Investigacion en place recognition: el descriptor invariante a yaw y la implementacion de referencia en PyTorch permiten reproducir experimentos del paper arXiv:2203.03397 y comparar con otros descriptores LiDAR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (recall, AUC, etc.) en la informacion disponible. Si se publican datos de rendimiento de inferencia en NPU Qualcomm:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 1,957 | 0 - 156 |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | w8a8 | 1,891 | 0 - 132 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 3,24 | 0 - 157 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a8 | 2,298 | 0 - 213 |
| Snapdragon X2 Elite | ONNX | float | 3,074 | 1 - 1 |
| Snapdragon X Elite | ONNX | float | 5,634 | 37 - 37 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 6,812 | 0 - 182 |
| Dragonwing IQ-8275 | ONNX | float | 5,847 | 0 - 4 |
| Dragonwing QCS8550 (Proxy) | ONNX | float | 5,616 | 0 - 3 |
| Dragonwing QCS6490 | ONNX | w8a8 | 704,463 | 11 - 14 |
| Dragonwing Q-6690 | ONNX | w8a8 | 1.165,395 | 5 - 202 |
| Dragonwing Q-7790 | ONNX | w8a8 | 233,174 | 11 - 197 |
| Snapdragon 7 Gen 4 Mobile | ONNX | w8a8 | 233,174 | 11 - 197 |

Los valores atipicos (QCS6490, Q-6690, Q-7790, 7 Gen 4) sugieren que en esos chipsets el modelo no se ejecuta de forma optimizada en NPU o cae a un camino mas lento; conviene validar el rendimiento en el chipset objetivo antes de desplegar.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo pesa 74,2 MB en float y 18,7 MB en w8a8, por lo que cabe en memoria de cualquier SoC movil moderno.
- GPU recomendadas: el objetivo principal son las NPU de chipsets Qualcomm (Snapdragon 8 Elite, Snapdragon X Elite, Dragonwing IQ-8275, QCS8550, QCS8450, IQ-9075, etc.). No se proporcionan datos de ejecucion en GPU de escritorio.
- Cabe en hardware consumer: si, en moviles y portatiles con Snapdragon; no hay datos para GPU consumer NVIDIA/AMD.
- Opciones de despliegue: Qualcomm AI Hub Workbench, libreria `ai-hub-models` (exportacion a ONNX y QNN_DLC), ejecucion en NPU via QNN. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: 1,9 a 6,8 ms por inferencia en la mayoria de chipsets Qualcomm en float o w8a8; ver tabla de benchmarks para casos concretos.

## Comparativa con modelos similares

No se dispone de datos comparativos de OverlapTransformer frente a otros descriptores LiDAR (por ejemplo, PointNetVLAD, MinkLoc3D o Scan Context) en la informacion proporcionada. La comparativa de precision y recall requeriria consultar el paper arXiv:2203.03397 y la literatura de place recognition LiDAR, que no forma parte de los datos disponibles.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| OverlapTransformer (Qualcomm) | 19,4 M | Nube de puntos LiDAR proyectada | GPL-3.0 | Pesos no distribuidos; exportable via `ai-hub-models` |
| PointNetVLAD | No disponible | Nube de puntos LiDAR | No disponible | No disponible |
| MinkLoc3D | No disponible | Nube de puntos LiDAR | No disponible | No disponible |
| Scan Context | No aplica (descriptor no aprendido) | Nube de puntos LiDAR | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia GPL-3.0: impone obligaciones de copyleft; para uso comercial en producto propietario conviene revisar la compatibilidad con la politica de licencias de la empresa.
- Los pesos pre-exportados no se distribuyen en este repositorio por restricciones de licencia; es necesario compilar y exportar el modelo con pesos propios mediante `ai-hub-models`.
- El modelo esta especializado en place recognition LiDAR; no sirve para generacion de texto, vision general, codigo ni tareas de lenguaje.
- Riesgo de degradacion en entornos con geometria repetitiva o cambios severos entre visitas (estaciones, vegetacion, obras), comun en descriptores globales de lugar.
- Los tiempos de inferencia en algunos chipsets (QCS6490, Q-6690, Q-7790, Snapdragon 7 Gen 4) son ordenes de magnitud superiores al resto; validar en el hardware objetivo.
- No hay datos publicados de precision, recall ni robustez frente a oclusiones o cambios de estacion en la informacion disponible.
- El modelo asume proyeccion esferica de la nube de puntos; la calidad del descriptor depende de la calibracion del LiDAR y del preprocesado.
- No se especifican sesgos conocidos ni limitaciones de idioma (no aplica).

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/OverlapTransformer
- Paper arXiv: https://arxiv.org/abs/2203.03397
- Implementacion original (haomo-ai): https://github.com/haomo-ai/OverlapTransformer
- Libreria Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/overlap_transformer
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Qualcomm (web corporativa): https://www.qualcomm.com/
- Qualcomm (catalogo de productos): https://www.qualcomm.com/products
