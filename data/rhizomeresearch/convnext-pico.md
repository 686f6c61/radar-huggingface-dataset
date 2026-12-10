# RhizomeResearch/convnext-pico

## Resumen

convnext-pico es un clasificador de imágenes ConvNeXt en su variante más pequeña (pico), publicado por RhizomeResearch como parte de Meristax, una biblioteca de modelos multimodales implementada en JAX y Equinox. No se trata de un modelo entrenado desde cero, sino de una conversión de los pesos oficiales de `timm/convnext_pico.d1_in1k` al formato de parámetros de Meristax, almacenados como safetensors. El modelo resuelve la tarea de clasificación de imágenes sobre ImageNet-1k y sirve como componente de visión dentro del ecosistema Meristax.

ConvNeXt es una red puramente convolucional que moderniza la CNN clásica incorporando decisiones de diseño propias de los Vision Transformers: convoluciones depthwise de kernel grande (7x7), cuellos de botella invertidos, LayerNorm y activación GELU. Con 9.045.672 parámetros, es un modelo extremadamente ligero pensado para entornos con recursos muy limitados o como extractor de características.

La relevancia de esta ficha es acotada: se trata de una conversión independiente de pesos ya existentes, con licencia Apache 2.0 heredada del upstream, y sin métricas propias publicadas. Su interés principal reside en la integración con JAX/Equinox para pipelines de inferencia en aceleradores TPU/GPU dentro de Meristax.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (CNN pura con diseño modernizado tipo ViT) |
| Parametros totales | 9.045.672 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, clasificación de imagen única) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (no es modelo de lenguaje) |
| Licencia | Apache 2.0 (heredada del upstream ConvNeXt/timm) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt pico es una red convolucional pura que adopta elementos del diseño de Vision Transformers. La arquitectura emplea bloques con convolución depthwise de 7x7, estructura de cuello de botella invertido (expansión 4x), normalización LayerNorm en lugar de BatchNorm y activación GELU. La variante pico es la más pequeña de la familia y forma parte de las variantes "atto a nano" de timm, algunas con cabezas entrenadas sobre ImageNet-12k.

Los pesos provienen de `timm/convnext_pico.d1_in1k` en la revisión `0d879cb0cfd9b851a13f007d3ed170dd049f1476`, convertidos a partir de un archivo Equimo 2.1.0. La conversión fue validada comparando las salidas con la implementación upstream: error absoluto máximo de 1,94e-05 y error absoluto medio de 4,59e-06. No se dispone de información sobre el dataset exacto de entrenamiento más allá de la indicación ImageNet-1k del nombre del checkpoint, ni sobre procesos de RLHF/DPO (no aplicables a un clasificador).

## Capacidades

- Clasificación de imágenes sobre las 1000 clases de ImageNet-1k.
- Extracción de características visuales (representaciones intermedias) para tareas downstream.
- Inferencia en JAX/Equinox con soporte de `jax.vmap` para procesar lotes.
- Carga de pesos en otra precisión o directamente en acelerador mediante los argumentos `dtype=` y `device=`.
- Verificación de integridad de cada archivo descargado mediante SHA-256 durante la carga.
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües (no es un modelo generativo).

## Casos de uso

- Clasificación de imágenes en el borde: con 9 millones de parámetros y 36,2 MB de pesos, el modelo cabe en dispositivos con memoria muy limitada y puede ejecutarse en CPU o aceleradores de baja potencia para etiquetado rápido.
- Extracción de características para transfer learning: las representaciones intermedias sirven como backbone congelado en pipelines de detección o segmentación posteriores.
- Preprocesado en pipelines multimodales de Meristax: actúa como codificador visual dentro de sistemas que combinan visión y texto, aprovechando la integración nativa con JAX.
- Filtrado y moderación de imágenes a gran escala: clasificación rápida de contenido en lotes mediante `jax.vmap` sobre GPU o TPU.
- Validación de pipelines de conversión: sirve como caso de prueba reproducible para verificar la equivalencia numérica entre implementaciones PyTorch y JAX (error máximo documentado de 1,94e-05).
- Prototipado e investigación en JAX: modelo de referencia ligero para experimentar con Equinox y comparar técnicas de entrenamiento en visión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente documenta la validación numérica de la conversión (error absoluto máximo 1,94e-05, error absoluto medio 4,59e-06) frente a la implementación upstream, sin cifras de precisión top-1/top-5 sobre ImageNet.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; los pesos ocupan 36,2 MB en el checkpoint y el modelo completo en memoria ronda unas decenas de MB en float32.
- GPU recomendadas: cualquier GPU moderna es sobredimensionada; funciona en CPU, GPUs integradas y aceleradores de borde. En servidor, A100 o H100 solo tendrían sentido para procesar lotes masivos.
- Cabe en cualquier GPU de consumo (RTX 4090, RTX 3060, e incluso iGPU) y en dispositivos embebidos.
- Opciones de despliegue: la vía nativa es Meristax sobre JAX/Equinox; no se documentan exportaciones a GGUF, ONNX ni integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| convnext-pico (esta ficha) | 9,05 M | no aplica | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face (Meristax) |
| timm/convnext_pico.d1_in1k (upstream) | 9,05 M | no aplica | Clasificación ImageNet-1k | Apache 2.0 | Hugging Face (timm, PyTorch) |
| convnext-atto (variante menor de timm) | menor que pico | no aplica | Clasificación ImageNet | Apache 2.0 | Hugging Face (timm) |
| MobileNetV3-Small | aprox. 2,5 M | no aplica | Clasificación ImageNet | Apache 2.0 | timm / torchvision |

La comparación directa más relevante es con el checkpoint upstream de timm, del que este modelo es una conversión numéricamente equivalente. Las variantes atto y femto de ConvNeXt en timm ofrecen alternativas aún más ligeras; MobileNetV3-Small es una opción CNN de propósito similar con menor número de parámetros.

## Limitaciones y advertencias

- Es un clasificador de 1000 clases de ImageNet-1k; no genera texto ni responde instrucciones.
- No dispone de métricas de rendimiento propias publicadas; la única validación documentada es la equivalencia numérica con el upstream.
- Puede heredar los sesgos presentes en ImageNet-1k, incluyendo desequilibrios de clase y sesgos demográficos en las etiquetas.
- Riesgo de clasificación errónea en dominios alejados de ImageNet (imágenes médicas, satelitales, industriales) sin reentrenamiento o fine-tuning.
- La licencia Apache 2.0 es la del upstream ConvNeXt/timm, no la de Meristax (MIT y Apache-2.0); el archivo LICENSE es una instantánea que puede cambiar aguas arriba, por lo que conviene verificar la versión vigente antes de uso comercial.
- Es una conversión independiente, no una release oficial de los autores originales; no implica endorsement.
- La carga requiere la biblioteca Meristax y un entorno JAX/Equinox; no hay soporte documentado para frameworks como PyTorch o TensorFlow directamente sobre estos pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RhizomeResearch/convnext-pico
- Modelo upstream: https://huggingface.co/timm/convnext_pico.d1_in1k
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
