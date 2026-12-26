# perennialtech/comic-text-and-bubble-detector-onnx

## Resumen

`perennialtech/comic-text-and-bubble-detector-onnx` es una exportación a ONNX del modelo de detección de objetos `ogkalu/comic-text-and-bubble-detector`, basado en la arquitectura RT-DETR v2 (`RTDetrV2ForObjectDetection`). Su función es localizar globos de diálogo y texto en páginas de cómic y manga, distinguiendo tres clases: `bubble`, `text_bubble` y `text_free`. El modelo ha sido preparado por perennialtech para su uso en Koharu, una herramienta de procesado de manga, con soporte tanto de ONNX Runtime (CPU/CUDA) como de TensorRT-RTX.

La relevancia de esta ficha radica en que se distribuye en formato ONNX listo para producción, con un grafo FP32 y otro FP16 de precisión mixta, lo que simplifica el despliegue en pipelines de traducción automática de manga o digitalización de cómics sin depender del ecosistema Python de PyTorch. El repositorio ocupa aproximadamente 0,3 GB y se publica bajo licencia Apache 2.0.

No se dispone de información sobre el número de parámetros, la longitud de contexto (no aplica a un detector) ni los idiomas soportados, ya que se trata de un modelo de visión por computador y no de un modelo de lenguaje.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RT-DETR v2 (`RTDetrV2ForObjectDetection`) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de detección de objetos) |
| Tipos de cuantizacion | FP32 y FP16 (precisión mixta fuertemente tipada) |
| Idiomas soportados | no disponible (modelo visual, independiente del idioma) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (`comic-text-and-bubble-detector.onnx` FP32 y `comic-text-and-bubble-detector-fp16.onnx` FP16) |

Interfaz de entrada y salida del grafo ONNX:

| Tensor | Direccion | Forma | Tipo | Descripcion |
|---|---|---|---|---|
| `pixel_values` | Entrada | `[1, 3, 640, 640]` | `float32` | RGB planar redimensionado a 640x640, escalado a `[0, 1]` sin normalización media/desviación |
| `logits` | Salida | `[1, 300, 3]` | `float32` | Logits de clase (`0`: `bubble`, `1`: `text_bubble`, `2`: `text_free`) |
| `pred_boxes` | Salida | `[1, 300, 4]` | `float32` | Cajas normalizadas `(cx, cy, w, h)` en `[0, 1]` |

## Arquitectura y entrenamiento

El modelo subyacente es RT-DETR v2, un detector de objetos end-to-end basado en transformer que elimina la necesidad de supresión de no máximos (NMS) mediante consultas de objeto aprendidas y un decodificador transformer. La arquitectura emplea un backbone convolucional para extraer características y un decodificador con atención para producir directamente un conjunto fijo de 300 detecciones con sus clases y cajas normalizadas.

La exportación a ONNX se realizó con `transformers` (`RTDetrV2ForObjectDetection`) a partir del checkpoint `ogkalu/comic-text-and-bubble-detector` (commit `16e8a622f91fabc6b5b65c96d32d1183f8843546`). La variante FP16 es de precisión mixta fuertemente tipada: usa FP16 en `Conv` y `MatMul`, pero mantiene FP32 en `LayerNormalization`, `GridSample`, `Sigmoid` y las entradas/salidas para preservar la estabilidad numérica. No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset ni si se aplicaron técnicas de ajuste fino adicionales.

## Capacidades

- Detección de objetos en páginas de cómic y manga con tres clases: globos (`bubble`), texto dentro de globo (`text_bubble`) y texto libre fuera de globo (`text_free`).
- Producción de hasta 300 detecciones por imagen con cajas normalizadas y logits de clase.
- Ejecución en ONNX Runtime (CPU y CUDA) y en TensorRT-RTX mediante el grafo FP16.
- Integración con Koharu, herramienta de procesado de manga de perennialtech.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües, al no ser un modelo de lenguaje.
- No dispone de modo de razonamiento ni de etiquetas think.

## Casos de uso

- Traducción automática de manga: el detector localiza globos y texto para que un pipeline posterior aplique OCR y traducción únicamente en las regiones relevantes, reduciendo falsos positivos y coste computacional.
- Digitalización de cómics escaneados: permite segmentar globos de diálogo y texto suelto para reconstruir capas editables o generar versiones accesibles.
- Reentintado y limpieza de páginas: al conocer las cajas de texto y globos, se pueden enmascarar y reconstruir esas regiones antes de reescribir el texto traducido.
- Indexación y búsqueda de contenido: extraer las regiones de texto permite construir índices de diálogos para búsqueda dentro de una colección de cómics.
- Control de calidad editorial: detectar globos y texto en páginas nuevas para verificar que no quedan textos sin localizar o mal colocados antes de maquetar.
- Despliegue en aplicaciones de escritorio o servidor ligero: el formato ONNX con variante FP16 permite ejecutar la detección en CPU o en GPU consumer con TensorRT-RTX sin cargar PyTorch.
- Automatización de flujos de fansub: integrar el detector en un pipeline de OCR y traducción para procesar capítulos completos de forma por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio ocupa 0,3 GB, por lo que la inferencia en FP32 o FP16 debería caber holgadamente en GPUs consumer, aunque no se confirma el consumo exacto.
- GPU recomendadas: no disponible; el modelo está pensado para ONNX Runtime (CPU/CUDA) y TensorRT-RTX, lo que sugiere compatibilidad con GPUs NVIDIA con soporte de TensorRT.
- Cabe en GPU consumer: previsiblemente sí, dado el tamaño del repositorio, aunque no se especifica el modelo mínimo.
- Opciones de despliegue: ONNX Runtime (CPU y CUDA) y TensorRT-RTX.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia, el modelo base `ogkalu/comic-text-and-bubble-detector` es la alternativa directa en formato PyTorch/transformers, mientras que esta versión ONNX está optimizada para despliegue en runtime sin dependencia de PyTorch.

| Modelo | Formato | Licencia | Contexto | Notas |
|---|---|---|---|---|
| `perennialtech/comic-text-and-bubble-detector-onnx` | ONNX (FP32/FP16) | Apache 2.0 | no aplica | Exportación para ONNX Runtime y TensorRT-RTX |
| `ogkalu/comic-text-and-bubble-detector` | PyTorch/transformers | Apache 2.0 | no aplica | Modelo base original |
| Otros detectores de cómic | no disponible | no disponible | no aplica | no disponible |

## Limitaciones y advertencias

- No se dispone de información sobre sesgos del modelo; al estar entrenado sobre cómics y manga, puede tener un rendimiento desigual según el estilo artístico o el idioma del texto.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero sí puede producir detecciones falsas o cajas imprecisas en páginas con fondos complejos.
- El modelo está especializado en globos y texto de cómic; no debe esperarse un buen rendimiento en documentos generales o escenas naturales.
- La entrada debe prepararse exactamente como se indica: RGB redimensionado a 640x640 y escalado a `[0, 1]` sin normalización media/desviación; un preprocesado incorrecto degradará las detecciones.
- La variante FP16 usa precisión mixta fuertemente tipada; su comportamiento puede diferir ligeramente de la FP32 en casos límite.
- La licencia Apache 2.0 permite uso comercial, pero se deben respetar las atribuciones del modelo base y de `transformers` incluidas en `NOTICE`.
- No se especifican requisitos mínimos de hardware ni latencias, por lo que conviene validar el rendimiento en el entorno de despliegue objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/perennialtech/comic-text-and-bubble-detector-onnx
- Modelo base: https://huggingface.co/ogkalu/comic-text-and-bubble-detector
- Repositorio Koharu: https://github.com/perennialtech/koharu
