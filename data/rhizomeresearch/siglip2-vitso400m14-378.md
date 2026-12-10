# RhizomeResearch/siglip2-vitso400m14-378

## Resumen

SigLIP 2 es una familia de codificadores vision-lenguaje desarrollada por Google Research, publicada en el paper arXiv:2502.14786 (2025). Extiende el preentrenamiento imagen-texto con pérdida sigmoide de SigLIP incorporando preentrenamiento basado en captioning, autodestilación y predicción enmascarada, lo que mejora la comprensión semántica, la localización y la calidad de las características densas. Este repositorio concreto es una conversión independiente de los pesos del codificador de imagen `google/siglip2-so400m-patch14-384` al formato JAX/Equinox de la librería Meristax, realizada por RhizomeResearch.

El checkpoint contiene únicamente el encoder de visión (ViT), no la torre de texto, por lo que su uso previsto es la extracción de características de imagen (`image-feature-extraction`): embeddings para búsqueda visual, clasificación lineal sobre features congeladas, detección/segmentación con cabezas ligeras o alineamiento con un decoder multimodal. Con 412.987.248 parámetros (aproximadamente 413 M), patch de 14 píxeles y resolución de 378, se sitúa en la gama "so400m" de la familia SigLIP 2.

La relevancia de esta ficha es doble: por un lado documenta una de las variantes más grandes de SigLIP 2 como extractor de features de propósito general; por otro, ilustra el ecosistema Meristax (JAX + Equinox) como alternativa a PyTorch para este tipo de modelos. La licencia Apache 2.0 heredada del upstream facilita el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) tipo SigLIP 2, patch 14, resolución 378 |
| Parametros totales | 412.987.248 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión sin contexto textual); entrada de imagen fija a 378x378 |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite carga en otra precisión vía `dtype=`) |
| Idiomas soportados | no disponible en esta ficha (el encoder es de visión; el modelo SigLIP 2 completo es multilingüe según el paper) |
| Licencia | apache-2.0 (heredada de SigLIP 2) |
| Formato de pesos | safetensors (layout JAX/Equinox de Meristax) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer con patch size de 14 y resolución de entrada de 378 píxeles, correspondiente a la variante "so400m" (shape-optimized, ~400 M de parámetros) de SigLIP 2. La arquitectura sigue el diseño de SigLIP con atención bidireccional sobre los tokens de parche y una cabeza de pooling para producir un embedding global, además de features densas por token útiles para tareas de localización.

El entrenamiento upstream combina la pérdida sigmoide imagen-texto de SigLIP con objetivos adicionales introducidos en SigLIP 2: preentrenamiento basado en captioning (generación de descripciones), autodestilación y predicción enmascarada. Según el paper, esto mejora la semántica, la localización y las características densas frente a SigLIP 1, y el modelo completo es multilingüe. No se dispone en esta ficha de detalles sobre número de tokens de entrenamiento, composición exacta del dataset ni si hubo RLHF/DPO (no aplicable a un encoder de visión). La conversión a Meristax se realizó desde un archivo Equimo 0.2.3, verificando cada fichero con SHA-256 y sin asignar pesos aleatorios antes de la carga.

## Capacidades

- Extracción de embeddings de imagen (globales) para retrieval, búsqueda visual y deduplicación.
- Extracción de features densas por token para segmentación, detección y tareas de localización.
- Clasificación lineal o few-shot sobre features congeladas (linear probing).
- Alineamiento imagen-texto cuando se empareja con una torre de texto compatible (no incluida en este repo).
- Uso como encoder visual en pipelines multimodales (VLM) que requieran un backbone SigLIP 2.
- Ejecución en JAX/Equinox con `jax.vmap` para lotes; carga en otra precisión o dispositivo vía `dtype=` y `device=`.
- No incluye: generación de texto, tool calling, agentes, razonamiento multi-paso ni capacidades de audio.

## Casos de uso

- Búsqueda visual y retrieval multimodal: indexar un corpus de imágenes con los embeddings globales de 378 px y recuperar por similitud coseno; el tamaño so400m ofrece mejor semántica que variantes base.
- Moderación y clasificación de imágenes: entrenar una cabeza lineal sobre features congeladas para detectar categorías (NSFW, productos, defectos) sin reentrenar el backbone.
- Segmentación y detección con cabezas ligeras: usar las features densas por token para tareas de localización (detección de objetos, segmentación semántica) con coste de entrenamiento bajo.
- Deduplicación de datasets de imágenes: calcular embeddings y agrupar por distancia para eliminar near-duplicates en pipelines de curación de datos.
- Backbone para VLM propios: integrar el encoder como torre visual en un modelo vision-lenguaje entrenado por el equipo, aprovechando el alineamiento de SigLIP 2.
- Búsqueda de productos en e-commerce: indexar el catálogo y permitir búsqueda por imagen o por texto (con torre de texto compatible), con latencia adecuada para servir en GPU consumer.
- Preprocesado en pipelines de datos científicos: extraer features de imágenes médicas o satelitales para clustering y análisis exploratorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El paper de SigLIP 2 (arXiv:2502.14786) reporta métricas para la familia completa, pero esta ficha no incluye cifras verificadas para esta conversión concreta; no se inventan números.

## Requisitos de hardware

- VRAM estimada: ~1,7 GB en fp32 para los pesos; ~0,85 GB en bf16/fp16. El pico de memoria en inferencia depende del tamaño de lote y de los mapas de atención a 378x378.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para lotes pequeños; A100/H100 para throughput alto o lotes grandes.
- Cabe en GPU consumer: sí, en RTX 3060, 4060, 4090 y similares; también en GPUs integradas con JAX CPU (lento).
- Opciones de despliegue: Meristax (JAX/Equinox) es la vía nativa; no se documentan exportaciones a GGUF, ONNX, vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución / patch | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SigLIP 2 so400m (este, encoder) | ~413 M | 378 / 14 | no aplica | Apache 2.0 | Hugging Face (Meristax) |
| SigLIP 2 base (encoder) | ~86 M (aprox., no verificado en esta ficha) | 224 o 256 / 16 | no aplica | Apache 2.0 | Hugging Face |
| SigLIP 1 so400m | ~400 M | 384 / 14 | no aplica | Apache 2.0 | Hugging Face |
| CLIP ViT-L/14 | ~428 M (encoder visión) | 336 / 14 | no aplica | MIT (OpenAI) | Hugging Face |

Los datos de las filas comparativas no proceden de la información proporcionada y deben verificarse en las fichas oficiales antes de usarse en producción.

## Limitaciones y advertencias

- Es solo el encoder de visión: no genera texto ni realiza tareas de razonamiento; requiere una torre de texto o cabezas adicionales.
- Conversión no oficial: no es un release de Google; no hay endorsement implícito y la fidelidad numérica frente al original no está validada en esta ficha.
- Riesgo de sesgos heredados del dataset de preentrenamiento upstream (no documentado aquí); pueden aparecer sesgos demográficos y culturales en los embeddings.
- Alucinación: no aplica directamente (no genera texto), pero los embeddings pueden producir recuperaciones erróneas en retrieval si el dominio difiere del entrenamiento.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero los términos pueden cambiar upstream; revisar LICENSE y NOTICE del repo antes de desplegar.
- Dependencia de Meristax/JAX: el ecosistema de despliegue es más limitado que PyTorch; no hay exportaciones documentadas a formatos estándar de serving.
- Sin datos de benchmarks ni de idiomas en esta ficha; no asumir rendimiento multilingüe sin validar con la torre de texto correspondiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/siglip2-vitso400m14-378
- Modelo upstream: https://huggingface.co/google/siglip2-so400m-patch14-384
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio big_vision (Google Research): https://github.com/google-research/big_vision
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
