# Younicorn/yolo26l-pose-ONNX

## Resumen

Younicorn/yolo26l-pose-ONNX es una exportación a formato ONNX del modelo YOLO26L-Pose de Ultralytics, orientado a la tarea de keypoint detection (estimación de poses humanas mediante detección de puntos clave). El repositorio lo publica el usuario Younicorn y contiene los grafos ONNX en dos precisiones (fp32 y fp16), junto con sus pesos externos en ficheros `*.onnx_data`, de modo que cualquier runtime compatible con ONNX Runtime puede cargarlos directamente en Python, C++, C#, o en navegador mediante onnxruntime-web.

El modelo está pensado para inferencia de detección de puntos clave sobre imágenes, con un tamaño de repositorio de 0,2 GB y un grafo fp32 de 105 MB. Su relevancia práctica radica en que ofrece una versión portable y lista para desplegar en múltiples entornos (GPU con CUDA, CPU, WebGPU y WASM) del modelo de pose de Ultralytics, con métricas de fidelidad y rendimiento medidas por el autor sobre un RTX 4070 Ti y un Intel i7-8700K.

No se dispone de información sobre arquitectura interna detallada, parámetros, longitud de contexto ni idiomas, ya que se trata de un modelo de visión por computador y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo de visión YOLO26L-Pose, exportado a ONNX) |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp32 y fp16 |
| Idiomas soportados | No disponible (tarea de visión, no lingüística) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |
| Pipeline | keypoint-detection |
| Tamano del repositorio | 0,2 GB |
| Libreria | onnx |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base YOLO26L-Pose (número de capas, bloques, mecanismos de atención o datos de entrenamiento). Lo que sí se documenta es que se trata de una exportación a ONNX del fichero `yolo26l-pose.pt` publicado en las releases de assets de Ultralytics, y que el repositorio incluye el grafo de referencia en float32 junto con su variante float16.

El autor indica que las variantes que perdían calidad o no aportaban ganancia fueron eliminadas, quedando únicamente fp32 y fp16. La fidelidad se mide como similitud coseno de las salidas respecto al grafo float32 sobre entradas reales (1 = idéntico), y para fp16 se reporta una fidelidad del 100,00 % en coco-pose. No se mencionan datos de entrenamiento, número de tokens (no aplica), ni técnicas de RLHF/DPO (no aplican a un modelo de visión).

## Capacidades

- Detección de keypoints (pose estimation) sobre imágenes, con pipeline `keypoint-detection`.
- Exportación a ONNX ejecutable en Python, C++, C#, transformers.js y otros programas compatibles con ONNX Runtime.
- Soporte de ejecución en GPU con CUDA, en CPU, y en navegador mediante WebGPU y WASM (requiere onnxruntime-web 1.30 o superior).
- Dos precisiones disponibles: fp32 (105 MB) y fp16 (53 MB).
- No se documentan capacidades de generación de texto, tool calling, agentes, multilingüismo ni modos de razonamiento, al no ser un modelo de lenguaje.

## Casos de uso

- Análisis de pose en aplicaciones web: cargar el grafo fp16 (53 MB) con onnxruntime-web 1.30+ y el proveedor WebGPU para estimar poses en el navegador sin backend, con fidelidad del 100 % respecto a fp32 en coco-pose.
- Procesamiento por lotes en servidor con GPU: usar el grafo fp32 con CUDA para obtener 36,0 imágenes/s en un RTX 4070 Ti, adecuado para pipelines de análisis de vídeo o imágenes almacenadas.
- Despliegue en entornos sin GPU: ejecutar la variante fp32 o fp16 en CPU (WASM o CPU de ONNX Runtime) para aplicaciones de escritorio o servidores sin acelerador.
- Integración en aplicaciones de escritorio en C++ o C#: cargar directamente los ficheros ONNX y sus `*.onnx_data` para estimación de pose en tiempo real en herramientas de captura o edición.
- Monitorización de ergonomía o seguridad laboral: detectar posturas y puntos clave en flujos de cámara para alertar de posturas incorrectas, aprovechando la portabilidad ONNX entre plataformas.
- Filtrado y anotación de datasets de imágenes: usar el modelo como etiquetador automático de keypoints antes de entrenar otros modelos o de revisar anotaciones.
- Prototipado rápido en investigación: el grafo fp32 de referencia permite comparar salidas y validar implementaciones propias de post-procesado de keypoints.

## Benchmarks y rendimiento

Los datos publicados por el autor en la model card son los siguientes (medidos en un NVIDIA RTX 4070 Ti de 12 GB e Intel i7-8700K, con ONNX Runtime 1.29):

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| fp32 | 105 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 36,0 imágenes/s (GPU) | 539 MB |
| fp16 | 53 MB | GPU, CPU, WebGPU, WASM | coco-pose: fidelidad 100,00 % | 35,5 imágenes/s (GPU) | 385 MB |

No se han publicado resultados de benchmarks adicionales (mAP, precisión/recall, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica VRAM exacta; el autor reporta memoria del proceso en carga ligera de 539 MB (fp32) y 385 MB (fp16).
- GPU recomendadas: el autor midió sobre una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se especifican otras GPU recomendadas.
- Cabe en GPU de consumo: sí, con los datos de memoria reportados (539 MB / 385 MB) cabe en cualquier GPU de consumo moderna con CUDA.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ con WebGPU o WASM, transformers.js.
- Latencia y throughput estimados: 36,0 imágenes/s en fp32 y 35,5 imágenes/s en fp16 sobre RTX 4070 Ti; no se reportan latencias en CPU.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la información proporcionada. Como referencia, el propio autor indica que este repositorio es una exportación ONNX del modelo `yolo26l-pose.pt` de Ultralytics, por lo que la alternativa directa sería usar el fichero `.pt` original con la librería Ultralytics, o exportaciones ONNX equivalentes de otros tamaños de la familia YOLO pose (no se aportan datos de esas variantes).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/yolo26l-pose-ONNX | No disponible | No aplica | 36,0 img/s (fp32, RTX 4070 Ti); fidelidad fp16 100 % | AGPL-3.0 | Hugging Face |
| yolo26l-pose.pt (Ultralytics) | No disponible | No aplica | No disponible | AGPL-3.0 | GitHub releases de Ultralytics |
| Otras variantes YOLO pose | No disponible | No aplica | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia AGPL-3.0: impone obligaciones de copyleft fuerte; el uso comercial en productos distribuidos o servicios en red requiere revisar el cumplimiento de la AGPL.
- La model card no documenta sesgos, tasas de alucinación (no aplica a un modelo de visión) ni limitaciones de idioma.
- En navegador, el proveedor WebGPU antiguo incluido en el import `onnxruntime-web` estándar puede producir salidas incorrectas con algunos grafos fp16; se requiere onnxruntime-web 1.30 o superior e importar `onnxruntime-web/webgpu`.
- La memoria reportada corresponde a carga ligera; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- No se publican métricas de precisión (mAP, OKS) del modelo base, solo fidelidad respecto al grafo fp32.
- El tamaño del repositorio (0,2 GB) incluye pesos externos `*.onnx_data`; es necesario descargarlos junto con el grafo ONNX.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26l-pose-ONNX
- Modelo base (Ultralytics assets): https://github.com/ultralytics/assets/releases/latest/download/yolo26l-pose.pt
