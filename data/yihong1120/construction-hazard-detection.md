# yihong1120/Construction-Hazard-Detection

## Resumen

Construction-Hazard-Detection es un conjunto de modelos de deteccion de objetos YOLO26 (y checkpoints heredados YOLO11) especializados en seguridad en obras de construccion, publicados por el usuario yihong1120 en Hugging Face con DOI propio (10.57967/hf/12438). El modelo resuelve la deteccion automatica de riesgos laborales en imagenes de obra: presencia o ausencia de casco, mascarilla y chaleco de seguridad, personas, conos, maquinaria, postes de servicios y vehiculos, con 11 clases definidas.

La relevancia actual radica en que ofrece artefactos listos para produccion en multiples formatos (PyTorch, ONNX y TensorRT en FP32, FP16, INT8 mixto y INT8 puro) con metricas de validacion publicadas sobre 6.664 imagenes originales y 61.458 instancias, ademas de microbenchmarks de latencia y throughput. El proyecto completo (servicios, entrenamiento y despliegue) vive en un repositorio GitHub separado, y el dataset de referencia esta en Roboflow.

No es un modelo de lenguaje ni multimodal generativo: es un detector de objetos de vision por computador con licencia AGPL-3.0, orientado a integracion en pipelines de videovigilancia industrial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (Ultralytics), con checkpoints heredados YOLO11; familia de detectores de una etapa |
| Parametros totales | 2.508.090 (n), 9.956.378 (s), 21.789.850 (m), 26.193.306 (l), 58.833.978 (x) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | FP32, FP16, TensorRT INT8/FP16 mixto (cabeza Detect en FP16), TensorRT INT8 puro |
| Idiomas soportados | en (etiquetas de clases en ingles) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt), ONNX (.onnx), TensorRT (.engine) |
| Tamano del repositorio | 1,9 GB |
| Pipeline | object-detection |
| Libreria | ultralytics |
| Clases | 11: Hardhat, Mask, NO-Hardhat, NO-Mask, NO-Safety Vest, Person, Safety Cone, Safety Vest, machinery, utility pole, vehicle |
| Resolucion de evaluacion | imgsz=640, batch size 16 |
| Conjunto de validacion | 6.664 imagenes originales, 61.458 instancias |

## Arquitectura y entrenamiento

Se trata de una familia de detectores de objetos YOLO26 de Ultralytics en cinco escalas (n, s, m, l, x), con arquitectura de deteccion en una etapa y pesos portables en PyTorch y ONNX, mas artefactos TensorRT compilados para el entorno documentado con RTX 4090. El repositorio incluye tambien checkpoints heredados YOLO11. No se detallan en la informacion disponible la composicion exacta del dataset de entrenamiento, el numero de tokens (no aplica) ni si se emplearon tecnicas de aumento o regularizacion especificas; el dataset es de tipo "custom" y su referencia publica esta en Roboflow.

La innovacion tecnica destacable es la evaluacion sistematica de precision frente a eficiencia en cuatro precisiones numericas: FP32, FP16, TensorRT INT8 mixto (con la cabeza Detect en FP16) y TensorRT INT8 puro. La calibracion INT8 se realizo con una muestra de 512 imagenes balanceada por clase extraida del mismo split de validacion original. El autor advierte que los resultados son de validacion, no de un test independiente retenido, y que los artefactos INT8 puros no se recomiendan para las variantes m y x por su perdida de precision.

## Capacidades

- Deteccion de objetos en imagenes de obra con 11 clases orientadas a seguridad laboral (EPI y riesgos).
- Identificacion de incumplimientos: persona sin casco (NO-Hardhat), sin mascarilla (NO-Mask) y sin chaleco (NO-Safety Vest).
- Deteccion de elementos de entorno: conos de seguridad, maquinaria, postes de servicios y vehiculos.
- Soporte de inferencia en PyTorch, ONNX Runtime y TensorRT, con precisiones FP32, FP16 e INT8.
- Integracion con el ecosistema Ultralytics (entrenamiento, validacion y exportacion).
- Capacidades de aplicacion de nivel superior segun los ejemplos de la model card: aviso por falta de chaleco, proximidad de trabajador a maquinaria y presencia en zona restringida delimitada por conos.
- No dispone de generacion de texto, razonamiento, codigo, tool calling, agentes ni capacidades multilingues; es exclusivamente un modelo de vision.

## Casos de uso

- Monitorizacion de EPI en obra: el modelo detecta en tiempo real si un trabajador lleva casco, mascarilla y chaleco, generando alertas cuando aparece una clase negativa (NO-Hardhat, NO-Mask, NO-Safety Vest). Es adecuado porque las clases estan disenadas explicitamente para esta tarea y las variantes n y s ofrecen latencias de 1-2 ms por imagen en TensorRT.
- Control de zonas restringidas: combinando la deteccion de Person con Safety Cone, el sistema puede marcar trabajadores que permanecen dentro de areas delimitadas por conos, tal como muestra el ejemplo de la model card.
- Prevencion de colisiones con maquinaria: la clase machinery permite calcular proximidad entre personas y equipos como plataformas elevadoras, emitiendo avisos de proximidad.
- Analisis de grabaciones historicas: el formato ONNX y la variante FP16 permiten procesar lotes de imagenes a throughput de hasta 3.623 img/s (YOLO26n) en GPU, util para auditorias de seguridad sobre archivos de video.
- Despliegue en borde con TensorRT INT8: en entornos con GPU limitada, las variantes n y s en INT8 mixto alcanzan 7.303 y 4.706 img/s respectivamente a batch 16, con perdida de precision moderada (0,4689 y 0,5956 de mAP50-95).
- Integracion en plataformas de gestion de obra: el repositorio GitHub asociado contiene servicios de produccion y configuracion de despliegue, por lo que el modelo puede conectarse a flujos de alerta y reporting existentes.
- Investigacion en deteccion de riesgos: el DOI y las metricas publicadas permiten citar y reproducir resultados sobre el split de validacion de 6.664 imagenes.

## Benchmarks y rendimiento

Resultados de validacion (box mAP50-95) sobre 6.664 imagenes originales, imgsz=640, batch 16:

| Modelo | Parametros | FP32 | FP16 | Mixto INT8/FP16 | INT8 puro |
|---|---:|---:|---:|---:|---:|
| YOLO26n | 2.508.090 | 0,4765 | 0,4764 | 0,4689 | 0,4368 |
| YOLO26s | 9.956.378 | 0,5996 | 0,5994 | 0,5956 | 0,5742 |
| YOLO26m | 21.789.850 | 0,5891 | 0,5889 | 0,5882 | 0,4979 |
| YOLO26l | 26.193.306 | 0,6482 | 0,6480 | 0,6361 | 0,6012 |
| YOLO26x | 58.833.978 | 0,6673 | 0,6670 | 0,6642 | 0,5560 |

Microbenchmark de eficiencia (latencia batch 1 en ms / throughput batch 16 en img/s, solo forward del modelo):

| Modelo | FP32 | FP16 | Mixto INT8/FP16 | INT8 puro |
|---|---:|---:|---:|---:|
| YOLO26n | 2,16 ms / 2.325 img/s | 2,36 ms / 3.623 img/s | 1,02 ms / 7.303 img/s | 0,98 ms / 7.402 img/s |
| YOLO26s | 2,28 ms / 964 img/s | 2,38 ms / 1.727 img/s | 1,32 ms / 4.706 img/s | 1,22 ms / 5.240 img/s |
| YOLO26m | 3,26 ms / 385 img/s | 2,56 ms / 739 img/s | 1,80 ms / 2.223 img/s | 1,68 ms / 2.620 img/s |
| YOLO26l | 4,32 ms / 312 img/s | 3,64 ms / 598 img/s | 2,52 ms / 1.753 img/s | 2,39 ms / 2.002 img/s |
| YOLO26x | 8,05 ms / 158 img/s | 4,86 ms / 315 img/s | 2,86 ms / 1.019 img/s | 2,54 ms / 1.189 img/s |

Notas del autor: a batch 1, FP16 puede ser ligeramente mas lento en los modelos pequenos por costes de lanzamiento y conversion de tipos; a batch 16, FP16 es consistentemente mas rapido. Las cifras son de forward del modelo, no FPS de camara en streaming (excluyen decodificacion RTSP, captura, colas, tracking, anotacion y reproduccion). No se publican comparativas con otros detectores en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita en la informacion proporcionada; por tamano de parametros, las variantes n y s caben holgadamente en GPUs consumer de 4-8 GB, mientras que l y x requieren GPUs de mayor memoria (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el autor documenta un entorno de referencia con RTX 4090 para los artefactos TensorRT; no se especifican otras GPU recomendadas.
- Cabe en consumer GPU: si, al menos las variantes n, s y m; las variantes l y x son mas exigentes y no hay datos confirmados de memoria.
- Opciones de despliegue: PyTorch con Ultralytics, ONNX Runtime, TensorRT (.engine). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un detector de objetos.
- Latencia y throughput: ver tabla de microbenchmarks; por ejemplo, YOLO26n en INT8 mixto alcanza 1,02 ms por imagen a batch 1 y 7.303 img/s a batch 16; YOLO26x en INT8 mixto alcanza 2,86 ms y 1.019 img/s.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Construction-Hazard-Detection YOLO26n | 2,5 M | no aplica | 0,4765 mAP50-95 (FP32) | AGPL-3.0 | Hugging Face, GitHub, Roboflow |
| Construction-Hazard-Detection YOLO26x | 58,8 M | no aplica | 0,6673 mAP50-95 (FP32) | AGPL-3.0 | Hugging Face, GitHub, Roboflow |
| Checkpoints YOLO11 heredados | no disponible | no aplica | no disponible | AGPL-3.0 (segun repositorio) | Incluidos en el mismo repo |
| Otros detectores YOLO genericos | no disponible | no aplica | no disponible | variable | no disponible |

No se han publicado en la informacion disponible comparativas con detectores alternativos (por ejemplo, YOLOv8 o YOLO11 de Ultralytics sin especializar) ni metricas de los checkpoints heredados YOLO11.

## Limitaciones y advertencias

- Los resultados son de validacion sobre el mismo split usado para calibrar INT8, no de un test independiente retenido; el rendimiento real en produccion puede diferir.
- Los artefactos INT8 puros degradan notablemente la precision en las variantes m (0,4979 frente a 0,5891 en FP32) y x (0,5560 frente a 0,6673); el autor no los recomienda para esos tamanos.
- Las imagenes y etiquetas de validacion no se redistribuyen en el repositorio, lo que limita la reproduccion exacta de las metricas.
- El modelo solo detecta las 11 clases definidas; no cubre otros riesgos de obra ni objetos fuera de esa taxonomia.
- Las etiquetas estan en ingles y el modelo no tiene capacidades linguisticas; cualquier interfaz multilingue debe construirse por encima.
- La licencia AGPL-3.0 impone obligaciones de copyleft en servicios en red; para uso comercial propietario puede requerir evaluacion legal o licencia alternativa.
- Los microbenchmarks excluyen el coste de decodificacion de video, tracking y anotacion, por lo que el FPS real de un pipeline de camaras sera inferior.
- No hay informacion sobre sesgos del dataset, composicion demografica de las imagenes ni riesgos de falsos positivos/negativos en condiciones de iluminacion adversas.
- El modelo no es generativo: no debe evaluarse como LLM ni usarse para tareas de texto.

## Enlaces

- Hugging Face: https://huggingface.co/yihong1120/Construction-Hazard-Detection
- Archivos del modelo: https://huggingface.co/yihong1120/Construction-Hazard-Detection/tree/main/models
- DOI: https://doi.org/10.57967/hf/12438
- GitHub del proyecto: https://github.com/yihong1120/Construction-Hazard-Detection
- Dataset en Roboflow: https://universe.roboflow.com/object-detection-qn97p/construction-hazard-detection
- Aplicacion Roboflow: https://app.roboflow.com/object-detection-qn97p/construction-hazard-detection
- Socio industrial: https://www.changdar.com.tw/
