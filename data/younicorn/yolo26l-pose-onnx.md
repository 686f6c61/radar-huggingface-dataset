# Younicorn/yolo26l-pose-ONNX

## Resumen

`yolo26l-pose-ONNX` es la exportación a ONNX del modelo de estimación de poses humanas (keypoint detection) `yolo26l-pose.pt` de Ultralytics, publicada por el usuario Younicorn. El repositorio ofrece el grafo en dos precisiones (`fp32` y `fp16`) con pesos externos, listos para cargarse en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformadores.js o entornos web).

El modelo resuelve la detección de keypoints sobre imágenes con un pipeline estándar de Ultralytics, pero empaquetado en un formato portable y verificable: el autor reporta fidelidad de salida respecto al grafo float32 de referencia (coseno 1.000 para `fp16`) y mediciones de velocidad y memoria en un RTX 4070 Ti. Es relevante porque permite desplegar la variante "large" de pose estimation en navegador (WebGPU/WASM) y en CPU sin depender de PyTorch.

El repositorio ocupa 0,2 GB e incluye, además de los grafos, los ficheros de pesos externos `*.onnx_data`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo YOLO de detección de keypoints, exportado a ONNX) |
| Parámetros totales | no disponible (tamaño de pesos: 105 MB en `fp32`, 53 MB en `fp16`) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | `fp32` y `fp16` (no se publican otras variantes) |
| Idiomas soportados | no disponible |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`), ruta `onnx/{component}_{precision}.onnx` |

## Arquitectura y entrenamiento

El autor no documenta la arquitectura interna ni el proceso de entrenamiento en la model card: solo indica que los grafos ONNX derivan de los pesos `yolo26l-pose.pt` publicados en las releases de Ultralytics. Por la naturaleza de la familia YOLO de pose, se trata de un detector de objetos de una sola etapa con cabeza de keypoints, pero no hay en la información disponible detalles sobre número de capas, composición del dataset, tokens/imágenes de entrenamiento ni si hubo fases de ajuste adicionales.

La innovación aportada por este repositorio no es arquitectónica, sino de empaquetado: se ofrecen todas las precisiones en un único repositorio, con pesos externos junto al grafo, y se descartan las variantes que perdían calidad o no aportaban nada. Se documenta también que, en navegador, WebGPU y WASM requieren onnxruntime-web 1.30 o superior, y que la importación `onnxruntime-web/webgpu` debe usarse para evitar resultados incorrectos con algunos grafos `fp16`.

## Capacidades

- Estimación de pose humana mediante detección de keypoints sobre imágenes (pipeline `keypoint-detection`).
- Inferencia en GPU (CUDA) y CPU con ONNX Runtime 1.29, según las mediciones del autor.
- Inferencia en navegador mediante WebGPU y WASM con onnxruntime-web 1.30 o superior.
- Carga directa desde múltiples lenguajes: Python, C++, C#, transformadores.js.
- Dos precisiones intercambiables: `fp32` (referencia) y `fp16` (misma fidelidad reportada).
- No se documentan capacidades de generación de texto, tool calling, agentes, razonamiento multilingüe, visión general ni audio.

## Casos de uso

- Análisis de movimiento en aplicaciones web: cargando el grafo `fp16` con onnxruntime-web (WebGPU) 1.30 o superior se obtiene estimación de pose en cliente sin servidor, con 53 MB de pesos y 385 MB de memoria de proceso reportados en las pruebas del autor.
- Vídeo vigilancia y conteo de personas en CPU: el grafo `fp32` puede ejecutarse en CPU (i7-8700K en las mediciones) cuando no hay GPU disponible, a cambio de mayor consumo de memoria (539 MB).
- Integración en aplicaciones de escritorio en C++ o C#: al ser ONNX con pesos externos, basta un runtime estándar para incrustar la detección de keypoints en un binario nativo.
- Preprocesado en pipelines de visión por computador: usar el modelo como etapa de extracción de keypoints antes de clasificadores de gestos, ergonomía o rehabilitación, aprovechando la salida fidelidad 1.000 respecto a float32 del `fp16`.
- Prototipado en transformadores.js: el modelo puede cargarse en entornos JavaScript/Node sin Python, lo que simplifica demos y notebooks interactivas.
- Evaluación comparativa de precisión de exportaciones: al publicar `fp32` y `fp16` con métricas de fidelidad y memoria, sirve como referencia para validar cuantizaciones propias del mismo modelo en producción.

## Benchmarks y rendimiento

La model card no publica resultados de benchmarks estándar (COCO mAP, precisión de keypoints, etc.). Solo aporta métricas de despliegue medidas en un RTX 4070 Ti (12 GB) con un Intel i7-8700K y ONNX Runtime 1.29:

| Precisión | Tamaño | Ejecución | Fidelidad a float32 | Velocidad | Memoria de proceso |
|---|---|---|---|---|---|
| `fp32` | 105 MB | GPU, CPU, WebGPU, WASM | referencia | 36,0 imágenes/s (GPU) | 539 MB |
| `fp16` | 53 MB | GPU, CPU, WebGPU, WASM | 1.000 (100,00 % en `coco-pose`) | 35,5 imágenes/s (GPU) | 385 MB |

No se han publicado resultados de benchmarks de precisión o mAP en la información disponible.

## Requisitos de hardware

- VRAM/memoria de proceso: 539 MB en `fp32` y 385 MB en `fp16` en carga ligera según el autor; lotes mayores o el pool de memoria por defecto de ONNX Runtime incrementan el consumo.
- GPU recomendadas: el autor valida un RTX 4070 Ti (12 GB) con CUDA; no se documentan otras GPU.
- Cabe en GPU de consumo: sí, la medición se realizó en una GPU consumer de 12 GB; el tamaño de pesos (105 MB / 53 MB) permite teóricamente tarjetas con mucha menos VRAM, aunque no hay mediciones publicadas.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#), onnxruntime-web 1.30+ con WebGPU o WASM, transformadores.js.
- Latencia y throughput: 36,0 imágenes/s en GPU para `fp32` y 35,5 imágenes/s para `fp16`; no hay datos de latencia por imagen ni de throughput en CPU.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/yolo26l-pose-ONNX` | 105 MB (`fp32`) / 53 MB (`fp16`) | no aplica | 36,0 imágenes/s GPU (`fp32`), 35,5 (`fp16`) | AGPL-3.0 | ONNX en Hugging Face |
| `yolo26l-pose.pt` (Ultralytics) | no disponible | no aplica | no disponible | AGPL-3.0 | Releases de Ultralytics (PyTorch) |

No se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- La model card no describe sesgos, dominios de entrenamiento ni cobertura de poblaciones; no hay información sobre sesgos conocidos.
- No hay resultados de precisión (mAP, OKS) publicados: el autor reporta fidelidad respecto a float32, no calidad absoluta del detector.
- El modelo solo realiza detección de keypoints; no soporta texto, razonamiento ni otras modalidades.
- Licencia AGPL-3.0: uso comercial posible, pero con obligaciones de copyleft que afectan a software derivado y servicios en red; hay que evaluar su compatibilidad antes de integrarlo en productos propietarios.
- En navegador, usar la importación `onnxruntime-web/webgpu` (1.30+) y no la importación antigua de onnxruntime-web, que produce salidas incorrectas en algunos grafos `fp16`.
- Los pesos externos (`*.onnx_data`) deben distribuirse junto al grafo; no son ficheros autónomos.
- Las mediciones de memoria y velocidad provienen de un único equipo (RTX 4070 Ti, i7-8700K, ONNX Runtime 1.29) y no se garantizan en otros entornos.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26l-pose-ONNX
- Pesos originales de Ultralytics: https://github.com/ultralytics/assets/releases/latest/download/yolo26l-pose.pt
- Repositorio de assets de Ultralytics: https://github.com/ultralytics/assets/releases/latest
- ONNX Runtime (runtime compatible): no se proporciona enlace en la información disponible.
