# Xylolabs/YOLO11l-QC

## Resumen

YOLO11l-QC es una exportación cuantizada del detector de objetos Ultralytics YOLO11l (variante grande) preparada por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm mediante el backend QNN de ONNX Runtime. El modelo realiza detección de objetos en 80 clases COCO con entrada fija de 1x3x640x640 y tres cabezas de detección sin procesar (pre-DFL), en dos variantes de precisión: W8A8 y W8A16.

No es un modelo de lenguaje ni un transformer generativo: es una red convolucional de detección de objetos empaquetada como context binaries de QNN (`onnxruntime-qnn`), pensada para despliegue en dispositivos edge con aceleración Hexagon HTP v68. Su relevancia radica en que permite ejecutar un detector de gama alta (YOLO11l) a 38,67 FPS en hardware embebido como el QCS6490 DragonWing con cuantización int8, manteniendo una similitud coseno de 0,999338 frente a FP32.

El repositorio ocupa 0,2 GB y se distribuye bajo licencia AGPL-3.0, heredada de Ultralytics. No incluye información sobre idiomas ni sobre parámetros totales del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11l (Ultralytics), red convolucional de deteccion de objetos con 3 cabezas pre-DFL |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (vision; entrada fija 1x3x640x640) |
| Tipos de cuantizacion | W8A8 y W8A16 (context binaries QNN para Hexagon HTP v68) |
| Idiomas soportados | no disponible (modelo de vision, no linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (context binaries QNN, `onnxruntime-qnn`) |

## Arquitectura y entrenamiento

El modelo es una exportación cuantizada de Ultralytics YOLO11l, un detector de objetos de una etapa basado en convoluciones con tres cabezas de detección que emiten predicciones sin procesar (pre-DFL, Distribution Focal Loss). La entrada es fija de 1x3x640x640 píxeles y la salida cubre las 80 clases del dataset COCO. No se proporciona información sobre el número de parámetros, la composición del dataset de entrenamiento ni si hubo etapas de ajuste adicionales.

La innovación técnica principal es la compilación a context binaries de QNN para la NPU Hexagon HTP v68, con dos niveles de precisión: W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits, activaciones en 16 bits). Los binarios resultantes pesan 27,59 MB (W8A8) y 29,01 MB (W8A16), lo que facilita el despliegue en dispositivos con memoria limitada.

## Capacidades

- Detección de objetos en 80 clases COCO sobre imágenes de 640x640 píxeles.
- Inferencia acelerada en NPU Qualcomm Hexagon HTP v68 mediante `onnxruntime-qnn`.
- Dos modos de precisión: W8A8 (mayor rendimiento) y W8A16 (mayor fidelidad numérica).
- Ejecución en modo `burst` sobre QCS6490 DragonWing.
- Script de evaluación incluido (`run_edge_vision_qc.py`) con soporte para bucle de inferencia (`--iters`).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al ser un modelo de visión puro.

## Casos de uso

- Vigilancia y videovigilancia en edge: el modelo procesa flujos de vídeo a 38,67 FPS en W8A8 sobre QCS6490, suficiente para detección en tiempo real de personas y vehículos sin depender de la nube.
- Sistemas de conteo y analítica en retail: detección de productos y clientes en cámaras instaladas en tiendas, con inferencia local en la NPU del dispositivo.
- Robótica móvil y drones: detección de obstáculos y objetos en plataformas con SoC Qualcomm, aprovechando el bajo consumo de la NPU Hexagon frente a la GPU.
- Automoción y ADAS de bajo coste: detección de peatones, señales y vehículos en cámaras embebidas con presupuesto térmico y energético reducido.
- Control de calidad industrial: inspección visual de piezas en líneas de producción con cámaras conectadas a dispositivos QCS6490.
- Seguridad perimetral: detección de intrusiones en cámaras IP con procesamiento local, evitando el envío de vídeo a servidores externos.
- Prototipado de visión en edge: evaluación de la fidelidad de la cuantización W8A8 frente a W8A16 mediante el script incluido y el archivo `yolo11l_eval.npz`.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x640x640):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 27,59 MB | 38,67 FPS | 25,858 ms | 0,999338 |
| QCS6490 DragonWing | W8A16 | 29,01 MB | 17,56 FPS | 56,963 ms | 0,999779 |

No se han publicado resultados de benchmarks adicionales (mAP, precisión por clase) en la información disponible.

## Requisitos de hardware

- NPU Qualcomm Hexagon HTP v68 (context binaries compilados específicamente para esta arquitectura).
- Dispositivo de referencia: QCS6490 DragonWing, en modo `burst`.
- Tamaño de binario: 27,59 MB (W8A8) y 29,01 MB (W8A16), apto para dispositivos con memoria embebida limitada.
- No está pensado para GPU de consumo (RTX 4090, A100, H100); los binarios QNN son específicos de Hexagon.
- Despliegue mediante `onnxruntime` y `onnxruntime-qnn` (Python), con dependencias `numpy` y `huggingface-hub`.
- Latencia y throughput medidos: 25,858 ms / 38,67 FPS en W8A8 y 56,963 ms / 17,56 FPS en W8A16 sobre QCS6490.
- No se dispone de datos de latencia en otros SoC Qualcomm ni en CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Precisión | Hardware objetivo | Licencia |
|---|---|---|---|---|---|
| YOLO11l-QC (W8A8) | no disponible | 640x640 | W8A8 | Hexagon HTP v68 | AGPL-3.0 |
| YOLO11l-QC (W8A16) | no disponible | 640x640 | W8A16 | Hexagon HTP v68 | AGPL-3.0 |
| Ultralytics YOLO11l (FP32) | no disponible | 640x640 | FP32 | GPU/CPU | AGPL-3.0 |
| YOLO11s / YOLO11m | no disponible | 640x640 | FP32/INT8 | GPU/CPU/NPU | AGPL-3.0 |

La comparativa se limita a variantes de la misma familia YOLO11, ya que no se dispone de datos de rendimiento de modelos alternativos en el mismo hardware Hexagon en la información proporcionada. YOLO11l-QC ofrece la ventaja de estar precompilado para QNN, mientras que el YOLO11l original en FP32 requeriría conversión y cuantización adicionales para ejecutarse en Hexagon.

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft que pueden afectar al uso comercial en productos propietarios; revisar el archivo NOTICE incluido.
- Los binarios QNN están compilados específicamente para Hexagon HTP v68; no son portables a otras arquitecturas de NPU ni a GPU/CPU sin reconversión.
- Entrada fija de 640x640: no admite resoluciones dinámicas sin recompilar el modelo.
- Solo 80 clases COCO: no cubre clases personalizadas sin reentrenamiento.
- No se han publicado métricas de mAP ni precisión por clase; la única referencia de fidelidad es la similitud coseno frente a FP32.
- Riesgo de degradación en W8A8 frente a W8A16 en escenarios con objetos pequeños o poco contrastados, aunque la diferencia de coseno es mínima (0,999338 vs 0,999779).
- Proyecto comunitario independiente: no está afiliado ni respaldado por Qualcomm Incorporated.
- No se dispone de información sobre sesgos del modelo ni sobre el dataset de entrenamiento original de YOLO11l en esta ficha.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/YOLO11l-QC
- Repositorio Ultralytics YOLO11: https://github.com/ultralytics/ultralytics
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/YOLO11l-QC/blob/main/BENCHMARKS.md
- NOTICE (referenciado en la model card): https://huggingface.co/Xylolabs/YOLO11l-QC/blob/main/NOTICE
- Script de evaluación: https://huggingface.co/Xylolabs/YOLO11l-QC/blob/main/run_edge_vision_qc.py
