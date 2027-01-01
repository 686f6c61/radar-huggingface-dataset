# Tiendat88/Vietnamese_Embedding_v2-mlx-8bit

## Resumen

Vietnamese_Embedding_v2-mlx-8bit es una cuantización a 8 bits en formato MLX del modelo de embeddings AITeamVN/Vietnamese_Embedding_v2, orientada a búsqueda semántica en vietnamita sobre hardware de Apple silicon. Se trata de una conversión comunitaria publicada por el usuario Tiendat88, no afiliada a los autores originales, que forma parte de una serie de cuantizaciones (junto con una versión de 6 bits).

El modelo base es un XLM-RoBERTa ajustado para similitud de frases, y esta versión reduce el repositorio de 2,27 GB a 604 MB manteniendo prácticamente intacta la calidad de recuperación: 96,1 nDCG@10 en XQuAD vi y 94,4 en Zalo Legal, con una similitud coseno de 0,9997 respecto a los embeddings del modelo original. Es relevante porque permite ejecutar recuperación semántica en vietnamita de forma local en un Mac sin GPU dedicada, usando la librería mlx-embeddings.

La interfaz es la de un modelo de embeddings con pooling de token CLS (primer token), no de media, y textos truncados a 512 tokens. La licencia es Apache 2.0, heredada del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer) |
| Parametros totales | no disponible |
| Parametros activos | no aplica |
| Longitud de contexto | 512 tokens (truncado en los ejemplos y evaluaciones de la model card) |
| Tipos de cuantizacion | 8 bits (MLX); existe tambien una variante de 6 bits del mismo autor |
| Idiomas soportados | vietnamita (vi); solo se ha medido en vietnamita |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX; tamano de repo 0,6 GB (604 MB) |

## Arquitectura y entrenamiento

El modelo base es AITeamVN/Vietnamese_Embedding_v2, una arquitectura XLM-RoBERTa (encoder transformer) ajustada para la tarea de similitud de frases (`sentence-similarity`). Esta versión no introduce cambios arquitectónicos: aplica cuantización de 8 bits en el formato de pesos MLX de Apple, pensada para ejecutarse con `mlx-embeddings` y `mlx.core` en chips Apple.

La model card indica que el pooling correcto es el del primer token (CLS), tomando `last_hidden_state[:, 0]` y normalizando el vector con norma L2. Advierte explícitamente de que no debe usarse el atributo `text_embeds` de la librería, que aplica mean pooling y no es adecuado para esta arquitectura. Los detalles de entrenamiento (datos, tokens, ajuste fino) no están en esta model card y se remiten a la ficha del modelo original AITeamVN/Vietnamese_Embedding_v2.

## Capacidades

- Generación de embeddings de texto en vietnamita para búsqueda semántica y similitud de frases.
- Recuperación de pasajes y documentos mediante similitud coseno entre vectores normalizados.
- Ejecución local en hardware de Apple silicon mediante MLX y `mlx-embeddings`.
- Compatible con el tokenizador de Hugging Face (`AutoTokenizer`) para tokenización y padding.
- No es un modelo generativo: no produce texto, no hace razonamiento ni tool calling ni soporta modo de pensamiento ("thinking mode").
- Capacidad multilingüe: no documentada; las evaluaciones solo cubren vietnamita.

## Casos de uso

- Búsqueda semántica local en Mac: indexar documentos en vietnamita y consultar por significado ejecutando el modelo en Apple silicon con MLX, sin depender de servicios en la nube.
- Recuperación de normativa legal vietnamita: la model card evalúa el modelo en Zalo Legal, lo que lo hace adecuado para sistemas de pregunta-respuesta sobre textos legales con búsqueda previa de artículos relevantes.
- Pregunta-respuesta sobre corpus vi (RAG): usar los embeddings como retriever en un pipeline en el que los pasajes recuperados se pasan a un LLM para la fase generativa.
- Búsqueda dentro de una aplicación de escritorio nativa de macOS: el tamaño de 604 MB y la ejecución en MLX permiten empaquetar el modelo en apps de escritorio para filtrar o sugerir contenido por similitud.
- Deduplicación y agrupamiento de documentos: generar embeddings de noticias o tickets y agrupar por similitud coseno para detectar duplicados o temas recurrentes.
- Motor de recomendación ligero: calcular la similitud entre la consulta o el perfil del usuario y un catálogo de elementos representados como texto.
- Evaluación de calidad de recuperación en vietnamita: usar el modelo en experimentos locales con conjuntos como XQuAD vi para comparar configuraciones de pipeline.

## Benchmarks y rendimiento

| Modelo | Tamano | XQuAD vi nDCG@10 | Zalo Legal nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (AITeamVN/Vietnamese_Embedding_v2) | 2,27 GB | 96,1 | 94,5 | – |
| Esta version (8 bits) | 604 MB | 96,1 | 94,4 | 0,9997 |
| Version de 6 bits del mismo autor | 462 MB | 95,9 | 94,2 | 0,9948 |

Notas de la model card: XQuAD vi consta de 600 preguntas sobre 240 pasajes. Zalo Legal consta de 400 preguntas sobre una muestra de 2.000 artículos extraídos de un corpus de 61.425 artículos, por lo que las puntuaciones no son comparables con las de leaderboards que evalúan sobre el corpus completo. Los textos se truncan a 512 tokens y solo se midió vietnamita.

## Requisitos de hardware

- VRAM estimada: no disponible de forma directa; el repositorio ocupa 604 MB en 8 bits, muy por debajo de los 2,27 GB del modelo original. La model card no desglosa memoria de inferencia.
- GPU recomendadas: hardware de Apple silicon (chips serie M), ya que el formato de pesos es MLX.
- ¿Cabe en consumer GPU? No hay indicación de compatibilidad con GPUs NVIDIA o AMD; el modelo está empaquetado para MLX, no para CUDA ni para GGUF. El tamaño de 604 MB estaría holgadamente al alcance de cualquier GPU convencional si existiera una conversión equivalente, pero esta versión concreta no la proporciona.
- Opciones de despliegue: `mlx-embeddings` con `mlx.core` y `AutoTokenizer` de Hugging Face. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad (nDCG@10) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Vietnamese_Embedding_v2-mlx-8bit (este) | no disponible | 512 tokens | XQuAD vi 96,1; Zalo Legal 94,4 | Apache 2.0 | MLX, Apple silicon |
| AITeamVN/Vietnamese_Embedding_v2 (original) | no disponible | 512 tokens | XQuAD vi 96,1; Zalo Legal 94,5 | Apache 2.0 | safetensors estándar, 2,27 GB |
| Vietnamese_Embedding_v2-mlx-6bit | no disponible | 512 tokens | XQuAD vi 95,9; Zalo Legal 94,2 | Apache 2.0 | MLX, 462 MB |

No hay datos en la información disponible para comparar con otros modelos de embeddings en vietnamita ajenos a esta familia.

## Limitaciones y advertencias

- Es una conversión comunitaria: el autor de la model card declara no estar afiliado a los autores originales del modelo base.
- Pooling: debe usarse el token CLS; el `text_embeds` de la librería aplica mean pooling y da resultados incorrectos para esta arquitectura.
- Contexto limitado a 512 tokens: los textos más largos se truncan, lo que puede degradar la recuperación de pasajes extensos.
- Solo se ha evaluado en vietnamita; el comportamiento multilingüe no está documentado.
- La evaluación en Zalo Legal se hizo sobre una muestra de 2.000 artículos de un corpus de 61.425, por lo que las puntuaciones no son comparables con leaderboards.
- Exclusivo de MLX: no es desplegable en CUDA, vLLM, llama.cpp ni Ollama sin conversión adicional.
- Riesgo de alucinación: no aplica en sentido generativo (es un modelo de embeddings), pero los resultados de recuperación pueden ser irrelevantes si la consulta y los documentos difieren en dominio o si se supera el límite de 512 tokens.
- Sesgos: no se documentan sesgos específicos en la información disponible; se remite a la ficha del modelo original para más detalles.
- Licencia Apache 2.0, heredada del original: permite uso comercial siempre que se conserve el aviso de licencia.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/Vietnamese_Embedding_v2-mlx-8bit
- Modelo original: https://huggingface.co/AITeamVN/Vietnamese_Embedding_v2
- Versión de 6 bits: https://huggingface.co/Tiendat88/Vietnamese_Embedding_v2-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
