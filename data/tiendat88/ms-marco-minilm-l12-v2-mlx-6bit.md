# Tiendat88/ms-marco-MiniLM-L12-v2-mlx-6bit

## Resumen
`Tiendat88/ms-marco-MiniLM-L12-v2-mlx-6bit` es una cuantización de 6 bits en formato MLX del cross-encoder `cross-encoder/ms-marco-MiniLM-L12-v2`, un modelo de reranking de textos (pipeline `text-ranking`) orientado a reordenar resultados de búsqueda según su relevancia respecto a una consulta. Lo publica el usuario `Tiendat88` como conversión comunitaria, sin afiliación con los autores originales, y está pensado para ejecutarse en equipos con chip Apple Silicon mediante la librería `mlx-embeddings`.

El modelo resuelve la segunda fase de un pipeline de recuperación de información: tras obtener una lista de candidatos con un buscador léxico, denso o híbrido, el cross-encoder puntúa cada par (consulta, documento) de forma conjunta y permite reordenar los resultados. La conversión reduce el peso del repositorio a 27 MB frente a los 133 MB del modelo original, manteniendo, según la model card, prácticamente intacta la calidad de reordenación: XQuAD en nDCG@10 de 99,3 y SciFact nDCG@10 de 86,2, con una correlación de puntuaciones de 0,9999 respecto al original.

Su relevancia actual es acotada pero clara: permite desplegar un reranker MiniLM de 12 capas en portátiles y equipos Mac sin GPU dedicada, con un consumo de disco mínimo, para prototipos y aplicaciones de búsqueda en inglés. No obstante, la ficha oficial de parámetros del repositorio no está verificada, el número de descargas y «likes» es 0 y el autor no publica detalles de entrenamiento propios, ya que solo cuantiza el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (cross-encoder, MiniLM-L12, 12 capas) con cabeza de clasificación lineal sobre `pooler_output` |
| Parametros totales | no disponible (el recuento de parámetros del repositorio figura como no verificado y no se debe inferir del tamaño de pesos) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | 512 tokens (truncado en `max_length=512` según el ejemplo de uso) |
| Tipos de cuantizacion | 6 bits en formato MLX; existe también una variante de 8 bits del mismo autor |
| Idiomas soportados | inglés (`en`); la evaluación publicada solo cubre inglés |
| Licencia | Apache-2.0 (la misma que el modelo base) |
| Formato de pesos | safetensors (pesos del encoder en MLX y cabeza de clasificación en `classifier.safetensors`) |

## Arquitectura y entrenamiento
La arquitectura subyacente es un cross-encoder basado en BERT MiniLM-L12: un transformer de 12 capas que procesa conjuntamente la consulta y el documento como una sola secuencia y produce una puntuación de relevancia a través de una cabeza de clasificación lineal aplicada sobre el vector `pooler_output`. En esta conversión, la cabeza no está integrada en la clase de modelo de `mlx-embeddings`, por lo que el autor la almacena en un archivo separado (`classifier.safetensors`) y la aplica manualmente en el código de ejemplo mediante una multiplicación matricial y la suma del sesgo.

No se dispone de información sobre el entrenamiento del modelo original en la información proporcionada: no se detallan el número de tokens, la composición del corpus MS MARCO, ni si se emplearon técnicas de RLHF o DPO. El único proceso documentado en esta ficha es la cuantización a 6 bits en MLX realizada por el autor de la conversión, que reporta una correlación de puntuaciones de 0,9999 con el modelo original y métricas de reordenación idénticas o casi idénticas (XQuAD en nDCG@10 de 99,3 frente a 99,3; SciFact de 86,2 frente a 86,2).

## Capacidades
- Reordenación de documentos (reranking) para consultas en inglés: puntúa pares (consulta, pasaje) y devuelve logits crudos, no normalizados al rango 0-1.
- Puntuación de relevancia conjunta de consulta y documento, propia de un cross-encoder, frente a la similitud independiente de un bi-encoder.
- Integración en pipelines de búsqueda de dos fases: recuperación de candidatos con un modelo denso o léxico y reordenación posterior con este cross-encoder.
- Ejecución nativa en Apple Silicon mediante `mlx-embeddings` y `mlx.core`.
- Truncado a 512 tokens por par, adecuado para pasajes cortos y fragmentos de documentos.
- No se documentan capacidades de generación de texto, tool calling, agentes, visión ni audio; el pipeline declarado es exclusivamente `text-ranking`.
- Capacidades multilingües no disponibles: solo se declara y evalúa inglés.

## Casos de uso
- Búsqueda documental en inglés sobre corpus internos: recuperar 20-100 candidatos con un índice BM25 o un bi-encoder y reordenarlos con este cross-encoder para mejorar la precisión en los primeros puestos (nDCG@10), un patrón estándar en RAG y motores de búsqueda corporativos.
- RAG (generación aumentada por recuperación): usar el reranker como filtro intermedio entre el retriever y el modelo generador, de modo que solo los pasajes con mayor logit de relevancia se incluyan en el contexto del LLM, reduciendo ruido y coste de tokens.
- Prototipado local en Mac: ejecutar el pipeline completo de búsqueda y reordenación en un portátil con Apple Silicon sin GPU dedicada, gracias a los 27 MB del repositorio y a la integración con MLX.
- Sistemas de preguntas y respuestas extractivas: ordenar pasajes candidatos antes de extraer la respuesta, aprovechando que el cross-encoder puntúa la consulta y el pasaje conjuntamente.
- Filtrado de resultados en catálogos o bases de conocimiento en inglés: reordenar entradas recuperadas por un buscador híbrido para priorizar las más pertinentes a la consulta del usuario.
- Evaluación y ajuste de pipelines de recuperación: usar los logits del reranker como señal para comparar configuraciones de retriever (por ejemplo, distintas estrategias de chunking o modelos de embedding) midiendo cómo cambia el orden final.
- Búsqueda en aplicaciones de escritorio o herramientas CLI para macOS: el tamaño reducido y la ausencia de dependencias de CUDA facilitan empaquetar el reranker dentro de una aplicación local.

## Benchmarks y rendimiento

| Modelo | Tamaño | XQuAD en nDCG@10 ↑ | SciFact nDCG@10 ↑ | Correlación de puntuaciones con el original ↑ |
|---|---|---|---|---|
| Original (`cross-encoder/ms-marco-MiniLM-L12-v2`) | 133 MB | 99,3 | 86,2 | – |
| MLX 8 bits | 36 MB | 99,3 | 86,3 | 1,0000 |
| MLX 6 bits (este modelo) | 27 MB | 99,3 | 86,2 | 0,9999 |

Condiciones de la evaluación según la model card: 200 consultas por conjunto, cada una reordenando 20 candidatos recuperados por `Vietnamese_Embedding_v2`, con el pasaje correcto siempre incluido entre los candidatos; textos truncados a 512 tokens; solo se midió inglés; las puntuaciones son logits crudos y no son comparables con rankings públicos.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible como cifra oficial; el repositorio ocupa 27 MB en disco en cuantización de 6 bits y el modelo opera sobre pares de hasta 512 tokens, por lo que la huella en memoria es muy reducida.
- GPU recomendadas: Apple Silicon (series M1, M2, M3 y M4) mediante MLX; no se documenta soporte para GPU NVIDIA en esta conversión.
- Cabe en GPU de consumo: sí, en equipos con chip Apple; no se proporcionan datos para GPU NVIDIA o AMD.
- Opciones de despliegue: `mlx-embeddings` con `mlx.core` y `huggingface_hub` para la descarga; la cabeza de clasificación se carga por separado desde `classifier.safetensors`. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Tiendat88/ms-marco-MiniLM-L12-v2-mlx-6bit` | no disponible (recuento sin verificar) | 512 tokens | XQuAD en 99,3; SciFact 86,2 (evaluación propia, 200 consultas) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| `Tiendat88/ms-marco-MiniLM-L12-v2-mlx-8bit` | no disponible | 512 tokens | XQuAD en 99,3; SciFact 86,3; correlación 1,0000 | Apache-2.0 | Hugging Face |
| `cross-encoder/ms-marco-MiniLM-L12-v2` (original) | no disponible en la información proporcionada | 512 tokens | XQuAD en 99,3; SciFact 86,2 | Apache-2.0 | Hugging Face, formato PyTorch/transformers |

No se dispone de datos en la información proporcionada para comparar con otros rerankers de la misma categoría (por ejemplo, modelos de la familia BGE o Cohere Rerank).

## Limitaciones y advertencias
- Solo inglés: el modelo declara `language: en` y la evaluación publicada solo cubre inglés; no hay evidencia de rendimiento en castellano ni en otros idiomas.
- Ventana de 512 tokens: los documentos más largos se truncan, lo que puede degradar la puntuación de pasajes extensos.
- Salida en logits crudos: las puntuaciones no están normalizadas al rango 0-1, por lo que requieren calibración o normalización propia si se van a usar como probabilidades o umbrales.
- Conversión comunitaria no afiliada a los autores originales: el mantenimiento, la reproducibilidad y la verificación de parámetros no están garantizados; el recuento de parámetros del repositorio figura como no verificado.
- Riesgo de alucinación: no aplica en el sentido generativo, pero el modelo puede asignar puntuaciones altas a pasajes léxicamente similares pero irrelevantes; la evaluación publicada usa conjuntos pequeños (200 consultas) con el pasaje correcto siempre presente, por lo que no refleja el rendimiento en recuperación realista.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribución y avisos de licencia; deben conservarse los términos del modelo base.
- Dependencia de MLX: solo ejecutable en el ecosistema Apple; no hay pesos GGUF ni safetensors estándar para transformers en este repositorio.
- Cabeza de clasificación separada: `mlx-embeddings` no incluye una clase de scoring para esta arquitectura, por lo que es necesario aplicar manualmente `classifier.safetensors`; un error en este paso produce puntuaciones inválidas.
- Metodología de evaluación no comparable con leaderboards: los candidatos provienen de `Vietnamese_Embedding_v2` y el pasaje correcto siempre está incluido, lo que infla las métricas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tiendat88/ms-marco-MiniLM-L12-v2-mlx-6bit
- Modelo base: https://huggingface.co/cross-encoder/ms-marco-MiniLM-L12-v2
- Variante de 8 bits: https://huggingface.co/Tiendat88/ms-marco-MiniLM-L12-v2-mlx-8bit
- Librería de inferencia: https://github.com/Blaizzy/mlx-embeddings
