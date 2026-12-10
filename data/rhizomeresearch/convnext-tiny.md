# RhizomeResearch/convnext-tiny

## Resumen

convnext-tiny es una conversión a JAX/Equinox de los pesos ConvNeXt-Tiny originalmente publicados por Meta AI Research y distribuidos a través de la librería timm (PyTorch Image Models) de Ross Wightman. El repositorio, mantenido por RhizomeResearch, forma parte del ecosistema Meristax, una librería de modelos multimodales escrita en JAX y Equinox. El modelo resuelve el problema de clasificación de imágenes sobre ImageNet-1k y su relevancia radica en ofrecer una implementación nativa en JAX de una arquitectura convolucional moderna, algo poco frecuente en el ecosistema, ya que la mayoría de los pesos publicados están en PyTorch.

ConvNeXt es una red puramente convolucional que moderniza el diseño de ResNet incorporando decisiones de diseño propias de los Vision Transformers: convoluciones depthwise de kernel grande (7x7), bottlenecks invertidos, normalización LayerNorm y activación GELU. Con 28,58 millones de parámetros, ConvNeXt-Tiny compite con Transformers de tamaño similar en clasificación de imágenes manteniendo la eficiencia de las convoluciones. Esta conversión concreta está pensada para investigadores que trabajan en JAX y necesitan un backbone de visión preentrenado sin salir de ese stack.

El checkpoint se distribuye en safetensors con el layout de parámetros de Meristax y ha sido validado contra la implementación upstream con un error absoluto máximo de 1,37e-06, lo que garantiza equivalencia numérica práctica. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura, estilo transformerizado) |
| Parametros totales | 28.589.128 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imágenes) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, precision original) |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Resolucion de entrada | 224x224 (estándar de ImageNet-1k en timm) |
| Numero de clases | 1000 (ImageNet-1k) |
| Framework | JAX + Equinox (librería Meristax) |
| Tamano del repo | 0,1 GB (114,4 MB de pesos) |
| Modelo base | timm/convnext_tiny.fb_in1k |

## Arquitectura y entrenamiento

ConvNeXt-Tiny es una red convolucional que adopta el paradigma de "modernización" propuesto en el paper "A ConvNet for the 2020s" (Liu et al., CVPR 2022). La arquitectura parte de un ResNet-50 y aplica progresivamente decisiones de diseño de los Vision Transformers: ratio de expansión de 4 en los bloques (bottleneck invertido), convoluciones depthwise de 7x7, uso de LayerNorm en lugar de BatchNorm, activación GELU en lugar de ReLU, menos capas de normalización y una etapa de downsampling separada con convolución 2x2. El resultado es una red convolucional que iguala o supera a Swin Transformer en ImageNet con un coste computacional comparable.

Los pesos de este repositorio provienen de `timm/convnext_tiny.fb_in1k` en la revisión `b43a6303c9fcf176d2d707478a128c2c91e93528`, es decir, el modelo entrenado por Facebook (Meta) sobre ImageNet-1k. El proceso de conversión pasó por un archivo de Equimo 2.1.0 y se validó comparando las salidas con la implementación upstream de PyTorch: el error absoluto máximo fue de 1,37e-06 y el error absoluto medio de 2,85e-07, lo que confirma que la conversión preserva el comportamiento numérico. No se dispone de información sobre el número exacto de tokens (imágenes) de entrenamiento ni sobre el uso de técnicas de aumento de datos específicas más allá de las estándar de timm.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k (perro, gato, coche, etc.).
- Extracción de características visuales como backbone convolucional para tareas downstream (detección, segmentación, retrieval).
- Inferencia en JAX con compilación JIT mediante `jax.jit` y vectorización de lotes con `jax.vmap`.
- Carga de pesos con verificación de integridad SHA-256 de cada archivo descargado.
- Soporte de precisión alternativa (`dtype=`) y carga directa en acelerador (`device=`).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingües: es exclusivamente un modelo de visión.
- No dispone de modo thinking, visión generativa, audio ni generación de texto.

## Casos de uso

- Clasificación de imágenes en producción con JAX: el modelo se integra en pipelines de inferencia escritos en JAX/Equinox sin necesidad de un puente a PyTorch, lo que simplifica el despliegue en entornos que ya usan ese stack (por ejemplo, TPU o GPUs con XLA).
- Backbone para fine-tuning en tareas de visión específicas: al ser un ConvNeXt-Tiny preentrenado en ImageNet-1k, sirve como inicialización para clasificación de dominios concretos (radiología, inspección industrial, satélite) sustituyendo la cabeza de 1000 clases.
- Extracción de embeddings visuales para búsqueda por similitud: las características de las capas intermedias o finales pueden usarse para construir índices vectoriales de imágenes en sistemas de recuperación visual.
- Preprocesado en pipelines multimodales de Meristax: al formar parte de una librería de modelos multimodales, puede actuar como codificador visual en arquitecturas que combinen visión y otras modalidades dentro del mismo framework.
- Prototipado e investigación en JAX: investigadores que comparan arquitecturas convolucionales frente a Transformers pueden usar este checkpoint como baseline reproducible sin depender de PyTorch.
- Validación de conversiones y reproducibilidad: el repositorio incluye métricas de error frente al original, lo que lo hace útil como referencia para verificar otras conversiones de timm a JAX.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes en 1000 categorías para tareas de etiquetado automático o triaje previo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas de fidelidad de la conversión (error absoluto máximo 1,37e-06 y error absoluto medio 2,85e-07 frente a la implementación upstream), no resultados de accuracy en ImageNet ni en otras tareas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (28,6 M de parámetros, ~114 MB de pesos) más el espacio de activaciones, que depende del tamaño de lote y la resolución de entrada.
- GPU recomendadas: cualquier GPU moderna es suficiente; A100, H100, RTX 4090, RTX 3090, RTX 2080 o incluso GPUs de gama media.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con al menos 2 GB de VRAM; también puede ejecutarse en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: al estar en JAX/Equinox, el despliegue natural es mediante `jax.jit` y `jax.vmap` en el stack Meristax; no es directamente compatible con vLLM, llama.cpp, Ollama ni TGI, que están orientados a modelos de lenguaje. Para servir el modelo habría que exponerlo con un servidor propio (FastAPI, etc.) sobre JAX.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Al ser un modelo convolucional pequeño, se espera latencia de milisegundos por imagen en GPU moderna, pero no se confirma con datos publicados.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/entrada | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/convnext-tiny (este) | 28,6 M | 224x224, 1000 clases | Clasificación de imágenes | Apache 2.0 | Hugging Face, JAX/Equinox |
| timm/convnext_tiny.fb_in1k | 28,6 M | 224x224, 1000 clases | Clasificación de imágenes | Apache 2.0 | Hugging Face, PyTorch |
| timm/convnext_atto.d2_in1k | no disponible en la información | 224x224, 1000 clases | Clasificación de imágenes | Apache 2.0 | Hugging Face, PyTorch |
| ResNet-50 (referencia clásica) | ~25,6 M | 224x224, 1000 clases | Clasificación de imágenes | Apache 2.0 (variantes) | Amplia |

La comparación más directa es con el checkpoint original de timm, del que este repositorio es una conversión fiel. Frente a ResNet-50, ConvNeXt-Tiny ofrece un diseño modernizado con mejor rendimiento reportado en el paper original, aunque no se dispone de cifras concretas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo exclusivamente de visión: no genera texto, no razona, no soporta tool calling ni agentes. Cualquier uso en esos contextos es inadecuado.
- Sesgos conocidos: al estar entrenado en ImageNet-1k, hereda los sesgos de ese dataset (desbalance de clases, representación geográfica y cultural sesgada, posibles asociaciones estereotipadas en categorías de personas).
- Riesgo de alucinación: en clasificación, se traduce en confianza alta sobre clases incorrectas cuando la imagen está fuera de distribución; no debe usarse como verdad absoluta sin umbrales de confianza.
- Limitaciones de resolución: el modelo está diseñado para 224x224; imágenes de mayor resolución requieren redimensionado o ajuste, lo que puede degradar el rendimiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los términos pueden cambiar upstream; se recomienda consultar la versión vigente del LICENSE y el NOTICE incluidos en el repositorio.
- Es una conversión independiente, no una release oficial de Meta ni de timm; no hay endorsement implícito por parte de los autores originales.
- Dependencia del ecosistema Meristax y JAX/Equinox: no es plug-and-play en PyTorch, TensorFlow ni en servidores de inferencia estándar para modelos de lenguaje.
- Sin datos publicados de accuracy en ImageNet para esta conversión concreta; la fidelidad numérica está validada, pero el rendimiento de la tarea no se documenta en la información disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/convnext-tiny
- Modelo base en timm: https://huggingface.co/timm/convnext_tiny.fb_in1k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia de referencia upstream: https://huggingface.co/timm/convnext_atto.d2_in1k
