# Tiendat88/Vietnamese_Reranker-mlx-6bit

## Resumen

Vietnamese_Reranker-mlx-6bit es una conversión comunitaria a cuantización de 6 bits en formato MLX del modelo AITeamVN/Vietnamese_Reranker, un reranker de búsqueda en vietnamita. Lo publica el usuario Tiendat88 y está pensado para ejecutarse en Apple silicon mediante la librería mlx-embeddings. Su función es reordenar los documentos recuperados por un sistema de búsqueda para alinearlos con la intención de la consulta.

El modelo se basa en una arquitectura XLM-RoBERTa con una cabeza de clasificación que puntúa pares consulta-documento. Frente al original de 2,27 GB, esta versión ocupa 463 MB, aproximadamente cinco veces menos, con una correlación de puntuaciones de 0,9989 respecto al modelo base. Es relevante para desarrolladores que despliegan pipelines de recuperación aumentada (RAG) en local sobre Mac, donde el ahorro de memoria es crítico.

La cuantización mantiene métricas muy cercanas al original (nDCG@10 de 99,1 en XQuAD vi y 93,8 en Zalo Legal), según las mediciones del autor. No obstante, se trata de una conversión no oficial, sin soporte de los autores originales y con un único idioma soportado: vietnamita.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder) con cabeza de clasificación |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncación usada en la evaluación) |
| Tipos de cuantización | 6 bits (MLX) |
| Idiomas soportados | vietnamita (vi) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) + `classifier.safetensors` para la cabeza de puntuación |

## Arquitectura y entrenamiento

El modelo es un reranker basado en XLM-RoBERTa, un transformer encoder multilingüe. Para puntuar un par (consulta, documento), se toma el embedding del token [CLS] de la última capa oculta, se aplica una capa densa con activación tanh y una proyección de salida que produce un escalar de relevancia. En esta versión MLX, la cabeza de clasificación se distribuye por separado en `classifier.safetensors` porque mlx-embeddings no incluye una clase de scoring nativa para esta arquitectura.

Los detalles de entrenamiento (volumen de datos, composición del dataset, uso de fine-tuning supervisado o preferencias) no están disponibles en la información proporcionada y remiten al modelo base AITeamVN/Vietnamese_Reranker. La conversión a MLX 6 bits fue realizada por la comunidad, sin afiliación con los autores originales. El único detalle técnico adicional documentado es la truncación de textos a 512 tokens durante la evaluación.

## Capacidades

- Reordenación de resultados de búsqueda (reranking): puntúa pares consulta-documento y devuelve una puntuación de relevancia donde valores más altos indican mayor adecuación.
- Búsqueda y recuperación aumentada (RAG): pensado para refinar los candidatos devueltos por un modelo de embeddings, como Vietnamese_Embedding_v2 en los experimentos del autor.
- Procesamiento en vietnamita: entrenado y evaluado exclusivamente en este idioma.
- Inferencia local en Apple silicon: ejecución con MLX y mlx-embeddings.
- Puntuación batch de pares: el código de ejemplo admite listas de pares con padding y truncación a 512 tokens.
- No dispone de tool calling, generación de texto, visión ni modo de razonamiento; es un modelo de scoring, no generativo.

## Casos de uso

- Búsqueda documental en vietnamita: reordenar los 20 candidatos devueltos por un retriever denso para colocar primero el pasaje más relevante; el autor reporta nDCG@10 de 99,1 en XQuAD vi en este escenario.
- RAG local en Mac: integrar el reranker tras el retriever en un pipeline que debe ejecutarse sin GPU NVIDIA, aprovechando los 463 MB de huella de memoria y la compatibilidad con MLX.
- Atención al cliente en vietnamita: reordenar respuestas candidatas de una base de conocimiento antes de mostrarlas al usuario, con la cabeza de scoring aplicada en lotes.
- Búsqueda jurídica: el autor evalúa el modelo en Zalo Legal con nDCG@10 de 93,8, lo que lo hace adecuado para consulta de normativa y documentación legal en vietnamita.
- Recuperación en sistemas de FAQ o portales corporativos: puntuar pares pregunta-artículo con textos truncados a 512 tokens, típico de entradas de FAQ y fichas de producto.
- Filtrado de resultados en e-commerce: reordenar descripciones de producto frente a consultas de usuario en vietnamita antes de renderizar la primera página de resultados.
- Evaluación offline de pipelines de búsqueda: usar la correlación de puntuaciones (0,9989 con el original) para reproducir resultados de un modelo de 2,27 GB en un entorno con menos memoria.

## Benchmarks y rendimiento

Los únicos datos disponibles son los publicados por el autor de la conversión en la model card. Cada conjunto consta de 200 consultas, con 20 candidatos por consulta recuperados por Vietnamese_Embedding_v2 y con el pasaje correcto siempre incluido; los textos se truncan a 512 tokens. El autor advierte que estos resultados no son comparables con tablas de leaderboard.

| Modelo | Tamaño | XQuAD vi nDCG@10 ↑ | Zalo Legal nDCG@10 ↑ | Correlación de puntuaciones con el original ↑ |
|---|---|---|---|---|
| Original (AITeamVN/Vietnamese_Reranker) | 2,27 GB | 99,1 | 93,9 | – |
| MLX 8 bits (Tiendat88) | 605 MB | 99,1 | 94,0 | 0,9999 |
| MLX 6 bits (este modelo) | 463 MB | 99,1 | 93,8 | 0,9989 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 463 MB de pesos según la model card; el tamaño del repositorio en Hugging Face es de 0,5 GB. La memoria adicional de activaciones depende del tamaño de lote y de la longitud de las secuencias (máximo 512 tokens).
- Hardware objetivo: chips Apple silicon (Mac con arquitectura arm64), requisito de la librería MLX.
- Cabe en cualquier Mac con Apple silicon: el modelo ocupa menos de 0,5 GB, por lo que es viable incluso en equipos con 8 GB de memoria unificada.
- No está pensado para GPU NVIDIA ni AMD: los pesos están en formato MLX, no en safetensors estándar de PyTorch ni en GGUF.
- Opciones de despliegue: mlx-embeddings sobre MLX; el código de ejemplo descarga el repositorio con huggingface_hub y carga la cabeza de clasificación desde `classifier.safetensors`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vietnamese_Reranker (AITeamVN) | 2,27 GB | 512 tokens (evaluación) | XQuAD vi 99,1; Zalo Legal 93,9 nDCG@10 | apache-2.0 | Hugging Face |
| Vietnamese_Reranker-mlx-8bit (Tiendat88) | 605 MB | 512 tokens (evaluación) | XQuAD vi 99,1; Zalo Legal 94,0 nDCG@10 | apache-2.0 | Hugging Face |
| Vietnamese_Reranker-mlx-6bit (este modelo) | 463 MB | 512 tokens (evaluación) | XQuAD vi 99,1; Zalo Legal 93,8 nDCG@10 | apache-2.0 | Hugging Face |

No se dispone de información sobre otros rerankers en vietnamita comparables en la documentación proporcionada.

## Limitaciones y advertencias

- Conversión comunitaria sin afiliación con los autores originales del modelo base; la responsabilidad de validación recae en quien la despliega.
- Soporte exclusivo de vietnamita; no se ha evaluado en otros idiomas.
- Truncación a 512 tokens: documentos más largos pierden información en la parte final, lo que puede degradar la puntuación.
- Los benchmarks publicados proceden de conjuntos reducidos (200 consultas) con el pasaje correcto siempre presente y candidatos generados por un retriever concreto; no son comparables con leaderboards ni garantizan el rendimiento en otros corpus.
- Riesgo de sesgos y errores heredado del modelo base; no se documentan análisis específicos en la información disponible.
- La cabeza de clasificación requirió almacenarse aparte y aplicarse manualmente porque mlx-embeddings no la soporta de forma nativa; un error en ese código produce puntuaciones incorrectas.
- Dependencia de Apple silicon: no puede ejecutarse en GPU NVIDIA o AMD sin reconvertir los pesos.
- Licencia apache-2.0, igual que el original, permite uso comercial; conviene revisar las condiciones y la información de entrenamiento del modelo base antes de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/Vietnamese_Reranker-mlx-6bit
- Modelo base original: https://huggingface.co/AITeamVN/Vietnamese_Reranker
- Versión MLX 8 bits: https://huggingface.co/Tiendat88/Vietnamese_Reranker-mlx-8bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
