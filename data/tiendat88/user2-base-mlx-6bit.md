# Tiendat88/USER2-base-mlx-6bit

## Resumen
USER2-base-mlx-6bit es una cuantizacion de 6 bits en formato MLX del modelo de embeddings deepvk/USER2-base, orientado a similitud semantica y busqueda de texto en ruso. La conversion la ha realizado el usuario Tiendat88, no los autores originales, y esta pensada para ejecutarse en Apple silicon mediante la libreria mlx-embeddings. El repositorio ocupa aproximadamente 0,1 GB y la model card indica un tamano de 131 MB para el conjunto de pesos cuantizados. El modelo base emplea una arquitectura ModernBERT, segun las etiquetas del repositorio, y produce representaciones vectoriales de frases o documentos para tareas de recuperacion semantica. Su relevancia practica radica en que reduce el tamano del modelo original de 596 MB a 131 MB manteniendo una calidad muy cercana en los dos conjuntos de evaluacion publicados por el autor de la conversion (XQuAD ru y RuBQ), lo que facilita desplegar busqueda semantica en local en equipos Apple sin GPU dedicada. El contexto de entrenamiento o inferencia no esta declarado de forma explicita; los ejemplos y las evaluaciones de la model card truncan los textos a 512 tokens.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (segun etiquetas del repositorio; detalles de capas no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible de forma explicita; los ejemplos y evaluaciones usan truncamiento a 512 tokens |
| Tipos de cuantizacion | 6 bits en formato MLX |
| Idiomas soportados | ruso (ru) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors para MLX (libreria mlx) |

## Arquitectura y entrenamiento
El modelo es una cuantizacion a 6 bits del checkpoint deepvk/USER2-base, que segun las etiquetas del repositorio corresponde a una arquitectura ModernBERT. La salida es un vector de embedding por texto tras aplicar un pooling por media de tokens, que la libreria mlx-embeddings ya aplica internamente. La model card no detalla el numero de capas, dimensiones ocultas ni la composicion del dataset de entrenamiento del modelo original; remite a la model card de deepvk/USER2-base para los detalles de entrenamiento, limitaciones y citacion. La conversion a MLX es comunitaria y no esta afiliada a los autores originales. Un punto tecnico relevante es que, en transformers 5.27.1, la entrada adicional `sliding_window: 128` presente en la configuracion duplica la ventana de atencion respecto a la configuracion original con `local_attention = 128`; como consecuencia, los embeddings calculados con esa version pueden diferir ligeramente de los de esta conversion (coseno aproximado de 0,995 en RuBQ). No se documenta el uso de RLHF, DPO ni tecnicas de RL en esta ficha.

## Capacidades
- Generacion de embeddings de frases y documentos para similitud semantica y recuperacion.
- Busqueda semantica de texto en ruso mediante similitud coseno entre consultas y documentos.
- Soporte de prefijos de tarea propios del modelo: `search_query:` para consultas y `search_document:` para documentos.
- Pooling por media de tokens aplicado por la libreria mlx-embeddings.
- Ejecucion en Apple silicon mediante MLX.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision, tool calling, agentes ni modo thinking.

## Casos de uso
- Busqueda semantica local en Mac: indexar un corpus de documentos en ruso con `search_document:` y consultar con `search_query:`, usando el modelo de 131 MB en Apple silicon sin GPU dedicada.
- Motor de preguntas frecuentes (FAQ) en ruso: generar embeddings de las preguntas frecuentes y recuperar la mas cercana a la consulta del usuario por similitud coseno.
- Deduplicacion de contenidos rusos: calcular embeddings de articulos, tickets o registros y agrupar los que superen un umbral de similitud para eliminar duplicados.
- Clasificacion por vecino mas proximo: usar los vectores como entrada de un clasificador k-NN o de un modelo sencillo para etiquetas de texto en ruso.
- Recomendacion de documentos relacionados: precalcular embeddings de un corpus y devolver los documentos mas cercanos a uno dado.
- Prototipado de recuperacion aumentada (RAG) en local: usar el modelo como recuperador ligero en un pipeline de prototipo sobre Apple silicon antes de pasar a infraestructura mayor.
- Filtrado de mensajes o comentarios por similitud con una lista de referencias conocidas (por ejemplo, casos ya etiquetados).

## Benchmarks y rendimiento
La model card publica resultados de evaluacion del autor de la conversion en dos conjuntos en ruso. Los corpus de RuBQ estan muestreados, por lo que, segun la propia model card, los resultados no son comparables con los de leaderboards. Solo se ha medido ruso y los textos se truncan a 512 tokens.

| Modelo | Tamano | XQuAD ru nDCG@10 ↑ | RuBQ nDCG@10 ↑ | Coseno con el original ↑ |
|---|---|---|---|---|
| deepvk/USER2-base (original) | 596 MB | 93,8 | 93,6 | – |
| Tiendat88/USER2-base-mlx-8bit | 168 MB | 93,8 | 93,6 | 1,0000 |
| Tiendat88/USER2-base-mlx-6bit | 131 MB | 93,9 | 93,5 | 0,9993 |

Detalles de evaluacion indicados en la model card: XQuAD ru usa 600 consultas sobre 240 documentos; RuBQ usa 400 consultas sobre 2000 documentos extraidos de un corpus de 56.826. No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware
- VRAM o memoria unificada estimada: no disponible como cifra oficial; el repositorio ocupa 0,1 GB y la model card indica 131 MB de pesos, por lo que la huella de inferencia es del orden de cientos de MB sumando activaciones.
- GPU recomendadas: no disponibles; el modelo esta orientado a Apple silicon mediante MLX y no se documentan GPUs NVIDIA.
- Compatibilidad con GPU de consumo: esta disenado para ejecutarse en equipos Apple con chip de la serie M; no se indica soporte para RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: libreria mlx-embeddings sobre MLX; no se documenta vLLM, llama.cpp, Ollama ni TGI para este repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tamano | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| deepvk/USER2-base (original) | 596 MB | no disponible; evaluado con truncamiento a 512 tokens | XQuAD ru nDCG@10 93,8; RuBQ 93,6 | apache-2.0 | Hugging Face |
| Tiendat88/USER2-base-mlx-8bit | 168 MB | no disponible; evaluado con truncamiento a 512 tokens | XQuAD ru nDCG@10 93,8; RuBQ 93,6; coseno 1,0000 con el original | apache-2.0 | Hugging Face |
| Tiendat88/USER2-base-mlx-6bit | 131 MB (repo 0,1 GB) | no disponible; evaluado con truncamiento a 512 tokens | XQuAD ru nDCG@10 93,9; RuBQ 93,5; coseno 0,9993 con el original | apache-2.0 | Hugging Face |

No se dispone de datos en la informacion proporcionada sobre otros modelos comparables de embeddings en ruso.

## Limitaciones y advertencias
- Solo se ha evaluado en ruso; el comportamiento en otros idiomas no esta documentado.
- Las evaluaciones se han hecho truncando los textos a 512 tokens; el modelo puede perder informacion en documentos mas largos.
- En búsqueda sobre RuBQ el corpus esta muestreado (2000 de 56.826 documentos), por lo que los valores de nDCG@10 son mas altos que sobre el corpus completo y no son comparables con leaderboards.
- Diferencia de embeddings con transformers 5.27.1: la entrada `sliding_window: 128` duplica la ventana de atencion y provoca una desviacion de coseno aproximada de 0,995 en RuBQ frente a esta conversion.
- Es una conversion comunitaria no afiliada a los autores originales; para detalles de entrenamiento, sesgos y citacion hay que remitirse a deepvk/USER2-base.
- Licencia apache-2.0 segun la model card, igual que el modelo original; no se indican restricciones adicionales, pero conviene verificar el texto de la licencia original antes de uso comercial.
- Riesgo de alucinacion en tareas generativas no aplica de forma directa al ser un modelo de embeddings, pero la calidad de recuperacion depende de la calidad del corpus indexado y del umbral de similitud elegido.
- El recuento de parametros no esta verificado y no se debe inferir el tamano de pesos ni la VRAM a partir de el; los datos de tamano proceden de la model card y del tamano del repositorio.

## Enlaces
- Hugging Face: https://huggingface.co/Tiendat88/USER2-base-mlx-6bit
- Modelo base: https://huggingface.co/deepvk/USER2-base
- Version 8 bits: https://huggingface.co/Tiendat88/USER2-base-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
