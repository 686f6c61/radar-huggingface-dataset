# Tiendat88/japanese-reranker-cross-encoder-small-v1-mlx-6bit

## Resumen

`Tiendat88/japanese-reranker-cross-encoder-small-v1-mlx-6bit` es una cuantización de 6 bits en formato MLX del reranker japonés `hotchpotch/japanese-reranker-cross-encoder-small-v1`, un cross-encoder basado en la arquitectura XLM-RoBERTa orientado a reordenar resultados de búsqueda según su relevancia respecto a una consulta. Lo publica el usuario de la comunidad Tiendat88, sin afiliación con los autores originales, y está pensado para ejecutarse en Mac con chip Apple mediante la librería `mlx-embeddings`.

El modelo ocupa 96 MB en disco (frente a los 471 MB del original en precisión completa) y mantiene una correlación de puntuaciones de 0,9997 con el modelo base, con una caída pequeña en calidad de ranking: 75,6 frente a 76,6 de nDCG@10 en JaQuAD y 86,0 frente a 86,4 en JaGovFaqs.

Su relevancia práctica está en que permite incorporar una etapa de reranking en japonés dentro de pipelines RAG en hardware de consumo Apple, sin GPU dedicada y con una huella de memoria muy reducida, a cambio de una integración manual del cabezal de clasificación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cross-encoder basado en XLM-RoBERTa (encoder transformer) con cabezal de clasificación |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | 512 tokens (truncado en la inferencia de referencia; no se documenta la longitud máxima del modelo base) |
| Tipos de cuantizacion | 6 bits (MLX); existe también una variante de 8 bits del mismo autor |
| Idiomas soportados | Japonés (ja) |
| Licencia | MIT |
| Formato de pesos | safetensors (pesos MLX) más `classifier.safetensors` para el cabezal de puntuación |

## Arquitectura y entrenamiento

Se trata de un cross-encoder: recibe pares (consulta, documento) y produce una puntuación de relevancia a partir del token especial de clasificación (`last_hidden_state[:, 0]`). El cabezal aplicado en el código de ejemplo es una capa densa con activación tanh seguida de una proyección lineal `out_proj` que devuelve un logit por par.

Esta versión concreta no ha sido entrenada por el autor del repositorio: es una conversión cuantizada a 6 bits del modelo `hotchpotch/japanese-reranker-cross-encoder-small-v1`, del que hereda los datos de entrenamiento y el procedimiento original. La model card remite explícitamente al repositorio del modelo base para consultar detalles de entrenamiento, limitaciones y citación, y no aporta información sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO. Tampoco se documenta ninguna innovación técnica más allá de la cuantización MLX.

## Capacidades

- Reranking de documentos en japonés: puntúa pares (consulta, pasaje) y permite reordenar una lista de candidatos recuperados.
- Puntuación de relevancia mediante logits sin normalizar, aplicables a ranking por orden relativo.
- Integración con `mlx-embeddings` sobre Apple silicon.
- Aplicación manual del cabezal de clasificación mediante `classifier.safetensors` (la librería no incluye una clase de scoring para esta arquitectura).
- Capacidad de truncado y padding por lotes mediante el tokenizador de Transformers (máximo 512 tokens en el ejemplo).
- No se documentan capacidades de generación de texto, tool calling, agentes, visión, audio ni modo de razonamiento.

## Casos de uso

- RAG en japonés sobre Mac: recuperar candidatos con un modelo de embeddings y reordenarlos con este cross-encoder antes de pasarlos al modelo generador, reduciendo el ruido en el contexto entregado al LLM.
- Búsqueda documental interna: indexar una base de documentos en japonés, recuperar los 20-50 más probables y reordenarlos con el cross-encoder para mejorar la precisión de los primeros resultados.
- Asistentes de soporte en japonés: seleccionar el fragmento de FAQ o manual más relevante para cada consulta del usuario antes de construir la respuesta.
- Prototipado local sin GPU: desarrollo y pruebas de pipelines de ranking en un portátil Apple gracias a los 96 MB del modelo y a la ejecución en MLX.
- Evaluación de calidad de recuperadores: usar las puntuaciones como referencia para comparar estrategias de chunking, embeddings o parámetros de búsqueda en corpus japoneses.
- Reranking en aplicaciones de comercio electrónico o catálogos: ordenar fichas de producto japonesas según su adecuación a la consulta del usuario en una etapa final del pipeline de búsqueda.

## Benchmarks y rendimiento

Los datos provienen de la evaluación del propio autor del repositorio: 200 consultas por conjunto, cada una con 20 pasajes recuperados por `Vietnamese_Embedding_v2` incluyendo siempre el pasaje correcto, textos truncados a 512 tokens y medición únicamente en japonés. Las puntuaciones son logits sin normalizar y no son comparables con tablas de leaderboards.

| Modelo | Tamaño | JaQuAD nDCG@10 | JaGovFaqs nDCG@10 | Correlación de puntuaciones con el original |
|---|---|---|---|---|
| Original (precisión completa) | 471 MB | 76,6 | 86,4 | – |
| MLX 8 bits | 125 MB | 76,3 | 86,2 | 1,0000 |
| MLX 6 bits (este modelo) | 96 MB | 75,6 | 86,0 | 0,9997 |

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 0,1 GB (96 MB según la model card); la memoria de trabajo durante la inferencia no está documentada.
- GPU recomendadas: chips Apple silicon (M1, M2, M3 y superiores) por el uso de MLX; no se documenta soporte para GPU NVIDIA.
- Cabida en GPU de consumo: el tamaño reducido lo hace apto para hardware Apple de gama base; no hay datos para otras plataformas.
- Opciones de despliegue: `mlx-embeddings` con `huggingface_hub` y `transformers` para el tokenizador; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MLX 6 bits) | 96 MB | 512 tokens (truncado en el ejemplo) | JaQuAD 75,6 / JaGovFaqs 86,0 nDCG@10 | MIT | Hugging Face, librería mlx |
| Original cross-encoder small v1 | 471 MB | no disponible | JaQuAD 76,6 / JaGovFaqs 86,4 nDCG@10 | MIT | Hugging Face |
| Versión MLX 8 bits | 125 MB | 512 tokens (truncado en el ejemplo) | JaQuAD 76,3 / JaGovFaqs 86,2 nDCG@10 | MIT | Hugging Face, librería mlx |

No se dispone de información sobre otros rerankers comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Solo japonés: el propio autor indica que únicamente se evaluó en japonés y la model card declara el idioma `ja`.
- Entrada limitada a 512 tokens en el código de referencia, con truncado explícito de consultas y documentos largos.
- Los benchmarks son una evaluación propia sobre 200 consultas por conjunto con un recuperador concreto; no son comparables con leaderboards públicos.
- Las puntuaciones de salida son logits sin normalizar; no deben interpretarse como probabilidades en rango 0-1 sin una calibración adicional.
- Es una conversión de la comunidad, no oficial: no hay garantías del autor original sobre el proceso de cuantización.
- Requiere aplicar manualmente el cabezal `classifier.safetensors`, ya que `mlx-embeddings` no ofrece una clase de scoring para esta arquitectura; un error en esta parte invalida el ranking.
- Al ser un cross-encoder, el coste crece linealmente con el número de pares consulta-documento, a diferencia de un bi-encoder.
- Licencia MIT heredada del modelo original; el uso comercial está permitido, pero se recomienda revisar la model card del modelo base para condiciones y citación.
- Riesgo de alucinación no aplica del mismo modo que en modelos generativos, pero sí existe riesgo de ordenar mal pasajes cuando la consulta y el documento superan los 512 tokens o quedan fuera de dominio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/japanese-reranker-cross-encoder-small-v1-mlx-6bit
- Modelo base: https://huggingface.co/hotchpotch/japanese-reranker-cross-encoder-small-v1
- Versión MLX 8 bits: https://huggingface.co/Tiendat88/japanese-reranker-cross-encoder-small-v1-mlx-8bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
