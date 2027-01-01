# Tiendat88/japanese-reranker-cross-encoder-small-v1-mlx-8bit

## Resumen

`Tiendat88/japanese-reranker-cross-encoder-small-v1-mlx-8bit` es una cuantización de 8 bits en formato MLX del cross-encoder japonés `hotchpotch/japanese-reranker-cross-encoder-small-v1`, pensado para reordenar resultados de búsqueda según su relevancia para una consulta en japonés. La conversión es de carácter comunitario y no está afiliada a los autores originales.

El modelo resuelve el paso de reordenamiento (reranking) dentro de un pipeline de recuperación de información: recibe pares consulta-documento y devuelve una puntuación de relevancia. Está optimizado para ejecutarse en Apple Silicon mediante la librería `mlx-embeddings`, con un peso aproximado de 125 MB, lo que lo hace adecuado para despliegues locales en equipos Mac.

Se trata de una arquitectura XLM-RoBERTa (encoder transformer) con cabeza de clasificación, licencia MIT y soporte exclusivo del idioma japonés. Su relevancia ahora radica en el ahorro de memoria (125 MB frente a 471 MB del original) manteniendo una correlación de puntuaciones de 1,0000 con el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) con cabeza de clasificación |
| Parametros totales | No disponible (recuento sin verificar; no se infiere del tamaño del repo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible de forma explícita; el ejemplo de uso trunca a 512 tokens |
| Tipos de cuantizacion | 8 bits en formato MLX (existe también una variante 6-bit) |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | MLX safetensors (incluye `classifier.safetensors` para la cabeza de scoring) |

## Arquitectura y entrenamiento

El modelo es una cuantización de 8 bits del cross-encoder `hotchpotch/japanese-reranker-cross-encoder-small-v1`, construido sobre XLM-RoBERTa. El paso de cuantización reduce el peso de 471 MB a 125 MB en Apple Silicon, manteniendo la cabeza de clasificación en un archivo separado (`classifier.safetensors`) porque `mlx-embeddings` no proporciona una clase de scoring para esta arquitectura; la puntuación se calcula manualmente con la capa densa, la función `tanh` y la proyección de salida.

Los detalles de entrenamiento (número de tokens, composición del dataset, uso de RLHF/DPO) no están disponibles en la información proporcionada; la model card remite a la página del modelo base para esa información. No se publican innovaciones técnicas destacables más allá del propio proceso de cuantización MLX.

## Capacidades

- Reordenamiento (reranking) de pares consulta-documento mediante cross-encoder en japonés.
- Puntuación de relevancia continua (logits brutos, no normalizados a 0–1).
- Procesamiento de textos truncados a 512 tokens.
- Ejecución local en Apple Silicon con `mlx-embeddings`.
- No dispone de generación de texto, tool calling, agentes, visión ni capacidades multilingües fuera del japonés.

## Casos de uso

- Por ejemplo, un sistema de búsqueda documental en japonés: recuperar candidatos con un retriever (denso o lexical) y reordenarlos con este cross-encoder para priorizar los más relevantes antes de responder al usuario.
- Atención al cliente sobre FAQ japonés: reordenar las respuestas candidatas de un soporte interno según la pregunta del cliente; encaja por su reducido peso (125 MB) y su ejecución local en equipos Mac.
- RAG en japonés en entornos sin GPU dedicada: usar el reranker en pipelines de generación aumentada para filtrar y ordenar pasajes recuperados antes de pasarlos al modelo generador.
- Búsqueda en base de conocimiento interna japonesa desplegada en portátiles Apple: al requerir solo Apple Silicon y no depender de CUDA, funciona en estaciones de trabajo de desarrollo.
- Filtrado de resultados para agentes de búsqueda: seleccionar los 5–10 documentos más relevantes entre 20 candidatos recuperados (el escenario evaluado en la model card), reduciendo el ruido antes de un paso posterior.
- Evaluación offline de pipelines de búsqueda japoneses: puntuar pares consulta-documento para medir la calidad del reranking en desarrollos locales, con código de ejemplo directo en la model card.

## Benchmarks y rendimiento

Los datos publicados en la model card comparan el modelo cuantizado con el original. La evaluación se realizó sobre 200 consultas por conjunto, reordenando 20 candidatos recuperados con `Vietnamese_Embedding_v2` y con el pasaje correcto siempre presente; los textos se truncaron a 512 tokens y solo se midió japonés. Las puntuaciones no son comparables con tablas de ranking públicas y son logits brutos.

| Modelo | Tamaño | JaQuAD nDCG@10 | JaGovFaqs nDCG@10 | Correlación con el original |
|---|---|---|---|---|
| Original | 471 MB | 76,6 | 86,4 | – |
| 8-bit (este modelo) | 125 MB | 76,3 | 86,2 | 1,0000 |
| 6-bit | 96 MB | 75,6 | 86,0 | 0,9997 |

## Requisitos de hardware

- Tamaño del repositorio: 0,1 GB (peso de 125 MB según la model card).
- Hardware objetivo: Apple Silicon (Mac con chip Apple); no se indica soporte CUDA.
- Opción de despliegue: `mlx-embeddings` con `mlx.core`; no se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- VRAM estimada: no disponible de forma explícita; por el tamaño de los pesos (125 MB) cabe holgadamente en memoria unificada de Apple Silicon.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | nDCG@10 (JaQuAD / JaGovFaqs) | Licencia | Disponibilidad |
|---|---|---|---|---|
| Original (`hotchpotch/japanese-reranker-cross-encoder-small-v1`) | 471 MB | 76,6 / 86,4 | MIT | Hugging Face |
| Este modelo (MLX 8-bit) | 125 MB | 76,3 / 86,2 | MIT | Hugging Face |
| MLX 6-bit (`Tiendat88/...-mlx-6bit`) | 96 MB | 75,6 / 86,0 | MIT | Hugging Face |

No se han detallado otros modelos comparables en la información disponible; las tres variantes comparten base y arquitectura.

## Limitaciones y advertencias

- Solo soporta japonés; no se evaluó ni se indica soporte para otros idiomas.
- Los textos se truncan a 512 tokens, por lo que documentos largos pierden contenido.
- Las puntuaciones son logits brutos sin normalizar a 0–1; cualquier umbralizacion debe hacerse con cuidado.
- Es una conversión comunitaria no afiliada a los autores originales; los detalles de entrenamiento y las limitaciones completas deben consultarse en el modelo base.
- Los benchmarks publicados usan un protocolo no comparable con tablas de ranking (200 consultas, 20 candidatos con el pasaje correcto siempre presente), por lo que no reflejan rendimiento absoluto.
- No se han documentado sesgos específicos ni tasas de alucinación en la información disponible, pero al ser un reranker no genera texto.
- Licencia MIT, permisiva para uso comercial; sin restricciones adicionales indicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/japanese-reranker-cross-encoder-small-v1-mlx-8bit
- Modelo base: https://huggingface.co/hotchpotch/japanese-reranker-cross-encoder-small-v1
- Variante 6-bit: https://huggingface.co/Tiendat88/japanese-reranker-cross-encoder-small-v1-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
