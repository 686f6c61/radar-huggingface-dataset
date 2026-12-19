# qualcomm/RTMDet

## Resumen

RTMDet es un detector de objetos en tiempo real basado en la implementación de OpenMMLab MMDetection, distribuido por Qualcomm en su catálogo Qualcomm AI Hub Models. El repositorio no contiene pesos preexportados, sino la configuración y el flujo de trabajo para compilar y exportar el modelo (checkpoint RTMDet Medium) a formatos optimizados para los aceleradores NPU de Qualcomm (Snapdragon, Dragonwing y QCS/SA).

El modelo resuelve la detección de objetos en imagen con predicción simultánea de cajas delimitadoras y clases, con una resolución de entrada de 640x640 y 27,5 millones de parámetros (105 MB en precisión float). Su relevancia radica en que Qualcomm publica tiempos de inferencia medidos sobre hardware real (desde 4,1 ms en Snapdragon 8 Elite Extreme Gen 6 con cuantización w8a16 hasta 138 ms en Dragonwing Q-6690), lo que permite estimar el rendimiento en dispositivos móviles y de borde antes de integrar el modelo.

No es un modelo de lenguaje: es un modelo de visión por computador para detección de objetos, con licencia Apache 2.0 y pipeline `object-detection`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de objetos RTMDet (familia de detectores densos de MMDetection); variante Medium |
| Parametros totales | 27,5 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; resolución de entrada 640x640) |
| Tipos de cuantizacion | float (FP), w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (checkpoint RTMDet Medium); exportación a ONNX y QNN_DLC para dispositivos Qualcomm |

## Arquitectura y entrenamiento

RTMDet es una arquitectura de detección de objetos en una sola etapa, diseñada para maximizar la eficiencia en tiempo real. La implementación de referencia procede de MMDetection 3.x (`configs/rtmdet`). El repositorio de Qualcomm no documenta detalles del entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO no aplica), por lo que esos datos deben consultarse en la publicación original de RTMDet.

La innovación relevante en este repositorio no está en la arquitectura sino en el pipeline de despliegue: Qualcomm AI Hub Workbench compila, perfila y evalúa el modelo para NPU de Qualcomm, con soporte de exportación a ONNX y a QNN_DLC. El modelo se ejecuta íntegramente en la NPU en todos los chipsets medidos, lo que reduce el consumo energético frente a ejecución en CPU o GPU. La cuantización w8a16 reduce los tiempos de inferencia entre un 10 % y un 40 % según el chipset, a costa de un mayor rango de memoria pico en algunos casos.

## Capacidades

- Detección de objetos en imagen con predicción de cajas delimitadoras y clases.
- Inferencia en tiempo real: tiempos medidos entre 4,1 ms y 138 ms según chipset y precisión.
- Ejecución en NPU de Qualcomm (Snapdragon, Dragonwing, QCS y SA).
- Exportación configurable: pesos personalizados (checkpoints fine-tuned), formas de entrada personalizadas y configuraciones de dispositivo/runtime.
- Formatos de despliegue: ONNX y QNN_DLC.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo de lenguaje).
- No se documentan capacidades de segmentación, visión-lenguaje ni audio.

## Casos de uso

- Detección de objetos en aplicaciones móviles Android: el modelo está etiquetado como `android` y `real_time`, y con 4-10 ms de inferencia en Snapdragon 8 Elite permite procesar vídeo a 30-60 fps en el dispositivo sin enviar frames a la nube.
- Automoción y sistemas embebidos: los chipsets SA8775P, SA8650P y SA8255P (plataformas de automoción de Qualcomm) ejecutan el modelo en 23,6 ms con QNN_DLC, adecuado para asistencia a la conducción de bajo nivel (detección de peatones, vehículos, señales).
- Robótica e IoT industrial: con 27,5 M de parámetros y 105 MB en float, el modelo cabe en dispositivos Dragonwing IQ-8275 o IQ-9075 con memoria pico de 3-12 MB en QNN_DLC, lo que permite detección en cámaras de inspección industrial.
- Control de calidad en línea de producción: la resolución 640x640 y la inferencia sub-30 ms permiten inspeccionar piezas en cinta transportadora a velocidad industrial.
- Sistemas de vigilancia y análisis de vídeo en el borde: el rango de memoria pico (1-351 MB según chipset y precisión) permite desplegar en cámaras IP con NPU Qualcomm sin servidor central.
- Prototipado y fine-tuning: al no distribuir pesos preexportados, el flujo está pensado para equipos que quieran entrenar o ajustar RTMDet con sus propios datos y exportarlo con la librería `qai_hub_models` a formas de entrada y dispositivos concretos.
- Evaluación comparativa de hardware: la tabla de rendimiento publicada permite seleccionar chipset en función del presupuesto de latencia (por ejemplo, 7,07 ms en Snapdragon 8 Elite Gen 5 frente a 31,5 ms en Snapdragon 8 Gen 1).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, COCO, etc.) en la información disponible. Los únicos datos de rendimiento son tiempos de inferencia y memoria pico medidos por Qualcomm AI Hub Workbench sobre hardware Qualcomm. Extracto representativo:

| Chipset | Runtime | Precision | Inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | w8a16 | 4,136 | 2 - 297 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 5,851 | 2 - 319 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 7,07 | 1 - 187 |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 9,467 | 0 - 181 |
| Snapdragon X2 Elite | ONNX | float | 8,896 | 5 - 5 |
| Snapdragon X Elite | ONNX | float | 16,878 | 51 - 51 |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 31,5 | 2 - 291 |
| Dragonwing IQ-8275 | ONNX | w8a16 | 13,83 | 2 - 11 |
| Dragonwing IQ-9075 | ONNX | w8a16 | 15,634 | 2 - 11 |
| Dragonwing Q-6690 | ONNX | w8a16 | 138,189 | 24 - 333 |
| SA8775P | QNN_DLC | float | 23,609 | 0 - 171 |
| QCS8450 | ONNX | w8a16 | 19,557 | 3 - 351 |

No hay datos de mAP ni de comparación con otros detectores en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido habitual; el modelo se ejecuta en NPU Qualcomm. En float ocupa 105 MB de pesos; la memoria pico medida varía entre 0 y 351 MB según chipset y precisión.
- GPU recomendadas: no se documentan GPU de escritorio; el objetivo son NPU de Qualcomm (Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite, Dragonwing IQ-8275/9075/X7181/Q-6690/Q-7790/Q-8750, QCS8450/8550/6490, SA8775P/8650P/8255P).
- Cabe en dispositivos de consumo: sí, en móviles y portátiles con Snapdragon (por ejemplo, Snapdragon 8 Gen 1 con 31,5 ms en float).
- Opciones de despliegue: Qualcomm AI Hub Workbench y la librería `qai_hub_models` (exportación a ONNX y QNN_DLC). No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI (no aplica a un detector de objetos).
- Latencia y throughput estimados: latencia de 4,1 a 138 ms según chipset y precisión; throughput no publicado explícitamente, pero a 4-10 ms por frame permite 100-250 fps teóricos en los chipsets más rápidos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de precisión ni de comparativas publicadas en la información proporcionada. Como referencia estructural, RTMDet Medium (27,5 M de parámetros) pertenece a la familia de detectores en una etapa de MMDetection, comparable en categoría a otros detectores densos como YOLO o los propios RTMDet de distintos tamaños, pero no hay cifras de mAP ni tiempos de otros modelos en el material disponible para establecer una comparación cuantitativa.

| Modelo | Parametros | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| RTMDet Medium (Qualcomm) | 27,5 M | 640x640 | Apache 2.0 | Repositorio de configuración; pesos no distribuidos |
| Alternativas de la misma categoría | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- El repositorio no distribuye pesos preexportados por restricciones de licencia; es necesario compilar y exportar con `qai_hub_models` usando pesos propios o el checkpoint RTMDet Medium.
- No se publican métricas de precisión (mAP) en la información disponible, por lo que no se puede evaluar la calidad de detección sin ejecutar la evaluación por cuenta propia.
- Los tiempos de inferencia publicados son específicos de hardware Qualcomm con NPU; no son extrapolables a CPU, GPU de escritorio ni a otros aceleradores.
- La cuantización w8a16 reduce la latencia pero puede degradar la precisión de detección; no se documenta la pérdida de mAP asociada.
- El modelo está orientado a detección de objetos genérica; no se documentan clases concretas, sesgos del dataset de entrenamiento ni comportamiento en dominios específicos.
- La licencia Apache 2.0 permite uso comercial, pero las restricciones de redistribución de pesos mencionadas en la model card deben verificarse antes de integrar en producto.
- No es un modelo de lenguaje: no tiene capacidades de generación de texto, razonamiento, tool calling ni multilingües.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/RTMDet
- Implementación de referencia RTMDet en MMDetection: https://github.com/open-mmlab/mmdetection/tree/3.x/configs/rtmdet
- Qualcomm AI Hub Models (librería): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/rtmdet
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Registro en Qualcomm: https://myaccount.qualcomm.com/signup
- Qualcomm (web corporativa): https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
