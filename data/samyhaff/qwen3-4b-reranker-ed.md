# samyhaff/qwen3-4b-reranker-ed

## Resumen

qwen3-4b-reranker-ed es un modelo de reranking pointwise especializado en desambiguación de entidades (entity disambiguation, ED), desarrollado por Samy Haffoudhi (usuario samyhaff) en el marco de un trabajo académico publicado en Findings de EACL 2027. Parte de Qwen3-Reranker-4B en su conversión a clasificación de secuencias y lo afina con LoRA (posteriormente fusionado) sobre el conjunto de datos ZELDA, de modo que el modelo puntúa pares (mención en contexto, candidato) y permite seleccionar la entidad correcta o construir una lista corta para un modelo de selección posterior.

El modelo resuelve un problema clásico de los pipelines de entity linking: dado un texto donde una mención aparece marcada con corchetes y un conjunto de candidatos con sus descripciones, decidir a qué entidad se refiere. Su interés radica en que evalúa explícitamente si el razonamiento de modelos pequeños ayuda en esta tarea, tanto en dominio como bajo cambio de distribución (shift), y publica resultados en ZELDA y ZESHEL (zero-shot).

Con 4.021.787.136 parámetros y pesos en safetensors, se distribuye bajo licencia Apache 2.0 y es compatible con text-embeddings-inference y endpoints, lo que facilita su despliegue en producción como componente de reranking dentro de arquitecturas RAG o de resolución de entidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder (Qwen3) adaptado a clasificación de secuencias con cabeza de pooling para scoring de pares |
| Parametros totales | 4.021.787.136 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo se construye sobre Qwen3-Reranker-4B, un decoder transformer de la familia Qwen3 convertido a clasificación de secuencias mediante la conversión de tomaarsen (Qwen3-Reranker-4B-seq-cls). Sobre esa base se aplica un ajuste fino con LoRA que posteriormente se fusiona en los pesos, entrenado como reranker pointwise: cada par formado por la mención contextualizada (delimitada con corchetes) y un candidato con su descripción se puntúa de forma independiente, y la decisión final consiste en elegir la puntuación máxima o conservar el top 10 como lista corta para un modelo de selección.

El entrenamiento se realiza sobre ZELDA, un conjunto de datos de desambiguación de entidades, y la evaluación del trabajo incluye también ZESHEL en régimen zero-shot. La model card no detalla el número de tokens de entrenamiento, la composición exacta del dataset ni si se emplearon técnicas de RLHF o DPO; tampoco se especifican innovaciones de decodificación más allá del uso de etiquetas think en el prompt de plantilla, que en la práctica quedan vacías.

## Capacidades

- Scoring de pares (mención en contexto, candidato) para desambiguación de entidades pointwise.
- Selección de la entidad correcta mediante argmax de puntuaciones o generación de listas cortas (top 10) para un modelo de selección posterior.
- Entity linking dentro de pipelines que combinan recuperación de candidatos y reranking.
- Manejo de menciones marcadas explícitamente con corchetes en el texto de entrada.
- Integración con vLLM mediante el runner de pooling para obtener puntuaciones directamente.
- Compatibilidad con text-embeddings-inference y endpoints.
- Soporte de plantilla de chat con etiquetas think (vacías en el prompt de ejemplo).
- Capacidades multilingües: no disponibles según la información proporcionada.

## Casos de uso

- Resolución de entidades en pipelines de entity linking: el modelo puntúa cada candidato recuperado previamente y selecciona el de mayor score, sustituyendo o complementando heurísticas de similitud léxica en sistemas de extracción de conocimiento.
- Construcción de grafos de conocimiento: al desambiguar menciones en corpus textuales, permite enlazar entidades con nodos canónicos de una base de conocimiento y mantener la coherencia del grafo.
- Búsqueda y RAG con entidades: en consultas que mencionan personas, organizaciones o lugares ambiguos, el reranker elige la entidad correcta antes de recuperar documentos, mejorando la precisión de la recuperación.
- Desambiguación de nombres propios en dominios especializados: por ejemplo, distinguir "Jordan" como país, persona o río en textos deportivos, geográficos o históricos, usando las descripciones de los candidatos como señal.
- Análisis de noticias y monitorización de medios: identificar de forma consistente a qué entidad se refiere cada mención a lo largo de un artículo o de un flujo de noticias, facilitando el seguimiento de temas y personas.
- Evaluación y anotación asistida de datasets de ED: el top 10 de candidatos puede servir como lista corta para revisión humana o para un modelo de selección, reduciendo el coste de anotación.
- Componente en sistemas de resolución de identidad en atención al cliente: desambiguar nombres de productos, clientes o sucursales en conversaciones multi-turno antes de consultar sistemas internos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ZELDA | Accuracy | 81.0 |
| ZESHEL | Normalized accuracy (true zero-shot) | 77.6 |

No se han publicado en la información disponible resultados comparativos adicionales (MMLU, HumanEval, GSM8K u otros) ni comparaciones numéricas con modelos alternativos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 4.021.787.136 parámetros, en fp16 serían aproximadamente 8 GB solo de pesos, a los que hay que sumar el contexto y el overhead del runtime.
- GPU recomendadas: no disponible en la información proporcionada; por tamaño, una GPU con al menos 16 GB de VRAM resulta un punto de partida razonable para fp16, y GPUs de datacenter (A100, H100) para mayor throughput.
- ¿Cabe en GPU de consumo? No confirmado; con cuantización a 8 bits o 4 bits podría caber en GPUs de consumo con 8-12 GB, pero no se dispone de datos de cuantización publicados.
- Opciones de despliegue: vLLM con runner de pooling (ejemplo oficial en la model card), text-embeddings-inference, transformers y endpoints compatibles.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| samyhaff/qwen3-4b-reranker-ed | 4.021.787.136 | no disponible | Reranking de desambiguación de entidades | apache-2.0 | Hugging Face |
| Qwen/Qwen3-Reranker-4B | no disponible | no disponible | Reranking general | no disponible | Hugging Face |
| tomaarsen/Qwen3-Reranker-4B-seq-cls | no disponible | no disponible | Reranking en formato de clasificación de secuencias | no disponible | Hugging Face |

La información disponible no incluye resultados de benchmarks de los modelos base ni de alternativas, por lo que no es posible establecer una comparación cuantitativa de rendimiento.

## Limitaciones y advertencias

- El modelo está especializado en desambiguación de entidades; su uso como reranker general no está validado en la información disponible.
- Riesgo de alucinación y de puntuaciones poco calibradas fuera del dominio de entrenamiento (ZELDA); el propio trabajo estudia el comportamiento bajo shift, con resultados inferiores en ZESHEL zero-shot (77.6 frente a 81.0 en dominio).
- Depende de que la mención esté marcada con corchetes y de que los candidatos incluyan descripciones; un formato de entrada distinto puede degradar el rendimiento.
- Idiomas soportados no disponibles; no se puede garantizar un comportamiento multilingüe.
- Longitud de contexto no disponible; textos muy largos pueden requerir truncamiento.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero sin garantías del autor; conviene revisar los términos de los modelos base y del dataset ZELDA.
- Para producción, se recomienda validar el modelo en el dominio concreto y considerar el top 10 como lista corta para un modelo de selección en lugar de confiar únicamente en el argmax.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/samyhaff/qwen3-4b-reranker-ed
- Paper: https://arxiv.org/abs/2611.30334
- Repositorio del pipeline y evaluación: https://github.com/samyhaff/ed-study
- Modelo base: https://huggingface.co/Qwen/Qwen3-Reranker-4B
- Conversión a clasificación de secuencias: https://huggingface.co/tomaarsen/Qwen3-Reranker-4B-seq-cls
- Colección del estudio: https://huggingface.co/collections/samyhaff/ed-study
