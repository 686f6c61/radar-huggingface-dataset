# Xylolabs/YOLO11s-QC

## Resumen

YOLO11s-QC es un paquete de binarios de contexto QNN cuantizados del modelo Ultralytics YOLO11s, preparados para ejecutarse en la NPU Hexagon de Qualcomm mediante ONNX Runtime con el proveedor de ejecución QNN. El modelo realiza detección de objetos sobre las 80 clases de COCO con una entrada fija de 1x3x640x640 y tres cabezas de detección sin procesar (pre-DFL). Lo publica Xylolabs como proyecto comunitario independiente, sin afiliación con Qualcomm.

Su relevancia radica en que ofrece un despliegue listo para hardware de borde con acelerador Hexagon (por ejemplo, QCS6490 DragonWing con HTP v68), algo poco habitual en el ecosistema de YOLO11, donde lo común son exportaciones a ONNX genérico, TensorRT o TFLite. Incluye dos variantes de cuantización, W8A8 y W8A16, con binarios de 10,66 MB y 10,98 MB respectivamente, y un script de evaluación incluido en el repositorio. El repositorio ocupa 0,2 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO11s (detector de una etapa, familia Ultralytics YOLO11), exportado a QNN context binary para Hexagon NPU |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; entrada fija 1x3x640x640) |
| Tipos de cuantizacion | W8A8 y W8A16 (enteros de 8 bits en pesos; activaciones de 8 o 16 bits) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 (heredada de Ultralytics YOLO11s) |
| Formato de pesos | QNN context binary (`.onnx` de contexto QNN, ejecutable con onnxruntime-qnn) |

## Arquitectura y entrenamiento

YOLO11s es un detector de objetos de una etapa de la familia YOLO11 de Ultralytics, con backbone y cuello convolucionales y tres cabezas de detección a distintas escalas. En esta publicación las cabezas se exportan sin la capa DFL (Distribution Focal Loss), de modo que la salida son predicciones crudas que el consumidor debe decodificar. La entrada está fijada a 1x3x640x640 píxeles y el conjunto de clases es el estándar de COCO (80 clases).

No se dispone de información sobre el procedimiento de entrenamiento (número de tokens o imágenes, composición del dataset, técnicas de aumento de datos o ajuste fino) más allá de que el modelo base es el YOLO11s oficial de Ultralytics entrenado sobre COCO. La innovación técnica de esta publicación no está en el entrenamiento, sino en la conversión a binarios de contexto QNN para la NPU Hexagon con dos esquemas de cuantización (W8A8 y W8A16), lo que permite ejecutar inferencia acelerada en hardware Qualcomm sin recompilar el grafo en cada arranque.

## Capacidades

- Detección de objetos en imágenes con entrada fija de 1x3x640x640 y 80 clases COCO.
- Salidas crudas de tres cabezas de detección pre-DFL, pensadas para decodificación posterior en el cliente.
- Ejecución acelerada en NPU Hexagon mediante ONNX Runtime con el proveedor QNN (`onnxruntime-qnn`).
- Dos modos de precisión intercambiables: W8A8 (mayor rendimiento) y W8A16 (mayor fidelidad numérica).
- Incluye un script de ejecución y evaluación (`run_edge_vision_qc.py`) con datos de evaluación en `.npz`.
- No incluye capacidades de lenguaje, visión-lenguaje, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Videovigilancia en dispositivos de borde: el modelo procesa fotogramas de 640x640 a 77,92 FPS en W8A8 sobre QCS6490, suficiente para análisis en tiempo real de varias cámaras en un único SoC con NPU Hexagon.
- Detección en robótica móvil y drones: la latencia mediana de 12,834 ms en W8A8 permite cerrar bucles de control de percepción a más de 50 Hz sin depender de la CPU.
- Automoción y sistemas embebidos con SoC Qualcomm: los binarios de contexto QNN se integran en pipelines de ONNX Runtime QNN sin necesidad de conversión en el dispositivo, reduciendo el tiempo de arranque.
- Control de calidad industrial en línea de producción: detección de piezas o defectos sobre imágenes fijas de 640x640 con un modelo de 10,66 MB que cabe en memoria de un SoC de bajo consumo.
- Aplicaciones de comercio minorista y análisis de aforo: conteo y localización de personas u objetos en cámaras fijas, aprovechando la cuantización W8A16 cuando se requiere mayor fidelidad numérica (coseno 0,999850 frente a FP32).
- Evaluación comparativa de cuantizaciones: el paquete incluye datos de evaluación y script para medir el impacto de W8A8 frente a W8A16 en precisión y rendimiento antes de desplegar en producción.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x640x640):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 10,66 MB | 77,92 FPS | 12,834 ms | 0,999357 |
| QCS6490 DragonWing | W8A16 | 10,98 MB | 46,51 FPS | 21,499 ms | 0,999850 |

No se han publicado resultados de benchmarks de precisión (mAP) en la información disponible; solo se reporta la similitud coseno frente a FP32.

## Requisitos de hardware

- Hardware objetivo: NPU Hexagon de Qualcomm, con binarios compilados para HTP v68 (probado en QCS6490 DragonWing). No se indica compatibilidad con otras versiones de HTP.
- VRAM/memoria: los binarios ocupan 10,66 MB (W8A8) y 10,98 MB (W8A16); el consumo total de memoria depende del runtime QNN y del búfer de entrada 1x3x640x640.
- GPU: no aplica; el modelo está orientado a NPU Hexagon, no a GPU NVIDIA o AMD.
- Cabe en hardware de borde de bajo consumo (SoC Qualcomm), no requiere GPU de escritorio.
- Despliegue: ONNX Runtime con `onnxruntime-qnn` (paquetes `onnxruntime`, `onnxruntime-qnn`, `numpy`, `huggingface-hub`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no son aplicables a este tipo de modelo.
- Latencia y throughput: 12,834 ms / 77,92 FPS en W8A8 y 21,499 ms / 46,51 FPS en W8A16 sobre QCS6490 en modo `burst`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLO11s-QC (este) | no disponible | 1x3x640x640 | 77,92 FPS W8A8 / 46,51 FPS W8A16 en QCS6490 | AGPL-3.0 | Hugging Face, binarios QNN |
| Ultralytics YOLO11s (FP32 original) | no disponible | 640x640 | no disponible en esta ficha | AGPL-3.0 | GitHub Ultralytics |
| Otras exportaciones YOLO11s (ONNX genérico, TensorRT, TFLite) | no disponible | 640x640 | no disponible | AGPL-3.0 | Repositorios comunitarios |

No se dispone de datos de benchmarks de los modelos comparables en la información proporcionada, por lo que la comparación cuantitativa de rendimiento no está disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0 heredada de Ultralytics YOLO11s: impone obligaciones de copyleft que pueden afectar al uso comercial y a la distribución de productos derivados; revisar el archivo NOTICE incluido.
- Los binarios están compilados para HTP v68 (QCS6490); no se garantiza su funcionamiento en otras versiones de Hexagon sin recompilación.
- Entrada fija de 1x3x640x640: no admite resoluciones dinámicas sin reexportar el modelo.
- Salidas crudas pre-DFL: requieren decodificación en el cliente; un uso incorrecto de las salidas produce detecciones erróneas.
- No se reportan métricas de precisión (mAP) en la información disponible, solo similitud coseno frente a FP32; el impacto real en precisión de detección debe validarse con el conjunto de evaluación incluido.
- Riesgo de sesgos y alucinaciones propio de un detector COCO: limitado a las 80 clases entrenadas y sensible a condiciones de imagen fuera de distribución.
- Proyecto comunitario independiente, sin afiliación ni soporte de Qualcomm; las marcas Qualcomm, Dragonwing y Hexagon pertenecen a Qualcomm Incorporated.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte de la comunidad no verificables.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/YOLO11s-QC
- Repositorio Ultralytics YOLO11s: https://github.com/ultralytics/ultralytics
- BENCHMARKS.md (referenciado en la model card): https://huggingface.co/Xylolabs/YOLO11s-QC/blob/main/BENCHMARKS.md
- NOTICE (referenciado en la model card): https://huggingface.co/Xylolabs/YOLO11s-QC/blob/main/NOTICE
- Script de ejecución (referenciado en la model card): https://huggingface.co/Xylolabs/YOLO11s-QC/blob/main/run_edge_vision_qc.py
