# qualcomm/Yolo-v4

## Resumen

Yolo-v4 es un modelo de deteccion de objetos en tiempo real derivado de la implementacion de YOLOv4 Tiny disponible en el repositorio de bubbliiiing. Qualcomm lo publica en su organizacion de Hugging Face como parte del ecosistema Qualcomm AI Hub Models, con el objetivo de ofrecer pesos y artefactos compilables y perfilados para la NPU (Hexagon) de los chipsets Snapdragon y Dragonwing. No es un modelo de lenguaje: es un detector de objetos convolucional que predice cajas delimitadoras y clases sobre imagenes de entrada de 416x416 pixeles.

El modelo es extremadamente compacto: 6,06 millones de parametros y 23,1 MB en precision float, que se reducen a 6,07 MB con cuantizacion w8a16. Esta orientado a inferencia en el dispositivo (edge), con tiempos de inferencia medidos por debajo de 1 ms en las NPU de las generaciones mas recientes de Snapdragon (8 Elite Gen 6, 8 Elite Gen 5, X2 Elite) y en el rango de 1 a 3 ms en generaciones anteriores y en las plataformas Dragonwing.

Su relevancia actual reside en la integracion con Qualcomm AI Hub Workbench, que permite compilar, perfilar y evaluar el modelo para dispositivos concretos, y en la disponibilidad de artefactos en formato ONNX y QNN_DLC (runtime de Qualcomm) con precision float y w8a16. La licencia es MIT, lo que facilita su uso comercial, aunque el autor no distribuye los pesos preexportados y remite a la libreria ai-hub-models para generarlos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de deteccion de objetos (YOLOv4 Tiny) |
| Parametros totales | 6,06 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, entrada 416x416) |
| Tipos de cuantizacion | float (FP32/FP16 segun runtime) y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | MIT |
| Formato de pesos | PyTorch (libreria pytorch); artefactos exportables a ONNX y QNN_DLC |

## Arquitectura y entrenamiento

Yolo-v4 en esta ficha corresponde a la variante Tiny de YOLOv4, una red convolucional de una sola etapa (single-stage detector) disenada para deteccion en tiempo real con un coste computacional muy bajo. La entrada es de 416x416 pixeles y la salida son cajas delimitadoras con sus clases asociadas. El checkpoint base procede de la implementacion de bubbliiiing (yolov4-tiny-pytorch), y Qualcomm lo reempaqueta y optimiza para su cadena de herramientas, sin que la model card documente el dataset de entrenamiento original ni el numero de tokens o imagenes utilizadas.

La innovacion tecnica relevante no esta en el entrenamiento, sino en el despliegue: Qualcomm AI Hub Models permite compilar el modelo para la NPU Hexagon de cada chipset, con configuraciones personalizadas de pesos, formas de entrada y runtime. Se ofrecen dos rutas de ejecucion, ONNX y QNN_DLC, y dos precisiones, float y w8a16, con metricas de tiempo de inferencia y memoria pico medidas en hardware real. No se documentan tecnicas de RLHF, DPO ni decodificacion especulativa, ya que no aplican a un detector de objetos.

## Capacidades

- Deteccion de objetos en imagenes: prediccion de cajas delimitadoras y clases sobre entradas de 416x416.
- Inferencia en tiempo real: tiempos medidos por debajo de 1 ms en NPU de Snapdragon 8 Elite Gen 6 y X2 Elite.
- Ejecucion en el dispositivo (edge): pensado para movil, portatil y plataformas embebidas con NPU Hexagon.
- Compatibilidad con dos runtimes: ONNX y QNN_DLC (runtime propietario de Qualcomm).
- Soporte de cuantizacion w8a16 para reducir el tamano del modelo a 6,07 MB y acelerar la inferencia.
- Exportacion personalizada mediante la libreria ai-hub-models: pesos propios, formas de entrada propias y configuracion de dispositivo y runtime.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision multimodal, tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Deteccion de objetos en aplicaciones moviles Android: el modelo se compila para la NPU del Snapdragon del dispositivo y permite detectar objetos en el flujo de camara con latencias inferiores a 3 ms, adecuado para realidad aumentada o filtros en tiempo real.
- Vision artificial en vehiculos y robots: sobre plataformas Dragonwing (QCS8550, QCS6490, IQ-8275) se integra en pipelines de percepcion embebida con consumo energetico bajo y memoria pico de pocos MB.
- Videovigilancia en el borde: al ejecutarse en NPU local, evita enviar video a la nube y reduce latencia y coste de ancho de banda; el modelo cabe en 6,07 MB con w8a16.
- Automatizacion industrial y control de calidad: deteccion de piezas o defectos en lineas de produccion con camaras conectadas a modulos Dragonwing, usando las variantes IQ-9075 o Q-8750.
- Prototipado rapido con Qualcomm AI Hub Workbench: el flujo permite compilar, perfilar y evaluar el modelo en dispositivos alojados antes de comprometerse con un despliegue fisico.
- Fine-tuning y despliegue de pesos propios: la libreria ai-hub-models acepta checkpoints ajustados y formas de entrada personalizadas, util para dominios especificos (retail, agricultura, logistica) que necesiten clases propias.
- Aplicaciones de bajo consumo en portatiles Snapdragon X Elite y X2 Elite: deteccion en tiempo real integrada en herramientas de escritorio sin GPU dedicada.

## Benchmarks y rendimiento

La model card no publica metricas de precision (mAP, IoU) sobre datasets de deteccion. Si se publican metricas de latencia y memoria pico por dispositivo y runtime:

| Runtime | Precision | Chipset | Inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| ONNX | float | Snapdragon 8 Elite Extreme Gen 6 | 0,686 | 2 - 31 |
| ONNX | float | Snapdragon 8 Elite Gen 6 | 0,827 | 0 - 28 |
| ONNX | float | Snapdragon 8 Elite Gen 5 For Galaxy | 0,790 | 0 - 29 |
| ONNX | float | Snapdragon X2 Elite | 0,901 | 2 - 2 |
| ONNX | float | Snapdragon 8 Gen 3 | 1,270 | 0 - 43 |
| ONNX | w8a16 | Snapdragon 8 Elite Extreme Gen 6 | 0,506 | 1 - 38 |
| ONNX | w8a16 | Snapdragon 8 Elite Gen 6 | 0,586 | 0 - 36 |
| ONNX | w8a16 | Snapdragon 8 Elite Gen 5 For Galaxy | 0,565 | 0 - 36 |
| ONNX | w8a16 | Snapdragon X2 Elite | 0,675 | 1 - 1 |
| ONNX | w8a16 | Snapdragon 8 Gen 3 | 0,987 | 0 - 56 |
| ONNX | w8a16 | Dragonwing QCS6490 | 14,685 | 15 - 20 |
| QNN_DLC | float | Snapdragon 8 Elite Gen 5 For Galaxy | 0,694 | 0 - 33 |
| QNN_DLC | float | Snapdragon 8 Elite Gen 6 | 0,946 | 0 - 27 |
| QNN_DLC | float | Snapdragon X2 Elite | 0,919 | 0 - 0 |
| QNN_DLC | float | Snapdragon 8 Gen 3 | 1,118 | 1 - 41 |

No se han publicado resultados de benchmarks de precision (mAP, recall) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no aplica en el sentido convencional; el modelo pesa 23,1 MB en float y 6,07 MB en w8a16, por lo que cabe en la memoria compartida de cualquier SoC movil.
- GPU recomendadas: no requiere GPU dedicada; el objetivo es la NPU Hexagon de los chipsets Snapdragon y Dragonwing.
- Compatibilidad con GPU de consumo: al ser un modelo de 6,06 M de parametros, puede ejecutarse en cualquier GPU de consumo (RTX 4090, RTX 3060, etc.) mediante PyTorch u ONNX Runtime, aunque el rendimiento optimo se obtiene en NPU Qualcomm.
- Opciones de despliegue: Qualcomm AI Hub Workbench y la libreria ai-hub-models; exportacion a ONNX y QNN_DLC; ejecucion en PyTorch para desarrollo.
- Latencia y throughput: entre 0,506 ms y 2,787 ms en NPU de gama alta segun chipset y precision; hasta 16,715 ms en plataformas de gama baja como Dragonwing Q-6690 con w8a16. La memoria pico oscila entre 0 y 168 MB segun configuracion.
- No se documenta soporte para vLLM, llama.cpp, Ollama o TGI, ya que no es un modelo de lenguaje.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Licencia | Enfoque |
|---|---|---|---|---|
| Yolo-v4 (esta ficha) | 6,06 M | 416x416 | MIT | Deteccion edge en NPU Qualcomm |
| YOLOv4 Tiny (original, bubbliiiing) | ~6 M | configurable | no disponible en la informacion | Deteccion en tiempo real en GPU/CPU |
| YOLOv8n (Ultralytics) | ~3,2 M | 640x640 | AGPL-3.0 | Deteccion edge en multiples runtimes |

La comparativa con YOLOv8n se ofrece como referencia de categoria por tamano y tarea, pero no se dispone de datos de rendimiento comparativo en la informacion proporcionada. No se han publicado metricas de precision que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- No se distribuyen pesos preexportados por restricciones de licencia; es necesario compilar y exportar el modelo con la libreria ai-hub-models.
- No se documenta el dataset de entrenamiento original ni las metricas de precision (mAP), por lo que no es posible evaluar su calidad de deteccion a partir de la ficha.
- Al ser la variante Tiny, la precision sera inferior a la de detectores de mayor tamano; adecuado para tiempo real, no para tareas que exijan maxima exactitud.
- Entrada fija de 416x416: objetos muy pequenos o escenas de alta resolucion pueden requerir reescalado y perder detalle.
- Sin capacidades linguisticas, multimodales ni de razonamiento; no es un modelo de lenguaje y no debe evaluarse como tal.
- El rendimiento optimo depende de la NPU Hexagon; en CPU o GPU generica la latencia sera mayor y no se han publicado metricas para esos casos.
- La licencia MIT permite uso comercial, pero conviene verificar las condiciones de los artefactos generados con Qualcomm AI Hub Workbench y del checkpoint base de bubbliiiing.
- Riesgo de sesgo heredado del dataset de entrenamiento original, no documentado en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/Yolo-v4
- Repositorio ai-hub-models (Yolo-v4): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/yolov4
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementacion base (bubbliiiing): https://github.com/bubbliiiing/yolov4-tiny-pytorch
- Paper YOLOv4 (arXiv:2004.10934): https://arxiv.org/abs/2004.10934
- Web de Qualcomm: https://www.qualcomm.com/
