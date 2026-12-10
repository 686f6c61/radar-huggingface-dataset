# RhizomeResearch/siglip2-vitb16-512

## Resumen

`siglip2-vitb16-512` es una conversión no oficial de los pesos del codificador de imagen SigLIP 2 de Google, publicada por RhizomeResearch para la librería Meristax, una colección de modelos multimodales implementados en JAX y Equinox. El modelo es un Vision Transformer (ViT-Base, patch 16, resolución 512x512) que produce embeddings de imagen, no un modelo generativo: su pipeline es `image-feature-extraction` y sirve como encoder visual para tareas de visión-lenguaje, clasificación por similitud, recuperación multimodal y extracción de características densas.

SigLIP 2, presentado en el paper arXiv:2502.14786 (Tschannen et al., 2025), extiende el preentrenamiento imagen-texto con pérdida sigmoide de SigLIP añadiendo preentrenamiento basado en captioning, auto-destilación y predicción enmascarada, lo que mejora la comprensión semántica, la localización y la calidad de las características densas. Esta ficha corresponde a la variante base con patch de 16 píxeles y resolución de 512, que ofrece un compromiso entre coste computacional y granularidad espacial.

El interés de esta publicación es de nicho: no es un release oficial de Google, sino una conversión de pesos a safetensors con layout de parámetros JAX/Equinox, derivada a su vez de un archivo de Equimo. Con 86.433.024 parámetros y un repo de 0,3 GB, está pensada para usuarios del ecosistema JAX que quieran cargar el encoder SigLIP 2 sin pasar por PyTorch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT), variante `vit`, patch 16, resolución 512 |
| Parámetros totales | 86.433.024 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto de texto) |
| Tipos de cuantización | no disponible (pesos publicados en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | no disponible (el encoder de imagen no procesa texto directamente; el modelo SigLIP 2 original es multilingüe en su torre de texto, no incluida aquí) |
| Licencia | Apache 2.0 (heredada de SigLIP 2) |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer de tamaño base con patch size de 16 y entrada de 512x512 píxeles, es decir, una rejilla de 32x32 parches por imagen. El checkpoint corresponde únicamente al codificador de imagen de SigLIP 2; no incluye la torre de texto ni la cabeza de similitud. Los pesos se han convertido al layout de parámetros de Meristax (JAX/Equinox) y se almacenan en safetensors, partiendo de un archivo de Equimo 0.2.3 con SHA-256 `c54bac303b701c61522a654d01e61bd93b7cf60377ec8df25be5da852ca7d757`.

El entrenamiento original de SigLIP 2 combina preentrenamiento imagen-texto con pérdida sigmoide, preentrenamiento basado en captioning, auto-destilación y predicción enmascarada, según el paper arXiv:2502.14786. La model card de esta conversión no detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO, por lo que esos datos deben consultarse en la documentación del modelo upstream `google/siglip2-base-patch16-512`. La innovación destacable de la familia SigLIP 2 es la mejora de características densas y localización respecto a SigLIP original, manteniendo el coste de inferencia de un ViT base.

## Capacidades

- Extracción de embeddings de imagen para recuperación y similitud (pipeline `image-feature-extraction`).
- Clasificación zero-shot mediante comparación de embeddings de imagen con embeddings de texto de un modelo compatible.
- Características densas y localización, gracias a las mejoras de SigLIP 2 en predicción enmascarada y auto-destilación.
- Comprensión semántica de escenas y objetos a resolución 512, con parches de 16 píxeles.
- No incluye generación de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un encoder visual.
- No incluye torre de texto, por lo que no realiza tareas de visión-lenguaje por sí solo; requiere emparejarlo con un encoder de texto compatible.
- Capacidades multilingües: no disponibles en este checkpoint (la torre de texto multilingüe de SigLIP 2 no forma parte de esta conversión).
- No dispone de modo thinking, visión generativa, audio ni otras capacidades especiales.

## Casos de uso

- Búsqueda visual y recuperación de imágenes: generar embeddings de un catálogo de imágenes y consultarlos por similitud vectorial en una base de datos como FAISS o pgvector; el encoder base de 86 M de parámetros permite indexar grandes volúmenes con coste moderado.
- Moderación de contenido visual: clasificar imágenes por similitud con prototipos de categorías prohibidas usando embeddings normalizados, sin necesidad de un clasificador supervisado específico.
- Deduplicación y clustering de imágenes: agrupar imágenes casi idénticas o de la misma temática en pipelines de curación de datasets, aprovechando las características densas de SigLIP 2.
- Preprocesamiento para sistemas multimodal: usar el encoder como extractor de características visuales que alimente un LLM o un cabezal de clasificación posterior en arquitecturas de visión-lenguaje.
- Segmentación y localización asistida: emplear las características densas del modelo para tareas de detección débilmente supervisada o generación de mapas de atención sobre regiones de la imagen.
- Investigación en JAX: reproducir experimentos de visión-lenguaje en el ecosistema JAX/Equinox sin depender de PyTorch, gracias a la conversión de pesos y a la carga verificada por SHA-256.
- Control de calidad en manufacturing o retail: comparar embeddings de imágenes de producto con referencias para detectar defectos o variaciones, a resolución 512 para capturar detalles finos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card de esta conversión no incluye métricas de evaluación, y los resultados de SigLIP 2 en tareas como ImageNet zero-shot, retrieval o segmentación deben consultarse en el paper arXiv:2502.14786 y en la model card del modelo upstream `google/siglip2-base-patch16-512`.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos ocupan aproximadamente 345,7 MB en precisión original; con activaciones y un lote pequeño, el consumo se mantiene por debajo de 1-2 GB en fp32 y menos en bf16/fp16.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; una RTX 3060 o superior es suficiente para lotes moderados. Para alto throughput, A100 o H100 con `jax.vmap` sobre lotes grandes.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3050, RTX 4060, RTX 4090 y similares, e incluso en CPU para inferencia puntual.
- Opciones de despliegue: la librería Meristax sobre JAX/Equinox; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un encoder visual de este tipo. El uso típico es `jax.jit` más `jax.vmap` para procesar lotes.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Resolución / patch | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/siglip2-vitb16-512 | 86,4 M | 512 / 16 | no aplica | Apache 2.0 | Hugging Face (conversión no oficial) |
| google/siglip2-base-patch16-512 | no disponible en la información | 512 / 16 | no aplica | Apache 2.0 | Hugging Face (oficial) |
| SigLIP original (ViT-B/16) | no disponible en la información | 384 / 16 (típico) | no aplica | Apache 2.0 | Hugging Face |
| CLIP ViT-B/16 | no disponible en la información | 224 / 16 | no aplica | MIT (según release) | Hugging Face / OpenAI |

La comparación directa con SigLIP 2 base oficial es la más relevante: misma arquitectura y pesos de origen, con la diferencia de que esta publicación es una conversión a JAX/Equinox y no incluye la torre de texto. Frente a CLIP ViT-B/16, SigLIP 2 incorpora mejoras de características densas y localización descritas en el paper, aunque no se dispone de cifras comparativas en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión no oficial: no cuenta con el respaldo de los autores originales de SigLIP 2 y puede divergir de los pesos upstream si estos se actualizan.
- Solo incluye el encoder de imagen; no puede realizar tareas de visión-lenguaje sin una torre de texto compatible.
- No se documentan sesgos conocidos en la model card; los sesgos del preentrenamiento original deben evaluarse en la documentación de `google/siglip2-base-patch16-512`.
- Riesgo de alucinación no aplica en sentido generativo, pero los embeddings pueden producir similitudes engañosas en dominios fuera de distribución.
- Limitaciones de idioma: no disponibles; al no incluir torre de texto, no hay soporte multilingüe directo en este checkpoint.
- Licencia Apache 2.0 heredada; permite uso comercial, pero conviene revisar el LICENSE y NOTICE incluidos, ya que los términos pueden cambiar upstream.
- La carga verifica cada archivo por SHA-256, pero el usuario debe validar el rendimiento en su propio dominio antes de producción.
- El repo tiene 0 descargas y 0 likes, lo que sugiere escasa validación comunitaria hasta la fecha.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/siglip2-vitb16-512
- Modelo upstream: https://huggingface.co/google/siglip2-base-patch16-512
- Paper SigLIP 2: https://arxiv.org/abs/2502.14786
- Repositorio Meristax: https://github.com/RhizomeResearch/meristax
- big_vision (Google Research): https://github.com/google-research/big_vision
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia de referencia SigLIP 2: https://huggingface.co/google/siglip2-base-patch16-256
