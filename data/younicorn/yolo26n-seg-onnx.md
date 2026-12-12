# Younicorn/yolo26n-seg-ONNX

## Resumen

yolo26n-seg-ONNX es una conversión a formato ONNX del modelo de segmentación de instancias yolo26n-seg, publicado por el usuario Younicorn en Hugging Face. El modelo original procede de los assets oficiales de Ultralytics y pertenece a la familia YOLO, orientada a detección y segmentación de objetos en tiempo real. Esta versión empaqueta los grafos ONNX en distintas precisiones dentro de un único repositorio, con la nomenclatura `onnx/{component}_{precision}.onnx` y pesos externos adjuntos en ficheros `*.onnx_data`.

La relevancia de esta publicación es fundamentalmente práctica: permite cargar el modelo en cualquier runtime compatible con ONNX Runtime (Python, C++, C#, transformers.js) sin depender del ecosistema PyTorch ni del paquete `ultralytics`. Al tratarse de un modelo de la variante "n" (nano), está pensado para inferencia ligera y despliegue en entornos con recursos limitados, incluyendo GPU de consumo y aceleración web mediante WebGPU.

No obstante, la información publicada es muy escasa: el repositorio no incluye pipeline declarado, no especifica idiomas (no aplica, al ser un modelo de visión), el tamaño del repo figura como 0.0 GB y solo se documenta una precisión (`fp16`). La licencia es AGPL-3.0, heredada del modelo original de Ultralytics.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de visión de la familia YOLO, tarea de segmentación de instancias) |
| Parametros totales | no disponible (variante nano; cifra exacta no publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | fp16 (float16 en pesos y cómputo); otras precisiones no publicadas |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo más allá de identificarlo como la conversión ONNX de `yolo26n-seg.pt`, procedente de los assets oficiales de Ultralytics. Se trata, por tanto, de un modelo de la familia YOLO dedicado a segmentación de instancias (la variante `-seg`), en su tamaño nano (`n`). No se aportan datos sobre el número de parámetros, la composición del dataset de entrenamiento, el número de tokens o imágenes vistas, ni sobre si hubo fases de ajuste fino posteriores.

La innovación técnica documentada se limita al proceso de exportación: se generan grafos ONNX con pesos externos para cada precisión, y las variantes que perdían calidad fueron descartadas y no se listan. Los grafos en float32 se emplean como referencia para construir el resto, pero no se publican. No hay información sobre técnicas de decodificación, atención u optimizaciones de inferencia específicas más allá del propio formato ONNX.

## Capacidades

- Segmentación de instancias: genera máscaras por objeto además de las cajas delimitadoras, según la tarea propia de la variante `-seg`.
- Detección de objetos: al ser un modelo YOLO de segmentación, produce detecciones con clases y confianzas asociadas.
- Inferencia multiplataforma: los grafos ONNX se cargan directamente en cualquier programa con ONNX Runtime (Python, C++, C#, transformers.js).
- Aceleración por hardware: la precisión `fp16` está pensada para GPU y WebGPU.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-step ni procesamiento de lenguaje, por tratarse de un modelo de visión.
- No se documentan capacidades multilingües (no aplica).

## Casos de uso

- Segmentación en tiempo real en aplicaciones de escritorio: el grafo `fp16` puede cargarse con ONNX Runtime en C++ o C# para separar objetos en vídeo con baja latencia, aprovechando su tamaño reducido (6 MB) y su consumo de VRAM contenido (277 MB).
- Procesamiento en el navegador: mediante transformers.js y WebGPU, el modelo puede ejecutar segmentación de imágenes del lado del cliente sin enviar datos a un servidor, útil en aplicaciones de privacidad.
- Automatización de anotación de datasets: usar las máscaras generadas como preetiquetado para acelerar el etiquetado manual en proyectos de visión por computador.
- Control de calidad industrial: segmentar piezas o defectos en imágenes de línea de producción sobre GPU de consumo, dado el bajo requisito de VRAM.
- Análisis de imágenes médicas o científicas de baja complejidad: como paso de segmentación previo en pipelines de investigación, siempre que la licencia AGPL sea compatible con el uso previsto.
- Prototipado rápido multiplataforma: al no depender de PyTorch, permite integrar el modelo en sistemas embebidos o aplicaciones .NET donde el stack de Python no está disponible.
- Robótica y sistemas de percepción ligera: la variante nano y la precisión fp16 encajan en dispositivos con GPU modesta que necesitan segmentación a alta frecuencia.

## Benchmarks y rendimiento

Los únicos datos publicados en la model card son los de la precisión `fp16`, medidos en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 y CUDA:

| Precision | Tamano | Ejecuta en | Calidad | Velocidad | VRAM |
|---|---|---|---|---|---|
| `fp16` | 6 MB | GPU, WebGPU | vision coco-seg: fidelidad 91,73 % | 22,4 items/s | 277 MB |

La métrica de calidad es la fidelidad al grafo float32, definida como la similitud coseno de las salidas sobre entradas reales (1 = idéntico). No se publican resultados de mAP, máscaras IoU ni otras métricas estándar de segmentación frente al modelo original.

## Requisitos de hardware

- VRAM estimada: 277 MB para la precisión `fp16` (medido en RTX 4070 Ti).
- GPU recomendadas: cualquier GPU compatible con CUDA y ONNX Runtime; el modelo original se midió en una RTX 4070 Ti de 12 GB.
- Cabe holgadamente en GPU de consumo: el consumo de 277 MB permite ejecutarlo en tarjetas con 4 GB o menos de VRAM.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, con ejecución CUDA o CPU), transformers.js con WebGPU en el navegador. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Rendimiento: 22,4 items/s en RTX 4070 Ti con `fp16` y ONNX Runtime 1.29. No se publican datos de latencia por imagen ni throughput en CPU.

## Comparativa con modelos similares

No se dispone de información suficiente para establecer una comparativa rigurosa: la model card no publica parámetros totales, métricas de mAP ni resultados frente al modelo original de Ultralytics. Como referencia cualitativa, la familia YOLO incluye variantes de detección y segmentación en formatos ONNX comparables, pero no se aportan datos numéricos que permitan tabular una comparación fiable.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yolo26n-seg-ONNX | no disponible | no aplica | fidelidad 91,73 % (fp16) | AGPL-3.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Información muy escasa: no se publican parámetros, métricas estándar de segmentación (mAP, IoU) ni detalles del entrenamiento, lo que dificulta evaluar su calidad frente al modelo original.
- Solo se publica la precisión `fp16`; las variantes con pérdida de calidad fueron eliminadas, pero no se documenta el criterio exacto ni las métricas de las descartadas.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la medición de fidelidad ni comparar directamente.
- La fidelidad del 91,73 % respecto a float32 implica que las salidas no son idénticas al modelo de referencia; en aplicaciones sensibles a pequeñas variaciones en máscaras esto puede ser relevante.
- Licencia AGPL-3.0: impone obligaciones copyleft fuertes. El uso comercial en servicios en red puede requerir liberar el código fuente del servicio; conviene revisar con asesoría legal antes de producción.
- El repositorio figura con 0 descargas y 1 like, y el tamaño del repo aparece como 0.0 GB, lo que sugiere que los pesos pueden no estar efectivamente alojados o que la información está incompleta.
- No se documentan sesgos del modelo; al ser un modelo de visión entrenado sobre datasets tipo COCO, puede heredar los sesgos de dichos datasets (clases, contextos y demografía representados).
- Riesgo de alucinación no aplica en el sentido de lenguaje, pero sí existe riesgo de falsos positivos o máscaras imprecisas en objetos poco representados.
- No se especifica la fecha de creación real ni la versión del modelo original de Ultralytics (la fecha indicada, 2026-12-12, resulta anómala).

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26n-seg-ONNX
- Modelo original (assets de Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26n-seg.pt
- Repositorio de Ultralytics: https://github.com/ultralytics
- ONNX Runtime: https://onnxruntime.ai/
- transformers.js: https://github.com/huggingface/transformers.js
