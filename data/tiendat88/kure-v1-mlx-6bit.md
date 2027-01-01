# Tiendat88/KURE-v1-mlx-6bit

## Resumen

KURE-v1-mlx-6bit es una cuantización de 6 bits en formato MLX del modelo de embeddings `nlpai-lab/KURE-v1`, publicada por el usuario comunitario Tiendat88. Su propósito es ejecutar búsqueda semántica en coreano sobre hardware Apple silicon (Mac con chips de la serie M) mediante la librería `mlx-embeddings`, reduciendo el peso del modelo original de 2,27 GB a 462 MB. No es un modelo de generación de texto, sino un encoder de frases que produce vectores normalizados para similitud semántica y recuperación de documentos (pipeline `sentence-similarity`).

Se trata de una conversión no oficial: el autor original del modelo base es nlpai-lab y esta versión no está afiliada a ellos. La cuantización se realiza con precisión de 6 bits, lo que comprime notablemente el modelo manteniendo una similitud coseno de 0,9962 respecto al original según los datos del autor. La ficha incluye la tabla comparativa de la model card con métricas en Ko-StrategyQA y XPQA ko, aunque con corpus reducidos y no comparables con leaderboards.

Es relevante para desarrolladores que necesiten indexar y consultar documentation en coreano en entornos locales sin GPU dedicada, aprovechando la aceleración de MLX en Mac. El modelo hereda la arquitectura xlm-roberta y la licencia MIT del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | xlm-roberta (según tags; encoder transformer) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (truncación recomendada en el ejemplo de uso) |
| Tipos de cuantizacion | 6-bit (MLX) |
| Idiomas soportados | coreano (ko) |
| Licencia | MIT |
| Formato de pesos | safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo es una cuantización de 6 bits en formato MLX del encoder `nlpai-lab/KURE-v1`. La arquitectura subyacente es xlm-roberta, un transformer encoder multilingüe, aunque el modelo está especializado y evaluado únicamente en coreano. La cuantización se realiza con la librería MLX de Apple, orientada a inferencia en Apple silicon. El autor indica que el vector de embedding debe extraerse del token CLS y normalizarse, y advierte de que no debe usarse el `text_embeds` de la librería, que aplica mean-pooling y no es el método esperado por este modelo.

No se dispone de detalles sobre el proceso de entrenamiento del modelo original en la información proporcionada: no constan número de tokens de entrenamiento, composición del dataset ni si hubo RLHF, DPO o aprendizaje contrastivo específico. La model card remite al repositorio de `nlpai-lab/KURE-v1` para los detalles de entrenamiento, limitaciones y citación.

## Capacidades

- Generación de embeddings de frases para recuperación semántica y similitud coseno entre consultas y documentos.
- Extracción del vector mediante token CLS con normalización L2, tal como se indica en el ejemplo de uso.
- Búsqueda semántica en coreano sobre corpus de documentos, con truncación a 512 tokens.
- Implementación optimizada para MLX y Apple silicon (`mlx-embeddings`).
- No se documentan capacidades de generación de texto, razonamiento de múltiples pasos, tool calling, visión, audio ni capacidades multilingües más allá del coreano.
- No consta soporte de agentes ni modo thinking.

## Casos de uso

- Búsqueda semántica local en coreano sobre documentos internos: el modelo permite indexar textos y consultar por similitud semántica en un Mac sin GPU dedicada, con 462 MB de peso y ejecución vía MLX.
- Recuperación de información para RAG en coreano: como encoder de embeddings puede alimentar un pipeline de question answering sobre corpus coreano, truncando entradas a 512 tokens.
- FAQs y atención al cliente en coreano: el modelo puede encajar en un sistema de recuperación de respuestas que mapea preguntas entrantes a artículos existentes por similitud coseno.
- Búsqueda en bases de conocimiento especializadas: la model card reporta resultados en Ko-StrategyQA (corpus de 2.000 documentos y 400 consultas), orientado a preguntas de razonamiento sobre documentos en coreano.
- Evaluación y agrupación de textos: clasificación zero-shot o clustering de documentos en coreano usando la similitud de los embeddings generados.
- Prototipado y demos en Apple silicon: gracias a la integración con MLX y al tamaño reducido, es viable ejecutar pruebas locales en MacBook o Mac Mini.
- Deduplicación de contenidos en coreano: comparación de similitud entre documentos para detectar duplicados semánticos.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión en la model card (corpus reducidos, no comparables con leaderboards):

| Modelo | Tamaño | Ko-StrategyQA nDCG@10 | XPQA ko nDCG@10 | Similitud coseno con el original |
|---|---|---|---|---|
| Original | 2.27 GB | 86.4 | 38.6 | – |
| MLX 8-bit | 604 MB | 86.5 | 38.7 | 0.9997 |
| MLX 6-bit (este modelo) | 462 MB | 86.6 | 38.2 | 0.9962 |

Notas del autor: Ko-StrategyQA se evalúa con 400 consultas y 2.000 documentos muestreados de un corpus de 9.251; XPQA ko con 400 consultas y 889 documentos. Los corpus están marcados como muestreados, por lo que las puntuaciones son más altas que sobre el corpus completo y no comparables con los rankings públicos. Los textos se truncan a 512 tokens. Solo se midió coreano.

## Requisitos de hardware

- Tamaño del repositorio: 0,5 GB (462 MB según el autor), adecuado para ejecución en equipos con Apple silicon.
- Orientado a MLX y Apple silicon (chips de la serie M), no a CUDA.
- No se dispone de estimaciones de VRAM dedicada al no ser un flujo de GPU convencional; el modelo está pensado para memoria unificada de Mac.
- Despliegue mediante la librería `mlx-embeddings` (`pip install mlx-embeddings`) con el ejemplo de carga proporcionado en la model card.
- No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI para esta conversión concreta.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KURE-v1-mlx-6bit (este modelo) | 462 MB | no disponible | 512 tokens | MIT | MLX, Apple silicon |
| nlpai-lab/KURE-v1 | 2.27 GB | no disponible | 512 tokens | MIT | Formato original del base |
| KURE-v1-mlx-8bit | 604 MB | no disponible | 512 tokens | MIT | MLX, Apple silicon |

Otros modelos comparables (por ejemplo, otros encoders de embeddings coreanos) no aparecen en la información disponible; no se dispone de tabla comparativa ampliada.

## Limitaciones y advertencias

- Conversión comunitaria no oficial: no está afiliada al autor original (`nlpai-lab`) y el autor no garantiza equivalencia exacta con el modelo base, aunque reporta una similitud coseno de 0,9962.
- Evaluación limitada: solo se comprobó coreano y con corpus reducidos; las métricas no son comparables con leaderboards públicos.
- Contexto limitado: truncación a 512 tokens, lo que puede perder información en documentos largos.
- Idiomas: solo coreano; no se documenta rendimiento multilingüe.
- Riesgo de alucinación: al ser un modelo de embeddings, no genera texto, pero la calidad de la recuperación dependerá del corpus y de la normalización correcta de los vectores.
- Uso correcto de la salida: debe usarse el vector del token CLS y no `text_embeds` de la librería, que aplica mean-pooling y no corresponde a este modelo.
- Licencia MIT heredada del modelo base; el autor remite a la model card de `nlpai-lab/KURE-v1` para detalles legales y condiciones.
- Hardware: la librería MLX está orientada a Apple silicon; no hay flujo documentado para GPUs NVIDIA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/KURE-v1-mlx-6bit
- Modelo original: https://huggingface.co/nlpai-lab/KURE-v1
- Versión MLX 8-bit del mismo autor: https://huggingface.co/Tiendat88/KURE-v1-mlx-8bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
