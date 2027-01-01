# Tiendat88/USER2-small-mlx-8bit

## Resumen
USER2-small-mlx-8bit es una cuantización comunitaria a 8 bits en formato MLX del modelo de embeddings deepvk/USER2-small, adaptada para ejecutarse en Apple silicon. El modelo original pertenece a la familia USER2 de deepvk, basada en la arquitectura ModernBERT, y está diseñado para generar representaciones vectoriales de textos en ruso orientadas a búsqueda semántica y similitud de frases. Esta conversión reduce el tamaño del artefacto a 39 MB (frente a 138 MB del original) sin pérdida apreciable de calidad de recuperación.

La relevancia de esta versión radica en que permite usar el modelo para recuperación semántica offline en Mac con chip Apple mediante la librería mlx-embeddings, sin depender de hardware NVIDIA ni de servicios en la nube. El modelo genera vectores normalizados de 512 tokens de contexto truncado máximo y está pensado íntegramente para idioma ruso. Es una conversión de la comunidad, no afiliada a los autores originales, publicada bajo licencia Apache 2.0 heredada del modelo base.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (modelo de embeddings tipo encoder) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens (truncado máximo indicado en el uso del autor); la ventana de atención local del modelo base es 128 |
| Tipos de cuantizacion | 8-bit MLX (existe también una versión 6-bit del mismo autor) |
| Idiomas soportados | Ruso |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento
El modelo base deepvk/USER2-small emplea la arquitectura ModernBERT, un transformer encoder modernizado con atención local deslizante, posición rotatoria (RoPE) y normalización RMSNorm. La versión aquí descrita mantiene dicha arquitectura y aplica cuantización uniforme a 8 bits en MLX, lo que reduce el artefacto a 39 MB manteniendo la estructura del modelo.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni el proceso de optimización (RLHF o DPO), que deben consultarse en la model card del modelo base deepvk/USER2-small. Como innovación destacable a nivel de despliegue, la conversión recurre a mlx-embeddings y aplica mean pooling de los tokens de forma nativa en la librería, devolviendo vectores ya promediados que el usuario normaliza con L2.

## Capacidades
- Generación de embeddings de texto en ruso para similitud semántica y recuperación de información.
- Mean pooling de tokens aplicado por la librería y normalización L2 resultante.
- Uso de prefijos de tarea del modelo base: `search_query:` para consultas y `search_document:` para documentos.
- Soporte de batching con padding y truncado a 512 tokens.
- Ejecución en Apple silicon mediante MLX (mlx-embeddings).
- No dispone de capacidades generativas, de tool calling ni de razonamiento multi-paso: es exclusivamente un modelo de embeddings.

## Casos de uso
- Búsqueda semántica local en Mac: el modelo permite indexar y consultar un corpus de documentos en ruso offline, usando vectores normalizados y similitud coseno, sin enviar datos a la nube.
- Motor de recuperación para RAG en ruso: se pueden calcular embeddings de chunks de 512 tokens y almacenarlos en una base vectorial (por ejemplo, con la propia búsqueda ANN local) para alimentar sistemas de pregunta-respuesta sobre documentación rusa.
- Atención al cliente en ruso: el modelo sirve para emparejar consultas de usuarios con artículos de la base de conocimiento mediante `search_query:` frente a `search_document:`, con bajo consumo de memoria (39 MB).
- Deduplicación y clustering de textos en ruso: al generar vectores para millones de documentos, se pueden agrupar noticias o tickets similares con umbralización por coseno.
- Clasificación zero-shot por prototipos: comparar el embedding de un texto contra descripciones de categorías para asignar etiquetas sin entrenamiento adicional.
- Evaluación de similitud en pipelines de datos: filtrar pares de frases duplicadas o casi idénticas en conjuntos de datos rusos antes de entrenar otros modelos.

## Benchmarks y rendimiento
Datos publicados por el autor de la conversión (solo idioma ruso, textos truncados a 512 tokens):

| Modelo | Tamaño | XQuAD ru nDCG@10 | RuBQ nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (deepvk/USER2-small) | 138 MB | 91.6 | 92.0 | – |
| 8-bit (este modelo) | 39 MB | 91.5 | 92.1 | 0.9999 |
| 6-bit (Tiendat88) | 30 MB | 91.6 | 92.3 | 0.9987 |

Notas: XQuAD ru evalúa 600 consultas sobre 240 documentos; RuBQ, 400 consultas sobre 2.000 documentos muestreados de un conjunto de 56.826, por lo que los resultados no son comparables con rankings sobre el corpus completo. Solo se midió ruso.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible en cifras verificadas; el artefacto ocupa 39 MB en disco en 8-bit MLX, por lo que cabe ampliamente en memoria unificada de Apple silicon.
- GPU recomendadas: chip Apple M1/M2/M3/M4 o superiores con memoria unificada; no está pensado para GPU NVIDIA (MLX es exclusivo de Apple silicon).
- Cabe en GPU de consumo: sí, en Mac con Apple silicon; no requiere GPU dedicada.
- Opciones de despliegue: mlx-embeddings sobre MLX (Apple silicon). No se documentan vLLM, llama.cpp ni TGI para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tamaño | Contexto | Licencia | Plataforma | Benchmarks ru |
|---|---|---|---|---|---|
| USER2-small-mlx-8bit (este) | 39 MB | 512 tokens | Apache 2.0 | Apple silicon (MLX) | XQuAD ru 91.5; RuBQ 92.1 |
| deepvk/USER2-small (original) | 138 MB | 512 tokens | Apache 2.0 | multiplataforma (transformers) | XQuAD ru 91.6; RuBQ 92.0 |
| USER2-small-mlx-6bit (mismo autor) | 30 MB | 512 tokens | Apache 2.0 | Apple silicon (MLX) | XQuAD ru 91.6; RuBQ 92.3 |

No se dispone en la información proporcionada de comparación con otros modelos de embeddings en ruso de terceros.

## Limitaciones y advertencias
- Solo cubre el idioma ruso; cualquier evaluación en castellano u otros idiomas no está respaldada.
- Los resultados de RuBQ se obtuvieron sobre un corpus muestreado y no son comparables con rankings oficiales.
- Es una conversión comunitaria no afiliada a deepvk; la calidad de la cuantización es responsabilidad del autor de la conversión.
- Diferencia de comportamiento con transformers 5.27.1: la entrada `sliding_window: 128` en el config duplica la ventana de atención, por lo que los embeddings calculados con esa versión pueden diferir ligeramente de los obtenidos con MLX.
- Al ser un modelo exclusivamente de embeddings, no genera texto, no soporta tool calling ni razonamiento multi-paso.
- Licencia Apache 2.0: permite uso comercial, pero el usuario debe revisar las condiciones y la citación del modelo base deepvk/USER2-small.
- Riesgo de alucinación no aplica directamente en recuperación, pero sí la posibilidad de recuperaciones irrelevantes cuando la consulta sale del dominio de entrenamiento o supera los 512 tokens.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/Tiendat88/USER2-small-mlx-8bit
- Modelo base: https://huggingface.co/deepvk/USER2-small
- Versión 6-bit del mismo autor: https://huggingface.co/Tiendat88/USER2-small-mlx-6bit
- Librería de inferencia: https://github.com/Blaizzy/mlx-embeddings
