# qualcomm/YOLO26-Detection

## Resumen

YOLO26-Detection es un modelo de detección de objetos en tiempo real desarrollado por Ultralytics y redistribuido por Qualcomm para su despliegue optimizado en dispositivos con aceleración NPU. Se trata de la variante N (nano) de la familia YOLO26, con 2,4 millones de parámetros y una resolución de entrada de 640x640, lo que lo sitúa en la gama ultraligera orientada a inferencia en el borde (edge). El modelo predice cajas delimitadoras y clases de objetos sobre imágenes, y su relevancia actual radica en la compilación específica para los chipsets Snapdragon y Dragonwing de Qualcomm, con latencias que en algunos casos bajan de los 2 ms.

El repositorio de Hugging Face no contiene pesos pre-exportados por restricciones de licencia: Qualcomm distribuye únicamente la integración con su librería Qualcomm AI Hub Models, que permite compilar y exportar el modelo con pesos propios, formas de entrada personalizadas y configuraciones de dispositivo/runtime a medida. El modelo base es YOLO26-N, exportable a formatos ONNX y QNN_DLC para ejecución sobre la NPU Hexagon de los SoC Qualcomm.

Esta ficha describe un modelo de visión por computador, no un modelo de lenguaje: no dispone de ventana de contexto, no genera texto y no soporta tool calling ni razonamiento multi-paso. Las métricas de rendimiento publicadas son tiempos de inferencia por dispositivo, no resultados de benchmarks de precisión (mAP).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detector de objetos de una etapa, familia Ultralytics), checkpoint YOLO26-N |
| Parametros totales | 2,4 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 640x640) |
| Tipos de cuantizacion | float y w8a16 (pesos 8 bits, activaciones 16 bits) |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | AGPL-3.0 |
| Formato de pesos | checkpoints PyTorch (Ultralytics); exportación a ONNX y QNN_DLC |
| Resolucion de entrada | 640x640 |
| Tamano del modelo | 9,2 MB (float); 3,2 MB (w8a16) |
| Runtime | ONNX, QNN_DLC |
| Unidad de computo principal | NPU (Hexagon) |
| Tarea (pipeline) | object-detection |

## Arquitectura y entrenamiento

YOLO26 es un detector de objetos de una etapa de la familia YOLO mantenida por Ultralytics, en la línea de las arquitecturas YOLO contemporáneas (backbone convolucional, cuello de agregación de características y cabecera de predicción densa de cajas y clases). La variante aquí publicada es el checkpoint YOLO26-N, el más pequeño de la familia, con 2,4 M de parámetros y 9,2 MB en precisión float. La implementación de referencia se encuentra en el repositorio de Ultralytics (`ultralytics/models/yolo/detect`).

No se dispone en la información proporcionada de detalles sobre el conjunto de datos de entrenamiento, el número de tokens o imágenes, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO (no aplicables a un detector). Tampoco se documentan innovaciones de decodificación especulativa ni mecanismos de atención lineal. La aportación específica de este repositorio es la cadena de exportación y compilación de Qualcomm AI Hub Workbench, que genera artefactos ONNX y QNN_DLC optimizados para la NPU de los SoC Snapdragon y Dragonwing, con soporte para cuantización w8a16.

## Capacidades

- Detección de objetos: predicción de cajas delimitadoras y clases sobre imágenes de entrada de 640x640.
- Inferencia en tiempo real sobre NPU: latencias por debajo de 2 ms en los chipsets de gama alta según la tabla de rendimiento publicada.
- Exportación configurable: compilación con pesos propios (incluidos checkpoints afinados), formas de entrada personalizadas y configuraciones de dispositivo y runtime.
- Ejecución en dos runtimes: ONNX (float y w8a16) y QNN_DLC (float), ambos sobre NPU.
- Despliegue en Android y en plataformas Snapdragon/Dragonwing (móvil, PC y dispositivos embebidos/IoT).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es un modelo puramente visual.
- No dispone de modo de razonamiento (thinking) ni de etiquetas think.

## Casos de uso

- Detección de objetos en aplicaciones Android en tiempo real: integrado mediante el runtime QNN sobre la NPU del Snapdragon, permite procesar fotogramas de cámara con latencias de 2-4 ms en gama alta, adecuado para apps de realidad aumentada o escaneo.
- Visión artificial en dispositivos IoT y embebidos: sobre chipsets Dragonwing (por ejemplo QCS6490, IQ-8275), el modelo cabe en pocos MB y se ejecuta en NPU, lo que habilita detección continua en cámaras de vigilancia o sensores industriales con bajo consumo.
- Automatización industrial y control de calidad: detección de defectos o piezas en líneas de producción usando checkpoints afinados con datos propios y exportados a QNN_DLC para el hardware disponible en planta.
- Robótica y drones: la variante nano de 2,4 M de parámetros y 3,2 MB cuantizada permite ejecutar detección a bordo en plataformas con Snapdragon, liberando la CPU para la lógica de navegación.
- Preprocesado en pipelines de analítica de vídeo: detección de personas, vehículos u objetos como primer estadio antes de un modelo más pesado, aprovechando la baja latencia para no convertirse en cuello de botella.
- Prototipado y evaluación de hardware: el flujo de Qualcomm AI Hub Workbench permite perfilar el modelo en dispositivos alojados antes de comprometerse con un SoC concreto, comparando latencia y memoria pico entre chipsets.
- Aplicaciones de accesibilidad: detección de obstáculos o reconocimiento de objetos en tiempo real en dispositivos móviles, con la inferencia en NPU para preservar batería.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (mAP, COCO) en la información disponible. La model card sí incluye una tabla de rendimiento de inferencia por dispositivo. Extracto representativo:

| Chipset | Runtime | Precision | Tiempo de inferencia (ms) | Memoria pico (MB) |
|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | w8a16 | 1,369 | 2 - 90 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | QNN_DLC | float | 1,488 | 0 - 90 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a16 | 2,21 | 7 - 96 |
| Snapdragon 8 Elite For Galaxy Mobile | QNN_DLC | float | 2,03 | 0 - 69 |
| Snapdragon X2 Elite | QNN_DLC | float | 2,11 | 0 - 0 |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 3,509 | 0 - 170 |
| Snapdragon 8 Gen 3 Mobile | ONNX | w8a16 | 3,505 | 0 - 217 |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a16 | 7,052 | 3 - 220 |
| Dragonwing QCS6490 | ONNX | w8a16 | 20,779 | 5 - 10 |
| Dragonwing Q-6690 | ONNX | w8a16 | 27,543 | 3 - 196 |

La cuantización w8a16 reduce aproximadamente un 30-40 % el tiempo de inferencia frente a float en los mismos chipsets y disminuye la memoria pico en varios casos.

## Requisitos de hardware

- VRAM: no aplica en el sentido de GPU de escritorio; el modelo está pensado para NPU integrada. El tamaño de pesos es de 9,2 MB (float) y 3,2 MB (w8a16), y la memoria pico observada en NPU oscila entre 0 y 220 MB según chipset y runtime.
- GPU recomendadas: no se documentan GPU de escritorio; el objetivo son las NPU Hexagon de Snapdragon 8 Gen 1/3, Snapdragon 8 Elite (y variantes Gen 5/Gen 6), Snapdragon X/X2 Elite, Snapdragon 7 Gen 4 y los SoC Dragonwing (QCS6490, QCS8550, QCS8450, IQ-8275, IQ-9075, IQ-X7181, Q-6690, Q-7790, Q-8750).
- GPU de consumo: irrelevante para el caso de uso; el modelo no se distribuye con artefactos listos para GPU de escritorio.
- Despliegue: Qualcomm AI Hub Models (compilación y exportación), runtime QNN y ONNX Runtime con EP de QNN/Hexagon; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables).
- Latencia y throughput: 1,37-3,5 ms en los Snapdragon de gama alta más recientes (ONNX w8a16 y QNN_DLC float), 3,3-8,3 ms en Snapdragon X/X2 Elite y 8 Gen 3, y 6,8-27,5 ms en los chipsets Dragonwing y Snapdragon 8 Gen 1.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de otros detectores (YOLOv8, YOLO11, RT-DETR, etc.) que permitan una comparación rigurosa de parámetros, contexto o precisión. Se indica, por tanto, "no disponible". Como referencia cualitativa, la familia YOLO26 de Ultralytics incluye variantes de mayor tamaño (S, M, L, X) que no se detallan aquí; esta ficha cubre únicamente la variante N optimizada por Qualcomm.

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos propietarios exige cumplir las obligaciones de la AGPL (entre ellas, la publicación del código fuente de las modificaciones y de la obra derivada que interactúe por red). Evaluar con detenimiento antes de integrar en productos cerrados.
- No se distribuyen pesos pre-exportados por restricciones de licencia: es necesario compilar y exportar con la librería de Qualcomm AI Hub Models y aportar los pesos propios.
- Modelo puramente visual: no procesa texto, no tiene capacidades multilingües ni de razonamiento, y no admite tool calling ni agentes.
- Sin datos publicados de precisión (mAP) en la información disponible; la tabla de rendimiento solo cubre latencia y memoria, no calidad de detección.
- La variante N es la más pequeña de la familia: menor precisión esperada en objetos pequeños, escenas densas u oclusiones en comparación con variantes superiores.
- Riesgo de falsos positivos y negativos inherente a los detectores de una etapa; requiere validación con datos del dominio de despliegue y posible ajuste fino.
- Dependencia del ecosistema Qualcomm: el rendimiento óptimo se obtiene en NPU Hexagon; en otros hardware el rendimiento será el del runtime ONNX genérico.
- Sesgos del dataset de entrenamiento de Ultralytics no documentados en la información disponible; pueden afectar a la equidad entre clases y demografías.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/qualcomm/YOLO26-Detection
- Implementación de referencia YOLO26-Detection (Ultralytics): https://github.com/ultralytics/ultralytics/tree/main/ultralytics/models/yolo/detect
- Librería Qualcomm AI Hub Models (YOLO26-Detection): https://github.com/qualcomm/ai-hub-models/blob/v0.68.0/src/qai_hub_models/models/yolo26_det
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Registro en Qualcomm: https://myaccount.qualcomm.com/signup
- Qualcomm (sitio corporativo): https://www.qualcomm.com/
- Qualcomm en Wikipedia: https://en.wikipedia.org/wiki/Qualcomm
