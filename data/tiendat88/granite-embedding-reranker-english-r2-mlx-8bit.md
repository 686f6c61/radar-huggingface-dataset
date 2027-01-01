# Tiendat88/granite-embedding-reranker-english-r2-mlx-8bit

## Resumen

`Tiendat88/granite-embedding-reranker-english-r2-mlx-8bit` es una conversión comunitaria a 8 bits en formato MLX del reranker `ibm-granite/granite-embedding-reranker-english-r2` de IBM, pensada para ejecutarse en Apple Silicon mediante la librería `mlx-embeddings`. Su función es reordenar documentos candidatos devueltos por un recuperador (retrieval) según su relevancia respecto a una consulta, devolviendo una puntuación logit cruda por par consulta-documento.

El modelo base emplea arquitectura ModernBERT y está especializado en inglés (etiqueta de idioma `en`), con un pipeline `text-ranking`. La conversión reduce el tamaño del repositorio a 169 MB (frente a los 598 MB del original en precisión completa), manteniendo una correlación de puntuaciones de 1.0000 con la versión no cuantizada y los mismos valores de nDCG@10 en las pruebas del autor de la conversión.

Es relevante porque permite desplegar un reranker de calidad sobre hardware Apple (Mac con chip M-series) sin GPU dedicada, integrándolo en pipelines de búsqueda semántica y RAG en local. No está afiliado al autor original y la información de entrenamiento, limitaciones y citación debe consultarse en el repositorio oficial de IBM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (transformer encoder, base del modelo original) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el ejemplo de uso trunca a 512 tokens |
| Tipos de cuantizacion | 8-bit (MLX); existe variante comunitaria adicional en 6-bit |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), con cabecera de clasificación separada en `classifier.safetensors` |

## Arquitectura y entrenamiento

El modelo se basa en `ibm-granite/granite-embedding-reranker-english-r2`, un reranker de arquitectura ModernBERT que puntúa pares consulta-documento. La conversión aplica cuantización de 8 bits en formato MLX para Apple Silicon; la cabeza de clasificación (capa densa, normalización de capa y clasificador con bias) se almacena por separado en `classifier.safetensors` y se aplica manualmente en el código de ejemplo, de modo que se reproduce la función de activación original y se devuelven logits crudos.

No se dispone de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO en la información proporcionada; esos datos remiten al repositorio original de IBM. La conversión comunitaria no modifica el entrenamiento, solo cuantiza los pesos.

## Capacidades

- Reordenación (reranking) de documentos candidatos por relevancia respecto a una consulta, devolviendo puntuaciones logit por par.
- Puntuación de pares consulta-documento por lotes (batching) con padding y truncado configurable (ejemplo con `max_length=512`).
- Integración con `mlx-embeddings` y ejecución en Apple Silicon.
- Uso como segunda etapa en pipelines de búsqueda semántica y RAG.
- Soporte de idioma inglés únicamente.
- No se indica soporte de tool calling, agentes, visión ni modo thinking en la información disponible.

## Casos de uso

- Búsqueda semántica en local sobre Mac: recuperar candidatos con un modelo de embeddings y reordenarlos con este reranker para mejorar la precisión del top-k, aprovechando su formato MLX para Apple Silicon.
- Pipelines de RAG en estación de trabajo Apple: reordenar fragmentos recuperados antes de pasarlos al LLM generador, con un modelo de 169 MB que cabe en memoria sin GPU dedicada.
- Búsqueda documental en inglés para intranets o bases de conocimiento: puntuar consultas y pasajes en lotes y filtrar los de mayor logit.
- Asistentes de preguntas y respuestas sobre documentación técnica en inglés: mejorar la selección de contexto relevante antes de la respuesta.
- Evaluación y prototipado de sistemas de recuperación: comparar configuraciones de retrieval usando las puntuaciones logit como señal de relevancia.
- Resumen y clasificación de resultados de bases de datos académicas (por ejemplo, SciFact en inglés): reordenar pasajes candidatos por relevancia.
- Despliegue de bajo coste en Mac mini o MacBook para demos de edición y búsqueda sin infraestructura cloud.

## Benchmarks y rendimiento

Datos proporcionados por el autor de la conversión (200 consultas por conjunto, 20 candidatos recuperados por consulta con `Vietnamese_Embedding_v2`, el pasaje correcto siempre incluido, textos truncados a 512 tokens; puntuaciones no comparables con leaderboards; medido solo en inglés):

| Modelo | Tamaño | XQuAD en nDCG@10 ↑ | SciFact nDCG@10 ↑ | Correlación de puntuaciones con el original ↑ |
|---|---|---|---|---|
| Original | 598 MB | 99.8 | 87.6 | – |
| 8-bit (este modelo) | 169 MB | 99.8 | 87.6 | 1.0000 |
| 6-bit (variante) | 132 MB | 99.8 | 87.4 | 0.9998 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible para este modelo.

## Requisitos de hardware

- Tamaño del repositorio: 0.2 GB (169 MB según la model card), compatible con memoria unificada de Apple Silicon.
- VRAM/memoria estimada: no disponible de forma explícita; el tamaño reducido permite ejecución en Mac con chip Apple M-series sin GPU dedicada.
- GPU recomendadas: Apple Silicon (M-series) mediante MLX; no se indica compatibilidad con GPU NVIDIA en la información disponible.
- Cabe en hardware de consumo: sí, en Mac con chip Apple; no se indica compatibilidad con CUDA/consumer GPU NVIDIA.
- Opciones de despliegue: `mlx-embeddings` (librería indicada), con descarga vía `huggingface_hub`; no se indican vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento (nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (8-bit MLX) | 169 MB | no disponible (ejemplo a 512 tokens) | XQuAD en 99.8; SciFact 87.6 | apache-2.0 | Hugging Face (comunidad) |
| Original `ibm-granite/granite-embedding-reranker-english-r2` | 598 MB | no disponible | XQuAD en 99.8; SciFact 87.6 | apache-2.0 | Hugging Face (IBM) |
| Variante 6-bit MLX | 132 MB | no disponible (ejemplo a 512 tokens) | XQuAD en 99.8; SciFact 87.4 | apache-2.0 | Hugging Face (comunidad) |

No se dispone de comparación con otros rerankers de la competencia en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta inglés (etiqueta `en`); no se ha medido rendimiento en otros idiomas.
- Los benchmarks reportados usan un protocolo propio (200 consultas, 20 candidatos, pasaje correcto siempre incluido) y no son comparables con leaderboards públicos.
- Las puntuaciones son logits crudos, no normalizados a 0–1; requieren interpretación o calibración según el caso de uso.
- El truncado de textos a 512 tokens en el ejemplo limita la evaluación de documentos largos; la longitud de contexto real no está documentada.
- Es una conversión comunitaria no afiliada a IBM; para detalles de entrenamiento, sesgos y limitaciones hay que consultar el repositorio original.
- Riesgo de alucinación no aplica directamente (es un reranker, no un generador), pero puede asignar puntuaciones altas a pasajes irrelevantes en dominios fuera de distribución.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base original.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Tiendat88/granite-embedding-reranker-english-r2-mlx-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-embedding-reranker-english-r2
- Variante 6-bit: https://huggingface.co/Tiendat88/granite-embedding-reranker-english-r2-mlx-6bit
- Librería `mlx-embeddings`: https://github.com/Blaizzy/mlx-embeddings
