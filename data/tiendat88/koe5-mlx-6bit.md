# Tiendat88/KoE5-mlx-6bit

## Resumen

KoE5-mlx-6bit es una cuantización de 6 bits del modelo de embeddings nlpai-lab/KoE5, publicada por el usuario Tiendat88. Se trata de una conversión comunitaria, no afiliada a los autores originales, orientada a la búsqueda semántica en equipos con chips Apple mediante la librería MLX y el paquete mlx-embeddings. El repositorio ocupa 0,5 GB y el autor indica un tamaño de pesos de 455 MB.

El modelo base es un XLM-RoBERTa ajustado para generar embeddings de frases con tarea sentence-similarity, y está optimizado para coreano e inglés. Esta variante mantiene la licencia MIT del original y reduce el espacio en disco de 2,24 GB (modelo original) a 455 MB, lo que facilita ejecutar recuperación semántica en portátiles y equipos de sobremesa con Apple Silicon.

Es relevante ahora porque permite desplegar un modelo de recuperación semántica de calidad cercana al original en hardware de consumo de Apple, sin depender de GPUs dedicadas ni de servicios en la nube, y con una pérdida de rendimiento muy pequeña según las métricas publicadas por el autor de la conversión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (transformer encoder, base) |
| Parámetros totales | no disponible (el recuento del repositorio no está verificado) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado en los ejemplos y benchmarks del autor) |
| Tipos de cuantización | 6 bits (formato MLX); existe también una variante comunitaria de 8 bits |
| Idiomas soportados | coreano (ko), inglés (en) |
| Licencia | MIT |
| Formato de pesos | MLX (safetensors, librería mlx) |

## Arquitectura y entrenamiento

La variante utiliza la arquitectura del modelo base nlpai-lab/KoE5, un XLM-RoBERTa ajustado para similitud entre frases. La conversión aplica una cuantización de 6 bits en el formato nativo de MLX, pensada para ejecutarse en Apple Silicon a través de mlx-embeddings. El pooling empleado es la media de los tokens (mean pooling), tal como indica la model card.

Los detalles de entrenamiento del modelo original (tokens, composición del dataset, uso de RLHF o DPO) no se incluyen en la información disponible; la model card remite a nlpai-lab/KoE5 para esa documentación. La conversión comunitaria mide el efecto de la cuantización comparando el modelo original, su versión de 8 bits y esta de 6 bits sobre Ko-StrategyQA y XPQA en coreano, con similitud coseno frente al original.

## Capacidades

- Generación de embeddings de frases y párrafos para similitud semántica y búsqueda.
- Recuperación semántica en coreano e inglés (el autor solo midió calidad en coreano).
- Codificación robusta con textos truncados a 512 tokens.
- Compatible con el flujo de trabajo de mlx-embeddings en Apple Silicon.
- Permitida la integración en pipelines de búsqueda y recuperación (RAG).
- No dispone de tool calling, agentes, visión ni modo de razonamiento, al ser un modelo de embeddings.

## Casos de uso

- Búsqueda semántica en coreano sobre corpus documentales: se indexan pasajes (por ejemplo, con el prefijo "passage:") y se consultan con prefijos "query:", como muestra el ejemplo de la model card; encaja en equipos Mac sin GPU dedicada.
- Recuperación para RAG: genera embeddings para fragmentos de una base de conocimiento y consultas, permitiendo alimentar un LLM generador con contexto relevante; su contexto de 512 tokens aconseja trocear los documentos.
- Clasificación por similitud: agrupar o etiquetar tickets, reviews o artículos comparando embeddings cosenos.
- Duplicados y deduplicación: detectar documentos o entradas redundantes en una base de datos interna de forma local.
- Recomendación basada en contenido: recomendar artículos o productos comparando el embedding de la consulta con el del catálogo.
- Atención al cliente bilingüe (coreano/inglés): emparejar preguntas de usuarios con respuestas predefinidas o FAQs almacenadas.

## Benchmarks y rendimiento

La model card proporciona resultados propios de la conversión comunitaria, no de leaderboards. Textos truncados a 512 tokens y medición solo en coreano.

| Modelo | Tamaño | Ko-StrategyQA nDCG@10 | XPQA ko nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 2,24 GB | 86,5 | 35,0 | – |
| MLX 8-bit | 595 MB | 86,5 | 35,4 | 0,9995 |
| MLX 6-bit (este) | 455 MB | 86,2 | 34,4 | 0,9930 |

El autor advierte que los corpus utilizados están submuestreados (Ko-StrategyQA: 400 consultas sobre 2.000 documentos de 9.251; XPQA ko: 400 consultas sobre 889 documentos), por lo que los resultados no son comparables con rankings públicos.

## Requisitos de hardware

- VRAM estimada: no disponible para GPU; el peso del fichero es de unos 455 MB según el autor.
- Hardware objetivo: chips Apple (Apple Silicon) mediante MLX; no está pensado para CUDA.
- GPU recomendadas: no aplica; se ejecuta en CPU/GPU integrada de Apple.
- Cabe en equipos Mac de consumo con suficiente memoria unificada (por el tamaño de 455 MB, holgadamente).
- Opciones de despliegue: mlx-embeddings sobre MLX. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tamaño | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| KoE5-mlx-6bit (este) | 455 MB (6 bits) | 512 tokens | ko, en | MIT | Hugging Face, MLX |
| nlpai-lab/KoE5 (original) | 2,24 GB | 512 tokens | ko, en | MIT | Hugging Face |
| KoE5-mlx-8bit | 595 MB | 512 tokens | ko, en | MIT | Hugging Face, MLX |

La comparativa relevante se limita al modelo base y a la variante de 8 bits; no se dispone de datos de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Es una conversión comunitaria, no oficial; el autor declara no estar afiliado a los autores originales.
- Solo se midió el rendimiento en coreano; el comportamiento en inglés o en otros idiomas no está evaluado.
- Contexto limitado a 512 tokens; documentos más largos deben trocearse.
- La cuantización de 6 bits introduce una pérdida pequeña pero no nula (coseno 0,9930 frente al original; XPQA ko baja de 35,0 a 34,4).
- Riesgo de degradación en tareas fuera del dominio de búsqueda semántica; no es un modelo generativo.
- Los benchmarks publicados usan corpus submuestreados y no son comparables con rankings públicos.
- La licencia MIT del original se mantiene, pero conviene revisar los términos y citaciones del modelo base antes de su uso en producción.
- Dependencia del ecosistema MLX: no hay formatos alternativos documentados.

## Enlaces

- Hugging Face: https://huggingface.co/Tiendat88/KoE5-mlx-6bit
- Modelo base: https://huggingface.co/nlpai-lab/KoE5
- Variante 8 bits: https://huggingface.co/Tiendat88/KoE5-mlx-8bit
- mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
