# RhizomeResearch/dinov2-vitg14

## Resumen

DINOv2 es una familia de Vision Transformers entrenados de forma auto-supervisada mediante auto-destilación sobre 142 millones de imágenes curadas. Este repositorio, `RhizomeResearch/dinov2-vitg14`, contiene una conversión de los pesos del modelo `facebook/dinov2-giant` al formato JAX/Equinox de la librería Meristax, empaquetados como safetensors. No se trata de un modelo nuevo: es una reimplementación de inferencia de los pesos originales de Meta AI adaptada al ecosistema JAX.

El modelo produce representaciones visuales de propósito general que funcionan en modo congelado (sin fine-tuning) para clasificación, recuperación de imágenes, segmentación y estimación de profundidad. Con 1.136 millones de parámetros y parches de 14x14 píxeles, es la variante "giant" de la familia DINOv2, la de mayor capacidad.

Su relevancia actual radica en que ofrece features visuales de referencia para pipelines de visión por computador en JAX, un ecosistema con menos opciones de modelos preentrenados que PyTorch. La licencia Apache 2.0 permite uso comercial, aunque conviene verificar los términos upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT) con parches de 14x14 |
| Parametros totales | 1.136.480.768 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de visión; resolución de entrada configurable, típicamente 518x518) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; admite conversión a otras precisiones vía `dtype=`) |
| Idiomas soportados | No disponible (modelo de visión, no lingüístico) |
| Licencia | Apache 2.0 (heredada de DINOv2) |
| Formato de pesos | safetensors (JAX/Equinox) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer estándar con tokenización por parches de 14x14 píxeles. El entrenamiento original de DINOv2 combina auto-destilación auto-supervisada con objetivos de imagen aumentada, sobre un dataset curado de 142 millones de imágenes. No se empleó etiquetado humano ni RLHF; el aprendizaje es puramente auto-supervisado, lo que produce features genéricas transferibles.

La variante con registros (`_reg`) añade tokens de registro según el trabajo *Vision Transformers Need Registers* (arXiv:2309.16588), que eliminan artefactos de alta norma en los mapas de features. Esta conversión a Meristax reorganiza los parámetros al layout JAX/Equinox y verifica cada fichero contra su digest SHA-256. El modelo acepta un ejemplo no batcheado; el batching se realiza con `jax.vmap`.

## Capacidades

- Extracción de features visuales de propósito general en modo congelado.
- Clasificación de imágenes mediante cabezas lineales sobre las features.
- Recuperación de imágenes (image retrieval) por similitud de embeddings.
- Segmentación semántica y de instancias con decodificadores ligeros.
- Estimación de profundidad monocular.
- Detección de correspondencias y matching entre imágenes.
- Soporte opcional de tokens de registro para mapas de features más limpios.
- No soporta tool calling, agentes ni generación de texto (no es un modelo lingüístico).

## Casos de uso

- Recuperación visual en catálogos: indexar embeddings de productos y buscar por similitud visual, aprovechando features congeladas sin reentrenar.
- Segmentación en pipelines médicos o industriales: usar los mapas de features como entrada a decodificadores ligeros para delimitar regiones de interés.
- Estimación de profundidad en robótica: generar mapas de profundidad monocular para navegación o manipulación con un decoder entrenado sobre las features del modelo.
- Control de calidad industrial: clasificación de defectos con una cabeza lineal entrenada sobre las features congeladas, reduciendo coste de anotación.
- Búsqueda de duplicados o near-duplicates: comparar embeddings para detectar imágenes repetidas o modificadas en grandes repositorios.
- Preentrenamiento de modelos downstream: servir como extractor de features fijo para tareas de visión con pocos datos etiquetados.
- Investigación en JAX: integrar un backbone visual de referencia en experimentos de aprendizaje multimodal dentro del ecosistema Equinox.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): en torno a 4,5 GB solo para pesos, más activaciones según resolución y batch.
- En bf16/fp16: aproximadamente 2,3 GB para pesos.
- GPU recomendadas: A100, H100 o RTX 4090 para lotes grandes; RTX 3090/4080 suficientes para inferencia individual.
- Cabe en GPU de consumo con 8 GB o más en bf16 para imágenes individuales; para lotes grandes se requiere más memoria.
- Opciones de despliegue: Meristax (JAX/Equinox) es la vía nativa; no se documenta soporte directo en vLLM, llama.cpp, Ollama ni TGI (orientados a modelos de lenguaje).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto/resolucion | Licencia | Disponibilidad |
|---|---|---|---|---|
| dinov2-vitg14 (este) | 1.136 M | Resolución configurable (típ. 518x518) | Apache 2.0 | Hugging Face (Meristax/JAX) |
| facebook/dinov2-giant | 1.136 M | Resolución configurable | Apache 2.0 | Hugging Face (PyTorch) |
| DINOv2 ViT-L/14 | ~300 M | Resolución configurable | Apache 2.0 | Hugging Face |
| CLIP ViT-L/14 | ~428 M | 224x224 | MIT (varía) | Hugging Face |

La comparación con CLIP es orientativa: CLIP es multimodal texto-imagen, mientras que DINOv2 es puramente visual y suele superar a CLIP en tareas densas como segmentación y profundidad.

## Limitaciones y advertencias

- Es un extractor de features, no un modelo generativo: no produce texto ni respuestas.
- Los sesgos del dataset de 142 millones de imágenes pueden reflejarse en las representaciones; no se documenta un análisis de sesgo específico en esta conversión.
- Sin cabezas de tarea no realiza clasificación ni segmentación directamente; requiere decodificadores adicionales.
- La licencia Apache 2.0 se hereda de DINOv2 y puede cambiar upstream; verificar antes de uso comercial.
- Esta es una conversión independiente, no una release oficial de los autores originales; no implica endorsement.
- El rendimiento depende de la resolución de entrada y del preprocesado; desviaciones del preprocesado original pueden degradar las features.
- No se documentan métricas de latencia ni throughput para esta implementación JAX.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/dinov2-vitg14
- Modelo base: https://huggingface.co/facebook/dinov2-giant
- Repositorio DINOv2: https://github.com/facebookresearch/dinov2
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper Vision Transformers Need Registers: https://arxiv.org/abs/2309.16588
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Fuente de conversión (Equimo): https://huggingface.co/poiretclement/equimo
- Licencia upstream: https://github.com/facebookresearch/dinov2/blob/main/LICENSE
