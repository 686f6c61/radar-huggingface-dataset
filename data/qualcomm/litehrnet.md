# qualcomm/LiteHRNet

## Resumen

LiteHRNet es un modelo de estimacion de pose humana (keypoint detection) publicado por Qualcomm en su repositorio de Qualcomm AI Hub Models. Se trata de una implementacion de la arquitectura Lite-HRNet, una variante lightweight de High-Resolution Network disenada para estimar la posicion de 17 articulaciones corporales junto con su nivel de confianza a partir de una imagen de una sola persona recortada y redimensionada a 256x192 pixeles.

El modelo es extremadamente compacto: 1,11 millones de parametros y 4,49 MB en precision float, lo que lo hace adecuado para inferencia en dispositivos moviles y plataformas embebidas con NPU. Qualcomm distribuye pesos pre-exportados en formatos ONNX, QNN_DLC y TFLITE, optimizados para ejecutarse en chipsets Snapdragon y Dragonwing mediante el runtime QAIRT.

Su relevancia radica en que permite estimacion de pose en tiempo real (entre 1,5 y 5,4 ms por inferencia en NPU, segun chipset) en dispositivos de bajo consumo, sin necesidad de GPU dedicada. No es un modelo de lenguaje ni multimodal generativo: es un modelo de vision por computador especializado en una unica tarea.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lite-HRNet (High-Resolution Network lightweight con convoluciones condicionales por pesos) |
| Parametros totales | 1,11 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada 256x192 pixeles) |
| Tipos de cuantizacion | float (los assets publicados son float; no se detallan cuantizaciones int8/int16 en la informacion disponible) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (libreria), ONNX, QNN_DLC, TFLITE |
| Tamano del modelo (float) | 4,49 MB |
| Resolucion de entrada | 256x192 pixeles |
| Numero de keypoints | 17 articulaciones con coordenada y confianza |
| Requiere detector de persona externo | Si (no incluido en el pipeline) |

## Arquitectura y entrenamiento

LiteHRNet se basa en la arquitectura Lite-HRNet, una evolucion de HRNet que mantiene representaciones de alta resolucion a lo largo de toda la red mediante ramas paralelas con intercambio de informacion entre resoluciones. La innovacion principal de Lite-HRNet frente a HRNet es la sustitucion de las convoluciones 1x1 por convoluciones condicionales por pesos (weighted conditional convolutions), lo que reduce drasticamente el coste computacional y el numero de parametros manteniendo la capacidad de representacion en alta resolucion.

La implementacion de referencia procede del repositorio HRNet/Lite-HRNet. Qualcomm no detalla en la model card los datos de entrenamiento (dataset, numero de imagenes, regimen de aumento de datos) ni si se aplico destilacion o ajuste fino adicional. El modelo espera una imagen pre-recortada que contenga una unica persona, redimensionada a 256x192, y devuelve 17 keypoints con su confianza. El pipeline completo requiere un detector de persona externo que no forma parte del modelo ni de las metricas reportadas.

## Capacidades

- Estimacion de pose humana con 17 keypoints (articulaciones corporales) y un valor de confianza por punto.
- Inferencia sobre un unico recorte de persona a resolucion 256x192.
- Ejecucion en NPU de chipsets Qualcomm Snapdragon y Dragonwing mediante QAIRT.
- Exportacion a ONNX, QNN_DLC y TFLITE para despliegue en movil y embebido.
- Exportacion con configuraciones personalizadas (pesos ajustados, formas de entrada personalizadas, dispositivo y runtime objetivo) mediante la libreria Qualcomm AI Hub Models.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto ni capacidades multilingues: es un modelo de vision especializado.

## Casos de uso

- Seguimiento de ejercicio en aplicaciones moviles: el modelo estima la pose en menos de 5 ms en NPU, lo que permite procesar fotogramas de video a 30 fps o mas en el propio dispositivo sin enviar imagenes a la nube, preservando la privacidad del usuario.
- Analisis ergonomico en el puesto de trabajo: integrado en una camara industrial o de portatil con NPU Snapdragon, el modelo detecta posturas y angulos articulares para alertar sobre malas posturas en tiempo real.
- Rehabilitacion fisioterapeutica asistida: al ejecutarse en movil o tableta, permite monitorizar rangos de movimiento articulares en casa y generar registros locales sin conexion.
- Interaccion gestual y control por pose: en aplicaciones de realidad aumentada o interfaces sin contacto, los 17 keypoints permiten reconocer gestos y posturas con latencia de milisegundos.
- Animacion y captura de movimiento de bajo coste: el modelo puede alimentar pipelines de rigging simplificado a partir de video grabado con un movil, extrayendo keypoints por fotograma.
- Analitica de aforo y comportamiento en retail o eventos: combinado con un detector de personas externo, permite clasificar posturas y orientaciones en camaras de vigilancia con hardware embebido Qualcomm.
- Prototipado de modelos de vision en Qualcomm AI Hub Workbench: el repositorio permite compilar, perfilar y evaluar el modelo en dispositivos alojados antes de desplegarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (por ejemplo, AP en COCO) en la informacion disponible. La model card solo reporta tiempos de inferencia y memoria pico por chipset y runtime:

| Runtime | Chipset | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad de computo |
|---|---|---|---|---|
| ONNX | Snapdragon 8 Elite Extreme Gen 6 Mobile | 1,776 | 1 - 102 | NPU |
| ONNX | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 1,967 | 1 - 106 | NPU |
| ONNX | Snapdragon 8 Elite For Galaxy Mobile | 2,213 | 0 - 104 | NPU |
| ONNX | Snapdragon 8 Gen 3 Mobile | 2,986 | 0 - 125 | NPU |
| ONNX | Snapdragon 8 Gen 1 Mobile | 5,172 | 1 - 128 | NPU |
| ONNX | Snapdragon X Elite | 4,471 | 5 - 5 | NPU |
| QNN_DLC | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 1,821 | 0 - 88 | NPU |
| QNN_DLC | Snapdragon 8 Gen 3 Mobile | 1,395 | 0 - 100 | NPU |
| QNN_DLC | Snapdragon 8 Gen 1 Mobile | 5,07 | 0 - 108 | NPU |
| QNN_DLC | Snapdragon SA8295P | 5,42 | 0 - 85 | NPU |
| TFLITE | Snapdragon 8 Elite Gen 5 For Galaxy Mobile | 1,529 | 1 - 83 | NPU |

Los datos de la tabla TFLITE estan truncados en la informacion disponible; solo se confirma la primera fila.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido habitual; el modelo ocupa 4,49 MB en float y la memoria pico reportada en NPU oscila entre 0 y 128 MB segun chipset y runtime.
- GPU recomendadas: no se reportan metricas en GPU; el modelo esta optimizado para NPU de Qualcomm.
- Cabe en hardware consumer: si, en cualquier movil o portatil con Snapdragon 8 Gen 1 o superior, Snapdragon X Elite/X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8450, QCS8550 o SA8295P.
- Opciones de despliegue: ONNX Runtime (1.30.0), QAIRT 2.51 con QNN_DLC, TFLITE, y exportacion personalizada mediante la libreria Qualcomm AI Hub Models. No se mencionan vLLM, llama.cpp ni Ollama (no aplican a un modelo de vision).
- Latencia y throughput estimados: entre 1,4 y 5,4 ms por inferencia en NPU segun chipset y runtime, lo que equivale a mas de 180 inferencias por segundo en los chipsets mas rapidos.

## Comparativa con modelos similares

No se dispone de datos comparativos de precision frente a otras arquitecturas de estimacion de pose (HRNet, MoveNet, MediaPipe Pose, YOLO-Pose) en la informacion proporcionada. La comparativa se limita a caracteristicas estructurales conocidas:

| Modelo | Parametros | Entrada | Licencia | Despliegue |
|---|---|---|---|---|
| LiteHRNet (Qualcomm) | 1,11 M | 256x192 | Apache 2.0 | ONNX, QNN_DLC, TFLITE en NPU Qualcomm |
| HRNet-W32 | no disponible en la informacion | 256x192 tipico | MIT (segun repo HRNet) | PyTorch, ONNX |
| MoveNet | no disponible en la informacion | 192x192 o 256x256 | Apache 2.0 (TensorFlow Hub) | TFLITE |
| MediaPipe Pose | no disponible en la informacion | 256x256 | Apache 2.0 | TFLITE, GPU/NPU |

Los datos de parametros y precision de los modelos alternativos no se han verificado en la informacion disponible y deben consultarse en sus respectivas fuentes.

## Limitaciones y advertencias

- El modelo espera una imagen con una unica persona ya recortada y redimensionada a 256x192; no realiza deteccion de personas, por lo que requiere un detector externo cuyo coste no esta incluido en las metricas.
- No se reportan metricas de precision (AP, PCK) en la model card, por lo que no es posible evaluar su exactitud frente a alternativas sin medirla en el propio dataset.
- El modelo esta optimizado y perfilado exclusivamente para chipsets Qualcomm; el rendimiento en GPU NVIDIA, CPU x86 o Apple Silicon no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero el usuario debe verificar las licencias de los pesos originales del repositorio HRNet/Lite-HRNet y de los datasets de entrenamiento subyacentes.
- Al ser un modelo de vision sin capacidades de lenguaje, no aplica ninguna de las advertencias tipicas de LLM (alucinacion textual, sesgos linguisticos, contexto), pero si los sesgos propios de los datasets de pose humana (variabilidad de iluminacion, oclusiones, diversidad corporal).
- La informacion sobre cuantizacion es limitada: los assets publicados son float y no se detallan variantes int8/int16, lo que puede afectar al despliegue en NPU con requisitos de precision reducida.
- La tabla de rendimiento TFLITE esta truncada en la fuente disponible, por lo que no se pueden extraer conclusiones completas sobre ese runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/LiteHRNet
- LiteHRNet en Qualcomm AI Hub: https://aihub.qualcomm.com/models/litehrnet
- Repositorio Qualcomm AI Hub Models (LiteHRNet): https://github.com/qualcomm/ai-hub-models/blob/v0.69.0/src/qai_hub_models/models/litehrnet
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementacion de referencia Lite-HRNet: https://github.com/HRNet/Lite-HRNet
- Paper Lite-HRNet (arXiv:2104.06403): https://arxiv.org/abs/2104.06403
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/litehrnet/releases/v0.69.0/litehrnet-onnx-float.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/litehrnet/releases/v0.69.0/litehrnet-qnn_dlc-float.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/litehrnet/releases/v0.69.0/litehrnet-tflite-float.zip
