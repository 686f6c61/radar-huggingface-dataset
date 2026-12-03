# timm/tinynext_t.in1k

## Resumen

TinyNeXt es una familia de transformers de visión híbridos diseñada específicamente para despliegue en TinyML y dispositivos edge. El modelo `tinynext_t.in1k` es la variante más pequeña de la familia, con tan solo 1,03 millones de parámetros y 0,3 GMACs, lo que lo sitúa en el rango de modelos que pueden ejecutarse en microcontroladores y hardware de muy baja potencia. Lo desarrollan los autores del artículo "An Efficient Hybrid Vision Transformer for TinyML Applications", presentado en ICCV 2025, y el checkpoint oficial ha sido convertido al formato de `timm` por el equipo de PyTorch Image Models.

La innovación principal reside en su diseño macro adaptado a la profundidad: bloques convolucionales con residual invertido en las dos primeras etapas, bloques de atención en la tercera y bloques convolucionales con squeeze-and-excitation en la etapa final. Además, emplea Lean Single-Head Self-Attention para reducir las operaciones limitadas por memoria, un cuello de botella típico en hardware edge. Está entrenado en ImageNet-1k y alcanza un 71,5 % de top-1 con solo 1 M de parámetros, lo que lo hace relevante para tareas de clasificación y extracción de características en entornos con restricciones severas de cómputo y memoria.

El modelo se distribuye con licencia MIT, lo que facilita su uso comercial, y se integra en el ecosistema `timm` con soporte para clasificación, extracción de mapas de características multiescala y generación de embeddings de imagen.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Hybrid vision transformer (CNN + atención + SE) |
| Parámetros totales | 1.038.712 (1,03 M) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión, entrada 224x224) |
| Tipos de cuantización | No disponible (compatible con cuantización estándar de PyTorch/timm) |
| Idiomas soportados | No disponible (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

TinyNeXt emplea una arquitectura híbrida que combina bloques convolucionales y de atención en un diseño macro adaptado a cada etapa. Las dos primeras etapas usan bloques convolucionales con residual invertido (similares a los de MobileNetV2), la tercera etapa incorpora bloques de atención con Lean Single-Head Self-Attention, y la etapa final utiliza bloques convolucionales con squeeze-and-excitation. Esta combinación busca reducir las operaciones limitadas por memoria (memory-bound) que penalizan a los transformers en hardware edge, manteniendo la capacidad de modelado global de la atención en la etapa de mayor abstracción.

El modelo fue entrenado por los autores del artículo en ImageNet-1k (1,28 M de imágenes, 1.000 clases) y el checkpoint oficial fue convertido al layout de state-dict de `timm`. Con 224x224 de resolución de entrada, 0,3 GMACs y 4,1 M de activaciones, el modelo está optimizado para inferencia en dispositivos con recursos muy limitados. No se dispone de información detallada sobre el número exacto de tokens de entrenamiento ni sobre el uso de técnicas de RLHF o DPO (no aplicables a un modelo de clasificación de imágenes).

## Capacidades

- Clasificación de imágenes en ImageNet-1k (1.000 clases).
- Extracción de mapas de características multiescala mediante `features_only=True`, con salidas de 32x56x56, 64x28x28, 96x14x14 y 192x7x7.
- Generación de embeddings de imagen (eliminando la capa de clasificación con `num_classes=0`).
- Inferencia en dispositivos edge y TinyML gracias a su reducido tamaño (1,03 M de parámetros) y bajo coste computacional (0,3 GMACs).
- Integración nativa con `timm` para transformaciones de datos, carga de pesos y evaluación.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (es un modelo puramente visual).

## Casos de uso

- Clasificación de imágenes en microcontroladores: el modelo cabe en dispositivos con pocos cientos de KB de memoria y puede ejecutar inferencia en tiempo real para tareas como detección de objetos simples o clasificación de escenas en cámaras inteligentes de bajo consumo.
- Extracción de características para pipelines de visión: sus mapas de características multiescala (desde 56x56 hasta 7x7) sirven como backbone ligero para tareas downstream como detección, segmentación o seguimiento en sistemas embebidos.
- Embeddings de imagen para búsqueda visual: eliminando la cabeza de clasificación se obtienen representaciones compactas útiles para recuperación de imágenes por similitud en aplicaciones móviles o IoT.
- Control de calidad industrial en edge: clasificación de defectos en líneas de producción con cámaras conectadas a dispositivos de bajo coste, sin necesidad de enviar imágenes a la nube.
- Agricultura de precisión: clasificación de estados de cultivos o plagas desde drones o sensores remotos con hardware limitado.
- Wearables y dispositivos médicos portátiles: análisis de imágenes dermatológicas o de sensores ópticos en tiempo real con restricciones estrictas de energía y memoria.
- Prototipado rápido con `timm`: al integrarse en el ecosistema `timm`, permite comparar y sustituir backbones ligeros en experimentos de investigación sin cambiar el código de carga.

## Benchmarks y rendimiento

Resultados de validación en ImageNet-1k evaluados en `timm` (interpolación bicúbica, `crop_pct=0.875`):

| Modelo | Params (M) | Tamaño imagen | Top-1 | Top-5 |
|---|---:|---:|---:|---:|
| tinynext_t.in1k | 1,03 | 224 | 71,544 | 90,248 |
| tinynext_s.in1k | 1,31 | 224 | 72,706 | 90,928 |
| tinynext_m.in1k | 2,33 | 224 | 75,294 | 92,244 |

No se han publicado en la información disponible resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros), al tratarse de un modelo de clasificación de imágenes.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (1,03 M de parámetros ≈ 4 MB de pesos, más activaciones de 4,1 M). Cabe holgadamente en cualquier GPU consumer e incluso en memoria unificada de dispositivos móviles.
- GPU recomendadas: cualquier GPU moderna es suficiente; para edge se recomienda hardware con soporte para operaciones INT8 (Coral Edge TPU, Jetson Nano, Raspberry Pi con acelerador).
- Cabe en GPU consumer: sí, en cualquier GPU consumer (GTX 1050, RTX 2060, RTX 4090, etc.) e incluso en CPU y microcontroladores.
- Opciones de despliegue: `timm` + PyTorch (principal), exportación a ONNX, TorchScript, TFLite o ejecución con `timm` en CPU. Compatible con herramientas de cuantización estándar de PyTorch.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Dado su tamaño (0,3 GMACs), se espera latencia de milisegundos en CPU moderna y microsegundos en GPU, pero no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Params (M) | Contexto/Entrada | Top-1 ImageNet | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| tinynext_t.in1k | 1,03 | 224x224 | 71,544 | MIT | Hugging Face (timm) |
| tinynext_s.in1k | 1,31 | 224x224 | 72,706 | MIT | Hugging Face (timm) |
| tinynext_m.in1k | 2,33 | 224x224 | 75,294 | MIT | Hugging Face (timm) |
| MobileNetV3-Small (referencia) | ~2,5 | 224x224 | ~67,7 | Apache 2.0 | Amplia |

La comparativa con MobileNetV3-Small se incluye como referencia de categoría (modelos ligeros para edge), pero no se dispone de datos oficiales del artículo que comparen directamente TinyNeXt con otras familias en la información proporcionada. Los tres modelos de la familia TinyNeXt son las alternativas directas dentro del mismo ecosistema.

## Limitaciones y advertencias

- Modelo exclusivamente de visión: no procesa texto, audio ni otros modalidades, por lo que no es adecuado para tareas de lenguaje o multimodales.
- Entrenado únicamente en ImageNet-1k (1.000 clases genéricas): el rendimiento en dominios especializados (médico, industrial, satelital) requerirá fine-tuning.
- Riesgo de sesgos heredados de ImageNet-1k: el dataset contiene sesgos demográficos, geográficos y de representación que pueden reflejarse en las predicciones.
- Riesgo de alucinación en clasificación: como todo clasificador, puede asignar clases con alta confianza a imágenes fuera de distribución o ambiguas.
- Sin información sobre calibración de confianza ni sobre robustez ante ataques adversariales.
- Licencia MIT: permite uso comercial sin restricciones significativas, pero se recomienda citar el artículo original y el proyecto `timm`.
- No se han publicado datos sobre latencia, throughput ni consumo energético en hardware específico, lo que limita la planificación de producción sin pruebas propias.
- El tamaño del repo es 0,0 GB (probablemente redondeado); verificar que los pesos se descargan correctamente antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/timm/tinynext_t.in1k
- Repositorio original: https://github.com/yuffeenn/TinyNeXt
- Artículo ICCV 2025: https://doi.org/10.1109/ICCV51701.2025.01852
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Licencia MIT: https://opensource.org/license/mit
