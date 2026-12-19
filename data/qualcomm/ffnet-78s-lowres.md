# qualcomm/FFNet-78S-LowRes

## Resumen

FFNet-78S-LowRes es un modelo de segmentacion semantica de imagenes desarrollado por Qualcomm AI Research, disenado para segmentar escenas de calle a nivel de pixel (carretera, acera, peaton, vehiculo, etc.) en 19 clases. Se trata de una "fuss-free network" (FFNet), una arquitectura pensada para ser sencilla de entrenar y desplegar, entrenada sobre el dataset Cityscapes y optimizada especificamente para ejecutarse en dispositivos con aceleracion NPU de Qualcomm.

El modelo forma parte del ecosistema Qualcomm AI Hub Models y se distribuye con artefactos pre-exportados en multiples runtimes (ONNX, QNN_DLC y TFLite) y precisiones (float y cuantizacion entera w8a8). Con 26,8 millones de parametros y una resolucion de entrada de 1024x512, el modelo ocupa 102 MB en float y 26,0 MB en w8a8, lo que lo hace adecuado para inferencia en tiempo real en movil y automocion.

Su relevancia actual radica en que cubre un caso de uso de vision por computador en el borde (edge): segmentacion de escenas de trafico con latencias de entre 2 y 38 ms segun el chipset, todo bajo licencia BSD-3-Clause, permisiva para uso comercial. No es un modelo de lenguaje, sino un modelo de vision puro para la tarea de segmentacion de imagenes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | FFNet (fuss-free network) para segmentacion semantica; arquitectura exacta no detallada en la informacion disponible |
| Parametros totales | 26,8 M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; resolucion de entrada 1024x512) |
| Tipos de cuantizacion | float y w8a8 (entero de 8 bits en pesos y activaciones) |
| Idiomas soportados | no aplica (modelo de vision) |
| Licencia | BSD-3-Clause |
| Formato de pesos | PyTorch (repo), ONNX, QNN_DLC, TFLite |
| Pipeline | image-segmentation |
| Clases de salida | 19 |
| Checkpoint | ffnet78S_BCC_cityscapes_state_dict_quarts_pre_down |
| Tamano del repo | 11,0 GB |

## Arquitectura y entrenamiento

FFNet-78S-LowRes es una red neuronal convolucional de segmentacion semantica perteneciente a la familia FFNet ("fuss-free network"), disenada por Qualcomm AI Research con el objetivo de reducir la complejidad de entrenamiento y despliegue manteniendo una calidad de segmentacion competitiva. El modelo se entrena sobre Cityscapes, un dataset de escenas de calle urbanas con anotaciones a nivel de pixel en 19 clases. La variante "LowRes" indica que opera con una resolucion de entrada reducida de 1024x512, lo que disminuye el coste computacional frente a resoluciones mayores.

La informacion disponible no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de Cityscapes, ni si se emplearon tecnicas de ajuste fino adicionales como RLHF (no aplicable a un modelo de vision). La innovacion principal destacable es la exportacion y optimizacion para el stack de Qualcomm (QAIRT 2.51, ONNX Runtime 1.30.0), con artefactos compilados para NPU en chipsets Snapdragon y Dragonwing, incluyendo cuantizacion w8a8 que reduce el tamano del modelo de 102 MB a 26,0 MB y acelera la inferencia entre 3 y 5 veces segun el dispositivo.

## Capacidades

- Segmentacion semantica de imagenes de escenas de calle a nivel de pixel en 19 clases (carretera, acera, peaton, vehiculo, etc.).
- Inferencia en tiempo real en dispositivos moviles y de automocion con NPU de Qualcomm.
- Ejecucion en multiples runtimes: ONNX, QNN_DLC y TFLite.
- Soporte de precision float y cuantizacion w8a8.
- Exportacion con configuraciones personalizadas (pesos ajustados, formas de entrada propias, dispositivo y runtime objetivo) mediante la libreria Qualcomm AI Hub Models.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni multilingues, al ser un modelo de vision puro.

## Casos de uso

- Conduccion autonoma y ADAS: el modelo segmenta la escena de calle en tiempo real (2-38 ms segun chipset) para identificar carretera, aceras, peatones y vehiculos, alimentando modulos de planificacion de trayectoria y deteccion de obstaculos en vehiculos con SoC Qualcomm.
- Asistencia a la conduccion en movil: integrado en aplicaciones de navegacion o dashcams en smartphones Snapdragon, aprovechando la NPU para segmentar el entorno con bajo consumo energetico y sin depender de la nube.
- Robotica de bajo coste: robots de reparto o limpieza que operan en entornos urbanos pueden usar el modelo para comprender la escena y evitar obstaculos, con un modelo de solo 26 MB en w8a8 que cabe en memoria limitada.
- Analisis de trafico urbano: procesamiento de video de camaras de vigilancia para cuantificar ocupacion de carriles, flujo de peatones y zonas transitables, desplegando el modelo en gateways edge con Dragonwing.
- Realidad aumentada y mapas: superposicion de capas semanticas sobre la camara del dispositivo para resaltar carretera o acera en aplicaciones de navegacion peatonal o vehicular.
- Prototipado rapido en Qualcomm AI Hub: investigadores pueden compilar y perfilar el modelo en dispositivos alojados mediante Qualcomm AI Hub Workbench para evaluar latencia y memoria antes de desplegar en produccion.
- Segmentacion como componente de pipelines mayores: el modelo puede servir como etapa de preprocesado para tareas posteriores (deteccion de anomalias en la via, estimacion de superficie transitable) en sistemas embebidos.

## Benchmarks y rendimiento

La model card proporciona metricas de latencia y memoria de inferencia por dispositivo y precision (no se publican metricas de calidad como mIoU en la informacion disponible). Se muestran los datos mas relevantes:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 7,223 | 0 - 187 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | ONNX | float | 8,879 | 0 - 178 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 8,445 | 7 - 189 | NPU |
| Snapdragon X2 Elite | ONNX | float | 10,236 | 10 - 10 | NPU |
| Snapdragon X Elite | ONNX | float | 19,334 | 48 - 48 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 33,014 | 0 - 228 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 38,12 | 5 - 15 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a8 | 2,263 | 2 - 199 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | w8a8 | 3,046 | 0 - 192 | NPU |
| Snapdragon X2 Elite | ONNX | w8a8 | 2,685 | 8 - 8 | NPU |
| Snapdragon X Elite | ONNX | w8a8 | 5,604 | 24 - 24 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a8 | 6,932 | 3 - 250 | NPU |
| Dragonwing QCS6490 | ONNX | w8a8 | 25,249 | 2 - 11 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a8 | 5,836 | 2 - 12 | NPU |
| Dragonwing QCS8550 (Proxy) | ONNX | w8a8 | 5,339 | 0 - 29 | NPU |

No se han publicado resultados de benchmarks de calidad (mIoU, accuracy por clase) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: 102 MB en float y 26,0 MB en w8a8 para los pesos; la memoria pico de inferencia reportada oscila entre 0 y 278 MB segun dispositivo y precision.
- GPU recomendadas: el modelo esta optimizado para NPU de Qualcomm (Snapdragon 8 Elite Gen 5/Gen 6, Snapdragon X Elite/X2 Elite, Dragonwing IQ-8275, QCS8550, QCS8450, QCS6490, IQ-9075, IQ-X7181, Q-8750). No se reportan metricas para GPU de escritorio (A100, H100, RTX 4090).
- Cabe en consumer GPU: si, por tamano (26-102 MB), aunque la informacion disponible no reporta rendimiento en GPU de consumo; el foco es NPU movil.
- Opciones de despliegue: ONNX Runtime 1.30.0, QAIRT 2.51 (QNN_DLC), TFLite; exportacion personalizada mediante la libreria Qualcomm AI Hub Models y Qualcomm AI Hub Workbench.
- Latencia y throughput: 2,263 ms en el chipset mas rapido con w8a8 (Snapdragon 8 Elite Gen 5 For Galaxy) hasta 38,12 ms en Dragonwing IQ-8275 en float; el throughput no se reporta explicitamente.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia de categoria, FFNet-78S-LowRes compite con modelos de segmentacion semantica de escenas de calle como las familias DeepLabv3+ o SegFormer entrenadas en Cityscapes, pero no se han incluido metricas de esos modelos en la informacion disponible para una comparacion rigurosa.

| Modelo | Parametros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| FFNet-78S-LowRes | 26,8 M | 1024x512 | BSD-3-Clause | Hugging Face, Qualcomm AI Hub |
| Alternativas (DeepLabv3+, SegFormer) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado exclusivamente en Cityscapes: el rendimiento puede degradarse en dominios visuales distintos (escenas interiores, climas extremos, camaras no urbanas).
- Solo 19 clases de segmentacion; no cubre categorias fuera del esquema de Cityscapes.
- Riesgo de errores de segmentacion en condiciones de baja iluminacion, oclusiones o resolucion reducida (1024x512).
- No es un modelo de lenguaje: no soporta texto, razonamiento, tool calling ni agentes.
- La cuantizacion w8a8 reduce el tamano y la latencia, pero puede introducir perdida de precision en la segmentacion; no se reportan metricas de calidad comparativas float vs w8a8 en la informacion disponible.
- Licencia BSD-3-Clause: permisiva para uso comercial, con obligacion de incluir el aviso de copyright y la clausula de exencion de responsabilidad.
- Las metricas de rendimiento estan ligadas a chipsets y versiones de SDK concretas (QAIRT 2.51, ONNX Runtime 1.30.0); cambios de version pueden alterar los tiempos.
- El repo ocupa 11,0 GB, aunque los artefactos individuales son pequenos (26-102 MB); conviene descargar solo el runtime y precision necesarios.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/FFNet-78S-LowRes
- Qualcomm AI Hub (modelo): https://aihub.qualcomm.com/models/ffnet_78s_lowres
- Repositorio FFNet (Qualcomm AI Research): https://github.com/Qualcomm-AI-research/FFNet
- Qualcomm AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/ffnet_78s_lowres
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper FFNet (arXiv): https://arxiv.org/abs/2206.08236
- Qualcomm (web corporativa): https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
