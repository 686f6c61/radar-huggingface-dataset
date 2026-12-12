# Younicorn/yolo26l-pose-ONNX

## Resumen

yolo26l-pose-ONNX es una conversión a formato ONNX del modelo YOLO26-L de estimación de pose (keypoints corporales) publicado por Ultralytics, distribuida por el usuario Younicorn. El repositorio contiene grafos ONNX listos para ejecutarse con cualquier runtime compatible (Python, C++, C#, transformers.js) sin necesidad de PyTorch ni del paquete `ultralytics`. Se ofrecen dos precisiones: `fp16` y `yd-q8mf16`, esta última una cuantización dinámica propia del autor ("Youni Dynamic") que promedia 8,4 bits manteniendo cómputo en float16.

El modelo resuelve la tarea de detección de personas con estimación de keypoints (pose estimation) sobre el dataset COCO-Pose. Es relevante para quienes necesitan desplegar estimación de pose en producción con ONNX Runtime, WebGPU o entornos WASM, evitando la dependencia del ecosistema Python de Ultralytics. El tamaño del repositorio es de 0,1 GB y los grafos van de 28 MB (cuantizado) a 53 MB (fp16), con pesos externos en ficheros `*.onnx_data`.

No se dispone de información sobre la arquitectura interna exacta del modelo original más allá de su pertenencia a la familia YOLO, ni sobre el número de parámetros, la composición del dataset de entrenamiento o los detalles del proceso de conversión a ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO26-L (familia YOLO de Ultralytics); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 (float16 pesos y cómputo); yd-q8mf16 (Youni Dynamic, 8,4 bits de media, cómputo float16) |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

Se trata de un modelo de la familia YOLO26 en su variante "L" (large) especializada en estimación de pose, es decir, detección de personas junto con la regresión de keypoints corporales. El autor no documenta la arquitectura interna (número de capas, mecanismos de atención, cabezas de detección) ni los detalles del entrenamiento original, que corresponden al checkpoint oficial `yolo26l-pose.pt` de Ultralytics.

La aportación del repositorio es la conversión a ONNX en dos precisiones. Los grafos float32 de referencia se usaron como base pero no se publican. La variante `yd-q8mf16` aplica una cuantización dinámica propietaria del autor que promedia 8,4 bits, con cómputo en float16. No se detalla la metodología de calibración ni el conjunto de datos empleado para medir la fidelidad respecto al grafo float32.

## Capacidades

- Detección de personas y estimación de keypoints corporales sobre imágenes, evaluada en COCO-Pose.
- Ejecución en GPU, CPU, WebGPU y WASM según la precisión: `fp16` en GPU y WebGPU; `yd-q8mf16` en GPU, CPU y wasm (WebGPU cuando ningún MatMul está a 8 bits).
- Carga directa desde cualquier programa con ONNX Runtime: Python, C++, C#, transformers.js.
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües (es un modelo puramente visual).
- No se documentan capacidades de segmentación, clasificación ni otras tareas más allá de pose.

## Casos de uso

- Análisis deportivo automatizado: el modelo puede procesar fotogramas de vídeo para extraer keypoints de atletas y calcular ángulos articulares, gracias a su reducido tamaño (28-53 MB) que permite ejecución en tiempo real.
- Control de acceso y aforo en espacios: detección de personas con pose para estimar orientación y comportamiento en cámaras de vigilancia, desplegable con ONNX Runtime en servidores con GPU modesta.
- Aplicaciones web interactivas: la variante `yd-q8mf16` puede ejecutarse en el navegador vía WebGPU o WASM, habilitando demos de estimación de pose sin backend.
- Rehabilitación y fisioterapia: seguimiento de ejercicios y posturas del paciente en aplicaciones de escritorio o móviles, integrando el grafo ONNX en C++ o C#.
- Robótica e interacción humano-máquina: detección de pose de operarios para sistemas de seguridad en entornos industriales, con latencia baja gracias al tamaño compacto del grafo.
- Edición y postproducción de vídeo: extracción de keypoints para rigging automático o seguimiento de actores en pipelines de efectos visuales.
- Investigación en visión por computador: uso como baseline reproducible en ONNX para comparar técnicas de cuantización o runtimes sin depender de PyTorch.

## Benchmarks y rendimiento

Los únicos datos publicados son las mediciones del autor sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA:

| Precision | Tamano | Calidad (COCO-Pose) | Velocidad | VRAM |
|---|---|---|---|---|
| fp16 | 53 MB | fidelidad 100,00 % respecto a float32 | 37,0 items/s | 455 MB |
| yd-q8mf16 | 28 MB | fidelidad 99,01 % respecto a float32 | 34,5 items/s | 431 MB |

La "calidad" se mide como similitud coseno de las salidas respecto al grafo float32 sobre entradas reales (1 = idéntico). No se publican métricas absolutas de la tarea (AP de keypoints, OKS, etc.) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: 455 MB para `fp16` y 431 MB para `yd-q8mf16` (medido en RTX 4070 Ti).
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 1 GB de VRAM libre; el autor midió en RTX 4070 Ti. No se documentan pruebas en A100, H100 u otras GPU de datacenter.
- Cabe holgadamente en cualquier GPU de consumo moderna (RTX 30/40, GTX 16, etc.) e incluso en iGPU con WebGPU.
- Despliegue: ONNX Runtime (Python, C++, C#, WebGPU, WASM), transformers.js. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión).
- Throughput medido: 37,0 items/s (`fp16`) y 34,5 items/s (`yd-q8mf16`) en RTX 4070 Ti. Latencia por ítem no publicada.

## Comparativa con modelos similares

No se han publicado comparaciones con otros modelos en la información disponible. Como referencia de categoría, cabría comparar con otras variantes de pose de la familia YOLO (yolo11l-pose, yolo26m-pose, etc.) o con RTMPose/MediaPipe Pose, pero no se dispone de datos medidos para establecer la comparación.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26l-pose-ONNX | no disponible | no aplica | 37,0 items/s (fp16, RTX 4070 Ti) | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial en servicios de red obliga a liberar el código fuente de la aplicación que lo integra. Es un caveat crítico para producción.
- Solo se publican dos precisiones; las variantes que perdieron calidad fueron eliminadas por el autor, por lo que no hay opciones intermedias documentadas.
- La calidad se expresa como fidelidad al float32, no como métrica absoluta de la tarea; no hay datos de AP/OKS sobre COCO-Pose.
- No se documentan sesgos del modelo ni el dataset de entrenamiento original (más allá de COCO-Pose como benchmark).
- Riesgo de fallo en poses ocluidas, multitudes densas o resoluciones muy bajas, inherente a los modelos de pose; no cuantificado por el autor.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado en diciembre de 2026; no hay evidencia de validación por terceros.
- No se especifica la metodología de cuantización `yd-q8mf16` ni su conjunto de calibración, lo que dificulta evaluar su robustez fuera de los datos medidos.
- El modelo no procesa lenguaje; cualquier uso que requiera texto, agentes o tool calling queda fuera de su alcance.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26l-pose-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26l-pose.pt
- Repositorio Ultralytics: https://github.com/ultralytics
- ONNX Runtime: https://onnxruntime.ai/
