# tencent/WeMM-Decision-27B

## Resumen

WeMM-Decision-27B es un modelo multimodal de la familia WeMM desarrollado por Tencent, publicado en Hugging Face con un pipeline de image-text-to-text y etiquetado internamente como `qwen3_5`. Con 26.085.330.160 parámetros totales (aproximadamente 26,1 mil millones), se posiciona en la gama de modelos densos de gran tamano orientados a tareas que combinan comprensión de imagen y texto con extracción de características y uso conversacional.

El modelo se distribuye bajo licencia Apache 2.0, aunque el repositorio está restringido (gated) y requiere aceptar condiciones en Hugging Face antes de la descarga. El repositorio ocupa 52,3 GB en formato safetensors, lo que sugiere pesos en precisión BF16 o FP16. La nomenclatura "Decision" y la inclusión de `feature-extraction` entre sus tags apuntan a un uso orientado a la toma de decisiones y a la representación de características multimodales, más que a un chatbot generalista puro.

La información pública disponible es muy limitada: no se han publicado resultados de benchmarks, composición del dataset de entrenamiento ni lista de idiomas soportados. Esta ficha recoge los datos verificables del repositorio y marca explícitamente como "no disponible" todo aquello que no puede confirmarse.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (etiqueta interna `qwen3_5`); detalles no disponibles |
| Parametros totales | 26.085.330.160 (~26,1 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repositorio en safetensors; sin GGUF publicado) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 52,3 GB) |

## Arquitectura y entrenamiento

El modelo se etiqueta con `qwen3_5`, lo que sugiere una base derivada de la familia Qwen 3.5 adaptada por Tencent para tareas multimodales de decisión. El pipeline declarado (`image-text-to-text`) y el tag `feature-extraction` indican que el modelo acepta imágenes y texto como entrada y puede emplearse tanto para generación condicionada como para obtener representaciones vectoriales. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron fases de RLHF o DPO.

El repositorio incluye `custom_code`, lo que implica que la carga del modelo requiere `trust_remote_code=True` en Transformers y que parte de la implementación no está integrada en la librería estándar. No se ha publicado información sobre innovaciones técnicas específicas (atención lineal, decodificación especulativa, mecanismos de thinking) en la documentación accesible.

## Capacidades

- Procesamiento conjunto de imagen y texto (image-text-to-text).
- Extracción de características (feature-extraction), útil para embeddings multimodales.
- Uso conversacional según el tag `conversational`.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Capacidades de razonamiento, código, matemáticas o tool calling: no disponibles en la información proporcionada.
- Soporte multilingüe: no disponible.
- Capacidades especiales (modo thinking, audio, vídeo): no disponibles.

## Casos de uso

- Búsqueda multimodal: generar embeddings de imágenes y texto para un sistema de recuperación semántica, aprovechando la capacidad de feature-extraction del modelo.
- Moderación de contenido visual: clasificar imágenes acompañadas de texto en pipelines de revisión, usando el modelo como extractor de representaciones y clasificador posterior.
- Asistentes sobre documentos escaneados: responder preguntas sobre capturas, facturas o formularios combinando OCR con la entrada image-text-to-text.
- Etiquetado automático de imágenes en catálogos: generar descripciones y metadatos a partir de fotografías de producto en flujos de e-commerce.
- Toma de decisiones asistida en entornos visuales: la nomenclatura "Decision" sugiere su uso en sistemas que deben elegir acciones a partir de observaciones visuales y contexto textual.
- Integración en pipelines de Transformers con código personalizado: al requerir `trust_remote_code`, encaja en infraestructuras que ya gestionan modelos con implementaciones propias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 52 GB solo para pesos, más overhead de activaciones y KV cache; se recomienda al menos 80 GB para ejecución cómoda.
- GPU recomendadas: A100 80 GB, H100 80 GB, o configuraciones multi-GPU (2× A6000 48 GB, 2× RTX 4090 24 GB con paralelismo).
- En consumer GPU: no cabe en una única RTX 4090 a precisión completa; requeriría cuantización (no publicada en el repo) o sharding multi-GPU.
- Opciones de despliegue: Transformers con `trust_remote_code=True`; vLLM, TGI o llama.cpp no están confirmados para esta arquitectura concreta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WeMM-Decision-27B | ~26,1 B | no disponible | Apache 2.0 | Gated en HF |
| Qwen2.5-VL-32B | ~32 B | no disponible en esta ficha | Apache 2.0 | Publico en HF |
| InternVL2.5-26B | ~26 B | no disponible en esta ficha | MIT / variable | Publico en HF |
| Llama 3.2 Vision 11B | ~11 B | no disponible en esta ficha | Llama license | Gated en HF |

La comparación se limita a tamano y licencia; no hay datos de rendimiento publicados para WeMM-Decision-27B que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Repositorio gated: es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Requiere `trust_remote_code=True`, lo que implica ejecutar código no auditado por la librería estándar; conviene revisar el código antes de usarlo en producción.
- Ausencia total de benchmarks publicados: no es posible evaluar su calidad frente a alternativas.
- Idiomas soportados no documentados; el rendimiento en castellano es desconocido.
- Riesgo de alucinación inherente a los modelos generativos multimodales; no hay evaluaciones publicadas que lo cuantifiquen.
- Sesgos: no documentados.
- Aunque la licencia es Apache 2.0, el acceso restringido y la falta de documentación dificultan su adopción en producción sin una evaluación previa.
- No se han publicado versiones cuantizadas (GGUF, AWQ, GPTQ), lo que limita el despliegue en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/tencent/WeMM-Decision-27B
- Tencent (sitio corporativo): https://www.tencent.com/
- Tencent en Wikipedia: https://en.wikipedia.org/wiki/Tencent
