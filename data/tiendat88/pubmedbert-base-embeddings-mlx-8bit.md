# Tiendat88/pubmedbert-base-embeddings-mlx-8bit

## Resumen

Tiendat88/pubmedbert-base-embeddings-mlx-8bit es una cuantización de 8 bits en formato MLX del modelo de embeddings NeuML/pubmedbert-base-embeddings, un encoder BERT base especializado en texto biomédico y PubMed. Lo publica el usuario Tiendat88 como conversión comunitaria, no afiliada a los autores originales, y su propósito es ejecutar búsqueda semántica y generación de embeddings en chips Apple Silicon mediante la librería mlx-embeddings.

El modelo ocupa 116 MB en el repositorio (frente a los 438 MB de la versión original) y mantiene una similitud coseno de 0,9998 con respecto al original según la model card. La tarea declarada es sentence-similarity con pooling por media de tokens y textos truncados a 512 tokens. Es relevante porque permite desplegar recuperación semántica sobre literatura médica en portátiles Mac sin depender de GPU dedicadas.

La información disponible es escasa: el repositorio tiene 0 descargas y 0 likes, se publicó el 1 de enero de 2027 y la model card está redactada en vietnamita e inglés. No se detallan hiperparámetros de cuantización, datos de entrenamiento ni evaluación más allá de dos conjuntos de recuperación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), base según el modelo de origen |
| Parametros totales | no disponible (el recuento de parametros del repositorio no esta verificado; no se infiere tamano de pesos a partir de el) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en la evaluacion y en el ejemplo de uso) |
| Tipos de cuantizacion | 8 bits en formato MLX; existe tambien una variante de 6 bits del mismo autor |
| Idiomas soportados | ingles (la model card indica que solo se midio ingles) |
| Licencia | apache-2.0 (la misma que el modelo original) |
| Formato de pesos | MLX (safetensors), libreria mlx-embeddings |

## Arquitectura y entrenamiento

El modelo es una conversión cuantizada a 8 bits del encoder BERT base de NeuML/pubmedbert-base-embeddings, derivado a su vez de PubMedBERT. La arquitectura es un transformer encoder sin cabecera generativa: produce representaciones vectoriales mediante mean pooling sobre los tokens, tal como muestra el código de ejemplo de la model card. El repositorio pesa 0,1 GB y la model card señala 116 MB para la versión de 8 bits.

No se han publicado en la información disponible detalles sobre el proceso de cuantización (calibración, granularidad de grupos, método de redondeo), ni sobre el entrenamiento del modelo base (número de tokens, composición del corpus, uso de RLHF o DPO). La model card remite al repositorio de NeuML/pubmedbert-base-embeddings para los detalles de entrenamiento, limitaciones y citación. Tampoco se indica si se aplicó destilación o ajuste tras la cuantización.

## Capacidades

- Generación de embeddings de frases y pasajes en inglés para similitud semántica y recuperación de información.
- Búsqueda semántica sobre texto biomédico y científico (dominio PubMed), con pooling por media de tokens.
- Similitud coseno entre consultas y documentos mediante normalización L2 de los vectores, tal como aparece en el ejemplo de la model card.
- No es un modelo generativo: no produce texto, razonamiento, código ni matemáticas.
- No incluye soporte de tool calling, function calling, agentes ni razonamiento multi-paso.
- Capacidades multilingües no disponibles: la model card indica que solo se evaluó inglés.
- Capacidades especiales (modelo de visión, audio, modo de razonamiento): no disponibles.

## Casos de uso

- Búsqueda semántica en un corpus de artículos médicos en un Mac: cargar el modelo con mlx-embeddings, indexar resúmenes PubMed truncados a 512 tokens y recuperar los pasajes más similares por coseno. Es adecuado porque el modelo está ajustado al dominio biomédico y ocupa 116 MB.
- Motor de preguntas y respuestas extractivo (RAG) en documentación clínica: usar los embeddings como fase de recuperación y pasar los fragmentos a un modelo generativo. La ventana de 512 tokens encaja con troceado de párrafos o resúmenes.
- Deduplicación y agrupación de registros de ensayos clínicos o publicaciones: calcular embeddings de títulos o resúmenes y agrupar por umbral de similitud coseno.
- Búsqueda de similitud de casos en fichas de pacientes anonimizadas o informes médicos: encoder local sin enviar datos a la nube, ejecutable en Apple Silicon.
- Indexación semántica de bases de datos de Wikipedia médica o guías de práctica clínica para un buscador interno del equipo de I+D.
- Clasificación ligera por vecino más cercano (few-shot) de fragmentos biomédicos: embeddings como características para un clasificador k-NN o regresión logística sin entrenar modelos adicionales.
- Evaluación de calidad de recuperación en pipelines de investigación: reproducción de las métricas de la model card (XQuAD en y SciFact) para comparar configuraciones de troceado.

## Benchmarks y rendimiento

La model card publica dos métricas de recuperación, medidas con textos truncados a 512 tokens y solo en inglés:

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (NeuML/pubmedbert-base-embeddings) | 438 MB | 78,9 | 77,8 | – |
| 8-bit (este modelo) | 116 MB | 78,8 | 77,8 | 0,9998 |
| 6-bit (mismo autor) | 89 MB | 78,5 | 77,8 | 0,9964 |

Nota de la model card: XQuAD en usa 600 consultas sobre 240 pasajes; SciFact usa 300 consultas sobre una muestra de 2.000 resúmenes de un corpus de 5.183, por lo que los valores son superiores a los del corpus completo y no son comparables con tablas de clasificación públicas. No se publicaron resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales.

## Requisitos de hardware

- VRAM/VRAM unificada estimada: el repositorio ocupa 0,1 GB (la model card indica 116 MB), por lo que cabe holgadamente en memoria unificada de cualquier Mac con Apple Silicon; no se indica una cifra exacta de pico de memoria en inferencia.
- GPU recomendadas: chip Apple Silicon con soporte MLX; no se documentan requisitos para GPU NVIDIA o AMD.
- Cabe en GPU de consumo: sí, en Apple Silicon de gama entrada, dado el tamano de 116 MB; no hay datos para GPUs de consumo con CUDA porque el formato es MLX.
- Opciones de despliegue: mlx-embeddings (librería declarada), con mlx.core y un tokenizer de transformers; no se confirma soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card no publica mediciones de velocidad.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | nDCG@10 XQuAD en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tiendat88/pubmedbert-base-embeddings-mlx-8bit | 116 MB | 512 tokens | 78,8 | apache-2.0 | Hugging Face, formato MLX |
| NeuML/pubmedbert-base-embeddings (original) | 438 MB | 512 tokens (truncado en la evaluacion) | 78,9 | apache-2.0 | Hugging Face |
| Tiendat88/pubmedbert-base-embeddings-mlx-6bit | 89 MB | 512 tokens | 78,5 | apache-2.0 | Hugging Face, formato MLX |

No se han proporcionado datos de otros modelos de embeddings biomédicos comparables en la información disponible.

## Limitaciones y advertencias

- Solo está validado en inglés; la model card indica explícitamente que no se midió otros idiomas.
- Textos truncados a 512 tokens: documentos más largos requieren troceado previo, con el consiguiente riesgo de perder contexto.
- Las métricas de SciFact se calcularon sobre una muestra de 2.000 de 5.183 resúmenes, por lo que sobrestiman el rendimiento en el corpus completo y no son comparables con tablas públicas.
- Conversión comunitaria no afiliada a los autores originales: no hay garantía de soporte, mantenimiento ni de que el proceso de cuantización esté documentado.
- No es un modelo generativo; no debe usarse para responder preguntas sin un sistema de recuperación y generación adicional.
- Al ser un modelo sobre literatura biomédica, no se ha evaluado su comportamiento fuera del dominio científico y existe riesgo de sesgo heredado del corpus de PubMed.
- El repositorio no tiene descargas ni likes en el momento de la consulta; la variante de 6 bits presenta menor fidelidad (coseno 0,9964 frente a 0,9998 de 8 bits).
- Licencia apache-2.0: permite uso comercial, pero se remite a la documentación del modelo original para condiciones y citación.
- No se dispone de datos sobre rendimiento, latencia ni consumo de memoria en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/pubmedbert-base-embeddings-mlx-8bit
- Modelo original: https://huggingface.co/NeuML/pubmedbert-base-embeddings
- Variante de 6 bits: https://huggingface.co/Tiendat88/pubmedbert-base-embeddings-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
