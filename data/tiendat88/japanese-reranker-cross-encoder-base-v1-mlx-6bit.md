# Tiendat88/japanese-reranker-cross-encoder-base-v1-mlx-6bit

## Resumen

`japanese-reranker-cross-encoder-base-v1-mlx-6bit` es una cuantización en 6 bits del modelo `hotchpotch/japanese-reranker-cross-encoder-base-v1`, un cross-encoder para reordenar (reranking) resultados de búsqueda en japonés. El modelo original lo publicó el usuario `hotchpotch`; esta variante es una conversión comunitaria realizada por `Tiendat88`, no afiliada a los autores originales.

El modelo resuelve el problema de precisión en la recuperación documental: dada una consulta y un conjunto de pasajes candidatos obtenidos por un motor de búsqueda vectorial, asigna una puntuación de relevancia a cada par consulta-pasaje para reordenarlos. Frente al original (445 MB), esta versión ocupa 91 MB, lo que facilita su despliegue en Apple Silicon mediante la librería `mlx-embeddings`.

Es relevante porque permite ejecutar un paso de reranking en local en equipos con chip Apple sin recurrir a APIs externas, manteniendo una correlación de puntuaciones de 0,9991 con respecto al modelo original según las mediciones del autor de la conversión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT cross-encoder con cabeza de clasificación (clasificación de pares consulta-pasaje) |
| Parametros totales | no disponible (el recuento no se ha verificado; no debe inferirse del tamaño del repo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la tokenización usada en las mediciones del autor) |
| Tipos de cuantizacion | 6 bits (formato MLX) |
| Idiomas soportados | japonés (`ja`) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), con cabeza de clasificación en `classifier.safetensors` |

## Arquitectura y entrenamiento

Se trata de un cross-encoder basado en BERT que procesa conjuntamente la consulta y el pasaje candidato y produce una puntuación de relevancia (logit sin normalizar) a través de una cabeza de clasificación. La arquitectura concreta, los datos de entrenamiento y el procedimiento de ajuste (RLHF, DPO u otros) del modelo original no se detallan en la información disponible; remite a la model card de `hotchpotch/japanese-reranker-cross-encoder-base-v1`.

La innovación de esta variante es exclusivamente de cuantización: se ha comprimido el modelo original de 445 MB a 91 MB en 6 bits para su ejecución en Apple Silicon con `mlx-embeddings`. Dado que esta librería no incluye una clase de scoring para esta arquitectura, la cabeza de clasificación se almacena por separado en `classifier.safetensors` y debe aplicarse manualmente mediante multiplicación matricial más sesgo en el código de inferencia.

## Capacidades

- Reordenación (reranking) de pasajes candidatos para una consulta dada en japonés.
- Puntuación de pares consulta-pasaje mediante un logit continuo (cuanto mayor, más relevante).
- Procesamiento de textos de hasta 512 tokens.
- Ejecución local en Apple Silicon mediante `mlx-embeddings`.
- Requiere tokenizador japonés (`fugashi` y `unidic-lite` en el ejemplo de uso).
- No dispone de soporte integrado de tool calling, agentes, visión ni audio en la información disponible.

## Casos de uso

- Búsqueda documental interna en japonés: tras una primera etapa de recuperación vectorial (por ejemplo, con un modelo de embeddings), el reranker reordena los 20-100 candidatos y coloca primero los pasajes más relevantes para la consulta.
- Atención al cliente en japonés: ordenar respuestas o artículos de una base de conocimiento para mostrar primero el más pertinente a la pregunta del usuario.
- RAG en local para Mac: integrar el modelo en un pipeline de generación aumentada donde el reranking se ejecuta en el mismo equipo sin llamadas a API.
- Sistemas de búsqueda sobre documentación técnica o FAQ gubernamentales en japonés: el modelo ha sido evaluado en conjuntos como JaQuAD y JaGovFaqs con nDCG@10 de 62,0 y 74,2 respectivamente (mediciones del autor de la conversión).
- Clasificación de relevancia en corpus japoneses: usar las puntuaciones del cross-encoder como señal para filtrar documentos poco relevantes antes de procesarlos.
- Prototipado y evaluación en investigación: comparar el comportamiento del modelo cuantizado con el original gracias a la alta correlación de puntuaciones (0,9991).

## Benchmarks y rendimiento

El autor de la conversión publica las siguientes mediciones, realizadas con 200 consultas por conjunto, reordenando 20 candidatos por consulta (recuperados con `Vietnamese_Embedding_v2`, con el pasaje correcto siempre incluido), textos truncados a 512 tokens y solo en japonés. Los scores son logits brutos, no normalizados a 0-1, y no son comparables con tablas de leaderboards.

| Modelo | Tamaño | JaQuAD nDCG@10 | JaGovFaqs nDCG@10 | Correlación de puntuaciones con el original |
|---|---|---|---|---|
| Original | 445 MB | 61,8 | 74,5 | - |
| MLX 8-bit | 118 MB | 61,9 | 74,6 | 1,0000 |
| MLX 6-bit (este modelo) | 91 MB | 62,0 | 74,2 | 0,9991 |

## Requisitos de hardware

- Compromiso de memoria en disco: 91 MB para los pesos cuantizados en 6 bits y el archivo `classifier.safetensors`.
- Ejecución orientada a equipos con chip de Apple (Apple Silicon) mediante `mlx-embeddings`; no se indica compatibilidad con CUDA en la información disponible.
- Al ser un modelo cuantizado a 6 bits de 91 MB, cabe holgadamente en cualquier Mac con memoria unificada, incluidos modelos de gama base.
- Dependencias de despliegue: `mlx-embeddings`, `fugashi`, `unidic-lite` y `transformers` (para el tokenizador).
- Opciones de despliegue alternativas (vLLM, llama.cpp, Ollama, TGI): no disponible para este formato MLX.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Tamaño | Cuantización | nDCG@10 JaQuAD | nDCG@10 JaGovFaqs | Licencia | Librería |
|---|---|---|---|---|---|---|
| `hotchpotch/japanese-reranker-cross-encoder-base-v1` (original) | 445 MB | fp (presumiblemente bf16/fp32) | 61,8 | 74,5 | MIT | transformers |
| `Tiendat88/...-mlx-8bit` | 118 MB | 8 bits MLX | 61,9 | 74,6 | MIT | mlx |
| `Tiendat88/...-mlx-6bit` (este modelo) | 91 MB | 6 bits MLX | 62,0 | 74,2 | MIT | mlx |

## Limitaciones y advertencias

- Solo soporta japonés; no hay información sobre rendimiento multilingüe.
- La ventana de contexto está limitada a 512 tokens, suficiente para pasajes cortos pero no para documentos extensos.
- Las puntuaciones de relevancia son logits sin normalizar; es necesario definir un umbral o aplicar una función sigmoide si se quiere una probabilidad.
- La librería `mlx-embeddings` no incluye la cabeza de scoring para esta arquitectura; hay que aplicar `classifier.safetensors` manualmente, lo que añade riesgo de errores de integración.
- Las evaluaciones publicadas son del autor de la conversión, con un protocolo propio (200 consultas, 20 candidatos, recuperador `Vietnamese_Embedding_v2`) que no es comparable con benchmarks estándar.
- Es una conversión comunitaria no afiliada a los autores originales; no hay garantía de soporte.
- Riesgo de alucinación no aplicable directamente (es un modelo de ranking, no generativo), pero las puntuaciones pueden ser erróneas en consultas fuera de dominio.
- La cuantización a 6 bits puede introducir pequeñas diferencias respecto al original; la correlación medida es 0,9991.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/japanese-reranker-cross-encoder-base-v1-mlx-6bit
- Modelo original: https://huggingface.co/hotchpotch/japanese-reranker-cross-encoder-base-v1
- Variante 8-bit: https://huggingface.co/Tiendat88/japanese-reranker-cross-encoder-base-v1-mlx-8bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
