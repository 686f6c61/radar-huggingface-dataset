# Younicorn/yolo26n-pose-ONNX

## Resumen

yolo26n-pose-ONNX es una exportación a formato ONNX del modelo YOLO26n-pose de Ultralytics, especializado en estimación de pose (detección de puntos clave del cuerpo humano) sobre imágenes. El repositorio, publicado por el usuario Younicorn, contiene los grafos ONNX en precisión fp16, junto con los pesos externos asociados, de modo que cualquier programa compatible con ONNX Runtime puede cargarlos directamente sin necesidad de convertir el modelo original.

La relevancia del artefacto reside en su formato: al estar en ONNX, es portable a múltiples lenguajes y entornos (Python, C++, C#, transformers.js, WebGPU) y permite ejecución acelerada por GPU con un consumo de VRAM muy reducido (276 MB medidos en una RTX 4070 Ti). No se trata de un modelo de lenguaje, sino de un modelo de visión por computador para una tarea concreta, por lo que muchas de las especificaciones habituales de las fichas de LLM no aplican.

La información publicada es escasa: no se detallan parámetros totales, contexto, idiomas ni pipeline, y el repositorio tiene un tamaño declarado de 0.0 GB. Los datos de rendimiento se limitan a una tabla de precisiones con una única variante (fp16) medida en hardware concreto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión YOLO para estimación de pose; arquitectura interna no detallada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantizacion | fp16 (float16); el resto de precisiones no se publican |
| Idiomas soportados | no disponible (no es un modelo lingüístico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo es una exportación ONNX del checkpoint `yolo26n-pose.pt` publicado por Ultralytics. La arquitectura subyacente es la de YOLO26 en su variante "n" (nano) para la tarea de pose, es decir, un detector de objetos de una sola etapa que además predice puntos clave del esqueleto humano. La model card no detalla la composición interna de la red, el número de capas ni los datos de entrenamiento empleados por Ultralytics.

La innovación del repositorio no está en el entrenamiento, sino en el empaquetado: se ofrecen grafos ONNX con pesos externos separados en archivos `*.onnx_data`, lo que permite cargarlos directamente en ONNX Runtime sin pasos de conversión. Los grafos en float32, según el autor, son la referencia a partir de la cual se construyen las demás precisiones, pero no se publican. Las variantes que perdían calidad fueron eliminadas y no se listan.

## Capacidades

- Estimación de pose: detección de puntos clave del cuerpo humano sobre imágenes.
- Detección de personas junto con sus keypoints, propia de la tarea pose de YOLO.
- Ejecución en GPU y WebGPU mediante ONNX Runtime.
- Carga directa desde múltiples lenguajes y entornos (Python, C++, C#, transformers.js).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No se documentan capacidades adicionales como segmentación, clasificación o visión multimodal.

## Casos de uso

- Análisis de movimiento deportivo: el modelo puede extraer keypoints de atletas en vídeo o imágenes para calcular ángulos articulares y detectar posturas incorrectas, gracias a su bajo coste computacional (44.4 items/s en RTX 4070 Ti).
- Monitorización de ergonomía en puestos de trabajo: integrado en una cámara fija, permite estimar la postura de los empleados y generar alertas cuando se detectan posiciones de riesgo, con un consumo de VRAM de 276 MB que deja margen para otros procesos en la misma GPU.
- Aplicaciones web de realidad aumentada: al ejecutarse en WebGPU, puede desplegarse en el navegador para superponer esqueletos o efectos sobre la persona detectada sin backend dedicado.
- Control de gestos en interfaces: los keypoints de brazos y manos permiten construir interfaces gestuales en tiempo real en aplicaciones de escritorio o web.
- Análisis de vídeo de seguridad: detección de personas y posturas (caídas, agachamientos) en flujos de vigilancia, aprovechando la portabilidad de ONNX Runtime en C++ o C#.
- Prototipado rápido en investigación: al ser un grafo ONNX autocontenido, permite integrar estimación de pose en pipelines experimentales sin depender del framework Ultralytics, facilitando la comparación con otros exportadores.

## Benchmarks y rendimiento

Los únicos datos publicados corresponden a la variante fp16, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA:

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| fp16 | 7 MB | GPU, WebGPU | vision coco-pose: fidelidad 91.46 % | 44.4 items/s | 276 MB |

La métrica de calidad es la fidelidad al grafo float32, definida como la similitud coseno de las salidas sobre entradas reales (1 = idéntico). No se publican resultados de métricas de tarea (mAP, OKS, etc.) ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM estimada: 276 MB en fp16 según la medición del autor en RTX 4070 Ti.
- GPU recomendadas: cualquier GPU compatible con CUDA para la variante fp16; también ejecutable en WebGPU.
- Cabe en GPU de consumo: sí, con 276 MB de VRAM es compatible con prácticamente cualquier GPU consumer moderna; el autor no especifica modelos concretos más allá de la RTX 4070 Ti.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js) y WebGPU; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 44.4 items/s medidos en RTX 4070 Ti con ONNX Runtime 1.29 y CUDA.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. El autor no incluye comparaciones con otras exportaciones ONNX de YOLO-pose ni con alternativas de estimación de pose (MediaPipe, OpenPose, etc.).

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26n-pose-ONNX (fp16) | no disponible | no aplica | 44.4 items/s, fidelidad 91.46 % vs fp32 | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial en servicios en red puede obligar a liberar el código fuente derivado; conviene revisar las implicaciones antes de integrarlo en producción.
- Solo se publica la variante fp16; no hay grafos float32 de referencia ni otras precisiones, lo que limita la comparación y el ajuste fino de calidad.
- La fidelidad del 91.46 % respecto a float32 implica una pérdida no despreciable de precisión en las salidas; no se documenta el impacto en métricas de tarea como OKS o mAP.
- No se detallan sesgos del modelo subyacente ni limitaciones de dominio (iluminación, oclusiones, diversidad de cuerpos), aunque son riesgos habituales en estimación de pose.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamaño declarado de 0.0 GB, lo que puede indicar que los pesos externos no están efectivamente alojados o que la métrica no los contabiliza.
- No se especifican requisitos de versiones de ONNX Runtime más allá de la 1.29 usada en las mediciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Younicorn/yolo26n-pose-ONNX
- Checkpoint original de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26n-pose.pt
