# occurra/object_detection

## Resumen

`occurra/object_detection` es una colección de exportaciones ONNX de los modelos Ultralytics YOLOv11 en las configuraciones concretas que utiliza el agente `object_detection` de la herramienta occurra. No se trata de un modelo entrenado desde cero, sino de una redistribución de los checkpoints oficiales `yolo11n.pt` y `yolo11s.pt` reexportados a ONNX con distintas precisiones (FP16, FP8, INT8) y dos resoluciones de entrada (640x640 y 640x480), pensadas para despliegue en hardware Apple (CoreML/ANE) y NVIDIA (TensorRT).

El paquete cubre dos tamaños del detector: la variante nano (~5 MB) y la small (~19 MB), cada una con cuatro variantes de precisión y dos resoluciones, lo que da un total de archivos autocontenidos sin ficheros sidecar de datos externos. La variante `apple` es NMS-free, con batch estático 1 y entrada uint8, mientras que las variantes para NVIDIA incorporan la NMS embebida en el grafo o cuantización QDQ según el caso.

Su relevancia es operativa: simplifica el despliegue de detección de objetos en producción al ofrecer artefactos ONNX listos para TensorRT y CoreML con convenciones de nombres explícitas y sin dependencias de calibración externa. La limitación principal es la licencia AGPL-3.0 heredada de Ultralytics, que condiciona el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | YOLOv11 (detector de objetos de una etapa, CNN) |
| Parametros totales | no disponible (nano ~5 MB de pesos, small ~19 MB de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16, FP8 (TensorRT QDQ), INT8 (QDQ embebido), variante `apple` en FP16 con entrada uint8 |
| Idiomas soportados | no disponible (no aplica; modelo de visión) |
| Licencia | AGPL-3.0 |
| Formato de pesos | ONNX (autocontenidos, sin sidecars de datos externos) |

Resoluciones de entrada disponibles: 640x640 (cuadrada, usada en Apple y por defecto) y 640x480 (4:3, ~25% menos FLOPs que 640x640).

## Arquitectura y entrenamiento

La arquitectura subyacente es YOLOv11, un detector de objetos de una etapa basado en CNN con cabeza de detección que predice cajas y clases. Los checkpoints originales (`yolo11n.pt`, `yolo11s.pt`) se descargan del feed de releases de Ultralytics y se reexportan mediante el script `ai_agent_toolbox/agents/python/object_detection/scripts/main.py` de la caja de herramientas occurra. No se aporta información sobre el dataset de entrenamiento original, el número de tokens (no aplica) ni el proceso de optimización (RLHF/DPO no aplica en un detector).

Las innovaciones técnicas relevantes están en el proceso de exportación, no en el entrenamiento: la variante `apple` elimina la NMS del grafo y usa batch estático 1 con entrada uint8 para facilitar la ejecución en el Neural Engine de Apple; las variantes para NVIDIA incorporan la NMS en el grafo (`fp16`) o aplican cuantización QDQ (`fp8`, `int8`). En la variante INT8, las capas DFL y las últimas convoluciones de caja y clase del head permanecen en FP16, y no se requiere caché de calibración externa. La variante FP8 se selecciona en GPUs con compute capability 12.x (RTX 50, RTX PRO Blackwell).

## Capacidades

- Detección de objetos en imágenes con cajas delimitadoras y etiquetas de clase (pipeline `object-detection`).
- Inferencia optimizada para TensorRT (NVIDIA) y CoreML / Apple Neural Engine (variante `apple`).
- NMS embebida en el grafo para las variantes NVIDIA; NMS-free para la variante Apple.
- Entrada de resolución configurable leída directamente del grafo ONNX (`graph.input[0].type`), sin fichero de configuración sidecar.
- Cuantización lista para producción: FP16, FP8 e INT8 con QDQ embebido y sin caché de calibración externa.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un detector de visión, no un modelo de lenguaje).

## Casos de uso

- Detección de objetos en tiempo real en dispositivos Apple: usar `yolo11n_apple_640x640.onnx` con CoreML/ANE para tareas de visión en macOS o iOS, aprovechando la entrada uint8 y la ausencia de NMS en el grafo para minimizar la latencia en el Neural Engine.
- Vigilancia con cámaras 4:3 en GPUs NVIDIA: desplegar `yolo11s_int8_640x480.onnx` en RTX 40 o anteriores; la entrada 4:3 reduce ~25% los FLOPs frente a 640x640 y la cuantización INT8 con QDQ embebido evita gestionar cachés de calibración.
- Despliegue en GPUs Blackwell (RTX 50, RTX PRO): seleccionar `yolo11s_fp8_640x480.onnx` para aprovechar la cuantización FP8 vía TensorRT QDQ en compute capability 12.x.
- Pipelines de análisis de vídeo en servidores: integrar los ONNX en TensorRT Execution Provider para procesar flujos con NMS embebida, reduciendo el código de post-proceso en el host.
- Prototipado rápido de detección: usar la variante nano (~5 MB) para iterar en local antes de pasar a la small (~19 MB) cuando se requiera mayor precisión (a costa de 3–4× más lentitud).
- Aplicaciones de borde con recursos limitados: el tamaño reducido de los pesos nano permite incluirlos en contenedores o imágenes de dispositivo sin dependencias externas, al ser archivos ONNX autocontenidos.
- Integración en el agente `object_detection` de occurra: los nombres de archivo son informativos y el agente lee la forma de entrada del propio grafo, lo que simplifica el intercambio de variantes sin reconfiguración.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo indica de forma cualitativa que la variante `s` es 3–4× más lenta que la `n` con un mAP marginalmente mejor, y que la entrada 640x480 es mediblemente más rápida en TensorRT que 640x640, sin cifras concretas.

## Requisitos de hardware

- VRAM estimada: no disponible con cifras; los pesos son pequeños (nano ~5 MB, small ~19 MB), por lo que el consumo dominante será el de activaciones y buffers de TensorRT, no los pesos.
- GPU recomendadas: NVIDIA RTX 50 / RTX PRO Blackwell para la variante FP8; NVIDIA RTX 40 y anteriores para INT8; Apple Silicon (CoreML/ANE) para la variante `apple`.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU consumer moderna; la model card no aporta cifras de VRAM mínima.
- Opciones de despliegue: ONNX Runtime con TensorRT Execution Provider (NVIDIA) y CoreML Execution Provider (Apple); la librería declarada es `onnx`.
- Latencia y throughput: no disponibles con cifras; solo se indica comparativamente que 640x480 es más rápido que 640x640 en TensorRT y que `s` es 3–4× más lento que `n`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| occurra/object_detection (YOLOv11n/s ONNX) | ~5 MB / ~19 MB de pesos | no aplica | no disponible (sin benchmarks publicados) | AGPL-3.0 | Hugging Face |
| Ultralytics YOLOv11 (checkpoints originales `.pt`) | mismos pesos | no aplica | benchmarks en la documentación de Ultralytics (no incluidos aquí) | AGPL-3.0 | GitHub / releases de Ultralytics |
| Otros detectores ONNX de una etapa (p. ej. exportaciones YOLOv8) | variable | no aplica | no disponible | variable (AGPL-3.0 en la familia YOLO de Ultralytics) | Hugging Face / repositorios |

La comparativa se limita a la familia YOLO porque la información proporcionada no incluye datos de otros detectores; no se dispone de cifras de rendimiento para establecer comparaciones cuantitativas.

## Limitaciones y advertencias

- Licencia AGPL-3.0 heredada de Ultralytics: el uso comercial requiere una licencia empresarial separada de Ultralytics; la exportación a ONNX no cambia esta condición.
- No es un modelo entrenado por el autor: cualquier limitación de precisión o sesgo del YOLOv11 original se hereda sin cambios.
- No se documentan sesgos del dataset de entrenamiento original ni clases soportadas en la información disponible.
- Riesgo de falsos positivos y negativos inherente a un detector de una etapa; la variante nano prioriza velocidad sobre precisión (mAP marginalmente inferior a la small).
- La variante `apple` está restringida a batch estático 1 y entrada uint8; no es adecuada para lotes grandes.
- La variante FP8 solo es aplicable en compute capability 12.x; en GPUs anteriores debe usarse INT8 o FP16.
- No aplica a tareas de lenguaje, razonamiento ni generación de texto.
- Sin métricas de latencia ni VRAM publicadas: es necesario medir en el hardware objetivo antes de dimensionar producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/occurra/object_detection
- Repositorio Ultralytics: https://github.com/ultralytics/ultralytics
- Licencia AGPL-3.0 de Ultralytics: https://github.com/ultralytics/ultralytics/blob/main/LICENSE
