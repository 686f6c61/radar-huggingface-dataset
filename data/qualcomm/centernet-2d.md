# qualcomm/CenterNet-2D

## Resumen

CenterNet-2D es un modelo de deteccion de objetos basado en la arquitectura CenterNet, publicado por Qualcomm en su repositorio de Hugging Face. El modelo detecta objetos localizando sus puntos centrales mediante mapas de calor (heatmaps), en lugar de utilizar el enfoque clasico de anchors y propuestas de regiones. La implementacion original proviene del repositorio de Xingyi Zhou (CenterNet, arXiv:1904.07850) y este repositorio contiene los ficheros pre-exportados y optimizados para dispositivos con chipsets Qualcomm Snapdragon y Dragonwing.

El modelo se distribuye en formatos precompilados para el runtime QNN de Qualcomm (tanto QNN ONNX como QNN Context Binary), lo que permite su despliegue directo en dispositivos moviles y de borde con aceleracion NPU. El repositorio tiene un tamano de 2,5 GB e incluye multiples variantes compiladas para distintos chipsets, desde Snapdragon 8 Gen 1 hasta Snapdragon 8 Elite Gen 6 y Dragonwing IQ-9075.

Es relevante para desarrolladores que necesitan ejecutar deteccion de objetos en tiempo real en dispositivos con hardware Qualcomm, aprovechando la aceleracion por NPU sin necesidad de compilar el modelo desde cero. La licencia MIT facilita su uso comercial y su integracion en aplicaciones Android y sistemas embebidos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CenterNet (deteccion basada en puntos centrales con heatmaps) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | float (precision flotante; no se mencionan otras cuantizaciones) |
| Idiomas soportados | no disponible (modelo de vision) |
| Licencia | MIT |
| Formato de pesos | PRECOMPILED_QNN_ONNX, QNN_CONTEXT_BINARY (tambien exportable via Qualcomm AI Hub Models) |

## Arquitectura y entrenamiento

CenterNet-2D sigue la arquitectura CenterNet original, que reformula la deteccion de objetos como una estimacion de puntos clave. El modelo predice un mapa de calor con los centros de los objetos, junto con regresiones de tamano (anchura y altura) y desplazamiento (offset) para refinar la localizacion. Este enfoque elimina la necesidad de anchors y de supresion no maxima (NMS) compleja, lo que simplifica el pipeline de inferencia y reduce la latencia.

La implementacion base es la de Xingyi Zhou (arXiv:1904.07850). No se dispone en la informacion proporcionada de detalles sobre el dataset de entrenamiento, el numero de tokens o imagenes utilizadas, ni sobre si se aplicaron tecnicas de aumento de datos o ajuste fino especificas. La innovacion principal de este repositorio es la exportacion y optimizacion del modelo para el runtime QNN de Qualcomm, con compilacion especifica para cada chipset (Snapdragon 8 Elite Gen 5, Snapdragon X2 Elite, Dragonwing IQ-8275, etc.), lo que permite ejecutar el modelo en la NPU del dispositivo con baja latencia.

## Capacidades

- Deteccion de objetos 2D en imagenes mediante localizacion de puntos centrales.
- Prediccion de cajas delimitadoras (bounding boxes) a partir de centros, tamanos y offsets.
- Inferencia optimizada para hardware Qualcomm (NPU via QNN).
- Despliegue en dispositivos moviles y de borde con chipsets Snapdragon y Dragonwing.
- Exportacion personalizada mediante la libreria Qualcomm AI Hub Models.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues (es un modelo puramente de vision).
- No se menciona soporte de agentes ni multi-step reasoning.

## Casos de uso

- Deteccion de objetos en aplicaciones Android en tiempo real: el modelo se integra mediante los binarios QNN precompilados para Snapdragon, permitiendo ejecutar deteccion sobre la camara del dispositivo con aceleracion NPU y baja latencia.
- Vigilancia y analisis de video en dispositivos de borde: con chipsets Dragonwing (IQ-8275, QCS8550), el modelo puede procesar flujos de video en camaras IP o dispositivos IoT sin depender de la nube.
- Automocion y robotica: la deteccion de centros y cajas permite localizar obstaculos o personas en sistemas embebidos con Snapdragon X Elite o X2 Elite, donde la NPU ofrece un rendimiento energetico adecuado.
- Control de calidad en linea de produccion: en dispositivos industriales con Dragonwing IQ-9075, el modelo puede detectar defectos o piezas en imagenes de camaras industriales, aprovechando la compilacion QNN para inferencia determinista.
- Realidad aumentada en movil: la deteccion de objetos en tiempo real permite superponer informacion sobre objetos reconocidos en la escena, usando los binarios para Snapdragon 8 Gen 1 o 8 Elite.
- Analisis de aforo y conteo de personas: el modelo puede contar personas en espacios comerciales o transporte publico mediante dispositivos con Snapdragon X Plus o X Elite, con procesamiento local que evita enviar video a servidores.
- Prototipado rapido con Qualcomm AI Hub Workbench: los desarrolladores pueden compilar, perfilar y evaluar el modelo en dispositivos alojados en la nube de Qualcomm antes de desplegarlo en produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card menciona que hay una seccion de "performance summary" con detalles de rendimiento por dispositivo, pero los datos concretos no aparecen en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. El repositorio ocupa 2,5 GB, pero incluye multiples binarios precompilados para distintos chipsets; el tamano de un binario individual no se especifica.
- GPU recomendadas: no aplica en el sentido tradicional; el modelo esta optimizado para NPU de Qualcomm (Snapdragon 8 Gen 1, Snapdragon 8 Elite, Snapdragon 8 Elite Gen 5, Snapdragon 8 Elite Gen 6, Snapdragon X Elite, Snapdragon X2 Elite, Snapdragon X Plus 8-Core, Dragonwing IQ-8275, Dragonwing QCS8550, Dragonwing IQ-9075).
- Cabe en consumer GPU: no disponible; el modelo esta disenado para dispositivos Qualcomm, no para GPU de escritorio.
- Opciones de despliegue: QNN ONNX Runtime (ONNX Runtime 1.30.0 con QAIRT 2.51), QNN Context Binary, y exportacion personalizada mediante Qualcomm AI Hub Models (libreria Python).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CenterNet-2D (Qualcomm) | no disponible | no aplica | no disponible | MIT | Hugging Face, precompilado para Qualcomm |
| CenterNet original (Xingyi Zhou) | no disponible | no aplica | no disponible en esta ficha | MIT (segun repositorio original) | GitHub |
| YOLO (familia) | no disponible en esta ficha | no aplica | no disponible en esta ficha | varía segun version | Multiples repositorios |
| SSD / MobileNet-SSD | no disponible en esta ficha | no aplica | no disponible en esta ficha | varía | Multiples repositorios |

No se dispone de datos comparativos de rendimiento en la informacion proporcionada. La comparativa se limita a aspectos de disponibilidad y licencia.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al ser un modelo de deteccion entrenado sobre datasets genericos, es probable que herede sesgos de los datos originales de CenterNet, pero no se detallan.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; en deteccion de objetos, el riesgo es de falsos positivos o falsos negativos, no cuantificado en la informacion disponible.
- Limitaciones de contexto o idioma: no aplica (modelo de vision); no se especifican limitaciones de resolucion de imagen ni de numero maximo de objetos detectables.
- Restricciones de licencia: licencia MIT, que permite uso comercial, modificacion y distribucion con atribucion. No se indican restricciones adicionales.
- Caveats para produccion: los binarios estan compilados para chipsets y versiones de SDK especificos (QAIRT 2.51, ONNX Runtime 1.30.0); es necesario verificar la compatibilidad con el dispositivo objetivo. El modelo no incluye pipeline de preprocesado ni postprocesado en la informacion proporcionada, por lo que el desarrollador debe implementar la decodificacion de heatmaps y cajas. No se proporcionan datos de precision (mAP) en la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/qualcomm/CenterNet-2D
- Implementacion original de CenterNet: https://github.com/xingyizhou/CenterNet
- Paper CenterNet (arXiv:1904.07850): https://arxiv.org/abs/1904.07850
- Libreria Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/centernet_2d
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Web de Qualcomm: https://www.qualcomm.com/
- Wikipedia Qualcomm (ES): https://fr.wikipedia.org/wiki/Qualcomm (redirige a version francesa; no se encontro enlace en espanol en los resultados)
