# RhizomeResearch/convnext-base

## Resumen

ConvNeXt-base es una red neuronal convolucional pura para clasificación de imágenes, publicada originalmente por Meta AI en el paper "A ConvNet for the 2020s" (CVPR 2022). Moderniza la arquitectura ResNet incorporando decisiones de diseño propias de los Vision Transformers (convoluciones depthwise de kernel grande, cuellos de botella invertidos, LayerNorm y GELU) y compite con Transformers en tareas de visión. El modelo que nos ocupa es una conversión de los pesos de `timm/convnext_base.fb_in1k` (entrenados sobre ImageNet-1k) al formato JAX/Equinox de la librería Meristax, desarrollada por RhizomeResearch.

Este repositorio no introduce un modelo nuevo: es un checkpoint convertido y validado para su uso dentro del ecosistema Meristax, una librería de modelos multimodales en JAX. La conversión preserva los pesos originales (error absoluto máximo de 1,16e-06 frente a la implementación de referencia) y los almacena en safetensors con verificación SHA-256. Es relevante para quienes trabajan con JAX y necesitan un clasificador de imágenes ConvNeXt sin depender de PyTorch.

El modelo cuenta con 88.591.464 parámetros (aproximadamente 88,6 M) y un tamaño de repo de 0,4 GB. Está pensado exclusivamente para clasificación de imágenes en ImageNet-1k (1000 clases), no para generación de texto ni tareas multimodales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura con diseño modernizado tipo ViT) |
| Parametros totales | 88.591.464 (88,6 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | no disponible (modelo de visión; etiquetas de clase en inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt-base es una red convolucional pura organizada en cuatro etapas con relaciones de reducción 1:4:8:16 y anchuras de 128, 256, 512 y 1024 canales. Cada bloque emplea convoluciones depthwise de 7x7, cuellos de botella invertidos (relación de expansión 4), LayerNorm en lugar de BatchNorm y activación GELU. La arquitectura incorpora downsampling mediante convoluciones 2x2 con stride 2 y una capa de clasificación final con pooling global y capa lineal. Esta configuración sigue el diseño del paper original de Liu et al. (2022).

Los pesos de este checkpoint proceden de `timm/convnext_base.fb_in1k`, es decir, el modelo ConvNeXt-base entrenado por Facebook (Meta) sobre ImageNet-1k (1,28 millones de imágenes, 1000 clases). No se dispone de información sobre el proceso exacto de entrenamiento (número de épocas, augmentación, recetas de optimización) en la información proporcionada; esos detalles están en el paper original y en la documentación de timm. La conversión a Meristax se realizó desde un archivo de Equimo 2.1.0 y se validó comparando salidas con la implementación upstream, con un error absoluto máximo de 1,16e-06 y un error absoluto medio de 2,76e-07.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k.
- Extracción de características visuales (representaciones intermedias de las cuatro etapas).
- Inferencia en JAX/Equinox, con soporte para `jax.vmap` para procesar lotes.
- Carga de pesos con verificación de integridad SHA-256 y posibilidad de especificar `dtype` y `device` al cargar.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni de generación de texto.
- No dispone de modo thinking, visión generativa, audio ni otras capacidades multimodales.

## Casos de uso

- Clasificación de imágenes en producción con JAX: el modelo puede integrarse en pipelines de inferencia escritos en JAX/Equinox, clasificando imágenes en las 1000 categorías de ImageNet sin necesidad de PyTorch. Es adecuado por su licencia Apache 2.0 y su tamaño moderado (88,6 M de parámetros).
- Extracción de características para transfer learning: las representaciones de las etapas intermedias pueden usarse como backbone congelado para tareas downstream (detección, segmentación, clasificación fine-grained) en proyectos que ya usan JAX.
- Filtrado y moderación de contenido visual: clasificación rápida de imágenes en categorías amplias para sistemas de moderación o etiquetado automático, aprovechando la inferencia ligera del modelo.
- Prototipado de investigación en visión con JAX: investigadores que comparan arquitecturas convolucionales frente a Transformers pueden usar este checkpoint como referencia reproducible dentro del ecosistema Meristax.
- Clasificación de imágenes en dispositivos con recursos limitados: con 88,6 M de parámetros y pesos de 354,4 MB, el modelo puede ejecutarse en GPUs de consumo y, con cuantización (no publicada), en CPUs.
- Benchmarking de conversiones JAX vs. PyTorch: sirve como caso de validación de pipelines de conversión de pesos, dado que el autor documenta el error numérico frente a la implementación original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo documenta la fidelidad de la conversión (error absoluto máximo de 1,16e-06 y medio de 2,76e-07 frente a la implementación upstream), no métricas de precisión sobre ImageNet ni otros conjuntos.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,4 GB en fp32 (354,4 MB de pesos más activaciones); en fp16/bf16 se reduce a unos 0,2 GB de pesos.
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM; funciona en A100, H100, RTX 4090, RTX 3090 y GPUs de gama media como RTX 3060.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer con 2 GB o más de VRAM; también es viable en CPU para inferencia por lotes pequeños.
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía oficial; no se publican variantes GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI, que además no aplican a un clasificador de imágenes.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvNeXt-base (este) | 88,6 M | no aplica | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face (Meristax) |
| timm/convnext_base.fb_in1k | ~88,6 M | no aplica | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face (PyTorch) |
| ConvNeXt-tiny | ~28 M | no aplica | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face (timm) |
| ViT-base-patch16-224 | ~86 M | no aplica | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face |

La comparación más directa es con el checkpoint original de timm, del que deriva este: misma arquitectura y mismos pesos, pero en formato JAX/Equinox en lugar de PyTorch. ConvNeXt-tiny ofrece una alternativa más ligera (28 M de parámetros) a costa de menor precisión. ViT-base es el competidor Transformer de tamaño similar. No se dispone de métricas de precisión en la información proporcionada para comparar rendimiento numérico.

## Limitaciones y advertencias

- Modelo exclusivamente de clasificación de imágenes: no genera texto, no razona y no soporta instrucciones.
- Entrenado solo sobre ImageNet-1k: las 1000 clases son limitadas y pueden no cubrir dominios específicos; el rendimiento en imágenes fuera de distribución puede degradarse.
- Sesgos conocidos: los sesgos de ImageNet-1k (representación desigual de categorías, sesgos geográficos y culturales) se heredan del checkpoint original; no se documentan análisis de sesgo adicionales.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar clases con alta confianza a imágenes ambiguas o fuera de distribución.
- Limitaciones de idioma: las etiquetas de clase están en inglés; no hay soporte multilingüe documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero la licencia es la del upstream (ConvNeXt/timm), no la de Meristax (MIT y Apache-2.0); los términos pueden cambiar upstream y deben verificarse antes de su uso.
- Es una conversión independiente, no una release oficial de los autores originales; no implica respaldo por su parte.
- Sin variantes cuantizadas publicadas (GGUF, ONNX), lo que limita el despliegue fuera del ecosistema JAX/Meristax.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria ni soporte documentado más allá de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/convnext-base
- Modelo upstream (timm): https://huggingface.co/timm/convnext_base.fb_in1k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- Repositorio ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Repositorio timm: https://github.com/huggingface/pytorch-image-models
- Repositorio Equimo: https://huggingface.co/poiretclement/equimo
