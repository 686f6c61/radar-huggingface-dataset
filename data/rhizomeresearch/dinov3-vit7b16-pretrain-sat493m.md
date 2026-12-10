# RhizomeResearch/dinov3-vit7b16-pretrain-sat493m

## Resumen

DINOv3 es una familia de modelos de visión auto-supervisados publicada por Meta AI (Facebook Research). Este repositorio concreto, `RhizomeResearch/dinov3-vit7b16-pretrain-sat493m`, no es una release oficial de Meta, sino una conversión independiente de los pesos originales `facebook/dinov3-vit7b16-pretrain-sat493m` al formato JAX/Equinox que utiliza la librería Meristax, desarrollada por RhizomeResearch. El modelo es un Vision Transformer de 7B parámetros (ViT-7B/16) entrenado sobre imágenes de satélite (SAT-493M) mediante aprendizaje auto-supervisado.

El problema que resuelve es la extracción de representaciones visuales densas y de alta calidad sin necesidad de etiquetas, lo que permite reutilizar el backbone en tareas de segmentación, detección, clasificación y recuperación de imágenes con fine-tuning mínimo. La variante SAT-493M está especializada en teledetección, lo que la hace relevante para aplicaciones geoespaciales, monitorización agrícola y análisis de cambio climático.

La relevancia actual radica en que DINOv3 escala el entrenamiento DINO a 7B parámetros e introduce Gram anchoring para preservar la nitidez de las características densas a alta resolución. Esta conversión a JAX/Equinox abre el modelo al ecosistema JAX, incluyendo aceleradores TPU y sharding automático, algo que la release original en PyTorch no ofrece de forma nativa.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-7B/16), auto-supervisado DINOv3 |
| Parámetros totales | 6.716.043.264 (~6,7B) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de visión; resolución de parche 16x16) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no aplica (modelo de visión, sin capacidades lingüísticas) |
| Licencia | DINOv3 License (no comercial en los términos upstream; consultar LICENSE) |
| Formato de pesos | safetensors (layout JAX/Equinox) |
| Tamaño del repo | 26,9 GB |
| Librería | meristax |
| Pipeline | image-feature-extraction |
| Modalidad | visión |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer con parches de 16x16 y aproximadamente 6,7B parámetros. Sigue la receta DINOv3 de Meta: entrenamiento auto-supervisado sin etiquetas sobre 493 millones de imágenes de satélite (SAT-493M), combinando objetivos de destilación tipo DINO con Gram anchoring, una técnica que ancla los mapas de características densas para evitar su degradación a alta resolución. El modelo grande (7B) se usa como profesor para destilar una familia de backbones ViT y ConvNeXt más pequeños, aunque este repositorio contiene únicamente el ViT-7B/16.

La conversión a Meristax transforma los pesos originales de PyTorch al layout de parámetros de JAX/Equinox, partiendo de un archivo Equimo 2.0.0-a1 (SHA-256 `d38b6ea3fdfaa0cd0106ad4b324f44656e2983a571db9dfdd5e14dcb066ccdab`). La carga verifica cada archivo descargado contra su digest SHA-256 y construye el modelo sin asignar pesos aleatorios previamente. El `config.json` registra los argumentos del constructor y la procedencia del checkpoint. No se dispone de detalles sobre el número exacto de tokens vistos, la composición del dataset SAT-493M ni si hubo etapas de RLHF o DPO (no aplicables en un modelo auto-supervisado de visión).

## Capacidades

- Extracción de características visuales densas (feature maps por parche) y globales (CLS token) para imágenes.
- Segmentación semántica y de instancias mediante fine-tuning ligero sobre las características densas.
- Detección de objetos y tareas de visión densa (profundidad, correspondencia, tracking) por transferencia.
- Recuperación de imágenes (image retrieval) y similitud visual en espacios de embedding.
- Clasificación de imágenes con cabezas lineales o pocas capas entrenables.
- Análisis de imágenes de satélite: clasificación de cobertura del suelo, detección de cambios, monitorización agrícola.
- No soporta tool calling, function calling ni razonamiento multi-paso (es un backbone de visión, no un modelo generativo de lenguaje).
- No tiene capacidades multilingües ni de generación de texto.
- Compatible con `jax.vmap` para procesar lotes y con `dtype=`/`device=` para cargar en otra precisión o acelerador.

## Casos de uso

- Segmentación de cobertura del suelo en imágenes de satélite: se congelan las características del ViT-7B/16 y se entrena una cabeza de segmentación ligera sobre ellas; la especialización SAT-493M reduce la necesidad de datos etiquetados en teledetección.
- Detección de cambios multi-temporales: se extraen embeddings de dos imágenes de la misma zona en fechas distintas y se comparan para identificar deforestación, urbanización o cambios en cultivos.
- Monitorización agrícola: clasificación de tipos de cultivo y estimación de estado fenológico a partir de parches Sentinel-2, usando el modelo como extractor de características con fine-tuning mínimo.
- Recuperación de imágenes geoespaciales: indexación de un archivo de imágenes satelitales por embedding para búsqueda por similitud visual (por ejemplo, localizar zonas con características similares a una consulta).
- Preentrenamiento para tareas downstream con pocos datos: al ser un backbone auto-supervisado de 7B, sirve como inicialización para modelos de visión en dominios con escasez de etiquetas.
- Investigación en representaciones visuales: análisis de la calidad de las características densas (Gram anchoring) y comparación con variantes LVD-1689M entrenadas en imágenes web.
- Destilación: uso del ViT-7B/16 como profesor para entrenar backbones más pequeños (ViT-S/B/L, ConvNeXt) adaptados a dominios específicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye tablas de métricas (mIoU, kNN, linear probe) para esta conversión concreta; los resultados oficiales de DINOv3 pueden consultarse en el paper arXiv:2508.10104 y en el repositorio de Meta, pero no se reproducen aquí para no atribuir cifras no verificadas a esta conversión.

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~27 GB (6,7B parámetros × 4 bytes), más activaciones según resolución y tamaño de lote.
- En bf16/fp16: ~13,5 GB de pesos, más activaciones; viable en una GPU de 24 GB (RTX 3090/4090) con lotes pequeños y resolución moderada.
- En 8-bit: ~6,7 GB de pesos; en 4-bit: ~3,4 GB, aunque la cuantización no está documentada para esta conversión y puede degradar las características densas.
- GPU recomendadas: A100 40/80 GB, H100, L40S para lotes grandes; RTX 4090/3090 para inferencia con lotes pequeños.
- Cabe en GPU de consumo (RTX 4090, 3090) en bf16 con resolución y lote reducidos; en fp32 requiere ≥32 GB.
- Despliegue: la librería Meristax (JAX/Equinox) es la vía documentada; no se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a un backbone de visión). Para PyTorch puede usarse la release upstream `facebook/dinov3-vit7b16-pretrain-sat493m`.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/resolución | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/dinov3-vit7b16-pretrain-sat493m (este) | 6,7B | parche 16x16 | satélite (SAT-493M) | DINOv3 License | JAX/Equinox (Meristax) |
| facebook/dinov3-vit7b16-pretrain-sat493m | 6,7B | parche 16x16 | satélite (SAT-493M) | DINOv3 License | PyTorch (upstream) |
| facebook/dinov3-vit7b16-pretrain-lvd1689m | 6,7B | parche 16x16 | imágenes web (LVD-1689M) | DINOv3 License | PyTorch (upstream) |
| DINOv2 ViT-g/14 | ~1,1B | parche 14x14 | imágenes web | Apache 2.0 (upstream DINOv2) | PyTorch |

La comparación directa con DINOv2 es aproximada: DINOv2 es más pequeño y con licencia permisiva, mientras que DINOv3 escala a 7B y cambia a una licencia propia más restrictiva. No se dispone de métricas comparativas verificadas en la información proporcionada.

## Limitaciones y advertencias

- Licencia DINOv3 License: restringe el uso comercial; es imprescindible revisar los términos actuales en el enlace upstream antes de cualquier despliegue en producción, ya que pueden cambiar.
- Esta es una conversión independiente, no una release oficial de Meta; no hay endorsement implícito ni soporte oficial.
- El modelo está especializado en imágenes de satélite (SAT-493M); su rendimiento en imágenes naturales o de dominio muy distinto puede ser inferior al de la variante LVD-1689M.
- Es un backbone de extracción de características: no genera texto, no razona y no soporta tool calling; no debe evaluarse como un LLM.
- Riesgo de sesgo geográfico y temporal en el dataset SAT-493M: la cobertura, resolución y distribución de las imágenes de entrenamiento condicionan las representaciones aprendidas.
- No se documentan tipos de cuantización soportados ni métricas de degradación al cuantizar; las características densas son sensibles a la precisión.
- El repositorio tiene 0 descargas y 0 likes en el momento de la ficha, lo que implica ausencia de validación comunitaria.
- Requiere la librería Meristax y el ecosistema JAX/Equinox; la integración con pipelines PyTorch estándar requiere usar la release upstream.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/RhizomeResearch/dinov3-vit7b16-pretrain-sat493m
- Modelo upstream: https://huggingface.co/facebook/dinov3-vit7b16-pretrain-sat493m
- Repositorio DINOv3 de Meta: https://github.com/facebookresearch/dinov3
- Paper DINOv3: https://arxiv.org/abs/2508.10104
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Archivo Equimo de origen: https://huggingface.co/poiretclement/equimo/tree/8add307d131813078a1707eaa0923b32eac7ba27
