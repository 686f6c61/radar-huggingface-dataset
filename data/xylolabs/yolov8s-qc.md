# Xylolabs/YOLOv8s-QC

## Resumen

YOLOv8s-QC es un paquete de binarios de contexto QNN cuantizados del modelo Ultralytics YOLOv8s, preparados por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo realiza deteccion de objetos sobre imagenes de entrada de 1x3x640x640 con 80 clases COCO, usando tres cabezas de deteccion crudas pre-DFL. El repositorio incluye dos builds de cuantizacion: W8A8 y W8A16.

La relevancia practica del paquete es que ofrece un formato listo para desplegar en hardware Qualcomm con el backend `onnxruntime-qnn`, evitando el trabajo de conversion y cuantizacion desde el modelo original. Segun los datos de la model card, en un QCS6490 DragonWing (Hexagon HTP v68) el build W8A8 alcanza 119,13 FPS con una latencia mediana de 8,394 ms, mientras que el build W8A16 alcanza 50,92 FPS con 19,637 ms.

El repositorio ocupa aproximadamente 0,2 GB y tiene 0 descargas y 0 likes en el momento de la consulta. La licencia es AGPL-3.0, heredada de Ultralytics YOLOv8s, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8s (detector de objetos de una etapa, tres cabezas de deteccion crudas pre-DFL) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | W8A8 y W8A16 (activaciones de 8 y 16 bits) |
| Idiomas soportados | no disponible (no aplica) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con binarios de contexto QNN para Hexagon HTP v68 |
| Tamano del repositorio | aproximadamente 0,2 GB |
| Tamano de binarios | 11,72 MB (W8A8) y 11,98 MB (W8A16) |
| Entrada | 1x3x640x640 |
| Salida | 80 clases COCO, 3 cabezas crudas pre-DFL |
| Runtime | onnxruntime, onnxruntime-qnn |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo base es Ultralytics YOLOv8s, un detector de objetos de una etapa con backbone y neck convolucionales y tres cabezas de deteccion a distintas escalas. Las salidas son cabezas crudas pre-DFL, es decir, distribuciones de cajas sin aplicar la capa de Distribution Focal Loss, lo que obliga al consumidor a aplicar el postprocesado correspondiente (DFL y NMS) para obtener detecciones finales.

El paquete no incluye informacion sobre el proceso de entrenamiento del modelo original (numero de tokens o imagenes, composicion del dataset, tecnicas de aumento de datos ni ajuste fino). Lo que si documenta es el proceso de cuantizacion: se generan dos variantes, W8A8 (pesos y activaciones en 8 bits) y W8A16 (pesos en 8 bits y activaciones en 16 bits), compiladas como binarios de contexto QNN para el Hexagon HTP v68. La cuantizacion W8A16 conserva mas fidelidad numerica (coseno de 0,999925 frente a FP32) a costa de aproximadamente la mitad de throughput (50,92 FPS frente a 119,13 FPS).

## Capacidades

- Deteccion de objetos en imagenes de 640x640 con 80 clases COCO.
- Inferencia acelerada en NPU Hexagon de Qualcomm mediante el backend `onnxruntime-qnn`.
- Dos perfiles de precision intercambiables (W8A8 para maximo rendimiento, W8A16 para mayor fidelidad numerica).
- Ejecucion en modo `burst` sobre HTP v68.
- Script de evaluacion incluido (`run_edge_vision_qc.py`) con soporte de archivo NPZ de evaluacion y numero configurable de iteraciones.
- No soporta generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Deteccion de objetos en tiempo real en dispositivos edge con NPU Qualcomm: el build W8A8 a 119,13 FPS permite procesar video a 30 FPS con margen amplio en un QCS6490, adecuado para camaras de vigilancia o robots moviles.
- Vision artificial industrial en linea de produccion: con 8,394 ms de latencia mediana se puede inspeccionar piezas en cinta transportadora sin cuello de botella en la etapa de inferencia.
- Sistemas de conteo y aforo en comercio minorista: el modelo detecta personas y objetos de las 80 clases COCO, y su bajo consumo de memoria (binario de 11,72 MB) permite convivir con otras tareas en el mismo SoC.
- Robotica movil y drones: la ejecucion en NPU libera CPU y GPU del SoC, y el tamano reducido del binario facilita el despliegue en dispositivos con almacenamiento limitado.
- Analitica de video en camaras IP con SoC Qualcomm: el paquete se integra via `onnxruntime-qnn` en pipelines existentes sin reentrenar ni reconvertir el modelo.
- Prototipado de aplicaciones de vision en placas DragonWing QCS6490: el script de evaluacion incluido permite medir throughput y latencia con el archivo NPZ de evaluacion antes de integrar el modelo en produccion.
- Aplicaciones de realidad aumentada o asistencia visual en dispositivos moviles con Hexagon: la variante W8A16 ofrece mayor fidelidad numerica (coseno 0,999925) cuando la precision de las cajas importa mas que el throughput.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x640x640):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---|---|---|---|
| QCS6490 DragonWing | W8A8 | 11,72 MB | 119,13 FPS | 8,394 ms | 0,999555 |
| QCS6490 DragonWing | W8A16 | 11,98 MB | 50,92 FPS | 19,637 ms | 0,999925 |

No se han publicado en la informacion disponible resultados de mAP ni de otros benchmarks de deteccion (COCO mAP, precision/recall) para estas variantes cuantizadas.

## Requisitos de hardware

- Hardware objetivo: NPU Qualcomm Hexagon HTP v68 (probado en QCS6490 DragonWing). No se documenta compatibilidad con otras versiones de HTP.
- VRAM: no disponible; el modelo se ejecuta en NPU, no en GPU.
- GPU recomendadas: no aplica; el paquete esta compilado para Hexagon y no se documenta ejecucion en GPU NVIDIA o AMD.
- Cabe en hardware consumer: no aplica en el sentido habitual; el objetivo son SoCs Qualcomm, no GPUs de consumo.
- Opciones de despliegue: `onnxruntime` con `onnxruntime-qnn` (backend QNN). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: 8,394 ms y 119,13 FPS en W8A8; 19,637 ms y 50,92 FPS en W8A16, medidos en QCS6490 DragonWing en modo `burst`.
- Dependencias de ejecucion: `onnxruntime`, `onnxruntime-qnn`, `numpy` y `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8s-QC (W8A8) | no disponible | no aplica | 119,13 FPS en QCS6490 (W8A8) | AGPL-3.0 | Hugging Face, 0 descargas |
| YOLOv8s-QC (W8A16) | no disponible | no aplica | 50,92 FPS en QCS6490 (W8A16) | AGPL-3.0 | Hugging Face, 0 descargas |
| Ultralytics YOLOv8s (FP32 original) | no disponible en la informacion | no aplica | no disponible en la informacion | AGPL-3.0 | GitHub Ultralytics |
| Otras variantes cuantizadas de YOLOv8s para QNN | no disponible | no aplica | no disponible | variable | no disponible en la informacion |

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a las dos variantes del propio paquete y al modelo original de Ultralytics.

## Limitaciones y advertencias

- Licencia AGPL-3.0 heredada de Ultralytics YOLOv8s: el uso en productos propietarios o servicios en red puede obligar a liberar el codigo fuente; revisar el archivo NOTICE y consultar con asesoria legal antes de uso comercial.
- El paquete esta compilado especificamente para Hexagon HTP v68; no se garantiza funcionamiento en otras versiones de HTP ni en otros SoCs Qualcomm.
- Las salidas son cabezas crudas pre-DFL: el consumidor debe implementar el postprocesado DFL y NMS; no se entregan detecciones finales listas para usar.
- Solo se documentan benchmarks en un unico dispositivo (QCS6490 DragonWing) en modo `burst`; el rendimiento en otros modos o dispositivos puede diferir.
- No se publican metricas de precision de deteccion (mAP) para las variantes cuantizadas; la unica medida de fidelidad es el coseno frente a FP32.
- El modelo base YOLOv8s tiene sesgos conocidos de los datasets de entrenamiento (COCO) en cuanto a clases, iluminacion, oclusiones y distribucion geografica de escenas.
- Riesgo de falsos positivos y falsos negativos inherente a la cuantizacion W8A8; la variante W8A16 reduce ese riesgo a costa de throughput.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- No se documenta el proceso de entrenamiento ni la composicion del dataset del modelo original en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/YOLOv8s-QC
- Repositorio Ultralytics YOLOv8s: https://github.com/ultralytics/ultralytics
- Archivo de benchmarks del paquete: BENCHMARKS.md (referenciado en la model card, sin URL absoluta en la informacion)
- Archivo NOTICE: NOTICE (referenciado en la model card, sin URL absoluta en la informacion)
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
