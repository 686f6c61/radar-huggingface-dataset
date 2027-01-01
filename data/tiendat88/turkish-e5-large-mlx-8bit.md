# Tiendat88/turkish-e5-large-mlx-8bit

## Resumen

`Tiendat88/turkish-e5-large-mlx-8bit` es una cuantización de 8 bits en formato MLX del modelo de embeddings `ytu-ce-cosmos/turkish-e5-large`, especializado en recuperación semántica y similitud de frases en turco. Lo publica el usuario Tiendat88 como conversión comunitaria, sin vinculación con los autores originales, y está pensado para ejecutar búsqueda semántica sobre chips de Apple (Apple silicon) mediante la librería `mlx-embeddings`.

El modelo resuelve el problema de generar representaciones vectoriales densas de textos en turco para tareas de recuperación de información, con una ocupación en disco de 595 MB frente a los 2,24 GB del modelo original. Es relevante porque permite desplegar un encoder de 24 capas y 1024 dimensiones en equipos Mac con memoria unificada, manteniendo una correlación coseno de 0,9996 con la versión sin cuantizar y un rendimiento prácticamente idéntico en XQuAD tr y TurHistQuad.

La versión cuantizada conserva la licencia MIT del modelo base y se distribuye en safetensors con pesos de 8 bits, orientada exclusivamente al idioma turco (`tr`).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer XLM-RoBERTa (encoder) |
| Parametros totales | No disponible (el alcance del recuento de parámetros no está verificado; no se infiere el tamaño a partir de los pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado usado en la evaluación; la longitud máxima del modelo base no se detalla) |
| Tipos de cuantizacion | 8 bits (MLX); existe una variante de 6 bits publicada por el mismo autor |
| Idiomas soportados | Turco (tr) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX, librería `mlx`) |

## Arquitectura y entrenamiento

El modelo es una cuantización de 8 bits del encoder `ytu-ce-cosmos/turkish-e5-large`, basado en la familia XLM-RoBERTa, tal como indica la etiqueta `xlm-roberta` del repositorio. El modelo base deriva de la familia E5 (embeddings de texto) adaptada al turco, y se utiliza para producir representaciones vectoriales mediante *mean pooling* sobre la última capa oculta, con normalización L2 posterior, tal como muestra el código de uso de la model card.

La cuantización se realizó con MLX para Apple silicon y el paquete `mlx-embeddings`. La model card no detalla el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de ajuste como RLHF o DPO; tampoco señala innovaciones técnicas más allá de la propia cuantización de 8 bits. Se recomienda consultar la model card del modelo base `ytu-ce-cosmos/turkish-e5-large` para los detalles de entrenamiento, limitaciones y citación.

## Capacidades

- Generación de embeddings de texto en turco para similitud semántica y recuperación de información.
- Soporte de consultas con prefijo de instrucción (`Instruct: ... Query: ...`), tal como usa la model card para búsqueda.
- *Mean pooling* con normalización L2 para obtener vectores comparables con producto escalar o distancia coseno.
- Uso en tareas de *sentence-similarity* (pipeline declarado `sentence-similarity`).
- Ejecución optimizada en Apple silicon mediante MLX.
- No soporta generación de texto libre, tool calling, agentes ni multimodalidad: es un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en turco: el modelo genera embeddings de documentos y consultas que permiten recuperar pasajes relevantes mediante similitud coseno, con rendimiento medido de 96,4 nDCG@10 en XQuAD tr y 54,1 en TurHistQuad.
- Búsqueda semántica local en Mac: al ejecutarse con MLX, permite construir índices vectoriales y hacer búsquedas en el propio equipo sin enviar datos a la nube, con un peso de 595 MB.
- Deduplicación de documentos turcos: comparar embeddings de artículos, noticias o registros para detectar contenidos duplicados o casi duplicados.
- Sistemas de recomendación de contenido en turco: representar ítems y perfiles de usuario como vectores y ordenar por similitud.
- Clustering y agrupación temática de textos: agrupar noticias o tickets por temática usando la distancia coseno entre embeddings.
- Filtrado de preguntas frecuentes y chatbots de recuperación: emparejar consultas de usuarios turcos con entradas de una base de conocimiento.
- Evaluación de similitud entre pares de frases: comparar traducciones, paráfrasis o respuestas candidatas en tareas de control de calidad de datos en turco.

## Benchmarks y rendimiento

| Modelo | Tamaño | XQuAD tr nDCG@10 ↑ | TurHistQuad nDCG@10 ↑ | Coseno con el original ↑ |
|---|---|---|---|---|
| Original | 2,24 GB | 96,4 | 54,3 | – |
| 8-bit (este modelo) | 595 MB | 96,4 | 54,1 | 0,9996 |
| 6-bit | 455 MB | 96,6 | 54,3 | 0,9944 |

Las métricas proceden de la model card: XQuAD tr evalúa 600 consultas sobre 240 documentos y TurHistQuad 400 consultas sobre 1.213 documentos, con textos truncados a 512 tokens y medición únicamente en turco. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que no aplican a un modelo de embeddings.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. El repositorio ocupa 0,6 GB (595 MB de pesos), por lo que la huella en memoria unificada es en ese orden; el alcance del recuento de parámetros no está verificado y no se infiere a partir de los pesos.
- GPU recomendadas: chips de Apple silicon (series M), al ser un formato MLX; no se especifican GPU NVIDIA en la información disponible.
- Cabe en GPU de consumo: sí, en equipos Mac con Apple silicon, dado el tamaño de 595 MB.
- Opciones de despliegue: `mlx-embeddings` (documentado por el autor) con `pip install mlx-embeddings`; no se indican vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Tamaño | Cuantización | XQuAD tr nDCG@10 | TurHistQuad nDCG@10 | Licencia |
|---|---|---|---|---|---|
| `Tiendat88/turkish-e5-large-mlx-8bit` | 595 MB | 8 bits MLX | 96,4 | 54,1 | MIT |
| `Tiendat88/turkish-e5-large-mlx-6bit` | 455 MB | 6 bits MLX | 96,6 | 54,3 | MIT (según el original) |
| `ytu-ce-cosmos/turkish-e5-large` (original) | 2,24 GB | Sin cuantizar | 96,4 | 54,3 | MIT |

No se dispone de comparativas con otros modelos de embeddings en turco en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión comunitaria: no está afiliada ni respaldada por los autores originales de `ytu-ce-cosmos/turkish-e5-large`.
- Solo se ha evaluado en turco; no hay datos de rendimiento en otros idiomas.
- Los textos se truncan a 512 tokens en la evaluación; documentos más largos pueden perder información relevante.
- Al ser un modelo de embeddings, no genera texto ni soporta tool calling o razonamiento multietapa.
- La cuantización de 8 bits introduce una pequeña degradación (54,1 frente a 54,3 en TurHistQuad; coseno 0,9996 con el original).
- La licencia MIT debe respetarse según las condiciones del modelo original; consúltese la model card del base para los términos completos.
- No se han publicado datos de sesgos ni de riesgo de alucinación; al no generar texto, el riesgo de alucinación se limita a la calidad de la recuperación.
- Requiere el ecosistema MLX y hardware Apple silicon para el flujo de ejecución documentado.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/turkish-e5-large-mlx-8bit
- Modelo base: https://huggingface.co/ytu-ce-cosmos/turkish-e5-large
- Variante 6-bit: https://huggingface.co/Tiendat88/turkish-e5-large-mlx-6bit
- Librería `mlx-embeddings`: https://github.com/Blaizzy/mlx-embeddings
