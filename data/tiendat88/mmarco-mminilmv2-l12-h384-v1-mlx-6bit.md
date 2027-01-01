# Tiendat88/mmarco-mMiniLMv2-L12-H384-v1-mlx-6bit

## Resumen

Tiendat88/mmarco-mMiniLMv2-L12-H384-v1-mlx-6bit es una conversión comunitaria a 6 bits en formato MLX del cross-encoder multilingüe `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`, pensada para reordenar (reranking) resultados de búsqueda en Apple silicon. No es un modelo generativo: es un reranker de arquitectura XLM-RoBERTa que puntúa pares (consulta, documento) y devuelve un score de relevancia. La conversión ocupa 96 MB en el repositorio, frente a los 471 MB del modelo original en precisión completa.

El modelo resuelve el segundo estadio de un pipeline de recuperación de información: dado un conjunto de candidatos recuperados por un retriever (en la model card se usan 20 pasajes recuperados con Vietnamese_Embedding_v2), reordena los documentos según su adecuación a la consulta. Es relevante ahora porque permite ejecutar reranking multilingüe de 14 idiomas en hardware Apple sin GPU dedicada, con una pérdida mínima frente al original: nDCG@10 de 97,9 frente a 98,1 en XQuAD vietnamita y correlación de scores de 0,9989.

La conversión la ha publicado el usuario Tiendat88 el 1 de enero de 2027 y no está afiliada a los autores originales. Se distribuye bajo licencia Apache 2.0, igual que el modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder, cross-encoder con cabeza de clasificación dense + tanh + out_proj) |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la model card; el ejemplo de uso trunca a 512 tokens |
| Tipos de cuantización | 6 bits (MLX); existe también una versión de 8 bits del mismo autor |
| Idiomas soportados | en, ar, zh, nl, fr, de, hi, in, it, ja, pt, ru, es, vi, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base es un cross-encoder basado en XLM-RoBERTa con 12 capas y dimensión oculta de 384 (según el nombre del checkpoint). Procesa conjuntamente la consulta y el documento como una única secuencia, toma la representación del token [CLS] (`last_hidden_state[:, 0]`) y la pasa por una cabeza de scoring compuesta por una capa `dense` con activación tanh y una capa `out_proj` que proyecta a un único logit de relevancia. Los pesos de la cabeza se almacenan por separado en `classifier.safetensors` porque la librería `mlx-embeddings` no incluye una clase de scoring para esta arquitectura.

Esta versión es una cuantización a 6 bits en MLX (formato de Apple silicon) del checkpoint original `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`. No se ha reentrenado: los detalles de entrenamiento del modelo base (datos, tokens, uso de RLHF/DPO) no están incluidos en la información disponible y remiten a la model card del modelo original. La conversión es comunitaria y no tiene afiliación con los autores originales.

## Capacidades

- Reordenación de resultados de búsqueda: puntúa pares (consulta, pasaje) y devuelve un score continuo de relevancia (mayor = más relevante).
- Uso multilingüe en 14 idiomas (en, ar, zh, nl, fr, de, hi, in, it, ja, pt, ru, es, vi) con soporte declarado de `multilingual`.
- Ejecución nativa en Apple silicon mediante MLX y la librería `mlx-embeddings`.
- Integración en pipelines de búsqueda como segunda etapa tras un retriever vectorial o léxico.
- No dispone de generación de texto, tool calling, capacidades de agente ni razonamiento multi-paso: es exclusivamente un modelo de ranking.

## Casos de uso

- Reordenación en buscadores corporativos: tras recuperar 20–100 candidatos con un retriever vectorial, el modelo puntúa cada par consulta-documento y reordena los resultados por relevancia antes de mostrarlos al usuario.
- Búsqueda en bases de conocimiento multilingües: gracias al soporte de 14 idiomas, permite reordenar resultados en consultas en español, francés, alemán, vietnamita, etc., sobre un corpus mixto.
- RAG (retrieval-augmented generation): reordenar los pasajes recuperados antes de pasarlos al modelo generador reduce el ruido en el contexto y la probabilidad de alucinaciones.
- Atención al usuario sobre FAQ o documentación: priorizar la respuesta más adecuada entre varias candidatas recuperadas de una base de preguntas frecuentes.
- Ejecución local en portátiles Mac: al ocupar 96 MB en 6 bits, se puede desplegar en equipos con Apple silicon sin GPU dedicada para tareas de búsqueda personal o prototipos.
- Evaluación y filtrado de corpus: puntuar pares consulta-documento para construir conjuntos de entrenamiento de retrievers o filtrar datos irrelevantes en pipelines de curación.

## Benchmarks y rendimiento

Los datos publicados en la model card corresponden a dos conjuntos de evaluación en vietnamita, con 200 consultas cada uno y 20 candidatos recuperados por Vietnamese_Embedding_v2, siempre incluyendo el pasaje correcto. Los textos se truncan a 512 tokens. Los autores advierten de que estos scores no son comparables con tablas de leaderboard.

| Modelo | Tamaño | XQuAD vi nDCG@10 ↑ | Zalo Legal nDCG@10 ↑ | Correlación de score con el original ↑ |
|---|---|---|---|---|
| Original | 471 MB | 98,1 | 90,6 | – |
| MLX 8-bit | 125 MB | 98,1 | 90,2 | 0,9999 |
| MLX 6-bit (este) | 96 MB | 97,9 | 90,6 | 0,9989 |

Solo se han medido resultados en vietnamita; no hay datos de benchmarks en otros idiomas ni en tareas estándar como MMLU, HumanEval o GSM8K (no aplicables a un reranker).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 96 MB en 6 bits, por lo que el uso de memoria es del orden de cientos de MB incluyendo activaciones y tokenizador.
- GPU recomendadas: no disponible. El formato MLX está orientado a Apple silicon (M1, M2, M3, M4 y variantes Pro/Max/Ultra).
- Cabe en consumer GPU: sí, en cualquier Mac con chip Apple; no hay soporte documentado para GPUs NVIDIA/AMD en formato MLX.
- Opciones de despliegue: librería `mlx-embeddings` (recomendada en la model card), con carga de pesos vía `huggingface_hub`. No se documentan opciones para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento (nDCG@10 vi) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Original (cross-encoder/mmarco-mMiniLMv2-L12-H384-v1) | 471 MB | no disponible (truncado a 512 en pruebas) | 98,1 / 90,6 | Apache 2.0 | Hugging Face |
| MLX 8-bit (mismo autor) | 125 MB | idem | 98,1 / 90,2 | Apache 2.0 | Hugging Face |
| MLX 6-bit (este) | 96 MB | idem | 97,9 / 90,6 | Apache 2.0 | Hugging Face |

No se dispone en la información proporcionada de comparativas con otros rerankers como BGE-reranker o MiniLM-L6 cross-encoders; no disponibles.

## Limitaciones y advertencias

- Es una conversión comunitaria, no oficial de los autores originales del modelo base.
- Solo se ha evaluado en vietnamita; no hay datos de rendimiento en otros de los 14 idiomas declarados.
- Los benchmarks usan 200 consultas y 20 candidatos con el pasaje correcto siempre incluido, por lo que los scores no son comparables con leaderboards públicos.
- Los textos se truncan a 512 tokens en las pruebas; no se documenta una longitud de contexto máxima oficial.
- La cabeza de scoring no está integrada en `mlx-embeddings`: hay que cargarla manualmente desde `classifier.safetensors` y aplicar el cálculo dense + tanh + out_proj (código de ejemplo en la model card).
- Restricción de plataforma: el formato MLX está vinculado a Apple silicon; no es portable a GPUs NVIDIA/AMD sin conversión.
- Riesgo de sesgos y de alucinación no evaluado en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones declaradas por el modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/mmarco-mMiniLMv2-L12-H384-v1-mlx-6bit
- Modelo base: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
- Versión MLX 8-bit: https://huggingface.co/Tiendat88/mmarco-mMiniLMv2-L12-H384-v1-mlx-8bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
