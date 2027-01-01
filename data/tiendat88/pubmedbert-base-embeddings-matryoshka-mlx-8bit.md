# Tiendat88/pubmedbert-base-embeddings-matryoshka-mlx-8bit

## Resumen

Este repositorio contiene una cuantización de 8 bits en formato MLX del modelo NeuML/pubmedbert-base-embeddings-matryoshka, una variante de PubMedBERT optimizada para generar embeddings de frases orientados a similitud semántica y recuperación en el dominio biomédico. Lo ha publicado el usuario Tiendat88 como conversión comunitaria, sin afiliación con los autores originales, y está pensado para ejecutarse en Apple silicon mediante la librería mlx-embeddings.

El modelo resuelve el problema de la búsqueda semántica y la recuperación de información sobre textos científicos en inglés, manteniendo las propiedades de embedding Matryoshka (representaciones truncables a distintas dimensiones). La cuantización reduce el tamaño del repositorio a 116 MB (0,1 GB) frente a los 438 MB del modelo original, con una pérdida mínima de calidad según las métricas publicadas por el autor.

Es relevante porque permite desplegar un modelo de embeddings biomédicos en portátiles y equipos Mac con memoria unificada limitada, sin GPU dedicada, manteniendo una fidelidad de coseno de 0,9992 respecto al original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | BERT (encoder transformer), con embedding Matryoshka |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens (truncado en las evaluaciones del autor) |
| Tipos de cuantizacion | 8 bits en formato MLX |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo subyacente es una variante de PubMedBERT (encoder transformer tipo BERT) especializada en dominio biomédico y entrenada para producir embeddings de frases con propiedad Matryoshka, es decir, representaciones que pueden truncarse a dimensiones menores sin perder completamente la utilidad semántica. El pooling empleado en esta conversión es mean pooling sobre la última capa oculta, tal como aparece en el fragmento de uso del README.

Los detalles de entrenamiento del modelo base (número de tokens, composición del corpus, si hubo ajuste con objetivos contrastivos o RLHF/DPO) no están disponibles en la información proporcionada; el README remite a la model card de NeuML/pubmedbert-base-embeddings-matryoshka para esa información. Esta conversión concreta es una cuantización post-entrenamiento a 8 bits realizada por un tercero, no un reentrenamiento: no se ha modificado la arquitectura ni el procedimiento de optimización del original, y la degradación se mide frente a los pesos sin cuantizar.

## Capacidades

- Generación de embeddings de frases en inglés para similitud semántica y búsqueda vectorial.
- Recuperación de información densa en dominio biomédico y científico (PubMed).
- Propiedad Matryoshka: los vectores pueden truncarse a dimensiones inferiores conservando calidad parcial.
- Pooling por media de tokens, con normalización L2 de los vectores resultantes.
- Inferencia en Apple silicon mediante mlx-embeddings, con pesos en formato MLX.
- No es un modelo generativo: no produce texto, no tiene tool calling, no soporta agentes multi-paso ni generación de código, y no dispone de capacidades de visión, audio ni modo de razonamiento.

## Casos de uso

- Búsqueda semántica en repositorios de artículos biomédicos: se indexan abstracts y texto completo (hasta 512 tokens por fragmento) y se recuperan los pasajes más relevantes para una consulta clínica, aprovechando las propiedades de dominio de PubMedBERT y la reducción de memoria del formato 8 bits.
- Sistema de preguntas y respuestas con recuperación aumentada (RAG) sobre documentación médica en inglés: el modelo actúa como codificador del índice vectorial y de las consultas, ejecutándose en portátiles Mac sin GPU dedicada gracias a MLX.
- Deduplicación y agrupación de registros bibliográficos: cálculo de similitud por coseno entre títulos y abstracts para detectar artículos duplicados o casi idénticos en una base de datos de citas.
- Clasificación de documentos por similitud con prototipos: comparar cada documento con etiquetas textuales de referencia y asignar la categoría más cercana en lugar de entrenar un clasificador supervisado.
- Búsqueda de pacientes o ensayos similares: en un prototipo local sobre Apple silicon se pueden recuperar casos clínicos anonimizados o ensayos con descripciones parecidas para revisión de un investigador.
- Recomendación de literatura científica: generar embeddings de un corpus de artículos y recomendar lecturas por vecindad de vectores de abstracts, todo en local con un repositorio de 116 MB.
- Evaluación rápida de pipelines de recuperación en Mac: como el modelo cuantizado mantiene un coseno de 0,9992 con el original, sirve para pruebas de desarrollo y benchmarking de infraestructura de búsqueda antes de desplegar la versión completa en servidor.

## Benchmarks y rendimiento

Datos publicados por el autor de la conversión, de acuerdo con su README. Aviso del propio autor: los corpus están muestreados y los resultados no son comparables con tablas de clasificación oficiales; solo se midió inglés y los textos se cortaron a 512 tokens.

| Modelo | Tamano | XQuAD en nDCG@10 | SciFact nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| NeuML/pubmedbert-base-embeddings-matryoshka (original) | 438 MB | 74,4 | 76,6 | no disponible |
| Tiendat88/pubmedbert-base-embeddings-matryoshka-mlx-8bit | 116 MB | 73,9 | 76,5 | 0,9992 |
| Tiendat88/pubmedbert-base-embeddings-matryoshka-mlx-6bit | 89 MB | 73,8 | 76,6 | 0,9947 |

Condiciones de las evaluaciones reportadas: XQuAD en con 600 consultas sobre 240 documentos; SciFact con 300 consultas sobre 2.000 documentos muestreados de un corpus de 5.183.

## Requisitos de hardware

- Tamaño del repositorio: 0,1 GB (116 MB), lo que acota la memoria necesaria para los pesos a ese orden de magnitud más las activaciones.
- Ejecución orientada a Apple silicon (MLX), es decir, procesadores Apple serie M con memoria unificada; no se proporcionan requisitos para GPU NVIDIA o AMD.
- El desglose de VRAM por cuantización no está disponible; solo existe la variante de 8 bits (116 MB) y la de 6 bits (89 MB) dentro de este autor.
- Cabe en cualquier equipo Apple silicon con memoria unificada de 8 GB o superior de forma holgada, ya que los pesos ocupan del orden de 116 MB.
- Opciones de despliegue: librería mlx-embeddings (`pip install mlx-embeddings`) sobre MLX. No se documentan soportes de vLLM, llama.cpp, Ollama ni TGI para este artefacto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tamano | Contexto | Resultado de referencia | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NeuML/pubmedbert-base-embeddings-matryoshka (original) | 438 MB | 512 tokens | XQuAD en 74,4; SciFact 76,6 | apache-2.0 | Hugging Face |
| Tiendat88/pubmedbert-base-embeddings-matryoshka-mlx-8bit | 116 MB | 512 tokens | XQuAD en 73,9; SciFact 76,5 | apache-2.0 | Hugging Face (MLX) |
| Tiendat88/pubmedbert-base-embeddings-matryoshka-mlx-6bit | 89 MB | 512 tokens | XQuAD en 73,8; SciFact 76,6 | apache-2.0 | Hugging Face (MLX) |
| Tiendat88/pubmedbert-base-embeddings-matryoshka-mlx-4bit | no disponible | no disponible | no disponible | no disponible | no mencionado en la información proporcionada |

## Limitaciones y advertencias

- Solo está evaluado y declarado para inglés; el rendimiento en castellano u otros idiomas no está medido y no es fiable por el dominio y el idioma del modelo base.
- Los benchmarks publicados usan corpus muestreados y truncado a 512 tokens, por lo que los valores no son comparables con tablas de clasificación oficiales.
- Es una conversión comunitaria no oficial; no hay garantía de mantenimiento, soporte ni corrección de errores por parte de los autores originales.
- Al ser un modelo cuantizado a 8 bits existe una degradación, pequeña pero medible, frente al original (0,9992 de coseno; caída de 0,5 puntos en XQuAD en nDCG@10).
- No es un modelo generativo: no sirve para completar texto, resumir, responder preguntas de forma directa ni ejecutar llamadas a funciones.
- Riesgo de alucinación no aplica en sentido generativo, pero sí puede producir falsos positivos de similitud en dominios ajenos al biomédico, dado que los embeddings están especializados.
- Restricciones de licencia: apache-2.0 heredada del modelo base, permisiva para uso comercial; conviene revisar la model card del original para detalles de atribución y citación.
- Depende del ecosistema MLX y de Apple silicon; no es portable directamente a GPUs NVIDIA sin reconversión de pesos.
- El repositorio presenta 0 descargas y 0 likes en el momento de la consulta, y los recuentos de parámetros no están verificados; no se debe inferir tamaño de pesos ni VRAM a partir de ellos.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Tiendat88/pubmedbert-base-embeddings-matryoshka-mlx-8bit
- Modelo base: https://huggingface.co/NeuML/pubmedbert-base-embeddings-matryoshka
- Variante de 6 bits: https://huggingface.co/Tiendat88/pubmedbert-base-embeddings-matryoshka-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
