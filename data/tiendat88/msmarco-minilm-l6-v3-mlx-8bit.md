# Tiendat88/msmarco-MiniLM-L6-v3-mlx-8bit

## Resumen

`Tiendat88/msmarco-MiniLM-L6-v3-mlx-8bit` es una conversión comunitaria a cuantización de 8 bits en formato MLX del modelo de embeddings `sentence-transformers/msmarco-MiniLM-L6-v3`, pensada para búsqueda semántica en equipos con chips Apple Silicon. El modelo original es un transformer BERT de tipo MiniLM entrenado para similitud de frases y recuperación de pasajes en inglés, y esta versión lo reempaqueta con la librería `mlx-embeddings` para reducir el tamaño del repositorio de 91 MB a 24 MB.

La propuesta de valor es clara: misma calidad de recuperación que el original con una huella de memoria casi cuatro veces menor, lo que permite ejecutar búsqueda semántica en portátiles Mac sin GPU dedicada. Según los datos del autor, la similitud coseno media con el modelo original es de 0,9998, y las métricas de recuperación medidas (XQuAD en nDCG@10 de 88,1 y SciFact nDCG@10 de 60,3) son prácticamente idénticas a las del original (88,1 y 60,4).

Es relevante ahora porque los flujos RAG y de recuperación local en Apple Silicon necesitan embeddings compactos y de baja latencia; sin embargo, se trata de un artefacto recién publicado (0 descargas, 0 likes) y no afiliado a los autores originales, por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT tipo MiniLM (transformer encoder), según el modelo base `sentence-transformers/msmarco-MiniLM-L6-v3` |
| Parametros totales | No disponible en la información proporcionada (el autor indica que el recuento no está verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 512 tokens (truncado en la tokenización de ejemplo) |
| Tipos de cuantizacion | 8 bits (MLX); existe también una variante de 6 bits del mismo autor |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería `mlx`, con pesos cuantizados a 8 bits) |

## Arquitectura y entrenamiento

El modelo base es `msmarco-MiniLM-L6-v3` de sentence-transformers, un encoder BERT derivado de MiniLM-L6 entrenado sobre el corpus MS MARCO para similitud de frases y recuperación de pasajes. El pipeline declarado es `sentence-similarity` y el modelo produce embeddings por *mean pooling* de los estados ocultos de los tokens, según se indica en la model card (el código de ejemplo aplica el pooling y normalización L2 explícitamente). El entrenamiento del modelo base corresponde a los autores originales y se documenta en su model card; el autor de esta conversión no aporta detalles adicionales sobre datos de entrenamiento, RLHF, DPO ni innovaciones técnicas.

La única intervención específica de esta versión es la cuantización a 8 bits con MLX y su empaquetado para `mlx-embeddings`. El autor reporta que la conversión preserva casi por completo el comportamiento del original: similitud coseno media de 0,9998 y diferencias de 0,1 puntos o menos en las métricas de recuperación. También existe una versión de 6 bits (19 MB, similitud coseno 0,9959) que sacrifica ligeramente la fidelidad.

## Capacidades

- Generación de embeddings de texto para similitud semántica y búsqueda.
- Recuperación de pasajes (retrieval) orientada a preguntas cortas sobre documentos, propia del dominio MS MARCO.
- *Mean pooling* con normalización L2, según el código de ejemplo proporcionado.
- Soporte de *batches* con *padding* y truncado a 512 tokens.
- Ejecución nativa en Apple Silicon mediante la librería MLX.
- Idiomas: únicamente inglés.
- No es un modelo generativo: no produce texto, no hace *tool calling*, no soporta razonamiento multi-paso ni capacidades multimodales.

## Casos de uso

- Búsqueda semántica local en Mac: el modelo permite construir un índice vectorial y consultar colecciones de documentos en un Apple Silicon sin GPU dedicada, gracias a que los pesos ocupan 24 MB y la inferencia no requiere red.
- RAG sobre corpora pequeños en inglés: usar los embeddings para recuperar pasajes antes de pasarlos a un LLM; es adecuado por su naturaleza de *retriever* entrenado en MS MARCO.
- Deduplicación semántica de textos: comparar miles de frases o títulos mediante similitud coseno para agrupar duplicados o variantes casi idénticas.
- Clasificación y enriquecimiento de datos por similitud: asignar etiquetas comparando el embedding de un documento con embeddings de prototipos por clase, aprovechando que las distancias son fiables en inglés.
- Sistemas de recomendación basados en contenido: representar ítems (títulos, descripciones) y calcular vecinos más cercanos dentro de una aplicación de escritorio en Mac.
- Búsqueda de FAQ o atención al cliente interna: indexar una base de preguntas y respuestas en inglés y devolver la respuesta más cercana con baja latencia en un equipo de desarrollo o portátil.
- Punto de partida para prototipado de motores de recuperación: por su tamaño y simplicidad, sirve para validar pipelines con `mlx-embeddings` antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Los datos publicados por el autor proceden de una evaluación propia en inglés con corpus reducidos, por lo que no son comparables con leaderboards estándar (el autor lo advierte explícitamente). XQuAD en se midió con 600 preguntas sobre 240 documentos; SciFact, con 300 preguntas sobre 2.000 documentos muestreados de 5.183. Los textos se truncaron a 512 tokens.

| Modelo | Tamaño | XQuAD en nDCG@10 ↑ | SciFact nDCG@10 ↑ | Coseno con el original ↑ |
|---|---|---|---|---|
| Original (`sentence-transformers/msmarco-MiniLM-L6-v3`) | 91 MB | 88,1 | 60,4 | – |
| 8-bit (este modelo) | 24 MB | 88,1 | 60,3 | 0,9998 |
| 6-bit (mismo autor) | 19 MB | 88,4 | 60,4 | 0,9959 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) adicionales; no aplican, pues el modelo no es generativo. No se han publicado datos de latencia ni throughput.

## Requisitos de hardware

- VRAM/memoria: el repositorio ocupa 24 MB y el modelo completo trabaja en memoria unificada de Apple Silicon; el recuento de parámetros no está verificado, por lo que no se puede calcular un pico de memoria preciso.
- GPU recomendadas: chips Apple Silicon (M1, M2, M3 y superiores) mediante MLX. No está pensado para GPU NVIDIA ni CUDA.
- Cabe en equipos de consumo sin problemas: cualquier Mac con Apple Silicon puede ejecutarlo.
- Despliegue: librería `mlx-embeddings` (instalación con `pip install mlx-embeddings`), con `AutoTokenizer` de Transformers para la tokenización. No se mencionan opciones como vLLM, Ollama o TGI, y no aplican a un modelo de embeddings MLX.
- Latencia y throughput: no disponible; no se han publicado medidas.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Calidad (según datos del autor) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sentence-transformers/msmarco-MiniLM-L6-v3` | 91 MB | 512 tokens | XQuAD en 88,1; SciFact 60,4 | Apache 2.0 | Hugging Face (oficial) |
| `Tiendat88/msmarco-MiniLM-L6-v3-mlx-8bit` (este) | 24 MB | 512 tokens | XQuAD en 88,1; SciFact 60,3 | Apache 2.0 | Hugging Face (comunidad) |
| `Tiendat88/msmarco-MiniLM-L6-v3-mlx-6bit` | 19 MB | 512 tokens | XQuAD en 88,4; SciFact 60,4 | Apache 2.0 | Hugging Face (comunidad) |

No hay datos de otros modelos comparables de la misma categoría (como `msmarco-distilbert-base-v4` o `e5-small`) en la información proporcionada, por lo que la comparación se limita al modelo base y a la variante de 6 bits del mismo autor.

## Limitaciones y advertencias

- Solo inglés: el modelo está declarado únicamente para `en`; no se ha medido su rendimiento en otros idiomas.
- Longitud máxima de 512 tokens: los textos más largos se truncan en la tokenización, con pérdida de información.
- No es generativo: no puede usarse como LLM ni para tareas de generación; solo produce embeddings.
- Evaluación del autor sobre corpus reducidos: los resultados de XQuAD en y SciFact no son comparables con leaderboards, según el propio autor.
- Conversión comunitaria: no está afiliada a los autores originales y apenas tiene uso (0 descargas, 0 likes) en el momento de los datos; falta validación independiente.
- Recuento de parámetros no verificado y tamaño de repositorio declarado como 0,0 GB en la ficha: conviene comprobar el contenido real del repositorio antes de desplegarlo.
- Riesgo de alucinación: no aplica en sentido estricto (no genera texto), pero sí existe riesgo de falsos positivos en recuperación semántica, especialmente con corpus fuera de dominio.
- Licencia: Apache 2.0, igual que el modelo original; permite uso comercial, pero se recomienda revisar las condiciones del modelo base.
- Compatibilidad limitada: requiere Apple Silicon y la librería MLX; no es portable directamente a CUDA.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/msmarco-MiniLM-L6-v3-mlx-8bit
- Modelo base original: https://huggingface.co/sentence-transformers/msmarco-MiniLM-L6-v3
- Variante de 6 bits del mismo autor: https://huggingface.co/Tiendat88/msmarco-MiniLM-L6-v3-mlx-6bit
- Librería `mlx-embeddings`: https://github.com/Blaizzy/mlx-embeddings
