# Tiendat88/bge-reranker-v2-m3-ko-mlx-6bit

## Resumen

`bge-reranker-v2-m3-ko-mlx-6bit` es una cuantización de 6 bits en formato MLX del modelo de reranking `dragonkue/bge-reranker-v2-m3-ko`, un cross-encoder basado en XLM-RoBERTa para reordenar resultados de búsqueda según su relevancia respecto a una consulta. Lo publica el usuario Tiendat88 como conversión comunitaria (no afiliada a los autores originales) y está pensado para ejecutarse en Mac con chip Apple silicon mediante la librería `mlx-embeddings`.

El modelo está especializado en coreano (idiomas `ko` y `en` en sus metadatos) y resuelve la segunda fase de un pipeline RAG o de búsqueda: dado un conjunto de candidatos recuperados por un modelo de embeddings, puntúa cada par consulta-documento con una cabeza de clasificación. Su relevancia práctica es el tamaño reducido (463 MB en disco, 0.5 GB de repositorio) frente a los 2.27 GB del original, lo que permite ejecutar el reranking en local en portátiles Apple sin GPU dedicada.

La conversión es de un modelo derivado cuyo preentrenamiento y ajuste provienen del backbone BGE reranker v2-m3 (XLM-RoBERTa). No se dispone de información sobre el número de parámetros ni sobre la composición del dataset de entrenamiento en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (cross-encoder de reranking con cabeza de clasificación) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens en la evaluación; contexto máximo del backbone no disponible |
| Tipos de cuantizacion | 6 bits en formato MLX (existe también una variante 8 bits del mismo autor) |
| Idiomas soportados | coreano (`ko`) e inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX; incluye `classifier.safetensors` para la cabeza de puntuación) |

## Arquitectura y entrenamiento

El modelo emplea un backbone transformer XLM-RoBERTa configurado como cross-encoder: procesa conjuntamente el par consulta-documento y produce una puntuación de relevancia escalar. La cabeza de clasificación aplica una proyección densa con activación `tanh` seguida de una proyección de salida, y en esta conversión se almacena de forma separada en `classifier.safetensors` porque `mlx-embeddings` no incluye una clase de scoring para esta arquitectura, según indica el autor.

Sobre el entrenamiento no se proporcionan datos en la información disponible (número de tokens, composición del dataset, uso de RLHF o DPO, proceso de ajuste del modelo base `dragonkue/bge-reranker-v2-m3-ko`, ni detalles del procedimiento de cuantización). Se conoce únicamente que la cuantización se realizó sobre el modelo base y que se midió su correlación de puntuaciones con respecto al original.

## Capacidades

- Reranking de pares consulta-documento: puntúa candidatos recuperados previamente por un modelo de embeddings y los ordena por relevancia.
- Integración con recuperación densa: pensado para operar sobre el output de un retriever (en la evaluación del autor se usa `Vietnamese_Embedding_v2` como recuperador).
- Soporte multilingüe limitado al coreano y al inglés según los metadatos del modelo; las mediciones del autor se realizan únicamente en coreano.
- Ejecución en Apple silicon mediante MLX (`mlx-embeddings`), sin dependencia de CUDA.
- No soporta tool calling, function calling, agentes ni modos de razonamiento; es un modelo de scoring, no un generador de texto.

## Casos de uso

- RAG en aplicaciones coreanas: reordenar los k documentos recuperados por un índice vectorial antes de pasarlos al generador, de forma que el contexto de la respuesta contenga los pasajes más relevantes según la consulta.
- Búsqueda interna en empresas con documentación en coreano: aplicar el reranker como fase de refinamiento sobre los resultados de un buscador BM25 o denso híbrido para mejorar la precisión en la primera página.
- Asistentes de preguntas y respuestas sobre bases documentales (KBQA): seleccionar los pasajes que se enviarán al LLM cuando el recuperador devuelve resultados con ruido o ambigüedad.
- Prototipado local en macOS: desarrolladores que quieran probar un pipeline de reranking sin acceso a GPU CUDA, aprovechando el tamaño de 463 MB y la compatibilidad con MLX.
- Evaluación offline de sistemas de recuperación: usar las puntuaciones del reranker para calcular métricas como nDCG@10 sobre conjuntos de validación coreanos.
- Filtrado de candidatos en recomendación de contenido textual: puntuar y descartar resultados con baja relevancia antes de presentar una lista final al usuario.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (cada conjunto con 200 consultas, 20 candidatos por consulta, siempre incluyendo el pasaje correcto; textos truncados a 512 tokens; medido solo en coreano; no comparable con leaderboards):

| Modelo | Tamano | Ko-StrategyQA nDCG@10 | XPQA ko nDCG@10 | Correlacion con el original |
|---|---|---|---|---|
| Original (`dragonkue/bge-reranker-v2-m3-ko`) | 2.27 GB | 89.5 | 44.0 | – |
| 8 bits (`Tiendat88/bge-reranker-v2-m3-ko-mlx-8bit`) | 605 MB | 89.5 | 44.3 | 0.9999 |
| 6 bits (este modelo) | 463 MB | 89.4 | 44.4 | 0.9990 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM: no disponible (no se especifica; el repositorio ocupa 0.5 GB y la cuantización en disco es de 463 MB).
- Tipo de aceleración: orientado a Apple silicon con MLX; no se documenta soporte para GPU NVIDIA ni AMD.
- Cabe en equipos de consumo: sí, al menos en Macs con chip Apple silicon (tamaño de pesos inferior a 0.5 GB).
- Opciones de despliegue: `mlx-embeddings` (librería declarada); no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible. El pipeline de ejemplo procesa lotes con `padding=True` y truncado a 512 tokens.

## Comparativa con modelos similares

| Modelo | Tamano | Idiomas | Licencia | Formato | Rendimiento documentado |
|---|---|---|---|---|---|
| `Tiendat88/bge-reranker-v2-m3-ko-mlx-6bit` | 463 MB | ko, en | Apache 2.0 | MLX safetensors | Ko-StrategyQA 89.4 nDCG@10 |
| `Tiendat88/bge-reranker-v2-m3-ko-mlx-8bit` | 605 MB | ko, en | Apache 2.0 | MLX safetensors | Ko-StrategyQA 89.5 nDCG@10 |
| `dragonkue/bge-reranker-v2-m3-ko` | 2.27 GB | ko, en | Apache 2.0 | safetensors (no MLX) | Ko-StrategyQA 89.5 nDCG@10 |

La diferencia principal frente a las otras dos variantes es el tamaño (463 MB frente a 605 MB y 2.27 GB) y la necesidad de aplicar la cabeza de clasificación manualmente, ya que `mlx-embeddings` no la carga de forma nativa. La pérdida de calidad respecto a la versión de 8 bits y al original es de 0.1 puntos en nDCG@10 en el conjunto medido.

## Limitaciones y advertencias

- Es una conversión comunitaria no oficial; los autores originales no la mantienen ni la respaldan.
- La cabeza de scoring no está integrada en `mlx-embeddings`: hay que cargar `classifier.safetensors` y aplicar el cálculo manualmente, lo que hace el código de integración más frágil ante cambios de API.
- Evaluación limitada: las métricas publicadas proceden de 200 consultas por conjunto y de un escenario controlado (el pasaje correcto siempre está entre los candidatos), por lo que no son comparables con benchmarks públicos.
- Solo se ha medido rendimiento en coreano; el comportamiento en inglés no está documentado en la información disponible.
- Los textos se truncan a 512 tokens, lo que puede degradar la puntuación en documentos largos.
- Como todo cross-encoder, puede verse afectado por sesgos del dataset de entrenamiento del modelo base; no se proporciona información sobre sesgos conocidos.
- Riesgo de alucinación no aplicable en su función de scoring, pero sus puntuaciones pueden ser engañosas si la distribución de la consulta difiere del dominio de entrenamiento.
- Restricción de uso: licencia Apache 2.0, sin restricciones conocidas para uso comercial.
- No es un modelo generativo: no debe utilizarse para redactar respuestas ni para tareas de generación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tiendat88/bge-reranker-v2-m3-ko-mlx-6bit
- Modelo base: https://huggingface.co/dragonkue/bge-reranker-v2-m3-ko
- Variante 8 bits: https://huggingface.co/Tiendat88/bge-reranker-v2-m3-ko-mlx-8bit
- Librería mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
