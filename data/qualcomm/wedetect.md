# qualcomm/WeDetect

## Resumen

WeDetect es un modelo de deteccion de objetos condicionado por texto, optimizado por Qualcomm para ejecutarse en dispositivos con NPU Snapdragon y Dragonwing. Utiliza una estrategia *prompt-then-detect*: los nombres de las clases textuales se reparametrizan en los pesos del modelo antes de la exportacion, de modo que el detector final trabaja con un vocabulario fijo y se ejecuta de forma eficiente en el dispositivo.

El repositorio publica assets pre-exportados y flujos de compilacion mediante Qualcomm AI Hub Models, con soporte de runtimes ONNX y QNN DLC. La variante documentada es `wedetect_tiny`, con 37,3 millones de parametros en el detector y una resolucion de entrada de 640x640.

Es relevante para desarrolladores que despliegan deteccion en movil, automocion o IoT sobre hardware Qualcomm: ofrece latencias de entre 4 y 76 ms segun chipset y precision, pero condicionadas a una licencia GPL-3.0 y a que los assets pre-exportados no se distribuyen por restricciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos condicionado por texto con regresion LTRB y mapas de caracteristicas multiescala (strides 8, 16 y 32) |
| Parametros totales | 37,3 M (detector) + 3 (text_encoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision); resolucion de entrada 640x640 |
| Tipos de cuantizacion | `float` y `mixed_with_float` |
| Idiomas soportados | No disponible |
| Licencia | gpl-3.0 |
| Formato de pesos | Assets optimizados para Qualcomm (ONNX, QNN_DLC); checkpoint base `wedetect_tiny` en PyTorch |

## Arquitectura y entrenamiento

WeDetect sigue un esquema de deteccion basado en texto: el prompt con los nombres de clase se inyecta en el modelo mediante reparametrizacion de pesos previa a la exportacion, lo que convierte al detector en un modelo de vocabulario fijo. La prediccion de cajas utiliza regresion LTRB (Left-Top-Right-Bottom) sobre mapas de caracteristicas multiescala con strides 8, 16 y 32, lo que permite detectar objetos de distintos tamanos en una unica pasada.

El checkpoint documentado en este repositorio es `wedetect_tiny`, con 37,3 M de parametros en el detector y un `text_encoder` de 3 parametros. El tamano del detector es de 143 MB en `float` y 35,9 MB en `mixed_with_float`; el del `text_encoder`, 592 B en `float` y 13,3 KB en `mixed_with_float`. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes empleados ni sobre el uso de RLHF o DPO. La implementacion de referencia procede de WeChatCV.

## Capacidades

- Deteccion de objetos condicionada por texto con vocabulario fijo fijado en los pesos tras la reparametrizacion.
- Regresion de cajas LTRB multiescala sobre entradas de 640x640.
- Despliegue en dispositivo con ejecucion en NPU Qualcomm mediante ONNX y QNN_DLC.
- Exportacion con pesos personalizados (checkpoints ajustados) e formas de entrada personalizadas.
- No dispone de generacion de texto ni de razonamiento conversacional.
- No se documenta soporte de tool calling, agentes ni capacidades multilingues.

## Casos de uso

- Deteccion en tiempo real en moviles: con latencias de 4,16 ms en Snapdragon 8 Elite Extreme Gen 6 Mobile (`mixed_with_float`) el modelo puede procesar flujos de camara a mas de 30 FPS en el propio terminal.
- Automocion y sistemas embarcados: latencias de 11,24 ms en Snapdragon SA8295P o 11,62 ms en Snapdragon X2 Elite permiten integrar la deteccion en pipelines de ADAS o vision de cabina.
- IoT industrial sobre Dragonwing: entre 15,5 y 35,4 ms en IQ-8275, IQ-9075 e IQ-X7181 con consumo de memoria de 3 a 16 MB, adecuado para inspeccion visual en planta.
- Personalizacion de clases por caso de uso: reparametrizando los nombres de clase en los pesos se obtiene un detector especializado (por ejemplo, productos en lineal o piezas defectuosas) sin coste adicional en inferencia.
- Ajuste fino con checkpoints propios: la libreria Qualcomm AI Hub Models permite exportar pesos ajustados y formas de entrada adaptadas al sensor de cada producto.
- Prototipado rapido en Qualcomm AI Hub Workbench: compilacion, perfilado y evaluacion en dispositivos alojados sin necesidad de hardware fisico propio.
- Despliegue con precision mixta para ahorrar memoria: `mixed_with_float` reduce el detector de 143 MB a 35,9 MB manteniendo latencias similares o inferiores en chipsets de nueva generacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precision (por ejemplo, COCO mAP) en la informacion disponible. Si se aportan datos de latencia y memoria maxima por chipset con runtime ONNX (`float`):

| Chipset | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | mixed_with_float | 4,158 | 5 - 340 | NPU |
| Snapdragon 8 Elite Gen 6 Mobile | mixed_with_float | 5,238 | 10 - 333 | NPU |
| Snapdragon X2 Elite | mixed_with_float | 7,367 | 9 - 9 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | mixed_with_float | 7,616 | 4 - 282 | NPU |
| Snapdragon X Elite | mixed_with_float | 16,318 | 35 - 35 | NPU |
| Snapdragon 8 Gen 1 Mobile | mixed_with_float | 24,795 | 0 - 357 | NPU |

## Requisitos de hardware

- VRAM o memoria: el detector ocupa 143 MB en `float` y 35,9 MB en `mixed_with_float`; la memoria pico observada oscila entre 3 MB y 357 MB segun chipset y precision.
- Hardware objetivo: NPU de Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5, 8 Elite Gen 6, 8 Elite Extreme Gen 6, X Elite, X2 Elite, SA8295P, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550 y QCS8450.
- GPU de consumo: no se documenta soporte para GPU de consumo; las pruebas publicadas son sobre NPU Qualcomm.
- Opciones de despliegue: runtime ONNX con ejecucion en NPU y QNN_DLC compilado; exportacion mediante la libreria Qualcomm AI Hub Models y Qualcomm AI Hub Workbench.
- Latencia: de 4,16 ms a 76,3 ms segun chipset, precision y runtime (ONNX o QNN_DLC).
- Throughput: no disponible de forma explicita; las latencias anteriores implican mas de 200 inferencias por segundo en los chipsets de gama alta.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qualcomm WeDetect (wedetect_tiny) | 37,3 M (detector) | 640x640 | Deteccion condicionada por texto, vocabulario fijo | gpl-3.0 | Assets pre-exportados no distribuidos; exportacion via Qualcomm AI Hub Models |
| WeChatCV WeDetect (implementacion de referencia) | No disponible | No disponible | Deteccion condicionada por texto | No disponible | Repositorio GitHub |
| YOLO de tamano similar | No disponible | Variable | Detector clasico de vocabulario fijo | No disponible | No disponible |
| Grounding DINO | No disponible | Variable | Deteccion abierta condicionada por texto | No disponible | No disponible |

No se dispone de datos de benchmarks que permitan comparar el rendimiento en precision contra estas alternativas.

## Limitaciones y advertencias

- Vocabulario fijo: las clases se reparametrizan en los pesos antes de la exportacion, por lo que cambiar las clases exige reexportar el modelo.
- Restriccion de distribucion: por motivos de licencia no se distribuyen los assets pre-exportados; hay que compilarlos con la libreria Qualcomm AI Hub Models.
- Licencia GPL-3.0: impone obligaciones de copyleft para uso comercial y redistribucion; debe revisarse antes de integrarlo en productos propietarios.
- Riesgo de alucinacion o falsos positivos en deteccion no cuantificado: no hay metricas de precision publicadas en la informacion disponible.
- Cobertura de idiomas no disponible: no se documenta en que idiomas funcionan los prompts textuales.
- Hardware especifico: el rendimiento medido corresponde a NPU Qualcomm; no se documentan latencias en CPU o GPU.
- Sin datos de sesgos, robustez ni comportamiento en condiciones de baja iluminacion u oclusion.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/WeDetect
- Qualcomm AI Hub Models (WeDetect): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/wedetect
- Repositorio de Qualcomm AI Hub Models: https://github.com/qualcomm/ai-hub-models
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementacion de referencia WeChatCV WeDetect: https://github.com/WeChatCV/WeDetect
- Qualcomm: https://www.qualcomm.com/
