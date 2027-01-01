# Tiendat88/BERTA-mlx-8bit

## Resumen

BERTA-mlx-8bit es una conversión cuantizada a 8 bits del modelo de embeddings sergeyzh/BERTA, publicada por el usuario Tiendat88 en Hugging Face. Su objetivo es ejecutar búsqueda semántica y cálculo de similitud entre frases sobre Apple silicon (chips M1/M2/M3/M4) mediante la librería MLX y el paquete mlx-embeddings, reduciendo el peso del modelo original de 513 MB a 137 MB.

El modelo es una conversión comunitaria, no oficial, del BERTA original. Según la model card, la cuantización a 8 bits mantiene prácticamente intactas las métricas de recuperación del modelo base: 94,7 nDCG@10 en XQuAD ru y 92,3 nDCG@10 en RuBQ, con un coseno de 0,9999 respecto a los embeddings del original. Está orientado a idiomas ruso e inglés y usa mean pooling sobre los tokens.

Es relevante porque demuestra que la cuantización de modelos de embeddings con MLX permite desplegar búsqueda semántica de calidad en portátiles y equipos de consumo con chip Apple, sin GPU dedicada, a un coste de memoria muy reducido.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), conversión a MLX |
| Parámetros totales | no disponible (el recuento del repo no está verificado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la evaluación) |
| Tipos de cuantización | 8 bits (versión publicada); existe también una versión 6 bits del mismo autor |
| Idiomas soportados | ruso (ru) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX); tamaño del repo 0,1 GB (137 MB según la model card) |

## Arquitectura y entrenamiento

El modelo subyacente, sergeyzh/BERTA, es un encoder transformer de la familia BERT adaptado al ruso y al inglés para tareas de representación de frases. Esta versión es una cuantización a 8 bits en formato MLX realizada por la comunidad; no se ha reentrenado el modelo, solo se han cuantizado los pesos del original.

La model card no detalla los datos de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO u otras técnicas). Para esa información remite a la ficha de sergeyzh/BERTA. El uso previsto es el de un modelo de embeddings: se aplica mean pooling sobre los estados ocultos ponderados por la máscara de atención, seguido de normalización L2 para producir vectores unitarios.

## Capacidades

- Generación de embeddings de frases y documentos para similitud semántica y búsqueda.
- Recuperación semántica multilingüe ruso-inglés (los benchmarks publicados solo cubren ruso).
- Uso con convenciones de prefijos tipo "search_query:" y "search_document:" en las entradas.
- Ejecución nativa en Apple silicon mediante MLX (librería mlx-embeddings).
- No es un modelo generativo: no soporta generación de texto libre, tool calling, agentes ni razonamiento multi-paso.
- No dispone de capacidades de visión ni de audio.

## Casos de uso

- Búsqueda semántica en aplicaciones macOS: integrar el modelo en una app nativa de Apple silicon para indexar documentos y consultar por significado usando MLX, con 137 MB de peso y sin GPU dedicada.
- Atención al cliente sobre documentación interna en ruso: indexar artículos de ayuda y recuperar los fragmentos relevantes a partir de la pregunta del usuario mediante similitud coseno de embeddings.
- Sistemas de preguntas y respuestas (RAG) en ruso: usar los embeddings para seleccionar pasajes de hasta 512 tokens antes de pasar la consulta a un modelo generativo.
- Duplicados y deduplicación de contenido: calcular la similitud coseno entre pares de textos para detectar noticias, titulares o entradas repetidas en ruso o inglés.
- Clasificación zero-shot por prototipos: construir embeddings de etiquetas o descripciones y asignar cada texto a la etiqueta más cercana, sin entrenamiento adicional.
- Clustering y exploración de corpus: agrupar documentos por proximidad semántica en herramientas de análisis de texto en Mac.
- Recomendación de contenido relacionado: ordenar por similitud semántica artículos, productos o preguntas frecuentes a partir de un texto de referencia.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos solo en ruso:

| Modelo | Tamaño | XQuAD ru nDCG@10 | RuBQ nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| BERTA original | 513 MB | 94,7 | 92,3 | — |
| BERTA-mlx-8bit | 137 MB | 94,7 | 92,3 | 0,9999 |
| BERTA-mlx-6bit | 104 MB | 94,9 | 92,2 | 0,9991 |

Advertencias del autor sobre la evaluación: XQuAD ru usa 600 preguntas sobre 240 documentos; RuBQ usa 400 preguntas sobre 2.000 documentos muestreados de un corpus de 56.826, y los corpora muestreados dan puntuaciones más altas que el corpus completo, por lo que estos resultados no son comparables con rankings públicos. Los textos se truncan a 512 tokens y solo se midió ruso.

## Requisitos de hardware

- VRAM/unified memory estimada: alrededor de 0,1 GB para los pesos (137 MB), más el overhead de ejecución; muy por debajo de 1 GB en la práctica.
- GPU recomendadas: no requiere GPU dedicada; está diseñado para chips Apple (serie M) con memoria unificada. No hay soporte MLX para CUDA.
- ¿Cabe en GPU de consumo? Sí, en cualquier Mac con chip Apple silicon; en el ecosistema CUDA no aplica este formato.
- Opciones de despliegue: MLX con mlx-embeddings (vía documentada en la model card), junto con el tokenizer de transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sergeyzh/BERTA (original) | 513 MB | 512 tokens | XQuAD ru 94,7 / RuBQ 92,3 | MIT | Hugging Face |
| BERTA-mlx-8bit | 137 MB | 512 tokens | XQuAD ru 94,7 / RuBQ 92,3 | MIT | Hugging Face (este modelo) |
| BERTA-mlx-6bit | 104 MB | 512 tokens | XQuAD ru 94,9 / RuBQ 92,2 | MIT | Hugging Face |

## Limitaciones y advertencias

- Es una conversión comunitaria, no oficial; el autor original del modelo base no la respalda ni la mantiene.
- Los benchmarks solo cubren ruso; el rendimiento en inglés no está medido.
- Las puntuaciones de RuBQ se calcularon sobre un corpus muestreado de 2.000 documentos, no sobre el corpus completo, y no son comparables con rankings públicos.
- Truncamiento a 512 tokens: los documentos largos deben dividirse en fragmentos, lo que puede perder contexto.
- Solo funciona con MLX en Apple silicon; no hay pesos en GGUF, ONNX ni safetensors estándar para ejecución en CUDA o CPU.
- Riesgo de resultados semánticamente próximos pero incorrectos en dominios muy especializados; conviene validar con un conjunto propio.
- Licencia MIT, permitida para uso comercial, con la condición de mantener el aviso de copyright.
- Repositorio sin descargas ni likes en el momento de la consulta; no hay un historial de mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/BERTA-mlx-8bit
- Versión 6 bits: https://huggingface.co/Tiendat88/BERTA-mlx-6bit
- Modelo base: https://huggingface.co/sergeyzh/BERTA
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
