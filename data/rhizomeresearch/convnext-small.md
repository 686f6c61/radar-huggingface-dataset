# RhizomeResearch/convnext-small

## Resumen

ConvNeXt-small es una red neuronal convolucional pura para clasificación de imágenes, originalmente publicada por Meta AI Research en el paper "A ConvNet for the 2020s" (CVPR 2022). Este repositorio concreto, `RhizomeResearch/convnext-small`, no es el release oficial de Meta, sino una conversión independiente de los pesos de `timm/convnext_small.fb_in1k` al formato JAX/Equinox que utiliza Meristax, una biblioteca de modelos multimodales desarrollada por RhizomeResearch.

El modelo resuelve la tarea de clasificación de imágenes sobre ImageNet-1k (1000 clases) y sirve como backbone visual dentro del ecosistema Meristax. Su relevancia radica en que permite ejecutar un ConvNeXt-small preentrenado en JAX puro, con pesos en safetensors y verificación de integridad por SHA-256, algo poco habitual en el ecosistema, donde la mayoría de implementaciones de ConvNeXt viven en PyTorch/timm.

Arquitectónicamente es un ConvNet modernizado con decisiones de diseño propias de Vision Transformers (convoluciones depthwise de kernel grande, bottlenecks invertidos, LayerNorm y GELU). Cuenta con 50.223.688 parámetros totales y un checkpoint de 200,9 MB. No es un modelo generativo ni multimodal: es un clasificador de imágenes de propósito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ConvNeXt (red convolucional pura con diseño inspirado en ViT) |
| Parametros totales | 50.223.688 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | no disponible (clasificacion de imagenes; etiquetas de ImageNet-1k en ingles) |
| Licencia | Apache 2.0 (heredada del upstream ConvNeXt, no la licencia propia de Meristax) |
| Formato de pesos | safetensors (layout de parametros JAX/Equinox) |

## Arquitectura y entrenamiento

ConvNeXt-small es una CNN pura que adopta elecciones de diseño de los Vision Transformers: convoluciones depthwise con kernels grandes (7x7), relación de expansión invertida en los bloques (4x), normalización LayerNorm en lugar de BatchNorm, activación GELU y una etapa de downsample con convolución 2x2. El resultado es una red con jerarquía espacial tipo ResNet pero con el sesgo inductivo modernizado de ViT, que compite con Transformers en clasificación de imágenes manteniendo la eficiencia de una convolución.

El entrenamiento original procede de Meta AI: los pesos `fb_in1k` de timm corresponden a un preentrenamiento y ajuste sobre ImageNet-1k. La model card de este repositorio no detalla el número de tokens/imágenes vistas, la composición exacta del dataset ni si hubo técnicas de aumento específicas más allá de lo documentado en el paper original. La conversión a Meristax se realizó desde un archivo Equimo 2.1.0 y se validó comparando salidas con la implementación upstream: error absoluto máximo de 1,46e-06 y error absoluto medio de 3,45e-07, lo que indica una fidelidad numérica muy alta respecto al original en PyTorch.

## Capacidades

- Clasificación de imágenes en 1000 clases de ImageNet-1k (predicción top-1 y top-5).
- Extracción de características visuales como backbone convolucional (representaciones intermedias por etapa).
- Inferencia en JAX/Equinox con pesos safetensors verificados por SHA-256.
- Carga directa en otra precisión o en acelerador mediante los argumentos `dtype=` y `device=`.
- Procesamiento de un ejemplo no batcheado por llamada; el batching se realiza con `jax.vmap`.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, texto, audio ni modo thinking.
- Capacidades multilingües: no aplica; las etiquetas de salida están en inglés (ImageNet-1k).

## Casos de uso

- Clasificación de imágenes en producción: el modelo devuelve directamente logits sobre 1000 clases de ImageNet, útil para etiquetado automático de imágenes en pipelines de contenido, moderación o catalogación.
- Backbone para transfer learning: al ser un ConvNeXt-small preentrenado, se puede congelar o ajustar finamente para tareas de visión específicas (detección, segmentación, clasificación custom) sustituyendo la cabeza de clasificación.
- Extracción de embeddings visuales: las representaciones intermedias sirven para búsqueda por similitud, clustering de imágenes o sistemas de recomendación visual.
- Investigación en JAX: permite reproducir y comparar resultados de ConvNeXt en el ecosistema JAX/Equinox sin depender de PyTorch, útil para experimentos de eficiencia y portabilidad.
- Preprocesado en pipelines multimodales: dentro de Meristax, este clasificador puede actuar como módulo visual previo a modelos multimodales mayores de la misma biblioteca.
- Validación de conversiones de pesos: el repositorio documenta métricas de error frente al upstream, por lo que sirve como referencia para verificar conversiones PyTorch→JAX en otros modelos.
- Prototipado rápido en entornos con aceleradores: la carga directa en `device=` y `dtype=` facilita desplegar el modelo en TPU/GPU sin reescribir código.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas de precisión top-1/top-5 ni comparativas numéricas con otros modelos; solo documenta la fidelidad de la conversión (error máximo 1,46e-06, error medio 3,45e-07 frente al upstream).

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 200,9 MB en safetensors; en fp32 ocupa aproximadamente 200 MB de pesos, más activaciones y overhead del runtime JAX. En fp16/bf16 se reduce a unos 100 MB de pesos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; A100, H100, RTX 4090, RTX 3090, RTX 3060 o superiores funcionan sin problema.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna (incluso integradas con suficiente memoria compartida), dado el reducido tamaño del modelo.
- Opciones de despliegue: JAX/Equinox mediante la librería Meristax (`convnext_small(pretrained=True)` o `meristax.from_pretrained`). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un clasificador de imágenes.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ConvNeXt-small (este repo) | 50,2 M | no aplica | Clasificacion ImageNet-1k | Apache 2.0 | Hugging Face (conversion JAX) |
| ConvNeXt-small (timm, upstream) | ~50 M | no aplica | Clasificacion ImageNet-1k | Apache 2.0 | Hugging Face / timm (PyTorch) |
| ResNet-50 | ~25,6 M | no aplica | Clasificacion ImageNet-1k | Apache 2.0 (segun implementacion) | Amplia (PyTorch, timm) |
| DeiT-small | ~22 M | no aplica | Clasificacion ImageNet-1k | Apache 2.0 | Hugging Face / timm |

La comparativa se limita a modelos de la misma categoría (clasificadores de imagen de tamaño pequeño-medio). No se dispone de datos de rendimiento numérico para comparar precisión entre ellos en la información proporcionada.

## Limitaciones y advertencias

- Es un clasificador cerrado de 1000 clases de ImageNet-1k; no genera texto ni responde a instrucciones.
- No es un modelo multimodal: no procesa lenguaje natural ni audio.
- Riesgo de sesgo heredado del dataset ImageNet-1k (categorías desequilibradas, sesgos culturales y de representación en las etiquetas).
- Riesgo de alucinación en el sentido de clasificaciones erróneas con alta confianza en imágenes fuera de distribución; no hay mecanismo de abstención.
- La licencia Apache 2.0 es la del upstream ConvNeXt, no la de Meristax (MIT y Apache-2.0); los términos pueden cambiar aguas arriba, por lo que conviene revisar la versión vigente antes de uso comercial.
- Es una conversión independiente, no un release oficial de Meta AI ni de timm; no hay endorsement implícito de los autores originales.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que implica poca validación por parte de la comunidad.
- No se documentan cuantizaciones ni formatos GGUF/ONNX, lo que limita su uso fuera del ecosistema JAX/Equinox.
- El modelo toma un ejemplo no batcheado por llamada; olvidar `jax.vmap` para lotes puede degradar el throughput en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/convnext-small
- Modelo upstream en timm: https://huggingface.co/timm/convnext_small.fb_in1k
- Paper ConvNeXt: https://arxiv.org/abs/2201.03545
- Repositorio oficial ConvNeXt (Meta): https://github.com/facebookresearch/ConvNeXt
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- PyTorch Image Models (timm): https://github.com/huggingface/pytorch-image-models
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
