# RhizomeResearch/dinov2-vitg14

## Resumen

dinov2-vitg14 es una conversión de los pesos de facebook/dinov2-giant al formato nativo de Meristax, una librería de modelos multimodales escrita en JAX/Equinox. El modelo original, DINOv2, es un Vision Transformer (ViT) de tipo giant con parche de 14 píxeles, entrenado de forma auto-supervisada mediante self-distillation sobre 142 millones de imágenes curadas. Su propósito no es generar texto ni imágenes, sino producir representaciones visuales de propósito general que funcionan en modo congelado para tareas de clasificación, recuperación, segmentación y estimación de profundidad.

Este repositorio concreto no aporta un modelo nuevo: es un artefacto de conversión que traslada los pesos oficiales de PyTorch al layout de parámetros de Equinox, almacenándolos en safetensors y verificando cada fichero con su digest SHA-256. Resulta relevante para equipos que ya trabajan en el ecosistema JAX y quieren reutilizar las features de DINOv2 sin salir de él, evitando la dependencia de PyTorch en el pipeline de inferencia.

El checkpoint contiene 1.136.480.768 parámetros y ocupa 4,55 GB en el repositorio. La licencia es Apache 2.0, heredada del modelo upstream, y el pipeline declarado es image-feature-extraction.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-g/14), self-supervised self-distillation |
| Parametros totales | 1.136.480.768 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, sin contexto textual) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (layout JAX/Equinox) |

## Arquitectura y entrenamiento

La arquitectura es un Vision Transformer de escala giant con tamaño de parche 14x14, que divide la imagen de entrada en tokens no solapados y los procesa con bloques de auto-atención. El entrenamiento original de DINOv2 combina self-distillation con una pérdida de imagen discriminativa, sin etiquetas, sobre un dataset curado de 142 millones de imágenes. No se emplea RLHF ni DPO, ya que no es un modelo generativo de lenguaje. Las variantes con registros (`_reg`) incorporan los tokens de registro descritos en *Vision Transformers Need Registers*, que eliminan artefactos de alta norma en los mapas de features; esta conversión concreta corresponde a la variante sin registros según la nomenclatura del repositorio.

La conversión a Meristax se realizó a partir de un archivo de Equimo 0.2.3 del repositorio poiretclement/equimo, con SHA-256 `94310e960c5aaf62782f2668e3253571a58f8ced8b45962742d0733aaa325501`. La carga construye el modelo sin asignar pesos aleatorios primero y valida la integridad de cada descarga. El modelo acepta un ejemplo no batcheado; el batching se realiza con `jax.vmap`.

## Capacidades

- Extracción de features visuales de propósito general en modo congelado.
- Clasificación de imágenes mediante cabezas lineales sobre las features extraídas.
- Recuperación de imágenes (image retrieval) por similitud en el espacio de representaciones.
- Segmentación semántica y de instancias a partir de los mapas de atención y features.
- Estimación de profundidad monocular.
- Base para fine-tuning en tareas visuales downstream.
- No soporta generación de texto, tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingües ni procesamiento de audio.
- No dispone de modo thinking ni de etiquetas think.

## Casos de uso

- Búsqueda visual en catálogos: indexar un corpus de imágenes de producto con las features de DINOv2 y recuperar por similitud vectorial; la calidad de las representaciones congeladas evita reentrenar el encoder.
- Deduplicación de datasets de imagen: calcular embeddings de cada muestra y agrupar por distancia para detectar near-duplicates antes del entrenamiento de otros modelos.
- Segmentación asistida en pipelines de anotación: usar los mapas de features para pre-segmentar objetos y reducir el trabajo manual de etiquetado.
- Control de calidad industrial: clasificar defectos superficiales con una cabeza lineal entrenada sobre las features congeladas, sin necesidad de grandes volúmenes de datos etiquetados.
- Estimación de profundidad en robótica o conducción asistida: obtener mapas de profundidad monocular como señal auxiliar en un pipeline JAX.
- Preprocesamiento para modelos multimodales: servir como encoder visual congelado en arquitecturas que combinen visión y lenguaje, manteniendo todo el stack en JAX/Equinox.
- Investigación en representaciones auto-supervisadas: reproducir experimentos de evaluación lineal y k-NN sobre DINOv2 sin depender de PyTorch.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye métricas propias de la conversión; los resultados de referencia corresponden al modelo upstream facebook/dinov2-giant y no se reproducen aquí.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (fp32): en torno a 4,5-5 GB solo para pesos, más activaciones según resolución de entrada.
- En bf16/fp16: aproximadamente 2,3 GB para pesos, más activaciones.
- GPU recomendadas: A100, H100 o cualquier acelerador con al menos 8 GB de memoria para fp32 a resoluciones moderadas.
- Cabe en GPU de consumo: RTX 3090, RTX 4090 y tarjetas con 8 GB o más en bf16.
- Despliegue: la librería Meristax sobre JAX; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de visión de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|
| RhizomeResearch/dinov2-vitg14 | 1.136 M | ViT-g/14, JAX/Equinox | Apache 2.0 | Hugging Face |
| facebook/dinov2-giant | 1.136 M | ViT-g/14, PyTorch | Apache 2.0 | Hugging Face |
| facebook/dinov2-large | 304 M | ViT-l/14, PyTorch | Apache 2.0 | Hugging Face |
| facebook/dinov2-base | 86 M | ViT-b/14, PyTorch | Apache 2.0 | Hugging Face |

La diferencia principal frente a las variantes oficiales es el framework: esta conversión está pensada para JAX/Equinox, mientras que las de Facebook están en PyTorch. El rendimiento en tareas downstream debería ser equivalente al del modelo upstream, aunque no se han publicado verificaciones comparativas en la información disponible.

## Limitaciones y advertencias

- Es una conversión independiente, no un release oficial de los autores originales; no implica endorsement.
- No se han publicado métricas que verifiquen la equivalencia numérica con el checkpoint original de PyTorch.
- Los sesgos del dataset de entrenamiento de DINOv2 (142 millones de imágenes curadas) se heredan sin cambios.
- No es un modelo generativo: no produce texto, imágenes ni respuestas; su uso se limita a extracción de features y tareas visuales derivadas.
- No procesa lenguaje, por lo que las filas de idiomas y contexto no aplican.
- La licencia Apache 2.0 permite uso comercial, pero los términos pueden cambiar upstream; conviene revisar la versión vigente enlazada en el repositorio.
- El repositorio tiene 0 descargas y 0 likes, sin validación comunitaria documentada.
- La integración depende de la librería Meristax y de su API; cambios en esa librería pueden romper la carga del checkpoint.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RhizomeResearch/dinov2-vitg14
- Modelo upstream: https://huggingface.co/facebook/dinov2-giant
- Repositorio DINOv2: https://github.com/facebookresearch/dinov2
- Paper DINOv2: https://arxiv.org/abs/2304.07193
- Paper Vision Transformers Need Registers: https://arxiv.org/abs/2309.16588
- Librería Meristax: https://github.com/RhizomeResearch/meristax
- Repositorio Equimo (origen de la conversión): https://huggingface.co/poiretclement/equimo
- Licencia upstream: https://github.com/facebookresearch/dinov2/blob/main/LICENSE
