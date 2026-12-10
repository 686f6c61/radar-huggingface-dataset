# RhizomeResearch/siglip2-vitso400m16-512

## Resumen

SigLIP 2 ViT-SO400M/16 a 512 píxeles es un codificador de imágenes (image encoder) derivado de la familia SigLIP 2 de Google DeepMind, publicada en febrero de 2025. Concretamente, este repositorio contiene una conversión de los pesos oficiales de `google/siglip2-so400m-patch16-512` al formato JAX/Equinox de la librería Meristax, manteniendo la licencia Apache 2.0 del original. El modelo es un Vision Transformer con aproximadamente 413,5 millones de parámetros (variante "shape-optimized 400M") que procesa imágenes de 512×512 con parches de 16×16.

SigLIP 2 mejora el preentrenamiento imagen-texto con pérdida sigmoide de SigLIP incorporando tres cambios clave: preentrenamiento basado en captioning, autodestilación y predicción enmascarada. Esto mejora la comprensión semántica, la localización espacial y la calidad de las características densas, lo que hace al modelo útil no solo para clasificación zero-shot y retrieval, sino también para tareas de segmentación y detección que requieren features por parche.

Este checkpoint es relevante para equipos que trabajan en el ecosistema JAX/Equinox y necesitan un codificador visual de referencia sin dependencias de PyTorch. No es un modelo generativo: su función es producir embeddings de imagen para pipelines de visión-lenguaje, retrieval multimodal o como torre visual en arquitecturas mayores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), parches 16×16, resolución 512×512 |
| Parámetros totales | 413.534.448 |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; entrada de imagen 512×512) |
| Tipos de cuantización | no disponible (pesos en safetensors; admite `dtype=` al cargar) |
| Idiomas soportados | no disponible (el modelo original SigLIP 2 es multilingüe; esta conversión no documenta idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer estándar con parches de 16×16 sobre imágenes de 512×512 (32×32 = 1024 tokens por imagen antes de pooling). El tamaño "SO400M" corresponde a la variante shape-optimized de 400M parámetros del linaje SigLIP 2, que en este checkpoint concreto suma 413,5M parámetros. El modelo produce embeddings de imagen; en el modelo original de Google, este encoder se combina con un text encoder para formar un modelo imagen-texto dual, pero este repositorio contiene únicamente la torre visual.

El entrenamiento original de SigLIP 2 parte del preentrenamiento sigmoide de SigLIP y añade captioning-based pretraining, self-distillation y masked prediction. Según el paper (arXiv:2502.14786), esto mejora las representaciones densas y la localización. No se dispone en la información proporcionada de detalles sobre número de tokens, composición exacta del dataset ni si hubo RLHF/DPO (no aplicable en un encoder de este tipo). La conversión a Meristax preserva los pesos y verifica cada fichero con SHA-256; los pesos provienen de un archivo Equimo 0.2.3 con hash `32af6194...`.

## Capacidades

- Extracción de características visuales (image feature extraction) a partir de imágenes de 512×512.
- Embeddings de imagen para retrieval multimodal (búsqueda imagen-imagen o imagen-texto si se combina con un encoder de texto compatible).
- Clasificación zero-shot (en el modelo original; este checkpoint expone solo el encoder visual).
- Localización y features densas por parche, útiles para segmentación y detección.
- Comprensión semántica de escenas y objetos.
- Compatibilidad con `jax.vmap` para procesamiento por lotes.
- Carga con `dtype=` y `device=` para control de precisión y acelerador.
- No soporta tool calling, agentes, generación de texto ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Búsqueda visual en catálogos de producto: indexar embeddings de imágenes de 512×512 y recuperar por similitud coseno en un motor vectorial; el tamaño 400M y la resolución 512 ofrecen un buen compromiso entre calidad y coste.
- Moderación de contenido visual: clasificar imágenes por similitud con prototipos etiquetados, aprovechando las features densas del modelo para detectar regiones sospechosas.
- Torre visual en pipelines visión-lenguaje: usar los embeddings como entrada a un modelo de lenguaje multimodal propio, sustituyendo la torre visual de PyTorch por una implementación JAX/Equinox.
- Segmentación asistida: extraer features por parche (32×32 tokens) y alimentar cabezales de segmentación ligeros para tareas de imagen médica o teledetección.
- Deduplicación y clustering de imágenes a gran escala: generar embeddings una vez y agrupar con k-means o HNSW; el modelo es determinista y no requiere generación.
- Control de calidad en fabricación: comparar imágenes de inspección contra una referencia mediante distancia en el espacio de embeddings, con umbral calibrado por línea de producción.
- Investigación en representaciones visuales: punto de partida para fine-tuning en JAX sin salir del ecosistema Equinox.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El repositorio no incluye métricas propias; las cifras del paper de SigLIP 2 corresponden al modelo original de Google y no se han replicado aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: ~1,7 GB en fp32 (tamaño del repo), ~0,85 GB en bf16/fp16; con activaciones para lotes grandes, prever 2-4 GB adicionales según batch y resolución.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; A100/H100 para throughput alto en lotes grandes; RTX 4090, RTX 3090, RTX 4070 o superiores para uso en consumer.
- Cabe en GPU consumer: sí, en todas las GPU modernas con ≥4 GB (RTX 3060 12 GB, RTX 4060 Ti, etc.).
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía documentada; no se indica soporte de vLLM, llama.cpp, Ollama ni TGI (no aplicables a un encoder visual JAX). Para servir en producción, exportar a un servidor JAX propio o convertir a otro runtime.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución / parche | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/siglip2-vitso400m16-512 (este) | 413,5M | 512 / 16 | no aplica | Apache 2.0 | Hugging Face (JAX/Equinox) |
| google/siglip2-so400m-patch16-512 | ~400M (SO400M) | 512 / 16 | no aplica | Apache 2.0 | Hugging Face (PyTorch) |
| google/siglip2-base-patch16-256 | ~93M | 256 / 16 | no aplica | Apache 2.0 | Hugging Face (PyTorch) |
| openai/clip-vit-large-patch14 | ~428M | 224 / 14 | no aplica | MIT (uso abierto) | Hugging Face (PyTorch) |

La comparación con CLIP ViT-L/14 es la más directa por tamaño; SigLIP 2 reporta mejoras en localización y features densas frente a CLIP en el paper original, pero no se dispone aquí de métricas replicadas para este checkpoint concreto.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, no razona y no soporta tool calling ni agentes.
- Solo contiene la torre visual; para retrieval imagen-texto hace falta un encoder de texto compatible (no incluido).
- Sesgos: hereda los sesgos del dataset de preentrenamiento de SigLIP 2 (no documentados en esta ficha); puede infrarepresentar culturas, géneros o contextos poco frecuentes.
- Riesgo de alucinación: no aplica en el sentido generativo, pero los embeddings pueden producir similitudes engañosas en dominios fuera de distribución.
- Limitaciones de idioma: no disponibles; el modelo original es multilingüe, pero esta conversión no documenta evaluación por idioma.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el aviso del autor indica que los términos pueden cambiar upstream; revisar la versión vigente antes de producción.
- Es una conversión independiente, no una release oficial de Google; no hay endoso implícito.
- El modelo toma un ejemplo no batcheado; hay que usar `jax.vmap` explícitamente para lotes, lo que añade complejidad frente a frameworks que batchean por defecto.
- Sin benchmarks publicados para esta conversión: validar empíricamente antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/siglip2-vitso400m16-512
- Modelo base: https://huggingface.co/google/siglip2-so400m-patch16-512
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Repositorio big_vision: https://github.com/google-research/big_vision
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia de referencia: https://huggingface.co/google/siglip2-base-patch16-256
