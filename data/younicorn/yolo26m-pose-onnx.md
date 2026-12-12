# Younicorn/yolo26m-pose-ONNX

## Resumen

yolo26m-pose-ONNX es una conversión a formato ONNX del modelo yolo26m-pose, un modelo de estimación de pose (pose estimation) de la familia YOLO publicada por Ultralytics. El repositorio, mantenido por el usuario Younicorn, no entrena ni modifica el modelo original: su aportación es empaquetar los grafos ONNX en dos precisiones listas para inferencia con ONNX Runtime en Python, C++, C#, o transformers.js, con pesos externos adjuntos (`*.onnx_data`).

El modelo resuelve la detección de puntos clave (keypoints) sobre personas en imágenes: detecta las personas y localiza sus articulaciones (hombros, codos, muñecas, caderas, rodillas, tobillos, etc.) en una sola pasada. Es relevante para desarrolladores que necesitan integrar estimación de pose en aplicaciones multiplataforma sin depender del ecosistema PyTorch, ya que los grafos ONNX se cargan directamente con ONNX Runtime.

El repositorio es de tamaño reducido (0,1 GB) y ofrece dos precisiones: `fp16` (44 MB, fidelidad 100,00 % respecto al grafo float32 de referencia) y `yd-q8mf16` (23 MB, 8,4 bits de media, fidelidad 99,17 %). No se dispone de información sobre el pipeline de Hugging Face ni sobre los idiomas, y la licencia es AGPL-3.0, heredada del modelo original de Ultralytics.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO (familia Ultralytics), modelo de estimación de pose; topología exacta no disponible |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | `fp16` (float16), `yd-q8mf16` (Youni Dynamic, 8,4 bits de media, cómputo float16) |
| Idiomas soportados | no disponible (no aplica, modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo original más allá de su pertenencia a la familia YOLO de Ultralytics y de su tarea (pose estimation). Se desconoce el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o imágenes vistas, y si hubo fases de ajuste fino específicas. El repositorio no documenta el proceso de entrenamiento: solo distribuye los grafos ONNX derivados del checkpoint `yolo26m-pose.pt` publicado en los assets de Ultralytics.

La innovación técnica del repositorio es el empaquetado multi-precisión: cada componente se publica como `onnx/{component}_{precision}.onnx` con sus pesos externos al lado. La precisión `yd-q8mf16` corresponde a "Youni Dynamic", una cuantización dinámica de 8,4 bits de media con cómputo en float16; el autor indica que las variantes que perdían calidad fueron eliminadas y no se listan. Los grafos float32 de referencia no se publican. No se documentan técnicas como decodificación especulativa ni atención lineal, propias de modelos de lenguaje y no aplicables aquí.

## Capacidades

- Estimación de pose sobre personas: detección de personas y localización de keypoints en una sola pasada.
- Evaluación reportada sobre el dataset coco-pose (métrica de fidelidad respecto al grafo float32).
- Inferencia multiplataforma vía ONNX Runtime: Python, C++, C#, transformers.js.
- Ejecución en GPU, CPU y WebAssembly; WebGPU disponible cuando ningún MatMul está a 8 bits.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- No dispone de capacidades multilingües, visión general, audio ni modo de razonamiento (thinking mode).

## Casos de uso

- Análisis deportivo: estimar la postura de atletas en vídeo o imágenes para calcular ángulos articulares y detectar errores de técnica, usando la precisión `fp16` en GPU para maximizar el rendimiento (43,5 items/s medidos).
- Aplicaciones web de fitness en el navegador: cargar el grafo `yd-q8mf16` con transformers.js y WebGPU/WebAssembly para dar retroalimentación postural en tiempo real sin backend.
- Monitorización de ergonomía en puestos de trabajo: procesar capturas de cámara para detectar posturas de riesgo, desplegando el modelo en CPU con la variante cuantizada de 23 MB.
- Edición y efectos de vídeo: integrar la estimación de keypoints en pipelines de postproducción para seguimiento de articulaciones y aplicación de efectos, aprovechando la carga directa del grafo ONNX desde C++.
- Robótica e interacción humano-máquina: usar los keypoints como señal de entrada para sistemas de captura de movimiento de bajo coste, con inferencia en GPU consumer.
- Aplicaciones móviles o embebidas: el tamaño reducido (23 MB en `yd-q8mf16`) y el consumo de VRAM medido (427 MB) permiten desplegar el modelo en entornos con recursos limitados mediante ONNX Runtime.
- Investigación en visión por computador: usar los grafos como referencia reproducible para comparar precisión y velocidad entre `fp16` y la cuantización dinámica.

## Benchmarks y rendimiento

Los datos publicados por el autor miden fidelidad respecto al grafo float32, velocidad y VRAM sobre una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA (salvo precisiones solo-CPU). No se publican métricas absolutas de precisión (mAP, OKS) sobre coco-pose.

| Precisión | Tamaño | Ejecución | Calidad (fidelidad a float32, coco-pose) | Velocidad | VRAM |
|---|---|---|---|---|---|
| `fp16` | 44 MB | GPU, WebGPU | 100,00 % | 43,5 items/s | 475 MB |
| `yd-q8mf16` | 23 MB | GPU, CPU, wasm | 99,17 % | 40,6 items/s | 427 MB |

No se han publicado resultados de benchmarks absolutos (mAP, OKS) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 475 MB para `fp16` y 427 MB para `yd-q8mf16` (medidos en RTX 4070 Ti con los datasets de evaluación).
- GPU recomendadas: cualquier GPU compatible con ONNX Runtime CUDA; el autor midió en una RTX 4070 Ti de 12 GB. No se documentan pruebas en A100 o H100.
- Cabe holgadamente en GPU consumer: con menos de 0,5 GB de VRAM, cualquier GPU moderna con soporte CUDA o WebGPU es suficiente.
- Opciones de despliegue: ONNX Runtime en Python, C++, C#, transformers.js; ejecución en GPU, CPU y WebAssembly.
- Latencia y throughput: 43,5 items/s (`fp16`) y 40,6 items/s (`yd-q8mf16`) como medias sobre los datasets, en la configuración indicada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones de modelos alternativos en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. Como referencia cualitativa, este repositorio se posiciona frente a otras distribuciones ONNX de modelos de pose de la familia YOLO por su empaquetado multi-precisión con pesos externos y por la cuantización dinámica `yd-q8mf16`, pero no se aportan cifras comparativas con alternativas concretas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26m-pose-ONNX | no disponible | no aplica | 43,5 items/s (`fp16`, RTX 4070 Ti) | AGPL-3.0 | Hugging Face |
| Alternativas | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: el uso comercial en servicios en red puede obligar a liberar el código fuente de la aplicación que lo integra. Es un caveat crítico para producción.
- El modelo original pertenece a Ultralytics; los términos de licencia y posibles restricciones adicionales del proyecto deben verificarse en su repositorio.
- No se publican métricas absolutas de precisión (mAP, OKS): la "fidelidad" del 99,17 % de `yd-q8mf16` mide similitud respecto al grafo float32, no la calidad real de la estimación de pose.
- Los grafos float32 de referencia no se publican, lo que dificulta la reproducibilidad de las mediciones de fidelidad.
- Solo se documentan dos precisiones; las variantes que perdían calidad fueron eliminadas, por lo que no hay opciones intermedias.
- El rendimiento medido corresponde a una única GPU (RTX 4070 Ti) y a ONNX Runtime 1.29; no hay datos para otras GPU, CPU o WebAssembly.
- No hay información sobre sesgos del dataset de entrenamiento ni sobre el rendimiento en grupos demográficos diversos, un riesgo conocido en modelos de pose.
- No se documentan limitaciones de idioma ni de contexto (no aplican a un modelo de visión).
- El repositorio tiene 0 descargas y 0 likes, y no se ha validado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26m-pose-ONNX
- Checkpoint original: https://github.com/ultralytics/assets/releases/latest/download/yolo26m-pose.pt
- Repositorio de Ultralytics: https://github.com/ultralytics
