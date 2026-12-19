# yihong1120/Construction-Hazard-Detection

## Resumen

Construction-Hazard-Detection es un conjunto de modelos de detección de objetos basados en la familia YOLO (YOLO26 y los checkpoints heredados YOLO11) desarrollado por yihong1120 para la detección de riesgos laborales en entornos de construcción. El modelo resuelve el problema de identificar automáticamente situaciones peligrosas en obra, como trabajadores sin casco, sin mascarilla o sin chaleco reflectante, así como la proximidad a maquinaria o la presencia en zonas restringidas.

Se distribuye como pesos portables en PyTorch (.pt), ONNX (.onnx) y artefactos TensorRT con cuantización INT8 y FP16, evaluados sobre un conjunto de validación original de 6.664 imágenes y 61.458 instancias a imgsz=640. El repositorio ocupa 1,9 GB e incluye cinco variantes de escala (n, s, m, l, x) con parámetros que van desde 2,5 millones hasta 58,8 millones.

Es relevante ahora porque ofrece un pipeline de detección de seguridad industrial listo para desplegar, con métricas de precisión y eficiencia publicadas por variante y por precisión numérica, lo que permite elegir el compromiso entre exactitud y rendimiento en GPU de consumo o de datacenter.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (detección de objetos, single-stage); checkpoints heredados YOLO11 |
| Parametros totales | 2.508.090 (n) / 9.956.378 (s) / 21.789.850 (m) / 26.193.306 (l) / 58.833.978 (x) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP32, FP16, INT8 mixto (cabezal Detect en FP16), INT8 puro |
| Idiomas soportados | en (etiquetas y documentación en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt), ONNX (.onnx), TensorRT (.engine) |
| Tamano del repositorio | 1,9 GB |
| Resolucion de inferencia evaluada | imgsz=640 |
| Numero de clases | 11 |
| Libreria | ultralytics |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura YOLO26 de detección de objetos en una sola etapa, con cinco escalas de capacidad (n, s, m, l, x). Se ofrecen checkpoints heredados de YOLO11 para compatibilidad. El repositorio incluye pesos portables en PyTorch y ONNX, además de motores TensorRT con cuantización INT8 mixta (cabezal Detect en FP16) y INT8 pura.

El entrenamiento se realizó sobre un dataset personalizado de detección de riesgos en construcción, referenciado en Roboflow. Las métricas publicadas se calcularon sobre 6.664 imágenes de validación originales (61.458 instancias) a imgsz=640 y batch 16; un etiquetado duplicado en una anotación fuente fue eliminado automáticamente por Ultralytics durante la validación. El conjunto de calibración de TensorRT es una muestra de 512 imágenes equilibrada por clase extraída del mismo split de validación original, por lo que los resultados son de validación y no de un test independiente.

Las 11 clases detectadas son: Hardhat, Mask, NO-Hardhat, NO-Mask, NO-Safety Vest, Person, Safety Cone, Safety Vest, machinery, utility pole y vehicle.

## Capacidades

- Detección de objetos en imágenes con 11 clases específicas de seguridad en obra.
- Identificación de incumplimientos: trabajador sin casco (NO-Hardhat), sin mascarilla (NO-Mask) y sin chaleco reflectante (NO-Safety Vest).
- Detección de elementos de contexto: personas, conos de seguridad, maquinaria, postes de servicios y vehículos.
- Soporte de inferencia en PyTorch, ONNX Runtime y TensorRT.
- Cuantización a FP16 e INT8 para despliegue de alto rendimiento.
- Capacidad de flagging de riesgos por proximidad (trabajador cerca de maquinaria) y por zona restringida (trabajador dentro de un área marcada con conos), según los ejemplos de la model card.
- No es un modelo de lenguaje: no soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Monitorización de seguridad en obra en tiempo real: el modelo procesa flujos de cámara y detecta trabajadores sin casco, mascarilla o chaleco, generando alertas automáticas. La variante n o s en TensorRT INT8 mixto alcanza entre 7.303 y 4.706 img/s a batch 16, adecuada para múltiples cámaras.
- Auditoría de cumplimiento en imágenes históricas: análisis por lotes de fotografías de obra para identificar incumplimientos y generar informes de seguridad, usando la variante x en FP16 (0,6670 mAP50-95) cuando prima la exactitud.
- Control de acceso a zonas restringidas: detección de personas dentro de áreas delimitadas por conos de seguridad, mediante la clase Person y la clase Safety Cone para definir la zona.
- Prevención de colisiones con maquinaria: detección conjunta de Person y machinery para emitir avisos de proximidad en entornos con grúas, elevadores o vehículos.
- Despliegue en dispositivos edge: los pesos ONNX y la variante n (2,5 M de parámetros, 0,98 ms de latencia a batch 1 en INT8 puro) permiten ejecución en hardware limitado.
- Integración en pipelines de inspección automatizada: uso de los motores TensorRT en servidores con RTX 4090 para procesar vídeo de obra con baja latencia (1,02 ms a batch 1 en la variante n mixta).
- Análisis de vídeo archivado para investigación de incidentes: localización de momentos en los que un trabajador estuvo sin protección o cerca de maquinaria.

## Benchmarks y rendimiento

Resultados de validación sobre 6.664 imágenes originales (61.458 instancias), imgsz=640, batch 16. Métrica: box mAP50-95.

| Modelo | Parametros | FP32 | FP16 | INT8/FP16 mixto | INT8 puro |
|---|---:|---:|---:|---:|---:|
| YOLO26n | 2.508.090 | 0,4765 | 0,4764 | 0,4689 | 0,4368 |
| YOLO26s | 9.956.378 | 0,5996 | 0,5994 | 0,5956 | 0,5742 |
| YOLO26m | 21.789.850 | 0,5891 | 0,5889 | 0,5882 | 0,4979 |
| YOLO26l | 26.193.306 | 0,6482 | 0,6480 | 0,6361 | 0,6012 |
| YOLO26x | 58.833.978 | 0,6673 | 0,6670 | 0,6642 | 0,5560 |

Eficiencia de inferencia (microbenchmark de forward del modelo, batch 1 latencia en ms / batch 16 throughput en img/s):

| Modelo | FP32 | FP16 | INT8/FP16 mixto | INT8 puro |
|---|---:|---:|---:|---:|
| YOLO26n | 2,16 ms / 2.325 img/s | 2,36 ms / 3.623 img/s | 1,02 ms / 7.303 img/s | 0,98 ms / 7.402 img/s |
| YOLO26s | 2,28 ms / 964 img/s | 2,38 ms / 1.727 img/s | 1,32 ms / 4.706 img/s | 1,22 ms / 5.240 img/s |
| YOLO26m | 3,26 ms / 385 img/s | 2,56 ms / 739 img/s | 1,80 ms / 2.223 img/s | 1,68 ms / 2.620 img/s |
| YOLO26l | 4,32 ms / 312 img/s | 3,64 ms / 598 img/s | 2,52 ms / 1.753 img/s | 2,39 ms / 2.002 img/s |
| YOLO26x | 8,05 ms / 158 img/s | 4,86 ms / 315 img/s | 2,86 ms / 1.019 img/s | 2,54 ms / 1.189 img/s |

Notas: a batch 1, FP16 puede ser marginalmente más lento en los modelos pequeños porque los costes de lanzamiento y conversión de tipo superan la ganancia de los tensor cores; a batch 16, FP16 es consistentemente más rápido. Son tiempos de forward del modelo, no FPS de cámara: excluyen decodificación RTSP, adquisición de fotogramas, encolamiento, tracking, anotación, codificación y reproducción en navegador.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; por tamaño de parámetros, la variante n (2,5 M) cabe en menos de 1 GB en FP32 y las variantes x (58,8 M) requieren del orden de 0,25 GB en FP32 solo para pesos, más memoria de activaciones.
- GPU recomendadas: la model card documenta un entorno RTX 4090 para los motores TensorRT; no se especifican otras GPU.
- GPU de consumo: las variantes n y s son aptas para GPU de consumo; la variante x en FP32 a batch 1 tarda 8,05 ms, viable en GPU moderna de consumo.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime (.onnx), TensorRT (.engine).
- Latencia y throughput: ver tabla de eficiencia; la variante n en INT8 puro alcanza 0,98 ms a batch 1 y 7.402 img/s a batch 16; la variante x en FP16 alcanza 4,86 ms a batch 1 y 315 img/s a batch 16.
- Los motores TensorRT se generaron para el entorno RTX 4090 documentado; su portabilidad a otras GPU no está garantizada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la información disponible. La model card solo compara internamente las variantes YOLO26n, s, m, l y x entre sí y frente a los checkpoints heredados YOLO11, sin ofrecer cifras de estos últimos.

| Modelo | Parametros | Contexto | mAP50-95 (FP32) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| YOLO26n | 2.508.090 | no aplica | 0,4765 | AGPL-3.0 | Hugging Face |
| YOLO26s | 9.956.378 | no aplica | 0,5996 | AGPL-3.0 | Hugging Face |
| YOLO26m | 21.789.850 | no aplica | 0,5891 | AGPL-3.0 | Hugging Face |
| YOLO26l | 26.193.306 | no aplica | 0,6482 | AGPL-3.0 | Hugging Face |
| YOLO26x | 58.833.978 | no aplica | 0,6673 | AGPL-3.0 | Hugging Face |

## Limitaciones y advertencias

- Los resultados son de validación sobre el mismo split original, no de un test independiente; el conjunto de calibración de TensorRT procede del mismo split, lo que puede inflar ligeramente las métricas.
- La cuantización INT8 pura degrada notablemente la exactitud en las variantes m (0,4979 frente a 0,5891 en FP32) y x (0,5560 frente a 0,6673); la model card desaconseja INT8 puro para m y x en este conjunto de validación.
- La licencia AGPL-3.0 impone obligaciones de copyleft: el uso comercial en servicios en red puede requerir la liberación del código fuente; conviene revisar con asesoría legal antes de producción.
- El modelo está entrenado para un dominio específico (seguridad en construcción) y un conjunto de 11 clases; su rendimiento fuera de ese dominio no está garantizado.
- Riesgo de falsos positivos y negativos en condiciones de iluminación adversa, oclusión o ángulos no representados en el dataset; no se publican métricas de precisión y recall por clase en la información disponible.
- Los motores TensorRT están compilados para un entorno RTX 4090 concreto; su uso en otras GPU puede requerir recompilación.
- Las imágenes y etiquetas de validación usadas para las métricas no se redistribuyen en el repositorio del modelo.
- Los tiempos de inferencia son de forward del modelo y no representan FPS de extremo a extremo en un pipeline de cámara.

## Enlaces

- Hugging Face: https://huggingface.co/yihong1120/Construction-Hazard-Detection
- Archivos del modelo: https://huggingface.co/yihong1120/Construction-Hazard-Detection/tree/main/models
- DOI: https://doi.org/10.57967/hf/12438
- GitHub del proyecto completo: https://github.com/yihong1120/Construction-Hazard-Detection
- Dataset en Roboflow: https://universe.roboflow.com/object-detection-qn97p/construction-hazard-detection
- Aplicación Roboflow: https://app.roboflow.com/object-detection-qn97p/construction-hazard-detection
- Socio industrial CHANG-DAR: https://www.changdar.com.tw/
