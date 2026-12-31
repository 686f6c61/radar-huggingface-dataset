# njutbao3/industrial-net-embed-06b-mlx-8bit

## Resumen

Industrial Network Embedding 0.6B — MLX 8-bit es un modelo de embeddings bi-lingüe (chino-inglés) especializado en recuperación de documentación técnica de redes industriales. Lo publica el usuario njutbao3 en Hugging Face como un ajuste fino (fine-tuning) de Qwen/Qwen3-Embedding-0.6B, con licencia Apache-2.0, orientado a búsqueda semántica sobre fichas de producto y datasheets de fabricantes como Moxa, Hirschmann, Westermo, Kyland, 3onedata y MRD.

El modelo está exportado en formato MLX cuantizado a 8 bits para Apple Silicon, con poda de vocabulario Byte-Level BPE (de 151.643 a 50.176 tokens, -66,91 %) y pooling por último token con normalización L2. Soporta representaciones de dimensión reducible (MRL) en 1024, 512 y 256 dimensiones, con prefijo de instrucción de consulta en inglés y mezcla de entrenamiento con un 73,7 % de consultas en chino.

Su interés radica en que ofrece una alternativa compacta y ejecutable en hardware de consumo Apple para búsqueda técnica especializada en un dominio muy concreto (redes industriales), con evaluación pública en cuatro configuraciones (ZH, EN, ZH→EN y agregado) y trazabilidad completa de las fuentes de datos utilizadas en el entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basado en Qwen/Qwen3-Embedding-0.6B (encoder de embeddings, fine-tuning del modelo base) |
| Parametros totales | No disponible (sin verificar; el modelo base Qwen3-Embedding-0.6B tiene 0,6 B segun su nombre, dato no confirmado en la informacion proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el script de ejemplo usa max_len=320 tokens) |
| Tipos de cuantizacion | MLX 8-bit con q_group_size=64 (modelo base en FP16 disponible tambien segun la evaluacion) |
| Idiomas soportados | Chino (zh) e ingles (en); incluye recuperacion cruzada ZH→EN |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (formato MLX, model.safetensors de 522.727.648 bytes) |
| Dimensionalidad de embedding | 1024, 512 y 256 (MRL) |
| Tamano del repositorio | 0,5 GB |
| Pooling | Last token pooling con left-padding, add_eos_token=True y normalizacion L2 |
| Vocabulario | 50.176 tokens (poda del 66,91 % respecto a 151.643 originales; 45.068 merges conservados) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-Embedding-0.6B y se ha sometido a un ajuste fino supervisado seguido de destilación offline de puntuaciones suaves (soft-score distillation) desde el profesor mlx-community/Qwen3-Embedding-4B-4bit-DWQ sobre 2.400 pares priorizados en chino, cruzados ZH-EN y de competidores. El corpus de entrenamiento está compuesto íntegramente por documentación pública: 3.400 documentos auditados (24,18 millones de caracteres; 2.057 en inglés y 1.343 en chino, 0 en ruso), procedentes de páginas y PDF oficiales de Moxa, Hirschmann, Westermo, Kyland, 3onedata y MRD, combinados con conjuntos públicos de Hugging Face (C-MTEB/DuRetrieval y sentence-transformers/natural-questions).

La mezcla final de entrenamiento contiene 7.200 pares: 5.400 del dominio (incluidos 2.299 pares de competidores y 503 pares paralelos ZH↔EN de Moxa), 1.800 pares generales de Hugging Face (25,0 % de la mezcla) y una proporción de consultas en chino del 73,7 %. Además del ajuste, destaca una poda de vocabulario Byte-Level BPE que reduce el tamaño del vocabulario de 151.643 a 50.176 tokens con un ratio de fertilidad de 1,0792×, verificación de 0 aciertos de token desconocido y 0 fallos de ida y vuelta, y remapeo limpio de 26 tokens especiales o añadidos. La cuantización a 8 bits con grupo de 64 alcanza una similitud coseno media por lote de 0,999734 frente a FP16 (mínimo 0,999651).

## Capacidades

- Generación de embeddings de texto para recuperación semántica (pipeline feature-extraction).
- Recuperación bilingüe chino-inglés y recuperación cruzada de consultas en chino sobre documentos en inglés (ZH→EN).
- Búsqueda sobre documentación técnica de redes industriales: datasheets, especificaciones de producto, normativas como EN 50155.
- Embeddings multiescala mediante MRL (1024, 512 y 256 dimensiones) para ajustar coste de almacenamiento e índice vectorial.
- Aplicación del prefijo de instrucción de consulta recomendado por el autor para mejorar la recuperación.
- Ejecución en Apple Silicon mediante la librería MLX (mlx_lm).
- No se indican capacidades de tool calling, agentes, razonamiento multi-paso, visión ni audio.

## Casos de uso

- Búsqueda técnica en catálogos de fabricantes: indexar fichas de producto de switches industriales, routers y pasarelas (Moxa, Hirschmann, Kyland, etc.) y recuperar los documentos relevantes a partir de consultas en chino o inglés gracias al ajuste con prefijo de instrucción y al soporte bilingüe.
- Asistente técnico de preventa: dada una consulta de un cliente sobre requisitos (por ejemplo, compatibilidad con EN 50155 o conectores M12), recuperar y ordenar los datasheets candidatos del propio catálogo y del de competidores.
- Selección de alternativas de competidor: los 2.299 pares de competidores del entrenamiento permiten construir herramientas que localicen productos equivalentes de Westermo, 3onedata o MRD a partir de las especificaciones de un modelo de Moxa.
- Normalización de especificaciones entre idiomas: convertir consultas en chino contra documentación en inglés (ZH→EN) para equipos comerciales con sedes en ambos mercados.
- Deduplicación y agrupación de documentación técnica: agrupar fichas existentes por similitud semántica para detectar versiones duplicadas o desactualizadas de un mismo producto.
- Recuperación aumentada en aplicaciones locales de Apple Silicon: integrar el modelo en herramientas de escritorio o pipelines de Mac Studio/MacBook para búsqueda interna de documentación sin depender de servicios en la nube, gracias a la cuantización MLX 8-bit.
- Búsqueda interna de soporte postventa: permitir a ingenieros de campo consultar documentación técnica desde dispositivos Apple con memoria limitada, gracias a que el modelo pesa aproximadamente 500 MiB.

## Benchmarks y rendimiento

Evaluación held-out de 4 vías con 364 consultas (zh=113, en=161, zh2en=90) sobre un corpus de 2.412 fragmentos:

| Modelo | ZH R@1 | ZH R@5 | ZH MRR@10 | EN R@1 | EN R@5 | EN MRR@10 | ZH→EN R@1 | ZH→EN R@5 | ZH→EN MRR@10 | ALL R@1 | ALL R@5 | ALL MRR@10 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-Embedding-0.6B (base) | 0,2920 | 0,5575 | 0,4048 | 0,2050 | 0,5093 | 0,3415 | 0,1333 | 0,3444 | 0,2232 | 0,2143 | 0,4835 | 0,3319 |
| Fine-tuned HF FP16 (pruned 50K) | 0,6018 | 0,7965 | 0,6833 | 0,6087 | 0,8944 | 0,7345 | 0,1889 | 0,2667 | 0,2362 | 0,5027 | 0,7088 | 0,5954 |
| MLX FP16 (pruned 50K) | 0,6018 | 0,7965 | 0,6833 | 0,6087 | 0,8944 | 0,7345 | 0,1889 | 0,2667 | 0,2362 | 0,5027 | 0,7088 | 0,5954 |
| MLX 8-bit g=64 (pruned 50K) | 0,5929 | 0,7965 | 0,6745 | 0,6087 | 0,8944 | 0,7340 | 0,1889 | 0,2556 | 0,2351 | 0,5000 | 0,7060 | 0,5922 |

La cuantización a 8 bits pierde aproximadamente 0,0027 puntos de R@1 en el agregado frente a FP16 y 0,0032 en MRR@10, manteniendo el rendimiento en inglés sin variación apreciable.

## Requisitos de hardware

- VRAM: el archivo model.safetensors ocupa 522.727.648 bytes (aproximadamente 499 MiB), por lo que cabe con holgura en cualquier dispositivo Apple con memoria unificada igual o superior a 2 GB.
- Plataforma objetivo: Apple Silicon exclusivamente, ya que el formato es MLX (depende de la librería mlx_lm). No se indica compatibilidad con CUDA ni con llama.cpp.
- GPU recomendadas: no aplica hardware NVIDIA; el modelo está pensado para chips Apple M1, M2, M3 y M4 y sus variantes Pro, Max y Ultra.
- Cabe en GPU de consumo: sí, en cualquier equipo Apple Silicon; no se declara soporte para GPU NVIDIA o AMD.
- Opciones de despliegue: mlx_lm (cargador indicado en el ejemplo del autor) con tokenizador de transformers. No se mencionan vLLM, Ollama, TGI ni llama.cpp.
- Latencia y throughput: no se han publicado mediciones de latencia ni de throughput en la información disponible.
- Nota de memoria: el script de ejemplo procesa lotes con max_len=320 y extrae la representación del último token; la memoria de trabajo depende del tamaño de lote y de la longitud máxima elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Rol |
|---|---|---|---|---|---|---|
| Qwen3-Embedding-0.6B | 0,6 B (segun nombre) | No disponible | Multilingue (no detallado) | Apache-2.0 | Hugging Face | Base generalista; R@1 agregado 0,2143 en el benchmark del autor |
| Industrial-Net-Embed-0.6B MLX 8-bit (este modelo) | No disponible | No disponible | zh, en | Apache-2.0 | Hugging Face, formato MLX | Especializado en redes industriales; R@1 agregado 0,5000 |
| Qwen3-Embedding-4B-4bit-DWQ | No disponible | No disponible | No disponible | No disponible | Hugging Face (mlx-community) | Profesor empleado en la destilación; no se publican sus resultados en esta ficha |
| Fine-tuned HF FP16 (pruned 50K) | No disponible | No disponible | zh, en | Apache-2.0 | No disponible en esta informacion | Variante FP16 del mismo ajuste; R@1 agregado 0,5027 |

Frente a su modelo base Qwen3-Embedding-0.6B, este ajuste mejora R@1 agregado de 0,2143 a 0,5000 (+133 % relativo) y R@1 en inglés de 0,2050 a 0,6087, si bien la ganancia en recuperación cruzada ZH→EN es más moderada (de 0,1333 a 0,1889 en R@1).

## Limitaciones y advertencias

- El modelo está especializado en un dominio muy concreto (documentación de redes industriales de fabricantes chinos y europeos); su rendimiento fuera de ese dominio no se ha evaluado y probablemente sea inferior al de los modelos generalistas.
- La recuperación cruzada ZH→EN es el punto débil del benchmark: R@1 de 0,1889 y R@5 de 0,2556, inferiores a los resultados en inglés monolingüe.
- Solo se han entrenado y evaluado dos idiomas (zh y en); no hay soporte declarado para castellano ni otros idiomas.
- El formato MLX limita el uso a hardware Apple Silicon; no hay pesos en safetensors estándar de PyTorch ni en GGUF publicados en esta ficha.
- Licencia Apache-2.0 heredada del modelo base; se permite uso comercial, pero el usuario debe verificar los términos de las fuentes de datos públicas empleadas (documentación de fabricantes) si redistribuye derivados del corpus.
- La poda de vocabulario a 50.176 tokens implica que el tokenizador debe usarse junto con el modelo publicado; mezclarlo con el tokenizador original de Qwen3-Embedding-0.6B produciría identificadores desalineados.
- La evaluación se realizó sobre un corpus pequeño (2.412 fragmentos) y 364 consultas, lo que limita la fiabilidad estadística de las cifras, especialmente en ZH→EN (90 consultas).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación independiente por parte de la comunidad.
- Se recomienda aplicar el prefijo de instrucción de consulta proporcionado por el autor; omitirlo puede degradar la recuperación, aunque no se han publicado métricas específicas para ese escenario.
- Riesgo de alucinación: no aplica directamente en un modelo de embeddings, pero las similitudes coseno pueden devolver documentos técnicamente parecidos pero no equivalentes; conviene combinar la recuperación con comprobación de metadatos (referencia, fabricante, versión).

## Enlaces

- Hugging Face: https://huggingface.co/njutbao3/industrial-net-embed-06b-mlx-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-0.6B
- Profesor de destilación: https://huggingface.co/mlx-community/Qwen3-Embedding-4B-4bit-DWQ
- Dataset C-MTEB/DuRetrieval: https://huggingface.co/datasets/C-MTEB/DuRetrieval
- Dataset sentence-transformers/natural-questions: https://huggingface.co/datasets/sentence-transformers/natural-questions
- Librería MLX: https://github.com/ml-explore/mlx
- Librería mlx_lm: https://github.com/ml-explore/mlx-lm
