# Tiendat88/japanese-reranker-cross-encoder-base-v1-mlx-8bit

## Resumen

`Tiendat88/japanese-reranker-cross-encoder-base-v1-mlx-8bit` es una cuantización de 8 bits en formato MLX del modelo `hotchpotch/japanese-reranker-cross-encoder-base-v1`, un cross-encoder BERT en japonés especializado en reordenar (reranking) resultados de búsqueda. Lo publica el usuario Tiendat88 como conversión comunitaria, no afiliada a los autores originales, y está pensado para ejecutarse en Apple Silicon mediante la librería `mlx-embeddings`.

El modelo resuelve el problema de la segunda fase de un pipeline de recuperación de información: dada una consulta y un conjunto de documentos candidatos devueltos por un retriever, asigna una puntuación de relevancia a cada par (consulta, documento) para reordenarlos. Al ser un cross-encoder, procesa consulta y documento conjuntamente, lo que suele ofrecer mayor precisión que un bi-encoder a costa de mayor coste computacional por par.

Su relevancia práctica radica en el tamaño reducido: 118 MB frente a los 445 MB del original, con una correlación de puntuaciones de 1.0000 respecto al modelo base en las evaluaciones publicadas por el autor de la conversión. La arquitectura es BERT base con una cabeza de clasificación binaria, ventana de contexto de 512 tokens y licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (cross-encoder) con cabeza de clasificación |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la evaluación publicada) |
| Tipos de cuantizacion | 8 bits (MLX); el autor publica también una variante de 6 bits |
| Idiomas soportados | Japones (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), con la cabeza de clasificación en `classifier.safetensors` |

## Arquitectura y entrenamiento

El modelo es una cuantización de 8 bits del cross-encoder `hotchpotch/japanese-reranker-cross-encoder-base-v1`, de arquitectura BERT base. La cuantización se ha realizado para MLX, el framework de Apple para ejecución en chips de la serie M. La cabeza de clasificación no está integrada en la clase de modelo de `mlx-embeddings`, por lo que el autor la almacena por separado en `classifier.safetensors` y debe aplicarse manualmente en el código de inferencia (producto matricial de la salida del pooler con los pesos de la cabeza más el sesgo).

No se dispone de información sobre el entrenamiento original (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas) en la información proporcionada; el autor remite a la model card del modelo base `hotchpotch/japanese-reranker-cross-encoder-base-v1` para esos detalles. Tampoco se documenta qué método de cuantización (por ejemplo, group-wise o affine) se ha empleado más allá de la indicación de 8 bits.

## Capacidades

- Reordenación de resultados de búsqueda: puntúa pares (consulta, documento) y permite ordenar candidatos por relevancia.
- Procesamiento de texto en japonés exclusivamente.
- Cross-encoder: evalúa consulta y documento de forma conjunta, capturando interacciones entre ambos.
- Ventana de 512 tokens con truncado.
- Inferencia en Apple Silicon mediante `mlx-embeddings` y `mlx.core`.
- Puntuaciones en bruto (logits), no normalizadas al rango 0-1.
- No se documentan capacidades de generación, tool calling, agentes, visión ni audio: el modelo solo produce una puntuación de relevancia.

## Casos de uso

- Búsqueda empresarial en japonés: como segunda fase de un pipeline RAG o de búsqueda documental, reordenar los 20-50 candidatos devueltos por un bi-encoder o un índice BM25 antes de mostrar resultados o pasarlos al generador. El bajo tamaño (118 MB) permite ejecutarlo en el mismo portátil que aloja el resto del pipeline.
- Atención al cliente automatizada: priorizar artículos de una base de conocimiento japonesa para responder consultas de usuarios, usando el reranker para asegurar que el fragmento más relevante entra en el prompt del LLM.
- Búsqueda interna en aplicaciones macOS/iOS: integrar el modelo en una app nativa de Apple Silicon para búsqueda semántica local sin depender de servicios en la nube.
- Evaluación offline de sistemas de recuperación: generar puntuaciones de relevancia para pares consulta-documento en experimentos de ajuste de retrievers sin necesidad de GPU dedicada.
- Prototipado de pipelines RAG en japonés: validar rápidamente la mejora de calidad que aporta un reranker cross-encoder antes de invertir en un despliegue con modelos de mayor tamaño.
- Filtrado de candidatos en motores de FAQ o foros: ordenar respuestas candidatas a una pregunta en japonés y descartar las de baja puntuación antes de la presentación al usuario.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por el autor de la conversión, medidos sobre 200 consultas por conjunto con 20 candidatos recuperados por `Vietnamese_Embedding_v2` (siempre con el pasaje correcto incluido), textos truncados a 512 tokens y solo en japonés. Según el propio autor, estos resultados no son comparables con leaderboards.

| Modelo | Tamano | JaQuAD nDCG@10 | JaGovFaqs nDCG@10 | Correlacion de puntuaciones con el original |
|---|---|---|---|---|
| Original (hotchpotch) | 445 MB | 61.8 | 74.5 | — |
| MLX 8-bit (este modelo) | 118 MB | 61.9 | 74.6 | 1.0000 |
| MLX 6-bit | 91 MB | 62.0 | 74.2 | 0.9991 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada para inferencia: aproximadamente 118 MB de pesos, más overhead de activaciones y tokenizador; el modelo cabe holgadamente en cualquier Mac con Apple Silicon.
- GPU recomendadas: no aplica GPU dedicada; está diseñado para chips Apple de la serie M (M1 o superior). No se documenta compatibilidad con CUDA.
- No cabe en el sentido estricto de "GPU de consumo NVIDIA" porque el formato es MLX, específico de Apple Silicon; en Mac, cabe en todos los modelos actuales.
- Opciones de despliegue: `mlx-embeddings` (librería principal), con dependencias `fugashi` y `unidic-lite` para la tokenización japonesa. No se documenta integración con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el tamaño reducido sugiere coste bajo, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Rendimiento (nDCG@10 JaQuAD / JaGovFaqs) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88 MLX 8-bit | 118 MB | 512 tokens | 61.9 / 74.6 | MIT | HF, MLX |
| hotchpotch original | 445 MB | 512 tokens | 61.8 / 74.5 | MIT | HF |
| Tiendat88 MLX 6-bit | 91 MB | 512 tokens | 62.0 / 74.2 | MIT | HF, MLX |

No se dispone de información sobre otros rerankers japoneses comparables en la información proporcionada, por lo que no se incluyen alternativas adicionales.

## Limitaciones y advertencias

- Solo soporta japonés; su uso con otros idiomas producirá puntuaciones sin validez.
- Ventana limitada a 512 tokens: los fragmentos más largos se truncan.
- Las puntuaciones son logits en bruto, no probabilidades normalizadas 0-1; requieren transformación si se van a interpretar como relevancia absoluta.
- Los benchmarks publicados proceden del autor de la conversión, con un protocolo no estándar (200 consultas, 20 candidatos recuperados con un modelo concreto), y no son comparables con leaderboards.
- Es una conversión comunitaria no afiliada a los autores originales; el código de inferencia debe aplicar manualmente la cabeza de clasificación, lo que añade riesgo de implementación incorrecta.
- No se documenta el entrenamiento original ni posibles sesgos del modelo base; consúltese la model card de `hotchpotch/japanese-reranker-cross-encoder-base-v1`.
- Restricción de plataforma: el formato MLX solo se ejecuta en Apple Silicon; no es directamente utilizable en GPUs NVIDIA ni en entornos Linux con CUDA.
- Licencia MIT, sin restricciones conocidas para uso comercial, heredada del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/japanese-reranker-cross-encoder-base-v1-mlx-8bit
- Modelo base original: https://huggingface.co/hotchpotch/japanese-reranker-cross-encoder-base-v1
- Variante 6-bit: https://huggingface.co/Tiendat88/japanese-reranker-cross-encoder-base-v1-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
