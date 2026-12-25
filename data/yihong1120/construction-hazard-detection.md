# yihong1120/Construction-Hazard-Detection

## Resumen

Construction Hazard Detection es un conjunto de modelos de deteccion de objetos orientado a seguridad en obras de construccion, publicado por el usuario yihong1120 bajo la libreria Ultralytics. Se distribuye en variantes YOLO26 y YOLO11 con pesos en PyTorch, ONNX y TensorRT, y reconoce 31 clases repartidas entre personas, equipos de proteccion personal (casco, chaleco, mascarilla y sus variantes negativas), maquinaria de obra, camiones, otros vehiculos e infraestructura como postes de servicios.

El problema que resuelve es la monitorizacion automatizada del cumplimiento de normas de seguridad y la identificacion de maquinaria y vehiculos en imagenes de obra, lo que permite construir alertas sobre personas sin casco, sin chaleco o sin mascarilla, y contabilizar maquinaria pesada. El repositorio ocupa 5,4 GB y agrupa 50 configuraciones evaluadas sobre el conjunto CHD Detect, con variantes cuantizadas en INT8 (PTQ y QAT), FP16 y FP32.

La relevancia actual radica en que ofrece un pipeline ya validado y desplegable en produccion con TensorRT u ONNX Runtime, con un DOI de modelo asignado y un espacio de demostracion publico, algo poco habitual en modelos de deteccion especializados en dominios industriales concretos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detectores de objetos de la familia YOLO (variantes YOLO26 y YOLO11 de Ultralytics, en escalas n, s, m, l, x) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de lenguaje); resolucion de entrada evaluada desde 96 hasta 960 pixeles segun la model card |
| Tipos de cuantizacion | FP32, FP16, INT8 PTQ, INT8 QAT y PTQ parcial |
| Idiomas soportados | en (ingles, etiquetas de clase) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt), ONNX y TensorRT |

## Arquitectura y entrenamiento

El modelo utiliza una arquitectura de deteccion de objetos de una sola etapa de la familia YOLO, implementada con la libreria Ultralytics. Se ofrecen variantes YOLO26 y YOLO11 en distintos tamanos (por ejemplo YOLO26n y YOLO26x), con pesos exportables a PyTorch, ONNX y TensorRT. La salida son cajas delimitadoras con clases y confianza, usando NMS con IoU 0,70 y umbral de confianza 0,50 en los ejemplos de referencia.

El entrenamiento se realizo sobre un conjunto de datos propio (custom) denominado CHD Detect, disponible en GitHub. La validacion se efectuo sobre 3.865 imagenes con 34.786 cajas repartidas en 31 clases. Se evaluaron 50 configuraciones, cada una con un entrenamiento independiente, contemplando distintas resoluciones de entrada, epocas base (por ejemplo 200 epocas base y 9 epocas de QAT en YOLO26n a 640) y precisiones de ejecucion. La model card advierte que la particion de validacion tambien se uso para seleccionar checkpoints y que no existe un split de test independiente. La evaluacion FP32 se realizo con ONNX Runtime CUDA con TF32 desactivado, y el resto de columnas con TensorRT; tanto el runtime como la precision pueden afectar a las puntuaciones.

## Capacidades

- Deteccion de objetos en imagenes de construccion con 31 clases: persona, casco, sin casco, chaleco, sin chaleco, mascarilla, sin mascarilla, cono de seguridad, ocho tipos de maquinaria, siete tipos de camion, seis tipos de vehiculo adicional y postes de servicios.
- Deteccion directa de clases negativas (`no_helmet`, `no_safety_vest`, `no_mask`), lo que permite identificar incumplimientos sin inferirlos por ausencia de deteccion.
- Deteccion de personas parcialmente visibles y transeuntes.
- Soporte de multiples formatos de despliegue y precisiones: PyTorch, ONNX, TensorRT, FP32, FP16, INT8 PTQ y INT8 QAT.
- Inferencia a multiples resoluciones de entrada, incluida alta resolucion (960 x 960) para escenas con objetos pequenos.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso ni capacidades de audio. No se documentan capacidades de segmentacion ni de estimacion de pose.

## Casos de uso

- Monitorizacion de cumplimiento de EPI en obra: el modelo detecta directamente `helmet`, `no_helmet`, `safety_vest`, `no_safety_vest`, `mask` y `no_mask` sobre imagenes de camaras de vigilancia, lo que permite emitir alertas cuando aparece una persona sin proteccion sin necesidad de inferir la ausencia a partir de la falta de deteccion.
- Control de acceso y presencia: la clase `person` cubre personas parcialmente visibles y transeuntes, util para contar trabajadores en zonas restringidas o detectar intrusiones en areas peligrosas.
- Inventario y trazabilidad de maquinaria pesada: las clases `excavator`, `bulldozer`, `loader`, `road_roller`, `asphalt_paver`, `crane`, `forklift`, `aerial_work_platform` y `piling_rig` permiten automatizar el registro de equipos presentes en cada frente de obra.
- Gestion de flota y logistica de obra: las clases de camiones (`dump_truck`, `concrete_mixer_truck`, `concrete_pump_truck`, `flatbed_truck`, `box_truck`, `semi_trailer`, `fire_truck`) y vehiculos auxiliares permiten contabilizar entradas y salidas de vehiculos y detectar presencia de camiones de bomberos como senal de emergencia.
- Analisis retrospectivo de imagenes historicas: al exportarse a ONNX y TensorRT con precision FP16 o INT8, puede procesar lotes de imagenes archivadas para auditar condiciones de seguridad por fecha y zona.
- Despliegue en dispositivos de borde: las variantes ligeras (YOLO26n, YOLO11n) en ONNX o TensorRT INT8 permiten ejecutar deteccion en equipos con GPU modesta o hardware embebido dentro de una caseta de obra, sin enviar video a la nube.
- Integracion en sistemas de gestion de seguridad: la salida de cajas y clases puede alimentar paneles de indicadores (porcentaje de cumplimiento de casco y chaleco por turno) mediante la API de Ultralytics o mediante pipelines que consuman las salidas ONNX/TensorRT.

## Benchmarks y rendimiento

Resultados de mAP50-95 (%) sobre las 3.865 imagenes de validacion de CHD Detect (34.786 cajas, 31 clases):

| Modelo | Entrada | Epocas base | Epocas QAT | FP32 | FP16 | INT8 PTQ | INT8 QAT | PTQ parcial |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| YOLO26n | 640 | 200 | 9 | 46,95 | 46,95 | 46,37 | 45,84 | 46,44 |

La model card indica que se evaluaron 50 configuraciones, pero en la informacion disponible solo aparece la fila correspondiente a YOLO26n a 640 en la tabla de resultados; el resto de filas no estan disponibles. No se han publicado resultados de benchmarks en la informacion disponible para comparativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Depende del tamano de la variante (n, s, m, l, x) y de la resolucion de entrada; a modo de referencia del propio proyecto, se ejecutan planes TensorRT en FP16 e INT8, lo que reduce el consumo frente a FP32.
- GPU recomendadas: no se especifican en la model card. El despliegue de referencia usa TensorRT (GPU NVIDIA) y ONNX Runtime CUDA; la evaluacion FP32 se hizo con ONNX Runtime CUDA con TF32 desactivado.
- Encaje en GPU de consumo: no confirmado en la informacion disponible. Las variantes ligeras (YOLO26n, YOLO11n) en FP16 o INT8 son las candidatas razonables para GPU de consumo, pero el dato no aparece publicado.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput estimados: no disponible. La model card menciona "selected downloads and timings" en el capitulo de descargas, pero las cifras no aparecen en la informacion proporcionada. Se indica que el modelo usa NMS con IoU 0,70 y umbral de confianza 0,50 en los ejemplos.

## Comparativa con modelos similares

| Modelo | Parametros | Clases / dominio | Contexto / resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Construction Hazard Detection (YOLO26 / YOLO11) | no disponible | 31 clases de seguridad en obra | hasta 960 x 960 en los ejemplos | AGPL-3.0 | Hugging Face, ONNX, TensorRT, PyTorch |
| YOLO26 / YOLO11 base (Ultralytics) | no disponible en la informacion proporcionada | 80 clases COCO generales | no disponible | AGPL-3.0 (Ultralytics) | Paquetes Ultralytics |
| Otros modelos de deteccion de EPI en obra | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion defendible con los datos proporcionados es frente a los modelos base de Ultralytics, dado que este modelo reutiliza la arquitectura YOLO26/YOLO11 y la licencia AGPL-3.0 del proyecto Ultralytics. No hay datos de rendimiento de esas alternativas en la informacion disponible para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- La particion de validacion se uso tambien para seleccionar checkpoints y no existe un split de test independiente, por lo que las metricas publicadas pueden estar optimistas respecto al rendimiento real en datos nuevos.
- Las puntuaciones dependen del runtime y de la precision: FP32 se evaluo con ONNX Runtime CUDA (TF32 desactivado) y el resto con TensorRT, por lo que las comparaciones entre columnas no aislan solo el efecto de la cuantizacion.
- La model card advierte de que un trabajador y su equipo pueden tener cajas solapadas, y que la ausencia de una deteccion `helmet` no permite por si sola concluir que el trabajador no lleva casco; hay que usar la clase `no_helmet` para esa conclusion.
- Se documenta un falso positivo concreto: en el umbral 0,25 en la demo, el modelo marca un bulldozer con 32% de confianza en una escena cuyas etiquetas de referencia solo incluyen excavadora y camion de volteo.
- Riesgo de alucinacion: como sistema de deteccion puede producir cajas espurias o clasificaciones erroneas, especialmente en clases visualmente proximas (tipos de camion, maquinaria) y a baja confianza; se recomienda fijar un umbral conservador (0,50 o superior) en produccion.
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada, pero al entrenarse sobre un dataset propio (CHD Detect) su generalizacion a otras regiones, condiciones de iluminacion, angulos de camara o tipos de obra no esta garantizada.
- Idioma: las etiquetas de clase estan en ingles y el modelo solo procesa imagenes; no admite entrada de texto ni instrucciones.
- Licencia AGPL-3.0: es una licencia copyleft fuerte; el uso comercial en servicios en red puede obligar a liberar el codigo de la aplicacion que integra el modelo, salvo que se disponga de una licencia comercial alternativa de Ultralytics.
- El repositorio ocupa 5,4 GB, lo que puede suponer un coste de almacenamiento y descarga relevante si solo se necesita una variante concreta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yihong1120/Construction-Hazard-Detection
- DOI del modelo: https://doi.org/10.57967/hf/12438
- Espacio de demostracion (YOLO26x): https://huggingface.co/spaces/yihong1120/construction-hazard-demo
- Codigo fuente en GitHub: https://github.com/yihong1120/Construction-Hazard-Detection
- Dataset CHD Detect en GitHub: https://github.com/yihong1120/CHD-Detect-Dataset
- Ejemplos anotados del dataset: https://github.com/yihong1120/CHD-Detect-Dataset#annotated-examples
- Particion de validacion YOLO26: https://github.com/yihong1120/CHD-Detect-Dataset#yolo26-validation
- Lista de clases: https://huggingface.co/yihong1120/Construction-Hazard-Detection/blob/main/models/yolo26_detect_31cls/classes.txt
- Fichero data.yaml: https://huggingface.co/yihong1120/Construction-Hazard-Detection/blob/main/models/yolo26_detect_31cls/data.yaml
- Socio industrial mencionado: https://www.changdar.com.tw/
