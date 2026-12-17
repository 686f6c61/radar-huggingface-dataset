# Xylolabs/YOLOv8l-QC

## Resumen

YOLOv8l-QC es un paquete de binarios de contexto QNN cuantizados del modelo Ultralytics YOLOv8l, preparado por Xylolabs para ejecutarse sobre la NPU Hexagon de Qualcomm. El modelo realiza deteccion de objetos sobre imagenes de entrada de 1x3x640x640 con las 80 clases de COCO, manteniendo las tres cabezas de deteccion crudas pre-DFL del YOLOv8l original. Se distribuye en dos variantes cuantizadas, W8A8 y W8A16, empaquetadas como ficheros ONNX de contexto compatibles con el proveedor de ejecucion onnxruntime-qnn.

La relevancia de esta ficha radica en que no es un modelo de lenguaje ni un modelo fundacional, sino un artefacto de despliegue orientado a inferencia en el borde (edge vision) sobre hardware Qualcomm. El repositorio ocupa aproximadamente 0,2 GB e incluye el script de ejecucion y evaluacion `run_edge_vision_qc.py`, junto con un fichero `yolov8l_eval.npz` para comprobacion numerica.

No se dispone de informacion sobre el numero de parametros del modelo original, el dataset de entrenamiento ni la composicion del proceso de cuantizacion mas alla de lo indicado en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv8l (detector de objetos de una etapa, tres cabezas crudas pre-DFL) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | W8A8 y W8A16 (binarios QNN) |
| Idiomas soportados | no disponible (modelo de vision, sin componente linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX de contexto QNN (`.onnx`) para onnxruntime-qnn |
| Entrada | 1x3x640x640 |
| Salida | 80 clases COCO, tres cabezas de deteccion crudas pre-DFL |
| Tamano del repo | 0,2 GB |
| Libreria | onnxruntime |

## Arquitectura y entrenamiento

El artefacto deriva de Ultralytics YOLOv8l, un detector de objetos de una etapa basado en una red troncal y un cuello de agregacion de caracteristicas que produce tres cabezas de deteccion a distintas escalas. En esta version las cabezas se mantienen en su forma cruda pre-DFL (Distribution Focal Loss), de modo que la decodificacion de cajas y clases debe realizarse en el postprocesado del usuario.

El proceso de entrenamiento del YOLOv8l original no se detalla en la informacion disponible. Lo que si se documenta es el flujo de cuantizacion: se generan binarios de contexto QNN para la NPU Hexagon, en dos precisiones (W8A8, pesos y activaciones a 8 bits; W8A16, pesos a 8 bits y activaciones a 16 bits), dirigidos al objetivo HTP v68. No se indica el metodo concreto de calibracion ni el conjunto de datos empleado para cuantizar.

## Capacidades

- Deteccion de objetos en imagenes de 640x640 con las 80 clases de COCO.
- Inferencia acelerada en la NPU Hexagon de Qualcomm mediante el proveedor onnxruntime-qnn.
- Dos modos de precision seleccionables (W8A8 y W8A16) con distinto compromiso entre velocidad y fidelidad numerica.
- Ejecucion en el borde (edge) sobre hardware Qualcomm, sin dependencia de GPU de escritorio.
- Evaluacion reproducible mediante el script `run_edge_vision_qc.py` y el fichero `yolov8l_eval.npz`.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, capacidades de agente ni soporte multilingue.

## Casos de uso

- Deteccion de objetos en tiempo real en dispositivos IoT con SoC Qualcomm: el binario W8A8 alcanza 31,84 FPS en QCS6490, lo que permite procesar flujo de video a mas de 30 imagenes por segundo en el propio dispositivo sin enviar frames a la nube.
- Vigilancia y analitica de video en camaras inteligentes: al ejecutarse sobre la NPU Hexagon, libera la CPU y reduce el consumo energetico frente a inferencia en CPU, adecuado para camaras con restricciones termicas.
- Robotica movil y drones: la deteccion de 80 clases COCO a 640x640 con latencia mediana de 31,4 ms (W8A8) permite bucles de percepcion a frecuencia de video en plataformas embebidas.
- Control de calidad industrial en linea de produccion: el modelo puede inspeccionar piezas en cinta transportadora detectando presencia, posicion y clase de objetos, con la variante W8A16 si se prioriza fidelidad numerica (coseno 0,999939 frente a FP32).
- Sistemas de conteo y aforo: deteccion de personas y vehiculos en escenas urbanas o interiores sobre hardware de bajo consumo, integrable en paneles de control de trafico.
- Prototipado de vision en el borde para investigacion: el repositorio incluye script de evaluacion y fichero NPZ de referencia, lo que facilita validar la precision de la cuantizacion antes de desplegar en produccion.
- Automatizacion de inventario en retail: deteccion de productos en estanterias mediante camaras conectadas a SoC Qualcomm, con procesamiento local que evita transmitir imagenes fuera del establecimiento.

## Benchmarks y rendimiento

Medidos en QCS6490 DragonWing (Hexagon HTP v68, modo `burst`, entrada 1x3x640x640):

| Hardware | Precision | Binario | Throughput | Latencia mediana | Coseno vs FP32 |
|---|---|---:|---:|---:|---:|
| QCS6490 DragonWing | W8A8 | 44,78 MB | 31,84 FPS | 31,410 ms | 0,999619 |
| QCS6490 DragonWing | W8A16 | 46,34 MB | 13,58 FPS | 73,639 ms | 0,999939 |

No se han publicado resultados de benchmarks de precision (mAP) sobre COCO en la informacion disponible. La model card remite a `BENCHMARKS.md` para el desglose completo.

## Requisitos de hardware

- NPU Qualcomm Hexagon con HTP v68 (el benchmark se realizo en QCS6490 DragonWing). No se documenta compatibilidad con otras generaciones de Hexagon.
- VRAM: no aplica; el modelo se ejecuta sobre la NPU del SoC, no sobre GPU dedicada.
- No cabe en GPU consumer en el sentido habitual: esta empaquetado como binario de contexto QNN, no como pesos genericos para CUDA.
- Tamano en disco: 44,78 MB (W8A8) y 46,34 MB (W8A16).
- Despliegue: onnxruntime con el proveedor onnxruntime-qnn; el script de ejecucion incluido usa `--ctx-onnx` y `--eval-npz`.
- Latencia y throughput medidos: 31,410 ms / 31,84 FPS (W8A8) y 73,639 ms / 13,58 FPS (W8A16) en QCS6490.
- Dependencias declaradas: `onnxruntime`, `onnxruntime-qnn`, `numpy`, `huggingface-hub`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| YOLOv8l-QC (W8A8) | no disponible | no aplica | 31,84 FPS en QCS6490, coseno 0,999619 | AGPL-3.0 | Hugging Face, ONNX QNN |
| YOLOv8l-QC (W8A16) | no disponible | no aplica | 13,58 FPS en QCS6490, coseno 0,999939 | AGPL-3.0 | Hugging Face, ONNX QNN |
| Ultralytics YOLOv8l (original) | no disponible en la informacion | no aplica | no disponible | AGPL-3.0 | GitHub Ultralytics |
| Otros detectores COCO en el borde | no disponible | no aplica | no disponible | variable | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparativa se limita a las dos variantes del propio artefacto y al modelo original de Ultralytics.

## Limitaciones y advertencias

- Licencia AGPL-3.0 heredada de Ultralytics YOLOv8l: el uso comercial en productos distribuidos o en servicios en red puede obligar a liberar el codigo fuente; revisar `NOTICE` antes de integrar.
- El modelo esta restringido a la NPU Hexagon HTP v68; no es portable a GPU CUDA ni a CPU generica sin reconversion.
- Las cabezas de salida son crudas pre-DFL: el usuario debe implementar la decodificacion de cajas y la aplicacion de NMS en el postprocesado.
- No se publican metricas de precision (mAP) del modelo cuantizado, solo similitud coseno frente a FP32; el impacto real en deteccion no esta cuantificado en la informacion disponible.
- La cuantizacion W8A8 reduce la latencia a menos de la mitad frente a W8A16 (31,4 ms frente a 73,6 ms) a costa de una fidelidad numerica ligeramente inferior (coseno 0,999619 frente a 0,999939); la eleccion debe validarse en el caso de uso concreto.
- Proyecto comunitario independiente: no esta afiliado, respaldado ni patrocinado por Qualcomm Incorporated; Qualcomm, Dragonwing y Hexagon son marcas registradas de Qualcomm.
- No se documentan sesgos del detector ni el conjunto de calibracion empleado en la cuantizacion.
- El repositorio no registra descargas ni likes en el momento de la consulta, por lo que no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/YOLOv8l-QC
- Ultralytics YOLOv8l (repositorio original): https://github.com/ultralytics/ultralytics
- BENCHMARKS.md (referenciado en la model card, dentro del repositorio)
- NOTICE (referenciado en la model card, dentro del repositorio)
- Script de ejecucion: `yolov8l-qc/run_edge_vision_qc.py` (incluido en el repositorio)
