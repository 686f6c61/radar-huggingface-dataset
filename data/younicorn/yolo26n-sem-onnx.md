# Younicorn/yolo26n-sem-ONNX

## Resumen

Younicorn/yolo26n-sem-ONNX es una conversión a formato ONNX del modelo YOLO26n-sem, un modelo de la familia YOLO (Ultralytics) orientado a tareas de segmentación semántica (el sufijo "sem" así lo indica). El repositorio publica los grafos ONNX en dos precisiones (fp32 y fp16), junto con los pesos externos necesarios para su carga. El autor del artefacto es el usuario de Hugging Face Younicorn, mientras que el modelo original procede del repositorio oficial de assets de Ultralytics.

El interés de esta publicación es práctico: permite ejecutar el modelo en cualquier runtime compatible con ONNX (ONNX Runtime en Python, C++, C#, o vía transformers.js en el navegador) sin depender del ecosistema PyTorch ni del paquete ultralytics. Al incluir la variante fp32 como referencia y la fp16 como alternativa más ligera, el repositorio facilita el despliegue en CPU, GPU y WebGPU.

La información disponible es escasa: el repositorio ocupa 0.0 GB según los metadatos, no declara pipeline, no especifica idiomas (es un modelo de visión, por lo que el dato no aplica realmente) y no incluye resultados de benchmarks más allá de las métricas de fidelidad y velocidad declaradas por el autor. La licencia AGPL-3.0 condiciona fuertemente su uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | YOLO26n-sem (red neuronal convolucional de detección/segmentación, familia Ultralytics YOLO) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión) |
| Tipos de cuantización | fp32 y fp16 (grafos ONNX); el autor menciona que las variantes mxfp4, fp8 e int16 fueron descartadas por pérdida de calidad |
| Idiomas soportados | no disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo subyacente es YOLO26n-sem, un modelo de la familia YOLO de Ultralytics especializado en segmentación semántica. Se trata de una arquitectura convolucional (CNN) de una sola etapa, típica de la familia YOLO, optimizada para inferencia rápida. La variante "n" corresponde al tamaño nano de la familia, lo que explica el reducido tamaño del grafo (7 MB en fp32, 4 MB en fp16).

No se dispone de información sobre el dataset de entrenamiento, el número de tokens (no aplica), ni sobre procesos de RLHF/DPO (no aplican a un modelo de visión). La model card no detalla innovaciones técnicas del entrenamiento original; únicamente describe el proceso de conversión a ONNX y las métricas de fidelidad de las precisiones publicadas. Las variantes que perdieron calidad fueron eliminadas del repositorio, lo que indica un proceso de validación por parte del autor.

## Capacidades

- Segmentación semántica de imágenes (tarea principal del modelo "sem").
- Inferencia en CPU, GPU y WebGPU gracias al formato ONNX.
- Ejecución multiplataforma mediante ONNX Runtime (Python, C++, C#, transformers.js).
- Dos niveles de precisión: fp32 (referencia) y fp16 (mayor velocidad y menor uso de VRAM).
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo (no aplican a un modelo de visión).
- No se declaran capacidades de visión más allá de la segmentación semántica (sin detección de objetos, OCR ni captioning documentados).

## Casos de uso

- Segmentación semántica en pipelines de visión por computador: el grafo ONNX fp32 puede cargarse directamente con ONNX Runtime en Python para etiquetar píxeles por clase en imágenes de producción, sin necesidad de instalar PyTorch.
- Despliegue en el navegador: la variante fp16, ejecutable en WebGPU, permite realizar segmentación semántica en el cliente mediante transformers.js, reduciendo la carga del servidor y la latencia de red.
- Procesamiento en dispositivos de borde (edge): el reducido tamaño del grafo (4-7 MB) y la posibilidad de ejecución en CPU lo hacen adecuado para dispositivos con recursos limitados donde no cabe un runtime de PyTorch completo.
- Integración en aplicaciones .NET o C++: al ser ONNX, puede embeberse en aplicaciones de escritorio o servicios nativos mediante ONNX Runtime C# o C++ API.
- Prototipado rápido de tareas de segmentación: el grafo fp32 sirve como referencia para validar resultados antes de pasar a la variante fp16 en producción.
- Automatización de análisis de imágenes en lotes: con una velocidad declarada de ~56 items/s en una RTX 4070 Ti, es viable procesar lotes moderados de imágenes en tareas de segmentación semántica offline.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad y velocidad medidas en una NVIDIA RTX 4070 Ti (12 GB) con ONNX Runtime 1.29 (CUDA salvo indicación CPU):

| Precisión | Tamaño | Calidad | Velocidad | VRAM |
|---|---|---|---|---|
| fp32 | 7 MB | referencia | 55.9 items/s | no disponible |
| fp16 | 4 MB | fidelidad 99.85 % (coseno vs fp32, coco-sem) | 56.7 items/s | 401 MB |

No se han publicado resultados de benchmarks estándar (mAP, IoU, etc.) en la información disponible. Las cifras anteriores son medidas del autor sobre su propio hardware y no comparan con otros modelos.

## Requisitos de hardware

- VRAM estimada: 401 MB para la variante fp16 (medido en RTX 4070 Ti); fp32 no declara VRAM medida.
- GPU recomendadas: cualquier GPU compatible con CUDA para ONNX Runtime; el autor midió en una RTX 4070 Ti.
- Cabe en GPU de consumo: sí, dado el reducido tamaño (4-7 MB de pesos) y los 401 MB de VRAM medidos para fp16.
- Opciones de despliegue: ONNX Runtime (Python, C++, C#, WebGPU), transformers.js.
- Latencia y throughput: ~55.9 items/s en fp32 y ~56.7 items/s en fp16 sobre RTX 4070 Ti, según el autor.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Younicorn/yolo26n-sem-ONNX | no disponible | no aplica | ~56 items/s en RTX 4070 Ti (fp16) | AGPL-3.0 | Hugging Face (ONNX) |
| YOLO26n-sem (original, Ultralytics) | no disponible | no aplica | no disponible en esta ficha | AGPL-3.0 | GitHub Ultralytics (PyTorch) |
| Otras variantes YOLO de segmentación | no disponible | no aplica | no disponible | AGPL-3.0 (Ultralytics) | Hugging Face / GitHub |

No se dispone de datos de benchmarks comparativos con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- La licencia AGPL-3.0 es copyleft fuerte: cualquier uso en red o distribución del software derivado obliga a liberar el código fuente bajo la misma licencia, lo que puede ser incompatible con productos comerciales cerrados.
- El modelo es de segmentación semántica; no se documentan capacidades de detección de objetos, OCR ni otras tareas de visión.
- No se dispone de información sobre sesgos del modelo, ya que no se detalla el dataset de entrenamiento.
- Riesgo de alucinación no aplica (modelo de visión), pero sí existe riesgo de errores de segmentación en dominios no representados en el entrenamiento.
- El repositorio tiene 15 descargas y 0 likes, lo que indica escasa validación por parte de la comunidad.
- Los metadatos indican un tamaño de repo de 0.0 GB, lo que puede ser un error de redondeo o indicar que los pesos externos no están incluidos en el cómputo; conviene verificar la integridad de los archivos `*.onnx_data` antes de usarlo en producción.
- No se declaran idiomas (no aplica) ni pipeline en los metadatos, lo que dificulta la integración automática en herramientas que dependen de esos campos.

## Enlaces

- Hugging Face: https://huggingface.co/Younicorn/yolo26n-sem-ONNX
- Modelo original (assets Ultralytics): https://github.com/ultralytics/assets/releases/latest/download/yolo26n-sem.pt
- Repositorio Ultralytics: https://github.com/ultralytics
