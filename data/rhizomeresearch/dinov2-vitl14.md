# RhizomeResearch/dinov2-vitl14

## Resumen

DINOv2 ViT-L/14 es la variante grande del modelo de visión auto-supervisado DINOv2 desarrollado por Meta AI (Facebook Research). Se trata de un Vision Transformer de 304 millones de parámetros que produce representaciones visuales de propósito general sin necesidad de ajuste fino; estas features funcionan directamente (en modo congelado) para clasificación, recuperación de imágenes, segmentación y estimación de profundidad. El modelo se entrenó con auto-destilación auto-supervisada sobre 142 millones de imágenes curadas, sin usar etiquetas.

Este repositorio concreto, `RhizomeResearch/dinov2-vitl14`, no es la publicación oficial de Meta, sino una conversión independiente de los pesos originales de `facebook/dinov2-large` al formato JAX/Equinox para la librería Meristax, una colección de modelos multimodales en JAX. Los pesos se han convertido al layout de parámetros de Meristax y se almacenan como safetensors. Es relevante para quienes trabajan en el ecosistema JAX y necesitan un encoder visual sólido sin pasar por PyTorch.

La arquitectura es un ViT-L/14 con parches de 14x14 píxeles y 24 bloques transformer. No es un modelo generativo: es un extractor de features visuales. La licencia es Apache 2.0, heredada del trabajo original de Meta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/14), auto-supervisado tipo DINOv2 |
| Parámetros totales | 304.368.640 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión, sin contexto textual) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (modelo de visión, sin capacidades lingüísticas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer con parches de 14x14 píxeles y 24 capas transformer, correspondiente a la variante "large" de DINOv2. Se entrenó con un objetivo de auto-destilación auto-supervisada: un estudiante aprende a igualar las representaciones de un profesor (media móvil del propio estudiante) sobre múltiples aumentos de la misma imagen, combinado con pérdidas de image-level y patch-level. El corpus de entrenamiento son 142 millones de imágenes curadas, sin anotaciones humanas.

La conversión a Meristax implica transformar los pesos originales de PyTorch al layout de parámetros de Equinox y guardarlos en safetensors. Según la model card, los pesos se obtuvieron a partir de un archivo de Equimo 0.2.3 y se validan mediante digest SHA-256 durante la carga. La librería Meristax procesa una única muestra no batcheada por llamada; para lotes se debe usar `jax.vmap`. Existen variantes con tokens de registro (`_reg`) que eliminan artefactos de alta norma en los mapas de features, aunque este repositorio concreto corresponde a la variante estándar `dinov2_vitl14`.

## Capacidades

- Extracción de features visuales de propósito general en modo congelado (frozen features).
- Clasificación de imágenes mediante cabezas lineales sobre las features extraídas.
- Recuperación de imágenes (image retrieval) por similitud de embeddings.
- Segmentación semántica a partir de los mapas de features por parche.
- Estimación de profundidad monocular usando las representaciones internas.
- Base para tareas densas de visión (detección, segmentación) con ajuste mínimo.
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto.
- No tiene capacidades multilingües ni de audio.
- No dispone de modo "thinking" ni etiquetas think.

## Casos de uso

- Recuperación de imágenes en un motor de búsqueda visual: se extraen embeddings de 304M de parámetros por imagen y se indexan en una base vectorial; la similitud coseno permite recuperar imágenes visualmente similares sin entrenamiento adicional.
- Clasificación de imágenes con pocas etiquetas: se congelan las features y se entrena una regresión logística o un clasificador lineal sobre ellas, reduciendo drásticamente el coste frente a fine-tuning completo.
- Segmentación semántica en pipelines de visión artificial: los mapas de features por parche alimentan un decodificador ligero para delimitar objetos en imágenes industriales o médicas.
- Estimación de profundidad para robótica o conducción: las representaciones internas del ViT sirven como entrada a cabezas de profundidad monocular, útil en sistemas de percepción que corren sobre JAX.
- Detección de duplicados y near-duplicates en catálogos de imágenes: los embeddings permiten agrupar imágenes casi idénticas en grandes repositorios sin anotaciones.
- Preprocesamiento para modelos multimodales: el encoder visual congelado actúa como extractor de features para un modelo visión-lenguaje construido en JAX, evitando reentrenar la torre visual.
- Control de calidad visual en producción: comparar embeddings de imágenes de referencia contra imágenes capturadas para detectar desviaciones o defectos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de clasificación, recuperación, segmentación ni profundidad para esta conversión concreta. Los resultados del DINOv2 original (por ejemplo, en ImageNet lineal, ADE20k o NYUv2) figuran en el paper arXiv:2304.07193, pero no se reproducen aquí al no estar incluidos en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,22 GB de pesos en precisión original; en fp32 se necesitan unos 1,3 GB solo para parámetros, más activaciones. En fp16/bf16 baja a unos 0,7 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para inferencia en bf16; A100, H100 o RTX 4090 para procesamiento por lotes a alta velocidad.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060 (12 GB), RTX 4060, RTX 4090 o superiores. También en GPUs integradas con suficiente memoria compartida, aunque con latencia mayor.
- Opciones de despliegue: la librería Meristax sobre JAX/Equinox; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje).
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/dinov2-vitl14 (este) | 304M | ViT-L/14 auto-supervisado, JAX | Imagen 14x14 parches | Apache 2.0 | Hugging Face (conversión independiente) |
| facebook/dinov2-large | 304M | ViT-L/14 auto-supervisado, PyTorch | Imagen 14x14 parches | Apache 2.0 | Hugging Face (oficial) |
| facebook/dinov2-base | 86M | ViT-B/14 auto-supervisado, PyTorch | Imagen 14x14 parches | Apache 2.0 | Hugging Face (oficial) |
| openai/clip-vit-large-patch14 | 428M | ViT-L/14 contrastivo texto-imagen | Imagen + texto | MIT | Hugging Face (oficial) |

La diferencia principal frente a `facebook/dinov2-large` es el framework (JAX/Equinox frente a PyTorch) y que se trata de una conversión no oficial. Frente a CLIP, DINOv2 no tiene torre de texto ni alineación texto-imagen, pero sus features suelen rendir mejor en tareas densas de visión sin ajuste fino.

## Limitaciones y advertencias

- Es una conversión independiente, no una publicación oficial de Meta AI; no hay respaldo ni soporte de los autores originales.
- La licencia Apache 2.0 se hereda del trabajo original; conviene revisar los términos actuales en el repositorio de DINOv2 antes de uso comercial, ya que pueden cambiar aguas arriba.
- No es un modelo generativo: no produce texto, código ni respuestas; cualquier expectativa de chat o razonamiento lingüístico es inválida.
- Las features pueden presentar artefactos de alta norma en los mapas de parches; las variantes con registros (`_reg`) mitigan este problema, pero este repositorio no las incluye.
- El modelo no está ajustado para ninguna tarea concreta; el rendimiento depende de la cabeza o el decodificador que se añada encima.
- No hay datos publicados de sesgo, robustez o comportamiento en dominios específicos (médico, satelital, industrial) para esta conversión.
- La carga requiere verificar digests SHA-256; un archivo corrupto o manipulado fallará, lo que es deseable pero añade fricción en entornos con caché parcial.
- Meristax procesa una muestra por llamada; el batching requiere `jax.vmap` explícito, lo que puede complicar pipelines que esperan batching automático.
- No se documentan cuantizaciones oficiales; usar precisión reducida sin validar puede degradar las features.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RhizomeResearch/dinov2-vitl14
- Modelo base oficial: https://huggingface.co/facebook/dinov2-large
- Repositorio DINOv2: https://github.com/facebookresearch/dinov2
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper Vision Transformers Need Registers: https://arxiv.org/abs/2309.16588
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
- Licencia Apache 2.0 del proyecto DINOv2: https://github.com/facebookresearch/dinov2/blob/main/LICENSE
