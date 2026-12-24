# qualcomm/YOLO26-Detection

## Resumen

YOLO26-Detection es el repositorio de Qualcomm que distribuye una versión optimizada para sus dispositivos del detector de objetos YOLO26 de Ultralytics, orientada a inferencia en tiempo real sobre NPU de plataformas Snapdragon y Dragonwing. El modelo toma una imagen de 640x640 píxeles y devuelve cajas delimitadoras con sus clases, cubriendo la tarea estándar de detección de objetos.

Qualcomm no publica los pesos ya exportados por restricciones de licencia: el repositorio actúa como punto de entrada a la librería `ai-hub-models`, con la que el usuario compila y exporta el checkpoint con sus propios pesos, formas de entrada y configuración de dispositivo objetivo. El checkpoint de referencia es YOLO26-N, con 2,4 millones de parámetros y 9,2 MB en coma flotante (3,2 MB en cuantización w8a16).

Su relevancia está en el despliegue en el borde: la model card reporta tiempos de inferencia de 1,369 ms a 3,509 ms en los Snapdragon más recientes y de hasta 27,543 ms en chipsets de gama más baja, siempre ejecutando en la NPU, lo que permite detección en vídeo a alta cadencia sin salir del dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos YOLO26 (checkpoint YOLO26-N); topología interna no detallada en la información disponible |
| Parametros totales | 2,4 M |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen de 640x640) |
| Tipos de cuantizacion | float y w8a16 |
| Idiomas soportados | no disponible (modelo de visión, sin componente de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch; exportación a ONNX y QNN_DLC (Qualcomm AI Engine Direct) mediante Qualcomm AI Hub Models |

## Arquitectura y entrenamiento

El modelo pertenece a la familia YOLO26 de Ultralytics, implementada en `ultralytics/models/yolo/detect`, y este repositorio contiene el flujo de exportación y perfilado de Qualcomm sobre dicha implementación. La model card no detalla la arquitectura interna (bloques, mecanismo de atención, función de pérdida ni cabezal), por lo que no se dispone de ese nivel de descripción.

Tampoco se publican datos sobre el conjunto de entrenamiento, el número de tokens o imágenes, la composición del dataset ni si hubo etapas de ajuste fino. Sí se documenta el proceso de compilación: Qualcomm AI Hub Workbench compila, perfila y evalúa el modelo para cada chipset, y el usuario puede reexportarlo con pesos propios, formas de entrada personalizadas y configuraciones de runtime específicas.

## Capacidades

- Detección de objetos en imagen: predicción de cajas delimitadoras y clases sobre entradas de 640x640 píxeles.
- Inferencia en tiempo real: tiempos por debajo de 4 ms en los Snapdragon de última generación ejecutando en NPU.
- Ejecución en el dispositivo: orientado a Android y a plataformas Snapdragon y Dragonwing, sin dependencia de la nube.
- Exportación configurable: soporte de ONNX y QNN_DLC, con precisión float o w8a16.
- Ajuste fino: la librería permite compilar checkpoints propios, no solo el YOLO26-N de referencia.
- No dispone de generación de texto, razonamiento, código, tool calling, capacidades de agente ni procesamiento de audio o lenguaje, al ser un modelo exclusivamente de visión.

## Casos de uso

- Detección en vídeo a alta cadencia en móvil: con 1,369 ms por fotograma en w8a16 sobre Snapdragon 8 Elite Extreme Gen 6, el modelo admite más de 700 inferencias por segundo en teoría, suficiente para análisis de flujos de cámara a 60 fps con margen.
- Automoción y robótica embebida: sobre Qualcomm Dragonwing QCS8550 o IQ-9075, con 3,3 ms a 4,1 ms en float, se puede integrar en lazos de percepción de baja latencia para detección de obstáculos.
- Cámaras inteligentes y vigilancia: el consumo de memoria pico se mantiene entre 2 MB y 215 MB según chipset y precisión, lo que permite ejecutar el detector junto a otros procesos en dispositivos con RAM limitada.
- Realidad aumentada y visión por computador en movilidad: la latencia inferior a 4 ms en NPU hace viable el seguimiento de objetos superpuesto en tiempo real en aplicaciones de gafas o móviles Snapdragon X Elite y X2 Elite.
- Inspección industrial en el borde: reexportando con pesos ajustados a defectos concretos, el modelo puede desplegarse en dispositivos Dragonwing IQ-8275 o IQ-X7181 con 4,1 ms a 8,8 ms por imagen.
- Sistemas de punto de venta y logística: detección de productos o paquetes en cámaras de mostrador sobre chipsets de gama media (QCS6490 a 20,779 ms en w8a16), con la ventaja de no enviar imágenes fuera del dispositivo.
- Prototipado y evaluación de precisión: el flujo de Qualcomm AI Hub Workbench permite perfilar el modelo por chipset antes de comprometerse con un hardware, usando las métricas de tiempo y memoria pico publicadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, precisión por clase) en la información disponible. La model card sí incluye una tabla extensa de rendimiento en tiempo de inferencia por chipset, runtime y precisión, que se resume a continuación con los valores más representativos.

| Chipset | Runtime | Precision | Tiempo (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | w8a16 | 1,369 | 2 - 90 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | QNN_DLC | float | 1,488 | 0 - 90 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 2,21 | 7 - 96 |
| Snapdragon X2 Elite | ONNX | w8a16 | 2,377 | 2 - 2 |
| Snapdragon 8 Elite For Galaxy Mobile | QNN_DLC | float | 2,03 | 0 - 69 |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 4,054 | 0 - 169 |
| Snapdragon X Elite | ONNX | w8a16 | 5,803 | 2 - 2 |
| Qualcomm Dragonwing IQ-8275 | QNN_DLC | float | 4,081 | 0 - 3 |
| Qualcomm Dragonwing QCS8550 (Proxy) | QNN_DLC | float | 3,305 | 0 - 61 |
| Qualcomm Dragonwing QCS6490 | ONNX | w8a16 | 20,779 | 5 - 10 |
| Qualcomm Dragonwing Q-6690 | ONNX | w8a16 | 27,543 | 3 - 196 |

En todos los casos el principal acelerador es la NPU. Los datos de la model card original se extienden a más de 40 combinaciones de chipset, runtime y precisión.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo no está pensado para GPU de escritorio; el checkpoint ocupa 9,2 MB en float y 3,2 MB en w8a16, con memoria pico de 0 MB a 220 MB según chipset en NPU.
- GPU recomendadas: no aplica; el soporte documentado es para NPU de Snapdragon (8 Gen 1, 7 Gen 4, 8 Elite, 8 Elite For Galaxy, 8 Elite Gen 5, 8 Elite Gen 6, 8 Elite Extreme Gen 6, X Elite, X2 Elite) y Dragonwing (IQ-8275, IQ-9075, IQ-X7181, QCS6490, QCS8450, QCS8550, Q-6690, Q-7790, Q-8750).
- GPU de consumo: no se documenta soporte en RTX, A100 ni H100 para esta distribución; los pesos exportados no se publican y deben compilarse con la librería de Qualcomm.
- Opciones de despliegue: Qualcomm AI Hub Models (repo `ai-hub-models`), Qualcomm AI Hub Workbench para compilar y perfilar, runtimes ONNX y QNN_DLC. No se mencionan llama.cpp, Ollama, vLLM ni TGI, que no son aplicables a un detector de objetos.
- Latencia y throughput: latencia de 1,369 ms a 27,543 ms por inferencia según chipset y precisión; el throughput no se publica de forma explícita, pero se deriva de la inversa de la latencia.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qualcomm YOLO26-Detection (YOLO26-N) | 2,4 M | 640x640 | AGPL-3.0 | Pesos no distribuidos; exportación vía ai-hub-models | Centrado en NPU de chipsets Qualcomm; tabla de latencias por chipset |
| Ultralytics YOLO26 (implementación original) | No disponible en la información | No disponible en la información | No disponible en la información | Repositorio GitHub de Ultralytics | Implementación fuente; este repo de Qualcomm se basa en ella |
| Otros detectores YOLO de Ultralytics | No disponible en la información | No disponible en la información | No disponible en la información | No disponible en la información | Sin datos proporcionados para comparar |

No se dispone de datos de benchmarks de precisión ni de modelos comparables adicionales en la información proporcionada, por lo que la comparativa queda limitada a los dos elementos anteriormente citados.

## Limitaciones y advertencias

- No se publican métricas de precisión (mAP, recall) ni datos del dataset de entrenamiento, lo que impide evaluar la calidad del detector con datos de esta ficha.
- Los pesos preexportados no se distribuyen: no se puede usar el modelo sin pasar por la librería de Qualcomm y compilar con los propios pesos o los del checkpoint YOLO26-N.
- Licencia AGPL-3.0: implica obligaciones de liberación del código fuente modificado y puede no ser compatible con determinados usos comerciales propietarios; conviene revisar la política de Ultralytics y de Qualcomm antes de producción.
- El rendimiento está medido únicamente sobre chipsets Qualcomm; extrapolar esos tiempos a otras NPU o GPU no es directo.
- La memoria pico varía de forma notable entre chipsets (de 2 MB a 220 MB), por lo que el presupuesto de memoria de producción debe validarse en el dispositivo objetivo.
- El modelo detecta clases de la taxonomía con la que se entrenó; si se ajusta con pesos propios, la precisión depende íntegramente de ese ajuste.
- Al ser un detector de visión puro, no proporciona explicaciones ni descripciones textuales de la escena; no es apta para tareas de razonamiento visual.
- Los tiempos de la tabla corresponden a configuraciones específicas de runtime y precisión; combinar otra configuración puede cambiar la latencia y la memoria pico.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/YOLO26-Detection
- Repositorio ai-hub-models (YOLO26-Detection): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/yolo26_det
- Repositorio general Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models
- Implementación de YOLO26 en Ultralytics: https://github.com/ultralytics/ultralytics/tree/main/ultralytics/models/yolo/detect
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Portal de Qualcomm: https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
