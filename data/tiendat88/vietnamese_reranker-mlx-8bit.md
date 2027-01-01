# Tiendat88/Vietnamese_Reranker-mlx-8bit

## Resumen
Vietnamese_Reranker-mlx-8bit es una cuantización de 8 bits en formato MLX del modelo AITeamVN/Vietnamese_Reranker, un reranker de búsqueda en vietnamita basado en una arquitectura xlm-roberta. Lo publica el usuario Tiendat88 como conversión comunitaria (no afiliada a los autores originales) y está pensado para ejecutarse en Apple silicon mediante la librería mlx-embeddings. Su función es reordenar una lista de pasajes candidatos según su relevancia respecto a una consulta, una pieza habitual en pipelines de recuperación aumentada (RAG) y búsqueda semántica.

El modelo ocupa 605 MB en disco frente a los 2,27 GB de la versión original, una reducción de aproximadamente 4x, y según la model card mantiene una correlación de puntuaciones de 0,9999 con el modelo de referencia. En las pruebas del autor (200 consultas por conjunto, 20 candidatos por consulta recuperados con Vietnamese_Embedding_v2 y truncado a 512 tokens) obtiene nDCG@10 de 99,1 en XQuAD vi y 94,0 en Zalo Legal, prácticamente idénticos a los del original (99,1 y 93,9).

Su relevancia actual es acotada pero concreta: permite desplegar un reranker vietnamita de calidad equivalente al original en equipos Mac con chip Apple sin GPU dedicada, a costa de depender de un ecosistema (MLX) y de una implementación manual de la cabeza de clasificación que la librería no incluye de serie.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | xlm-roberta (encoder transformer) con cabeza de clasificación lineal de tipo tanh y proyección, usada como reranker de pares consulta-documento |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la model card; los ejemplos de uso y las pruebas aplican truncado a 512 tokens |
| Tipos de cuantización | 8 bits (MLX); existe también una variante de 6 bits publicada por el mismo autor |
| Idiomas soportados | vietnamita (vi) |
| Licencia | apache-2.0 (la misma que el modelo original) |
| Formato de pesos | safetensors (MLX); la cabeza de clasificación va aparte en `classifier.safetensors` |

## Arquitectura y entrenamiento
El modelo es un encoder xlm-roberta adaptado a la tarea de ranking de pasajes: recibe pares (consulta, documento), extrae la representación del token [CLS] (`last_hidden_state[:, 0]`), la pasa por una capa densa con activación tanh y por una proyección de salida que produce una puntuación escalar por par. Cuanto mayor es la puntuación, mayor es la relevancia estimada. Esta conversión cuantiza los pesos del modelo base AITeamVN/Vietnamese_Reranker a 8 bits en formato MLX y separa la cabeza de scoring en un fichero safetensors independiente, porque mlx-embeddings no dispone de una clase de scoring nativa para esta arquitectura.

No se han publicado en la información disponible detalles sobre el entrenamiento del modelo base: ni el número de tokens, ni la composición del dataset, ni si se empleó ajuste supervisado con pares positivos y negativos, destilación o preferencias (RLHF/DPO). La model card remite al repositorio del modelo original para consultar esos datos.

## Capacidades
- Puntuación de relevancia consulta-documento para reordenar listas de candidatos recuperados.
- Reranking en vietnamita, con medición de calidad reportada únicamente en ese idioma.
- Procesamiento por pares con truncado configurable (los ejemplos y las pruebas usan `max_length=512`).
- Ejecución nativa en Apple silicon mediante MLX, sin depender de CUDA.
- Cuantización de 8 bits con comportamiento prácticamente idéntico al modelo de 2,27 GB en las pruebas publicadas (correlación de puntuaciones de 0,9999).
- No soporta generación de texto, tool calling, razonamiento multi-paso ni capacidades multimodales: es un modelo de ranking de una sola pasada.

## Casos de uso
- RAG sobre normativa y documentos legales vietnamitas: reordenar los 20 o 50 pasajes recuperados por un retriever denso antes de pasarlos al LLM generador, como en el conjunto Zalo Legal donde obtiene nDCG@10 de 94,0, para reducir contexto irrelevante y coste de generación.
- Búsqueda semántica en aplicaciones Mac: integrar el reranker en una app de escritorio con chip Apple (M1/M2/M3) usando mlx-embeddings, aprovechando que el modelo ocupa 605 MB y no requiere GPU dedicada.
- Sistemas de preguntas y respuestas sobre corpus vietnamitas (por ejemplo XQuAD vi, con nDCG@10 de 99,1 en las pruebas del autor): ordenar las respuestas candidatas para que el pasaje más pertinente quede arriba.
- Análisis y curación de contenido en equipos de producto: puntuar noticias, fichas o artículos frente a una consulta del usuario para priorizar resultados dentro de un buscador interno en vietnamita.
- Prototipado rápido en portátiles con memoria unificada limitada: comparar el comportamiento del reranker original y el cuantizado (correlación de puntuaciones de 0,9999) para decidir el despliegue final sin necesidad de infraestructura cloud.
- Filtrado de candidatos en pipelines de recomendación de contenido en vietnamita: usar la puntuación escalar del par (consulta, documento) como feature para un ranking posterior.

## Benchmarks y rendimiento
Los únicos datos disponibles son los proporcionados por el autor de la conversión en la model card. Cada conjunto tiene 200 consultas; para cada una se reordenan 20 pasajes recuperados con Vietnamese_Embedding_v2 incluyendo siempre el pasaje correcto. El texto se trunca a 512 tokens. El autor advierte expresamente de que estas cifras no son comparables con tablas de leaderboards por la construcción de los conjuntos.

| Modelo | Tamaño | XQuAD vi nDCG@10 ↑ | Zalo Legal nDCG@10 ↑ | Correlación de puntuaciones con el original ↑ |
|---|---|---|---|---|
| Original (AITeamVN/Vietnamese_Reranker) | 2,27 GB | 99,1 | 93,9 | – |
| MLX 8-bit (este modelo) | 605 MB | 99,1 | 94,0 | 0,9999 |
| MLX 6-bit | 463 MB | 99,1 | 93,8 | 0,9989 |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K u similares) en la información disponible, ni corresponde a este tipo de modelo.

## Requisitos de hardware
- VRAM/almacenamiento: 605 MB para los pesos en 8 bits, sin contar el tokenizador ni estructuras de ejecución. La versión de 6 bits ocupa 463 MB y la original 2,27 GB.
- GPU recomendadas: modelos con chip Apple silicon (M1, M2, M3 y variantes Pro/Max/Ultra), donde se ejecuta de forma nativa mediante MLX. No se indica compatibilidad con CUDA en la información disponible.
- Encaje en hardware de consumo: sí; al ocupar 605 MB y ejecutarse en memoria unificada, cabe en cualquier Mac con Apple silicon, incluso en configuraciones de 8 GB de RAM.
- Opciones de despliegue: MLX con la librería `mlx-embeddings`; la cabeza de scoring debe aplicarse manualmente cargando `classifier.safetensors`, tal como muestra el ejemplo de la model card. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles. El modelo procesa pares consulta-documento con truncado a 512 tokens, así que el coste crece linealmente con el número de candidatos por consulta; no se publican cifras de latencia ni de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros / tamaño | Contexto | Rendimiento reportado | Licencia | Disponibilidad / plataforma |
|---|---|---|---|---|---|
| Vietnamese_Reranker-mlx-8bit (este modelo) | no disponible (605 MB en 8 bits) | no disponible; truncado a 512 tokens en las pruebas | XQuAD vi nDCG@10 99,1; Zalo Legal nDCG@10 94,0 | apache-2.0 | Hugging Face; MLX (Apple silicon) |
| Vietnamese_Reranker-mlx-6bit | no disponible (463 MB en 6 bits) | no disponible; 512 tokens en pruebas | XQuAD vi 99,1; Zalo Legal 93,8; correlación 0,9989 | apache-2.0 | Hugging Face; MLX (Apple silicon) |
| AITeamVN/Vietnamese_Reranker (original) | no disponible (2,27 GB) | no disponible; 512 tokens en pruebas | XQuAD vi 99,1; Zalo Legal 93,9 | apache-2.0 | Hugging Face; librería del modelo base no detallada |

No se dispone en la información proporcionada de otros rerankers vietnamitas comparables (por ejemplo, alternativas multilingües) con datos que permitan una comparación honesta.

## Limitaciones y advertencias
- Solo se ha evaluado en vietnamita; el rendimiento en otros idiomas no está medido y no debe asumirse a partir del tokenizador multilingüe de xlm-roberta.
- Los benchmarks del autor son internos (200 consultas, 20 candidatos, respuesta correcta siempre presente) y no son comparables con leaderboards públicos; las ambiguas cifras de nDCG@10 de 99 o 94 no deben leerse como rendimiento absoluto.
- Los textos se truncan a 512 tokens en los ejemplos y pruebas; documentos más largos necesitan troceado previo y podrían perder información relevante.
- No es un modelo generativo: no produce texto, no sigue instrucciones ni soporta tool calling. Cualquier uso como LLM es incorrecto.
- La cabeza de clasificación está fuera de mlx-embeddings y se aplica con código manual; un error en el orden o signo de las capas (tanh, `dense`, `out_proj`) produce puntuaciones inválidas.
- Es una conversión comunitaria, no oficial; la model card advierte de que no está afiliada a los autores originales, por lo que las actualizaciones, correcciones y soporte dependen del usuario Tiendat88.
- Licencia apache-2.0 heredada del modelo original: permite uso comercial, pero debe mantenerse la atribución y revisarse los datos de entrenamiento del base para asegurar cumplimiento.
- Riesgo de alucinación no aplicable en sentido generativo, pero sí existe riesgo de falsos positivos en la puntuación cuando consulta y documento comparten vocabulario sin relación semántica; no se ha medido ese comportamiento fuera de los conjuntos del autor.
- En el momento de la ficha el modelo tiene 0 descargas y 0 likes, sin validación independiente ni issues públicos que aporten evidencia adicional de comportamiento en producción.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Tiendat88/Vietnamese_Reranker-mlx-8bit
- Modelo base original: https://huggingface.co/AITeamVN/Vietnamese_Reranker
- Variante de 6 bits: https://huggingface.co/Tiendat88/Vietnamese_Reranker-mlx-6bit
- Librería de inferencia: https://github.com/Blaizzy/mlx-embeddings
