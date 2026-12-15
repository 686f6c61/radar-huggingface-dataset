# Younicorn/yolo26s-pose-ONNX

## Resumen

`yolo26s-pose-ONNX` es un paquete de grafos ONNX derivados del modelo `yolo26s-pose.pt` de Ultralytics, distribuido por el usuario Younicorn en Hugging Face. El repositorio agrupa en un único espacio las distintas precisiones del modelo de estimación de pose (detección de puntos clave sobre personas) ya exportadas a ONNX, de modo que cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js, etc.) pueda cargarlas directamente sin necesidad de reconvertir el modelo original.

El modelo resuelve la tarea de pose estimation: localizar personas en una imagen y predecir sus puntos clave corporales. La relevancia de este repositorio reside en que ofrece los grafos ya exportados y verificados en dos precisiones (`fp16` y `fp32`), con pesos externos en archivos `*.onnx_data`, y con métricas de fidelidad, velocidad y memoria medidas por el autor en hardware concreto (RTX 4070 Ti de 12 GB e Intel i7-8700K con ONNX Runtime 1.29). El tamaño total del repositorio es de aproximadamente 0,1 GB.

Se trata de un artefacto de despliegue (grafo ONNX cuantizado en fp16 y fp32) más que de un modelo entrenado desde cero; la arquitectura subyacente corresponde al modelo YOLO de Ultralytics para pose, cuyos detalles internos no se documentan en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLO (modelo de deteccion de pose de Ultralytics); grafo exportado a ONNX, detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | fp16 (pesos y computo float16) y fp32 (pesos y computo float32) |
| Idiomas soportados | no disponible (no es un modelo linguistico) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`); rutas `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El repositorio contiene grafos ONNX exportados a partir de `yolo26s-pose.pt`, el checkpoint de estimación de pose de Ultralytics. La model card no describe la arquitectura interna (número de capas, bloques, mecanismos de atención ni parámetros), por lo que estos datos deben considerarse no disponibles. Tampoco se documentan el dataset de entrenamiento, el número de tokens o imágenes, ni si hubo fases de ajuste fino o RLHF (no aplicable en un modelo de visión).

La innovación práctica del repositorio es la organización de las precisiones en un único espacio (`onnx/{component}_{precision}.onnx`), con los pesos externos adyacentes en archivos `*.onnx_data`. El autor indica que las variantes que perdían calidad o no aportaban nada fueron eliminadas, y que el grafo `fp32` se publica como referencia a partir del cual se construyen las demás precisiones. La fidelidad se mide como similitud coseno de las salidas frente al grafo float32 sobre entradas reales (1 = idéntico).

## Capacidades

- Estimación de pose sobre personas: detección de personas y predicción de puntos clave corporales (tarea `coco-pose`).
- Ejecución multiplataforma mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Dos precisiones seleccionables: `fp16` para GPU/CPU/WebGPU/WASM y `fp32` como referencia de máxima fidelidad.
- Carga directa de los grafos ONNX sin reconversión desde el checkpoint original.
- No dispone de generación de texto, razonamiento, código, matemáticas, tool calling, capacidades de agente ni multilingüismo: es un modelo puramente visual de pose estimation.

## Casos de uso

- Análisis de movimiento deportivo: cargar el grafo `fp16` en ONNX Runtime y procesar fotogramas de vídeo para extraer puntos clave y calcular ángulos articulares; los 44,3 imágenes/s en GPU permiten análisis en tiempo casi real sobre secuencias.
- Control de calidad en ergonomía laboral: detectar posturas de trabajadores en imágenes de cámara fija y aplicar reglas sobre los puntos clave para señalar posturas de riesgo, aprovechando la portabilidad de ONNX a C++ o C# en sistemas embebidos.
- Aplicaciones web de prueba de pose: usar la variante `fp16` con WebGPU o WASM en el navegador vía transformers.js, sin backend de inferencia dedicado, para demos interactivas de captura de movimiento.
- Sistemas de vigilancia y seguridad: integrar el grafo ONNX en un pipeline de C++ con ONNX Runtime para detectar caídas o comportamientos anómalos a partir de la pose, con la ventaja de que el modelo cabe en 21 MB en fp16.
- Prototipado de investigación en visión por computador: emplear el grafo `fp32` como referencia reproducible para comparar algoritmos de post-procesado o de cuantización, gracias a la métrica de fidelidad publicada (99,75 % para fp16).
- Despliegue en dispositivos de borde: usar `fp16` en CPU (Intel i7-8700K) o en WASM para aplicaciones de bajo consumo donde no hay GPU disponible, con un consumo de memoria de proceso de 305 MB en carga ligera.

## Benchmarks y rendimiento

Datos medidos por el autor en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29:

| Precision | Tamano | Ejecucion | Calidad | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 21 MB | GPU, CPU, WebGPU, WASM | vision coco-pose: fidelidad 99,75 % | 44,3 imagenes/s (GPU) | 305 MB |
| `fp32` | 42 MB | GPU, CPU, WebGPU, WASM | fidelidad a float32: referencia | 45,4 imagenes/s (GPU) | 391 MB |

No se han publicado resultados de benchmarks adicionales (mAP, OKS, etc.) en la informacion disponible. La memoria indicada corresponde al proceso en carga ligera; un lote mayor o el pool de memoria por defecto de ONNX Runtime consumen más.

## Requisitos de hardware

- VRAM estimada para inferencia: no se publica VRAM dedicada; la memoria de proceso medida es de 305 MB (`fp16`) y 391 MB (`fp32`) en carga ligera.
- GPU recomendadas: el autor midió en una NVIDIA RTX 4070 Ti (12 GB); no se especifican otras GPU.
- Cabe en GPU de consumo: sí, con un consumo de memoria de proceso inferior a 400 MB, es apto para cualquier GPU de consumo con soporte CUDA.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, transformers.js), WebGPU, WASM; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de visión ONNX).
- Latencia y throughput estimados: 44,3 imágenes/s en GPU para `fp16` y 45,4 imágenes/s en GPU para `fp32` (medidos en RTX 4070 Ti con ONNX Runtime 1.29); no se publican cifras de CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `yolo26s-pose-ONNX` (este) | no disponible | no aplica (vision) | 44,3-45,4 img/s en GPU; fidelidad fp16 99,75 % | AGPL-3.0 | Hugging Face, ONNX |
| `yolo26s-pose.pt` (Ultralytics) | no disponible | no aplica (vision) | no disponible en la informacion | AGPL-3.0 | GitHub Ultralytics assets |
| Otras variantes YOLO pose de Ultralytics | no disponible | no aplica (vision) | no disponible en la informacion | AGPL-3.0 | GitHub Ultralytics assets |

No se dispone de datos suficientes en la informacion proporcionada para comparar con alternativas de otros fabricantes (por ejemplo, modelos de pose de MediaPipe o MMPose); se indica como no disponible.

## Limitaciones y advertencias

- Licencia AGPL-3.0: cualquier uso comercial o distribución de software que integre el modelo debe cumplir las obligaciones de la AGPL, incluida la publicación del código fuente derivado en los términos de la licencia; es una restricción importante para producción.
- La model card no documenta sesgos del modelo ni su comportamiento en condiciones de iluminación, oclusión o multitudes; no hay información al respecto.
- Riesgo de alucinación no aplicable en el sentido lingüístico, pero sí existe riesgo de falsos positivos o puntos clave imprecisos en detecciones de baja confianza, no cuantificado en la información disponible.
- No se documentan limitaciones de contexto ni de idioma porque el modelo no procesa texto.
- La memoria y velocidad publicadas corresponden a condiciones concretas (RTX 4070 Ti, ONNX Runtime 1.29, carga ligera); en producción con lotes mayores o pools de memoria por defecto el consumo será superior.
- El repositorio tiene 52 descargas y 0 likes, sin pipeline declarado; la ausencia de validación comunitaria y de benchmarks estándar (mAP/OKS) supone un caveat para adoptarlo en producción sin evaluación propia.
- Los archivos de pesos externos (`*.onnx_data`) deben acompañar al grafo `.onnx`; cargar solo el `.onnx` sin ellos provoca fallo de carga.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26s-pose-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26s-pose.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases/latest
