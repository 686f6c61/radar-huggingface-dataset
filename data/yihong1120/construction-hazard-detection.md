# yihong1120/Construction-Hazard-Detection

## Resumen

Construction-Hazard-Detection es un conjunto de modelos de detección de objetos YOLO26 (con checkpoints heredados de YOLO11) especializados en seguridad en obras de construcción. Lo desarrolla el autor independiente yihong1120 como parte de un sistema de aplicación más amplio alojado en GitHub, con un partner industrial (CHANG-DAR). El modelo detecta 11 clases de interés para la prevención de riesgos laborales: casco, mascarilla, chaleco reflectante y sus versiones de incumplimiento, además de personas, conos de seguridad, maquinaria, postes de servicios y vehículos.

El problema que resuelve es la monitorización automática de cumplimiento de equipos de protección individual (EPI) y la detección de situaciones de riesgo en obra, como trabajadores sin chaleco o sin casco, proximidad a maquinaria o presencia en zonas restringidas. Es relevante porque ofrece artefactos listos para producción en varios formatos (PyTorch, ONNX, TensorRT INT8/FP16) con métricas de validación publicadas sobre 6.664 imágenes, algo poco habitual en modelos de nicho.

La familia cubre cinco escalas (n, s, m, l, x) desde 2,5 hasta 58,8 millones de parámetros, lo que permite desplegar desde dispositivos de borde hasta servidores con GPU. La licencia AGPL-3.0 es un factor determinante para su adopción en productos comerciales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26 (familia Ultralytics), con checkpoints heredados YOLO11 |
| Parametros totales | 2.508.090 (n) / 9.956.378 (s) / 21.789.850 (m) / 26.193.306 (l) / 58.833.978 (x) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen a imgsz=640) |
| Tipos de cuantizacion | FP32, FP16, INT8 mixto (cabeza Detect en FP16), INT8 puro |
| Idiomas soportados | en (etiquetas y documentación en inglés) |
| Licencia | AGPL-3.0 |
| Formato de pesos | PyTorch (.pt), ONNX (.onnx), TensorRT (.engine) |

## Arquitectura y entrenamiento

Se trata de detectores de objetos de la familia YOLO26 de Ultralytics, una arquitectura de detección en una sola etapa (single-stage) basada en CNN con cabeza de detección Detect. El repositorio incluye también checkpoints YOLO11 como legado. No se especifica en la información disponible la composición exacta del dataset de entrenamiento, el número de tokens (no aplica) ni si hubo fases de ajuste fino específicas más allá del entrenamiento estándar de Ultralytics.

El dataset de referencia es un conjunto personalizado alojado en Roboflow (Construction Hazard Detection), con 11 clases. La validación se realiza sobre 6.664 imágenes originales sin aumento (61.458 instancias) a imgsz=640 y batch 16. Para la cuantización TensorRT INT8 se emplea un conjunto de calibración de 512 imágenes balanceado por clase, extraído del mismo split de validación. Las imágenes y etiquetas de validación no se redistribuyen en el repositorio del modelo.

## Capacidades

- Detección de objetos en imágenes en 11 clases: Hardhat, Mask, NO-Hardhat, NO-Mask, NO-Safety Vest, Person, Safety Cone, Safety Vest, machinery, utility pole, vehicle.
- Detección de incumplimiento de EPI (casco, mascarilla, chaleco) mediante clases negativas explícitas.
- Detección de personas y su relación espacial con maquinaria y zonas restringidas (la lógica de proximidad y zonas se implementa en la aplicación, no en el modelo).
- Inferencia en tiempo real con latencias de milisegundos (ver tabla de eficiencia).
- Exportación a múltiples backends: PyTorch, ONNX Runtime, TensorRT (FP32, FP16, INT8 mixto, INT8 puro).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües; es un detector puro de visión.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades de modelos de lenguaje.

## Casos de uso

- Monitorización de EPI en obra en tiempo real: el modelo detecta personas sin casco, sin mascarilla o sin chaleco reflectante en flujos de cámara, permitiendo alertas automáticas al supervisor. La variante YOLO26n con INT8 mixto alcanza 7.303 img/s a batch 16, adecuada para múltiples cámaras simultáneas.
- Control de acceso a zonas restringidas: combinando la detección de personas con la de conos de seguridad y postes, la aplicación puede delimitar zonas y flagear trabajadores dentro de ellas, como muestra el ejemplo del repositorio.
- Prevención de colisiones con maquinaria: la detección de la clase machinery junto con Person permite calcular proximidad y generar avisos cuando un trabajador se acerca a una excavadora o plataforma elevadora.
- Auditoría de seguridad retrospectiva: procesamiento por lotes de grabaciones con ONNX Runtime o TensorRT para identificar infracciones de EPI y generar informes de cumplimiento.
- Despliegue en dispositivos de borde: las variantes n y s (2,5 y 10 M de parámetros) en FP16 o INT8 caben en GPUs de consumo y en hardware embebido con TensorRT, permitiendo inferencia local sin enviar vídeo a la nube.
- Integración en sistemas de videovigilancia existentes: los artefactos ONNX permiten integrarse en pipelines propios (por ejemplo, con OpenCV o Triton) sin depender del stack Ultralytics.
- Formación y simulación de seguridad: uso del modelo para etiquetar automáticamente imágenes de obra y construir datasets de entrenamiento o material didáctico.

## Benchmarks y rendimiento

Resultados de validación sobre 6.664 imágenes originales (61.458 instancias), imgsz=640, batch 16. Métrica: box mAP50-95.

| Modelo | Parametros | FP32 | FP16 | INT8/FP16 mixto | INT8 puro |
|---|---:|---:|---:|---:|---:|
| YOLO26n | 2.508.090 | 0,4765 | 0,4764 | 0,4689 | 0,4368 |
| YOLO26s | 9.956.378 | 0,5996 | 0,5994 | 0,5956 | 0,5742 |
| YOLO26m | 21.789.850 | 0,5891 | 0,5889 | 0,5882 | 0,4979 |
| YOLO26l | 26.193.306 | 0,6482 | 0,6480 | 0,6361 | 0,6012 |
| YOLO26x | 58.833.978 | 0,6673 | 0,6670 | 0,6642 | 0,5560 |

Eficiencia de inferencia (latencia batch 1 en ms / throughput batch 16 en img/s, solo forward del modelo):

| Modelo | FP32 | FP16 | INT8/FP16 mixto | INT8 puro |
|---|---:|---:|---:|---:|
| YOLO26n | 2,16 ms / 2.325 img/s | 2,36 ms / 3.623 img/s | 1,02 ms / 7.303 img/s | 0,98 ms / 7.402 img/s |
| YOLO26s | 2,28 ms / 964 img/s | 2,38 ms / 1.727 img/s | 1,32 ms / 4.706 img/s | 1,22 ms / 5.240 img/s |
| YOLO26m | 3,26 ms / 385 img/s | 2,56 ms / 739 img/s | 1,80 ms / 2.223 img/s | 1,68 ms / 2.620 img/s |
| YOLO26l | 4,32 ms / 312 img/s | 3,64 ms / 598 img/s | 2,52 ms / 1.753 img/s | 2,39 ms / 2.002 img/s |
| YOLO26x | 8,05 ms / 158 img/s | 4,86 ms / 315 img/s | 2,86 ms / 1.019 img/s | 2,54 ms / 1.189 img/s |

Nota: a batch 1, FP16 puede ser marginalmente más lento en los modelos pequeños por costes de lanzamiento y conversión de tipo. Los tiempos son solo forward del modelo y excluyen decodificación RTSP, captura, colas, tracking, anotación y codificación.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño de los pesos (desde ~5 MB en FP16 para YOLO26n hasta ~118 MB para YOLO26x en FP16) el consumo es bajo, pero no se publica la VRAM total necesaria.
- GPU recomendadas: el entorno documentado para los artefactos TensorRT es una RTX 4090. Para las variantes grandes (l, x) se recomienda A100/H100 o RTX 4090; las variantes n y s funcionan en GPUs de consumo.
- Cabe en GPU de consumo: sí, todas las variantes en FP16 e INT8 caben en GPUs de consumo modernas (RTX 3060 en adelante); las variantes n y s podrían ejecutarse en hardware embebido con TensorRT.
- Opciones de despliegue: Ultralytics (PyTorch), ONNX Runtime, TensorRT. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a detección de objetos).
- Latencia y throughput: ver tabla de eficiencia; YOLO26n INT8 mixto alcanza 1,02 ms de latencia batch 1 y 7.303 img/s batch 16 en el entorno de referencia.

## Comparativa con modelos similares

No se han publicado en la información disponible comparativas directas con otros modelos de detección de riesgos en construcción. Como referencia de categoría, cabría comparar con otras variantes YOLO (YOLOv8, YOLO11) o detectores como RT-DETR, pero no se aportan métricas de esos modelos en este repositorio, por lo que no se incluyen cifras comparativas.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Construction-Hazard-Detection (YOLO26x) | 58,8 M | no aplica | mAP50-95 0,6673 (FP32) | AGPL-3.0 | Hugging Face + GitHub |
| YOLO11 (legado, incluido) | no disponible | no aplica | no disponible | AGPL-3.0 | Hugging Face |
| Otros detectores de EPI | no disponible | no aplica | no disponible | variable | no disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: el uso comercial en productos o servicios en red exige liberar el código fuente bajo la misma licencia; es un obstáculo importante para adopción empresarial cerrada.
- Los resultados publicados son de validación, no de un conjunto de test independiente; el conjunto de calibración INT8 procede del mismo split de validación, lo que puede inflar ligeramente las métricas.
- El INT8 puro degrada notablemente la precisión en las variantes m y x (0,4979 y 0,5560 frente a 0,5891 y 0,6673 en FP32); el autor no lo recomienda para esas variantes.
- El modelo solo detecta las 11 clases definidas; no generaliza a otros EPI (guantes, protección auditiva, arnés) ni a otras categorías de riesgo.
- Riesgo de falsos negativos y positivos en condiciones de iluminación adversa, oclusión o ángulos no representados en el dataset; no se documentan análisis de sesgo.
- La lógica de zonas restringidas y proximidad a maquinaria reside en la aplicación, no en el modelo; requiere desarrollo adicional.
- Documentación y etiquetas solo en inglés.
- No se redistribuyen las imágenes de validación, lo que dificulta la reproducción exacta de las métricas por terceros.
- El repositorio ocupa 1,9 GB, principalmente por los artefactos TensorRT y ONNX de todas las variantes.

## Enlaces

- Hugging Face: https://huggingface.co/yihong1120/Construction-Hazard-Detection
- GitHub del proyecto: https://github.com/yihong1120/Construction-Hazard-Detection
- Dataset en Roboflow: https://universe.roboflow.com/object-detection-qn97p/construction-hazard-detection
- Referencia del dataset (app): https://app.roboflow.com/object-detection-qn97p/construction-hazard-detection
- Partner industrial CHANG-DAR: https://www.changdar.com.tw/
- Métricas de validación: https://huggingface.co/yihong1120/Construction-Hazard-Detection/blob/main/evaluation/yolo26_precision.csv
- Benchmark de inferencia: https://huggingface.co/yihong1120/Construction-Hazard-Detection/blob/main/evaluation/yolo26_inference_benchmark.csv
- Metodología de evaluación: https://huggingface.co/yihong1120/Construction-Hazard-Detection/blob/main/evaluation/README.md
- Licencia: https://huggingface.co/yihong1120/Construction-Hazard-Detection/blob/main/LICENSE
