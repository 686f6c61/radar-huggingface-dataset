# RhizomeResearch/siglip2-vitb16-224

## Resumen

siglip2-vitb16-224 es una conversión no oficial de los pesos del codificador de imágenes SigLIP 2 de Google, publicada por RhizomeResearch para su uso con Meristax, una biblioteca de modelos multimodales escrita en JAX y Equinox. El modelo original, google/siglip2-base-patch16-224, pertenece a la familia SigLIP 2 presentada por Google Research en el artículo arXiv:2502.14786 (2025), que extiende el preentrenamiento imagen-texto con pérdida sigmoidea de SigLIP mediante preentrenamiento basado en captioning, autodestilación y predicción enmascarada.

Se trata de un Vision Transformer (ViT-B) con parches de 16x16 y resolución de entrada de 224x224, con 85.797.120 parámetros totales según los safetensors del repositorio. Su función es la extracción de características visuales (image-feature-extraction): produce embeddings de imagen útiles para clasificación zero-shot, recuperación multimodal, segmentación y otras tareas que requieran representaciones densas de calidad.

La relevancia de esta ficha es doble. Por un lado, documenta un checkpoint de SigLIP 2 en un formato alternativo (JAX/Equinox con safetensors) que puede interesar a quienes trabajan fuera del ecosistema PyTorch. Por otro, advierte de que se trata de una conversión independiente, sin respaldo de los autores originales, con 0 descargas y 0 likes en el momento de la consulta, y cuyo uso productivo debe evaluarse con cautela.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B), parches 16x16, resolución 224x224 |
| Parametros totales | 85.797.120 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en safetensors, sin variantes GGUF/AWQ/GPTQ publicadas) |
| Idiomas soportados | no disponible (el modelo original es multilingüe según el paper, pero la model card no detalla idiomas) |
| Licencia | Apache 2.0 (heredada del modelo upstream) |
| Formato de pesos | safetensors (layout JAX/Equinox de Meristax) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer base con parches de 16x16 sobre imágenes de 224x224, correspondiente al codificador de imágenes de google/siglip2-base-patch16-224. SigLIP 2 parte del preentrenamiento imagen-texto con pérdida sigmoidea de SigLIP y lo amplía con tres componentes: preentrenamiento basado en captioning, autestilación (self-distillation) y predicción enmascarada. Según el paper, estas técnicas mejoran la comprensión semántica, la localización y la calidad de las características densas respecto a SigLIP original.

Los detalles concretos de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; el paper arXiv:2502.14786 los documenta para la familia completa. La conversión publicada por RhizomeResearch transforma los pesos al layout de parámetros JAX/Equinox de Meristax y los almacena en safetensors, partiendo de un archivo Equimo 0.2.3 de poiretclement/equimo con SHA-256 c3976267a12e3b94b373e177a6b6ff97df05f5e40a213b6777d08eb79d5107e5. La carga verifica cada archivo descargado contra su digest SHA-256 y permite especificar dtype y device.

## Capacidades

- Extracción de características visuales: genera embeddings de imagen para tareas downstream (clasificación, recuperación, clustering).
- Comprensión semántica mejorada respecto a SigLIP original, según el paper de SigLIP 2.
- Localización y características densas: útil para segmentación y tareas que requieren mapas de características espaciales.
- Alineación imagen-texto heredada del preentrenamiento SigLIP 2, que habilita clasificación zero-shot y recuperación multimodal cuando se combina con un codificador de texto compatible.
- Capacidades multilingües: el paper de SigLIP 2 las describe para la familia, aunque la model card de esta conversión no detalla idiomas concretos.
- No soporta tool calling, function calling ni razonamiento multi-paso: es un codificador de visión, no un modelo generativo de lenguaje.
- No dispone de modo thinking, visión generativa ni audio.

## Casos de uso

- Búsqueda visual y recuperación imagen-imagen: los embeddings del codificador permiten indexar un catálogo de imágenes y recuperar las más similares mediante distancia coseno; adecuado por su naturaleza de feature extractor.
- Clasificación zero-shot de imágenes: combinando los embeddings de imagen con un codificador de texto SigLIP 2 compatible, se pueden asignar etiquetas sin entrenamiento específico.
- Moderación de contenido visual: extraer características de imágenes subidas por usuarios y entrenar un clasificador ligero encima para detectar categorías prohibidas.
- Segmentación y localización de objetos: las características densas mejoradas de SigLIP 2 sirven como backbone para cabezales de segmentación o detección.
- Preprocesamiento en pipelines multimodales: usar el codificador como extractor de features dentro de un sistema mayor de visión-lenguaje, siempre que el resto del pipeline sea compatible con JAX/Equinox.
- Investigación en representaciones visuales: evaluar la calidad de embeddings de SigLIP 2 en tareas de benchmark sin depender de PyTorch, gracias al formato JAX/Equinox.
- Deduplicación de imágenes en datasets: calcular embeddings y agrupar imágenes near-duplicate para limpiar corpus de entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El paper arXiv:2502.14786 contiene las evaluaciones de la familia SigLIP 2, pero esta conversión concreta no incluye métricas propias.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 343,2 MB en safetensors; en fp32 serían aproximadamente 343 MB, y en bf16/fp16 alrededor de 172 MB, más memoria para activaciones (dependiente del tamaño de lote y la resolución).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de VRAM libre para inferencia en lote pequeño; A100, H100 o RTX 4090 son sobredimensionadas para este modelo, que cabe holgadamente en GPUs consumer.
- Cabe en GPU consumer: sí, en cualquier GPU moderna con 2 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.).
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía documentada; no se han publicado conversiones a vLLM, llama.cpp, Ollama ni TGI, que además no aplican a un codificador de visión de este tipo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| RhizomeResearch/siglip2-vitb16-224 | 85,8 M | no aplica (visión) | Apache 2.0 | Hugging Face, 0 descargas | Conversión JAX/Equinox de SigLIP 2 |
| google/siglip2-base-patch16-224 | ~86 M (no confirmado en la información) | no aplica (visión) | Apache 2.0 | Hugging Face, oficial | Modelo upstream en PyTorch |
| google/siglip-base-patch16-224 | no disponible | no aplica (visión) | Apache 2.0 | Hugging Face, oficial | Predecesor sin las mejoras de SigLIP 2 |
| openai/clip-vit-base-patch16 | no disponible | no aplica (visión) | MIT (según modelo original) | Hugging Face, oficial | Alternativa clásica de alineación imagen-texto |

La comparación con alternativas se limita a la información disponible; no se han publicado métricas comparativas en esta ficha.

## Limitaciones y advertencias

- Conversión no oficial: no es un release de los autores de SigLIP 2 y no implica su respaldo; la validez de los pesos depende del proceso de conversión de RhizomeResearch.
- Sin tracción comunitaria: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la validación externa del checkpoint.
- Licencia Apache 2.0 heredada del upstream, no la licencia propia de Meristax (MIT y Apache-2.0); los términos pueden cambiar en el upstream y conviene verificar la versión vigente antes de uso comercial.
- Es un codificador de visión, no un modelo generativo: no produce texto, no razona y no soporta agentes ni tool calling; usarlo para esas tareas sería un error de categoría.
- Riesgo de sesgos heredados del dataset de preentrenamiento de SigLIP 2, no documentados en esta model card.
- Riesgo de alucinación no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en dominios alejados de la distribución de entrenamiento.
- Idiomas soportados no especificados en la model card de esta conversión; la naturaleza multilingüe se infiere del paper, no de la ficha del repositorio.
- Dependencia del ecosistema Meristax/JAX/Equinox: la integración con pipelines PyTorch requiere conversión adicional.
- Sin benchmarks propios publicados para esta conversión.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/siglip2-vitb16-224
- Modelo upstream: https://huggingface.co/google/siglip2-base-patch16-224
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Repositorio big_vision de Google Research: https://github.com/google-research/big_vision
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia Apache 2.0 (referencia upstream): https://huggingface.co/google/siglip2-base-patch16-256
