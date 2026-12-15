# Younicorn/yolo26m-sem-ONNX

## Resumen

yolo26m-sem-ONNX es un paquete de grafos ONNX exportados a partir del checkpoint `yolo26m-sem.pt` de Ultralytics, correspondiente a un modelo de visión por computador de la familia YOLO (variante "m" y tarea "sem", presumiblemente segmentación semántica). Lo publica el usuario Younicorn en Hugging Face y su propósito es ofrecer el modelo en formato ONNX listo para ejecutarse en cualquier runtime compatible (Python, C++, C#, transformers.js, WebGPU, WASM), evitando la dependencia del framework original de entrenamiento.

El repositorio incluye dos precisiones (`fp16` y `fp32`) con pesos externos adyacentes (`*.onnx_data`), y descarta variantes que no aportaban calidad o rendimiento. El tamaño total del repositorio es de aproximadamente 0,1 GB. Es relevante porque permite desplegar un detector/segmentador Ultralytics en entornos de inferencia heterogéneos con un único formato y métricas de fidelidad y velocidad medidas por el autor.

No se dispone de información sobre la arquitectura interna, el número de parámetros, el dataset de entrenamiento ni los idiomas, ya que la model card solo documenta el proceso de exportación y las métricas de las precisiones ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de vision de la familia YOLO, checkpoint `yolo26m-sem.pt` de Ultralytics) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision) |
| Tipos de cuantizacion | `fp16`, `fp32` (variantes que perdian calidad o no aportaban mejora fueron eliminadas) |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo más allá de identificarlo como el checkpoint `yolo26m-sem.pt` de Ultralytics, lo que apunta a una red de la familia YOLO en variante "m" (medium) y tarea "sem" (segmentación semántica). No se indican número de capas, tipo de backbone, mecanismos de atención ni detalles del cuello/head. Tampoco se documenta el dataset de entrenamiento, el número de imágenes, el número de épocas ni si hubo técnicas de aumento de datos o ajuste fino.

El trabajo publicado se centra en la exportación a ONNX: se generan grafos `onnx/{component}_{precision}.onnx` con pesos externos, y se publica también el grafo `fp32` como referencia a partir del cual se construyen las demás precisiones. Las variantes que perdían calidad o no aportaban ganancia se eliminaron y no se listan. No se menciona decodificación especulativa, atención lineal ni otras innovaciones técnicas.

## Capacidades

- Inferencia de visión por computador en tareas de segmentación semántica (según la denominación "sem" del checkpoint).
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Dos precisiones disponibles: `fp16` (pesos y cómputo en float16) y `fp32` (referencia en float32).
- Carga directa de los grafos `onnx/{component}_{precision}.onnx` junto con sus ficheros `*.onnx_data`.
- No se documentan capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni multilingüismo, al no ser un modelo de lenguaje.
- No se documenta ningún modo "thinking", visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Segmentación semántica en pipelines de visión industrial: cargar `onnx/fp16.onnx` en ONNX Runtime con CUDA para procesar imágenes de una línea de producción a ~52,9 imágenes/s en una RTX 4070 Ti, clasificando píxeles por clase en tiempo casi real.
- Despliegue en navegador con transformers.js o WebGPU: usar la precisión `fp16` (27 MB) para ejecutar segmentación semántica en cliente sin backend, aprovechando que el grafo ONNX es compatible con WebGPU y WASM.
- Integración en aplicaciones C# o C++ de escritorio: consumir el grafo ONNX mediante ONNX Runtime nativo para tareas de segmentación en herramientas de inspección o análisis de imagen, evitando dependencias de PyTorch.
- Servicio de segmentación en CPU: ejecutar la precisión `fp32` (53 MB) en un Intel i7-8700K con ONNX Runtime 1.29, adecuado para entornos sin GPU donde el throughput no es crítico.
- Prototipado y validación de modelos: usar el grafo `fp32` como referencia de fidelidad (cosine similarity = 1 respecto a sí mismo) para comparar implementaciones propias o cuantizaciones adicionales frente al original.
- Investigación reproducible en visión: partir de los grafos ONNX publicados para evaluar el efecto de la precisión (`fp16` frente a `fp32`) en la calidad de salida sobre datos reales, con una fidelidad medida del 99,92 % para `fp16`.
- Empaquetado ligero para dispositivos embebidos: el tamaño de 27 MB en `fp16` y un consumo de memoria de proceso de 457 MB en carga ligera lo hacen viable en equipos con recursos moderados.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad, velocidad y memoria medidas en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad se define como la similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico).

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 27 MB | GPU, CPU, WebGPU, WASM | vision coco-sem: fidelidad 99,92 % | 52,9 imagenes/s (GPU) | 457 MB |
| `fp32` | 53 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 49,3 imagenes/s (GPU) | 567 MB |

No se han publicado resultados de benchmarks estándar (mAP, IoU, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica VRAM; el autor reporta memoria de proceso en carga ligera de 457 MB (`fp16`) y 567 MB (`fp32`), que puede aumentar con lotes mayores o con el pool de memoria por defecto de ONNX Runtime.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB) con CUDA; no se indican otras GPU.
- Cabe en GPU de consumo: sí, según la medición en RTX 4070 Ti; no se confirma compatibilidad con GPU de gama inferior.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js, WebGPU y WASM; el autor cita ONNX Runtime 1.29.
- Latencia y throughput: 52,9 imágenes/s en GPU para `fp16` y 49,3 imágenes/s en GPU para `fp32`; no se reportan cifras de CPU ni latencias por imagen.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El único punto de comparación interno es entre las dos precisiones publicadas (`fp16` frente a `fp32`), resumido en la tabla de benchmarks anterior. No se han encontrado datos de otros checkpoints YOLO ni de modelos de segmentación semántica alternativos en la información disponible.

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: el uso en servicios en red puede obligar a liberar el código fuente del servicio, lo que condiciona el uso comercial propietario.
- No se documentan sesgos del modelo ni del dataset de entrenamiento; al ser un modelo de visión, los sesgos dependerán de las clases y datos usados en Ultralytics, no detallados aquí.
- Riesgo de alucinación no aplica en el sentido de modelos de lenguaje, pero sí existe riesgo de falsos positivos o segmentaciones incorrectas en imágenes fuera de dominio; no se proporcionan métricas de precisión/recall.
- No se especifican idiomas ni dominios de aplicación; la tarea "sem" sugiere segmentación semántica, pero no se detalla el conjunto de clases.
- Las métricas de velocidad y memoria se midieron en un hardware concreto (RTX 4070 Ti, i7-8700K) y con ONNX Runtime 1.29; otros entornos pueden variar.
- El autor advierte que un lote mayor o el pool de memoria por defecto de ONNX Runtime incrementan el consumo de memoria respecto a los valores reportados.
- No se indica si el repositorio incluye el grafo `fp32` completo además de las precisiones listadas; la model card menciona que se publica, pero no se detalla la estructura exacta de ficheros más allá de `onnx/{component}_{precision}.onnx` y `*.onnx_data`.
- El pipeline en Hugging Face figura como "no disponible", por lo que la integración automática con la librería `transformers` no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26m-sem-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26m-sem.pt
