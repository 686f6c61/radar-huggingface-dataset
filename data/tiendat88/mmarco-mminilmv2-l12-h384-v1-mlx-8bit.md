# Tiendat88/mmarco-mMiniLMv2-L12-H384-v1-mlx-8bit

## Resumen

mmarco-mMiniLMv2-L12-H384-v1-mlx-8bit es una cuantización a 8 bits en formato MLX del cross-encoder multilingüe `cross-encoder/mmarco-mMiniLMv2-L12-H384-v1`, orientada a tareas de reordenamiento (reranking) de resultados de búsqueda. El modelo original es un MiniLMv2 de 12 capas con dimensión oculta de 384, destilado desde un modelo mayor y entrenado sobre datos de mMARCO en 14 idiomas. Esta versión ha sido convertida por el usuario comunitario Tiendat88, no por los autores originales, y se distribuye en un repositorio de 0,1 GB (125 MB según la model card).

El modelo resuelve un problema concreto: dado un conjunto de pasajes candidatos recuperados por un motor de búsqueda o un modelo de embeddings bi-encoder, puntúa cada par (consulta, pasaje) para ordenarlos por relevancia respecto a la intención de la consulta. Es un componente típico de las arquitecturas de recuperación en dos fases (retrieval + reranking) en sistemas RAG, motores de búsqueda interna y asistentes documentales.

Su relevancia actual radica en que ejecuta un cross-encoder multilingüe en Apple Silicon mediante MLX (framework de Apple para cómputo en sus chips) con una huella de 125 MB y una correlación de puntuaciones de 0,9999 respecto al modelo original, lo que permite desplegar reordenadores de calidad en portátiles Mac sin depender de GPU dedicadas. La cuantización a 8 bits reduce el tamaño un 73 % en comparación con los 471 MB del original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer cross-encoder basado en XLM-RoBERTa (mMiniLMv2-L12-H384) |
| Parametros totales | No disponible (el recuento del repositorio figura como sin verificar; no se debe inferir el tamaño de los pesos a partir de él) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens (truncado aplicado en el ejemplo de uso) |
| Tipos de cuantizacion | 8 bits en formato MLX; existe también una variante de 6 bits publicada por el mismo autor |
| Idiomas soportados | Multilingüe: en, ar, zh, nl, fr, de, hi, in, it, ja, pt, ru, es, vi |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), con cabecera de clasificación adicional en `classifier.safetensors` |

## Arquitectura y entrenamiento

El modelo es un cross-encoder de la familia MiniLMv2, concretamente mMiniLMv2-L12-H384, con 12 capas transformer y dimensión oculta de 384 tokens, derivado de XLM-RoBERTa mediante destilación de conocimiento. Sobre la representación del token `[CLS]` se aplica una cabeza de puntuación que consiste en una proyección densa (`dense`) con activación tanh seguida de una proyección de salida (`out_proj`), cuya salida escalar es la puntuación de relevancia del par consulta-pasaje.

El modelo base fue entrenado sobre el corpus mMARCO, una colección multilingüe de conjuntos de datos de recuperación derivados de MS MARCO y traducidos a múltiples idiomas. No se dispone de datos proporcionados sobre número de tokens de entrenamiento, composición exacta del dataset, ni sobre el uso de RLHF o DPO en el proceso de entrenamiento; estos detalles se remiten al modelo original. La contribución de esta ficha es la cuantización a 8 bits en MLX, que conserva una correlación de puntuaciones de 0,9999 con el original según la model card, y que requiere aplicar manualmente la cabeza de clasificación usando `classifier.safetensors`, ya que la librería `mlx-embeddings` no dispone de una clase de puntuación nativa para este tipo de arquitectura.

## Capacidades

- Puntuación de relevancia de pares consulta-pasaje para reordenamiento (reranking) de resultados de búsqueda.
- Soporte multilingüe en 14 idiomas, incluyendo español, inglés, vietnamita, chino, árabe, francés, alemán, hindi, indonesio, italiano, japonés, neerlandés, portugués y ruso.
- Ejecución nativa en Apple Silicon mediante la librería MLX y `mlx-embeddings`.
- Compatibilidad con tokenización mediante `AutoTokenizer` de Hugging Face.
- Procesamiento por lotes de pares de textos con truncado a 512 tokens.
- No dispone de generación de texto, tool calling, capacidades de agente, vision ni audio: es un modelo de clasificación de ranking, no de generación.

## Casos de uso

- Reordenamiento en pipelines RAG: tras una fase de recuperación vectorial con un bi-encoder, este cross-encoder puntúa los 20-50 candidatos más relevantes para reordenarlos antes de pasarlos al LLM, mejorando la precisión de la respuesta final gracias a su evaluación conjunta de consulta y pasaje.
- Búsqueda documental multilingüe en entornos corporativos: permite puntuar consultas en español contra documentos en inglés, francés o alemán en la misma aplicación, aprovechando la cobertura de 14 idiomas del modelo base.
- Atención al cliente mediante búsqueda en base de conocimiento: el modelo reordena artículos de ayuda para elegir el más adecuado a la pregunta del cliente, ejecutable en la propia máquina del agente o en un Mac mini de soporte.
- Desarrollo local en Apple Silicon: prototipado de sistemas de búsqueda y evaluación de rankings directamente en portátiles Mac con 125 MB de pesos en memoria, sin necesidad de GPU dedicada.
- Filtrado de candidatos en motores de búsqueda interna: dado un conjunto de resultados recuperados por Elasticsearch u otro motor, el modelo aplica una segunda fase de ordenación que prioriza pasajes que responden realmente a la intención de la consulta.
- Evaluación de la calidad de recuperación: uso del modelo como juez de relevancia para construir conjuntos de validación y comparar estrategias de chunking o embeddings en experimentos de recuperación de información.

## Benchmarks y rendimiento

Se han publicado resultados de benchmarks en la model card, aunque la model card advierte explícitamente que esas puntuaciones no son comparables con los rankings públicos de referencia porque se obtuvieron con 200 consultas por conjunto, reordenando 20 candidatos generados por Vietnamese_Embedding_v2 con el pasaje correcto siempre incluido, y solo en vietnamita.

| Modelo | Tamaño | XQuAD vi nDCG@10 | Zalo Legal nDCG@10 | Correlación con el original |
|---|---|---|---|---|
| Original | 471 MB | 98.1 | 90.6 | — |
| 8-bit MLX (esta versión) | 125 MB | 98.1 | 90.2 | 0.9999 |
| 6-bit MLX | 96 MB | 97.9 | 90.6 | 0.9989 |

No se han publicado en la información disponible resultados de benchmarks estándar como MMLU, HumanEval o GSM8K; este modelo, además, no es un modelo generativo, por lo que esas métricas no aplicarían.

## Requisitos de hardware

- VRAM/ memoria unificada: según la model card, el repositorio ocupa 0,1 GB y los pesos 8-bit pesan 125 MB, más la cabeza de clasificación y las activaciones de inferencia; se estima un consumo inferior a 1 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: el modelo está diseñado para Apple Silicon (chips M1, M2, M3 y superiores de Apple) mediante MLX; no se ha validado en GPU NVIDIA o AMD porque MLX está orientado a Mac.
- Equipo de consumo: cabe holgadamente en cualquier Mac con Apple Silicon, incluidos modelos con 8 GB de memoria unificada.
- Opciones de despliegue: `mlx-embeddings` con `mlx.core`, cargando el modelo mediante `snapshot_download` y aplicando la cabeza de `classifier.safetensors` con el código de la model card; el modelo base original puede desplegarse con `sentence-transformers` o `transformers` (CrossEncoder) en otras plataformas.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Formato / librería | Tamaño | Contexto | Idiomas | Licencia | Rendimiento informado |
|---|---|---|---|---|---|---|
| mmarco-mMiniLMv2-L12-H384-v1 (original) | PyTorch, sentence-transformers/miniLM | 471 MB | 512 tokens | 14 | Apache 2.0 | Referencia en la tabla de la model card (XQuAD vi 98.1; Zalo Legal 90.6) |
| mmarco-mMiniLMv2-L12-H384-v1-mlx-8bit | MLX 8 bits, `mlx-embeddings` | 125 MB | 512 tokens | 14 | Apache 2.0 | XQuAD vi 98.1; Zalo Legal 90.2; correlación 0.9999 |
| mmarco-mMiniLMv2-L12-H384-v1-mlx-6bit | MLX 6 bits, `mlx-embeddings` | 96 MB | 512 tokens | 14 | Apache 2.0 | XQuAD vi 97.9; Zalo Legal 90.6; correlación 0.9989 |

Otros reordenadores multilingües como `BAAI/bge-reranker-base` o `BAAI/bge-reranker-v2-m3` existen en el ecosistema, pero no se dispone de datos comparativos en la información proporcionada.

## Limitaciones y advertencias

- La model card indica que los resultados de benchmark solo se midieron en vietnamita y con un esquema de evaluación no comparable con rankings estándar; el rendimiento en español no está medido de forma directa en la documentación disponible.
- El modelo trunca las entradas a 512 tokens, por lo que pasajes o consultas más largos no se evalúan completos.
- Al ser una cuantización a 8 bits, puede existir una pérdida mínima de precisión frente al original, aunque la model card reporta una correlación de 0,9999; la variante de 6 bits ya muestra una caída mayor (correlación 0,9989).
- Es una conversión comunitaria no afiliada a los autores originales del modelo, por lo que el soporte y la trazabilidad de la conversión dependen del autor de la ficha (Tiendat88).
- La librería `mlx-embeddings` no incluye una clase de puntuación para esta arquitectura, por lo que hay que aplicar la cabeza manualmente; un error en la carga de `classifier.safetensors` o en el orden de las proyecciones produce puntuaciones incorrectas.
- Licencia Apache 2.0: permite uso comercial con atribución y conservación de avisos de licencia.
- Al ser un clasificador de relevancia, presenta el sesgo inherente de los datos de entrenamiento (mMARCO, derivado de MS MARCO); no genera texto y no debe usarse como fuente factual, sino como ordenador de pasajes.
- No dispone de resultados de benchmarks en español ni en los demás idiomas distintos del vietnamita que se hayan documentado en la información aportada.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tiendat88/mmarco-mMiniLMv2-L12-H384-v1-mlx-8bit
- Modelo base original: https://huggingface.co/cross-encoder/mmarco-mMiniLMv2-L12-H384-v1
- Variante 6 bits del mismo autor: https://huggingface.co/Tiendat88/mmarco-mMiniLMv2-L12-H384-v1-mlx-6bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
