# RhizomeResearch/dinov2-vitb14-reg

## Resumen

dinov2-vitb14-reg es una conversión al ecosistema Meristax (JAX/Equinox) de los pesos de facebook/dinov2-with-registers-base, el Vision Transformer base de DINOv2 con parches de 14x14 y tokens de registro. DINOv2, desarrollado por Meta AI Research, entrena ViTs con auto-destilación auto-supervisada sobre 142 millones de imágenes curadas, produciendo características visuales de propósito general que funcionan congeladas para clasificación, recuperación, segmentación y estimación de profundidad. La variante `_reg` incorpora los tokens de registro descritos en *Vision Transformers Need Registers*, que eliminan los artefactos de alta norma en los mapas de características.

Este repositorio no es un modelo nuevo ni un fine-tuning: es una conversión de formato de los pesos originales de Meta a safetensors con el layout de parámetros de Meristax, pensada para que los usuarios de esa librería puedan cargar el modelo directamente. El modelo tiene 86.583.552 parámetros y un tamaño de repositorio de 0,3 GB. Es relevante para quienes trabajan con JAX y necesitan un extractor de características visuales densas sin depender de PyTorch.

Al ser un modelo de extracción de características (pipeline `image-feature-extraction`), no genera texto ni mantiene conversaciones: su salida son embeddings visuales por imagen y por parche, útiles como base congelada para tareas posteriores.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-B/14) con tokens de registro |
| Parámetros totales | 86.583.552 |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión; resolución de entrada típica 518x518 en DINOv2) |
| Tipos de cuantización | no disponible (pesos en safetensors; la model card no documenta cuantizaciones) |
| Idiomas soportados | no aplica (modelo de visión, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 (heredada de DINOv2) |
| Formato de pesos | safetensors (layout JAX/Equinox de Meristax) |

## Arquitectura y entrenamiento

El modelo es un Vision Transformer de tamaño base con parches de 14x14 (ViT-B/14). DINOv2 lo entrena mediante auto-destilación auto-supervisada: un modelo estudiante aprende a igualar las representaciones de un profesor (media móvil del estudiante) sobre vistas aumentadas de la misma imagen, sin etiquetas. El dataset de entrenamiento, según el paper, consta de 142 millones de imágenes curadas (LVD-142M). La variante con registros añade tokens de registro aprendidos que absorben la información global que de otro modo se filtraba hacia los parches, eliminando los artefactos de alta norma en los mapas de características.

La conversión a Meristax transforma los pesos originales al layout de parámetros de JAX/Equinox y los almacena en safetensors. Según la model card, los pesos se obtuvieron a partir de un archivo Equimo 0.2.3 del repositorio poiretclement/equimo, con verificación SHA-256. La carga en Meristax construye el modelo sin asignar pesos aleatorios y comprueba cada fichero descargado contra su digest SHA-256.

## Capacidades

- Extracción de características visuales densas: embeddings globales por imagen y por parche, útiles como representación congelada.
- Clasificación de imágenes con cabezas lineales sobre las características congeladas.
- Recuperación de imágenes (image retrieval) mediante similitud de embeddings.
- Segmentación semántica y de instancias a partir de los mapas de parches.
- Estimación de profundidad monocular con cabezas específicas sobre las características.
- Detección de correspondencias entre imágenes (matching de parches).
- Eliminación de artefactos de alta norma en los mapas de características gracias a los tokens de registro.
- No soporta tool calling, agentes, generación de texto ni capacidades multilingües: es exclusivamente un modelo de visión.

## Casos de uso

- Búsqueda visual inversa en catálogos de producto: extraer embeddings con el modelo congelado e indexarlos en una base vectorial para recuperar imágenes similares por similitud coseno.
- Etiquetado automático de imágenes: entrenar un clasificador lineal sobre las características congeladas para taxonomías internas sin reentrenar el backbone.
- Segmentación de imágenes médicas o satelitales: usar los mapas de parches como entrada a cabezas de segmentación ligeras, aprovechando que las características generalizan con pocos datos etiquetados.
- Control de calidad visual en líneas de producción: comparar embeddings de piezas contra una referencia para detectar defectos o desviaciones.
- Estimación de profundidad para robótica o conducción asistida: alimentar una cabeza de profundidad con las características densas del modelo.
- Deduplicación de datasets de imágenes: calcular embeddings y agrupar por cercanía para eliminar duplicados o casi duplicados antes del entrenamiento.
- Preprocesamiento para pipelines multimodales en JAX: servir como codificador visual congelado en sistemas que ya usan Meristax y `jax.vmap` para procesar lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de evaluación propias de esta conversión; los resultados de referencia de DINOv2 ViT-B/14 con registros están en el paper original (arXiv:2304.07193) y en la model card de facebook/dinov2-with-registers-base, pero no se reproducen aquí para no atribuir cifras no verificadas a esta conversión.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint pesa 346,4 MB en precisión original; en fp32 ocupa aproximadamente 0,35 GB de pesos, más activaciones según el tamaño del lote y la resolución de entrada.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM para lotes pequeños a resolución 518x518; A100, H100 o RTX 4090 para lotes grandes o extracción masiva.
- Cabe en GPU de consumo: sí, en tarjetas con 4 GB o más (GTX 1650, RTX 3050, RTX 4060, etc.), ajustando el tamaño de lote.
- Opciones de despliegue: la librería Meristax (JAX/Equinox) es la vía documentada; también se puede usar el modelo original de Meta vía PyTorch/timm o los pesos de facebook/dinov2-with-registers-base si se prefiere el ecosistema PyTorch. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de visión de este tipo).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Arquitectura | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RhizomeResearch/dinov2-vitb14-reg | 86,6 M | ViT-B/14 con registros (JAX) | imagen, 518x518 típico | Apache 2.0 | Hugging Face, librería Meristax |
| facebook/dinov2-with-registers-base | ~86 M | ViT-B/14 con registros (PyTorch) | imagen, 518x518 típico | Apache 2.0 | Hugging Face, PyTorch |
| facebook/dinov2-base | ~86 M | ViT-B/14 sin registros (PyTorch) | imagen, 518x518 típico | Apache 2.0 | Hugging Face, PyTorch |
| google/vit-base-patch16-224 | ~86 M | ViT-B/16 supervisado | imagen, 224x224 | Apache 2.0 | Hugging Face, PyTorch |

La diferencia principal frente a dinov2-base es la presencia de tokens de registro, que eliminan artefactos en los mapas de características. Frente a ViT-B/16 supervisado, DINOv2 ofrece características auto-supervisadas que generalizan mejor con pocos datos etiquetados. La conversión de RhizomeResearch es funcionalmente equivalente a facebook/dinov2-with-registers-base, pero en formato JAX/Equinox.

## Limitaciones y advertencias

- No es un modelo generativo: no produce texto, respuestas ni razonamiento; solo embeddings visuales.
- No dispone de procesamiento de lenguaje ni capacidades multilingües.
- Riesgo de sesgo heredado de las 142M imágenes de entrenamiento de DINOv2: puede infrarrepresentar ciertas categorías, culturas o condiciones de iluminación.
- No hay evaluación específica de esta conversión publicada; la fidelidad numérica respecto al original depende del proceso de conversión y no está verificada con benchmarks en la model card.
- Licencia Apache 2.0 heredada de DINOv2; los términos pueden cambiar upstream, por lo que conviene consultar la versión vigente antes de uso comercial.
- Es una conversión independiente, no una release oficial de Meta AI; no implica endorsement de los autores originales.
- El modelo requiere `jax.vmap` para procesar lotes (toma un ejemplo no batcheado), lo que añade complejidad frente a frameworks con batching nativo.
- Repositorio con 0 descargas y 0 likes: sin validación comunitaria ni soporte documentado más allá de la model card.

## Enlaces

- Hugging Face: https://huggingface.co/RhizomeResearch/dinov2-vitb14-reg
- Modelo base: https://huggingface.co/facebook/dinov2-with-registers-base
- Repositorio DINOv2: https://github.com/facebookresearch/dinov2
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper Vision Transformers Need Registers: https://arxiv.org/abs/2309.16588
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio Equimo (origen de la conversión): https://huggingface.co/poiretclement/equimo
- Licencia DINOv2: https://github.com/facebookresearch/dinov2/blob/main/LICENSE
