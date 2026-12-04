# shobsd/Qwen3-Reranker-0.6B-8bit-mlx

## Resumen

Qwen3-Reranker-0.6B-8bit-mlx es una cuantización en 8 bits del modelo de reranking Qwen/Qwen3-Reranker-0.6B, publicada por el usuario shobsd. Se trata de un reranker cross-encoder de la familia Qwen3, diseñado para reordenar un conjunto de documentos candidatos según su relevancia respecto a una consulta, una pieza clave en pipelines de búsqueda y recuperación aumentada por generación (RAG). El modelo base lo desarrolla el equipo Qwen de Alibaba.

Esta versión concreta está cuantizada con MLX en precisión de 8 bits con cuantización afín y tamaño de grupo 64, y conserva los pesos sin más modificaciones que la cuantización. El repositorio ocupa 0.6 GB y contiene 595.776.512 parámetros. Su propósito declarado es servir como reranker de búsqueda en una aplicación de estudio offline para el Bhagavad Gita y los Upanishads que ejecuta todos los modelos en el propio iPad, por lo que está pensada para inferencia local en hardware Apple.

La relevancia de esta ficha es acotada: no es un modelo generativo, sino un componente de infraestructura de búsqueda. Su interés radica en que demuestra el despliegue de rerankers de la familia Qwen3 en dispositivos Apple mediante MLX, con licencia Apache 2.0 y un tamaño que cabe holgadamente en memoria unificada de dispositivos de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder (familia Qwen3, derivado de Qwen3-Reranker-0.6B) |
| Parametros totales | 595.776.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8 bits, cuantizacion afin con group size 64 (MLX) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base Qwen3-Reranker-0.6B pertenece a la familia Qwen3 y se emplea como cross-encoder de reranking: recibe un par consulta-documento y produce una puntuación de relevancia que permite reordenar los candidatos recuperados por un sistema de búsqueda previo. Esta versión es una cuantización del modelo base en 8 bits con cuantización afín y tamaño de grupo 64, generada con la librería MLX de Apple. Los pesos, según la model card, son idénticos a los originales salvo por la cuantización.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en el modelo base dentro de la información proporcionada. La model card de esta cuantización no detalla innovaciones técnicas adicionales más allá de la propia cuantización MLX.

## Capacidades

- Reranking de documentos: puntúa pares consulta-documento para reordenar resultados de búsqueda por relevancia.
- Integración en pipelines RAG: actúa como segunda etapa de recuperación tras un retriever inicial (por ejemplo, búsqueda densa o BM25).
- Inferencia local en Apple Silicon mediante MLX, sin necesidad de GPU dedicada.
- Ejecución offline: adecuado para aplicaciones que no requieren conectividad de red.
- Capacidades generativas: no disponible; es un modelo de reranking, no de generación de texto.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Búsqueda semántica en aplicaciones móviles: el modelo se integra como reranker en una app de iPad que ejecuta todo el pipeline en el dispositivo, reordenando fragmentos de texto sagrado según la consulta del usuario sin conexión.
- RAG offline para documentación personal: permite construir asistentes de consulta sobre corpus privados que funcionan sin enviar datos a la nube, gracias a su tamaño reducido y a la inferencia MLX.
- Segunda etapa de recuperación en sistemas de búsqueda: tras un retriever inicial que devuelve decenas de candidatos, el reranker puntúa y reordena los resultados para mejorar la precisión de la respuesta final.
- Aplicaciones de estudio y referencia: la propia model card indica su uso en una app de estudio del Bhagavad Gita y los Upanishads, donde el reranker selecciona los pasajes más relevantes para cada pregunta.
- Prototipado rápido en Mac: al estar cuantizado en 8 bits y en formato MLX, permite experimentar con pipelines de reranking en un Mac sin infraestructura adicional.
- Filtrado de resultados en motores de búsqueda internos: útil en entornos con recursos limitados donde no se puede desplegar un reranker de mayor tamaño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al tratarse de una cuantización de 8 bits de un modelo de 0.6B parámetros, el peso de los pesos ronda los 0.6 GB, por lo que la memoria necesaria para inferencia es muy reducida (del orden de 1-2 GB incluyendo overhead).
- GPU recomendadas: hardware Apple Silicon (M1, M2, M3, M4 y superiores) con memoria unificada; el modelo está empaquetado para MLX, no para CUDA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no está pensado para GPUs NVIDIA en este formato.
- Opciones de despliegue: MLX (librería nativa de Apple); para otros entornos habría que recurrir al modelo base en formato estándar.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-Reranker-0.6B-8bit-mlx (este) | 595.776.512 | no disponible | Apache 2.0 | safetensors MLX 8-bit | Cuantización MLX para Apple Silicon |
| Qwen/Qwen3-Reranker-0.6B (base) | no disponible | no disponible | Apache 2.0 | safetensors | Modelo original sin cuantizar |
| Otros rerankers de la familia Qwen3 | no disponible | no disponible | Apache 2.0 | no disponible | No se dispone de datos en la informacion proporcionada |

No se dispone de información suficiente para comparar con alternativas de otros fabricantes (por ejemplo, rerankers de BGE o Cohere) en términos de rendimiento o contexto.

## Limitaciones y advertencias

- Es un modelo de reranking, no de generación: no produce texto ni respuestas, solo puntuaciones de relevancia.
- La cuantización en 8 bits puede introducir una ligera degradación en la precisión del ranking respecto al modelo base, aunque la model card no cuantifica esta pérdida.
- Formato específico para MLX: no es directamente utilizable en entornos CUDA, vLLM o llama.cpp sin conversión.
- No se dispone de información sobre sesgos, idiomas soportados ni riesgos de alucinación (al no ser generativo, el riesgo de alucinación se traslada al sistema que consume sus puntuaciones).
- Licencia Apache 2.0: permite uso comercial, pero se recomienda conservar la atribución a los autores originales del modelo base.
- Repositorio con muy pocas descargas (29) y sin likes: comunidad reducida, menor soporte y validación externa.
- No se dispone de datos de benchmarks que permitan evaluar su calidad frente a alternativas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/shobsd/Qwen3-Reranker-0.6B-8bit-mlx
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-0.6B
- Librería MLX: no disponible en la información proporcionada
- Paper o blog del modelo base: no disponible en la información proporcionada
