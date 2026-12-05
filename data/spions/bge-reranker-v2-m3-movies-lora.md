# spions/bge-reranker-v2-m3-movies-lora

## Resumen

`spions/bge-reranker-v2-m3-movies-lora` es un cross-encoder de reranking especializado en la desambiguación de fichas de películas en ruso. Se obtiene por fine-tuning con LoRA del modelo `BAAI/bge-reranker-v2-m3` (XLM-RoBERTa-large, 567.755.777 parámetros), seguido de la fusión del adaptador en los pesos base, de modo que el repositorio contiene un checkpoint HF estándar sin dependencia de PEFT. El problema que resuelve es concreto: los rerankers genéricos puntúan alto fichas casi idénticas (remakes, secuelas, series con el mismo reparto, títulos parecidos) y aceptan prácticamente cualquier candidato. Sobre un conjunto de evaluación retenido, el modelo base alcanza precisión 0,6411 con recall 0,9983 a umbral 0,5; este fine-tune sube a precisión 0,9740 manteniendo recall 0,9919.

La arquitectura es `XLMRobertaForSequenceClassification` con `num_labels=1`, idéntica a la del reranker original, por lo que es un reemplazo directo en transformers, vLLM y text-embeddings-inference. El entrenamiento se realizó sobre 264.723 pares binarios (query, document) con etiquetas asignadas por un juez LLM y negativos duros extraídos de una lista corta de BM25. La entrada son fichas estructuradas con plantilla fija: títulos en ruso y alternativos, géneros, director, reparto y descripción.

Es relevante ahora porque demuestra un patrón reproducible y barato (coste de ejecución aproximado de 6 USD en una NVIDIA L4) para adaptar rerankers multilingües a dominios con alta densidad de near-duplicates, un escenario habitual en catálogos de streaming, música o comercio. La contrapartida es que el fine-tune es monolingüe en la práctica: el 98,5 % de las letras del corpus son cirílicas y no se evaluó en otros idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa-large, `XLMRobertaForSequenceClassification` con `num_labels=1` (cross-encoder) |
| Parametros totales | 567.755.777 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens (`max_length` usado en entrenamiento y en el ejemplo de uso) |
| Tipos de cuantizacion | no disponible (el autor no publica variantes cuantizadas; al ser un checkpoint HF estándar admite las habituales de transformers, vLLM y text-embeddings-inference) |
| Idiomas soportados | Ruso (entrenamiento y evaluación); el modelo base es multilingüe pero este fine-tune no se entrenó ni evaluó en otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (checkpoint transformers; adaptador LoRA fusionado con `merge_and_unload()`) |

## Arquitectura y entrenamiento

El modelo es un cross-encoder basado en XLM-RoBERTa-large: recibe el par (query, document) concatenado y devuelve un único logit que, tras aplicar sigmoid, se interpreta como probabilidad de que el candidato describa la misma película. La cabeza de clasificación se entrenó completa (`modules_to_save=["classifier"]`) y el adaptador LoRA se aplicó sobre `query`, `key`, `value`, `attention.output.dense`, `intermediate.dense` y `output.dense` en las 24 capas, con r=16 y alpha=32. Tras dos épocas con `BCEWithLogitsLoss`, learning rate 2e-5, batch efectivo 32 (16 × acumulación 2) y `max_length` 512, el adaptador se fusionó en los pesos base.

Los datos son 264.723 pares con etiqueta binaria puntual, divididos de forma estratificada por etiqueta con semilla 42 en 232.956 pares de entrenamiento (88 %) y 31.767 de evaluación retenida (12 %). Las etiquetas las asignó un juez LLM y los negativos son duros, procedentes de una lista corta de BM25. Solo el 18,6 % de las queries únicas tienen a la vez un documento positivo y uno negativo, lo que descarta reformatear el corpus al esquema listwise `pos/neg` de FlagEmbedding (perdería cerca del 80 % de las filas) y explica la elección de clasificación binaria sobre pares. El entrenamiento se ejecutó en una NVIDIA L4 en Modal con un coste aproximado de 6 USD.

## Capacidades

- Reranking de pares (query, document) con salida de un único logit; sigmoid para obtener probabilidad y umbral de referencia 0,5.
- Desambiguación de fichas casi duplicadas: remakes, secuelas, series con reparto compartido y títulos similares.
- Procesamiento de texto estructurado con plantilla fija (`Название`, `Жанр`, `Режиссер`, `В ролях`, `Описание`), omitiendo campos vacíos.
- Reordenación y filtrado de candidatos procedentes de una primera etapa de recuperación (BM25 o embeddings).
- Compatibilidad directa con text-embeddings-inference y vLLM mediante `vllm serve`, sin configuración adicional.
- Capacidad multilingüe heredada del modelo base, aunque no validada por el autor fuera del ruso.
- No soporta tool calling, function calling, razonamiento multi-paso ni modo thinking: es un clasificador de pares, no un modelo generativo.

## Casos de uso

- Deduplicación de catálogos de streaming: tras una recuperación BM25 sobre el índice de fichas, el modelo reordena los candidatos y filtra los que superan 0,5, separando remakes y secuelas de la película consultada. Es el escenario exacto para el que se entrenó.
- Resolución de entidades en pipelines de agregación de metadatos: al ingerir fichas de distintas fuentes, se compara cada registro nuevo contra los existentes para decidir si es la misma película antes de fusionar campos.
- Enriquecimiento de bases de datos editoriales: dado un título y un año, se recuperan candidatos y se confirma la coincidencia para enlazar sinopsis, reparto y géneros sin intervención manual.
- Segunda etapa de un sistema RAG sobre documentación audiovisual: el cross-encoder reordena los fragmentos recuperados por embeddings cuando el corpus contiene descripciones de obras parecidas.
- Moderación de duplicados en plataformas de reseñas: detectar si dos entradas creadas por usuarios describen la misma película para consolidarlas y evitar fragmentación de comentarios.
- Evaluación de calidad de índices de búsqueda: usar las puntuaciones del modelo como referencia para medir si el recuperador de primera etapa está devolviendo near-duplicates en lugar de coincidencias reales.
- Filtrado previo en sistemas de recomendación: descartar candidatos que no son la misma obra antes de agregar señales de interacción, evitando contaminar el histórico de un ítem con el de su remake.

## Benchmarks y rendimiento

Conjunto retenido de 31.767 pares, umbral 0,5, según la model card:

| Modelo | Accuracy | Precision | Recall | ROC AUC |
|---|---|---|---|---|
| `BAAI/bge-reranker-v2-m3` (zero-shot) | 0,6564 | 0,6411 | 0,9983 | 0,9382 |
| Piloto (40k pares, 2 épocas) | 0,9756 | 0,9713 | 0,9894 | 0,9923 |
| Este modelo (232.956 pares, 2 épocas) | 0,9788 | 0,9740 | 0,9919 | 0,9937 |

No se han publicado resultados en MMLU, HumanEval, GSM8K ni otros benchmarks generales; el modelo es un clasificador de pares y esas evaluaciones no aplican.

## Requisitos de hardware

- VRAM en fp16: aproximadamente 1,2 GB de pesos (568 M de parámetros), más overhead de activaciones y tokenizador; en la práctica cabe holgadamente en 4 GB.
- VRAM en fp32: alrededor de 2,3 GB de pesos, coherente con el tamaño del repositorio (2,3 GB).
- GPU recomendadas: NVIDIA L4 (la usada en el entrenamiento), T4, A10, A100 y H100 para despliegues con concurrencia; cualquier GPU consumer con 8 GB o más es suficiente para inferencia en fp16.
- Cabe en GPU consumer: sí, en RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090 y equivalentes; también en GPUs de 4-6 GB con cuantización.
- Opciones de despliegue: transformers (`AutoModelForSequenceClassification`), vLLM (`vllm serve spions/bge-reranker-v2-m3-movies-lora`) y text-embeddings-inference, ya que la arquitectura y el tokenizador son idénticos al modelo base.
- Latencia y throughput: no disponibles en la información proporcionada; el límite práctico es `max_length=512` por par y el coste de concatenar query y documento en cada candidato.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `spions/bge-reranker-v2-m3-movies-lora` | 567.755.777 | 512 | Fichas de películas en ruso | Apache 2.0 | Hugging Face |
| `BAAI/bge-reranker-v2-m3` | ~568 M | 512 | Propósito general, multilingüe | Apache 2.0 | Hugging Face |
| `BAAI/bge-reranker-v2-m3` zero-shot en este dominio | ~568 M | 512 | Fichas de películas en ruso | Apache 2.0 | Hugging Face |

Frente al modelo base, la diferencia medida es de +0,333 puntos de precisión y +0,0555 de ROC AUC en el conjunto retenido, con una caída de recall de 0,0064. No se dispone de comparación con otros rerankers de la familia BGE ni con alternativas como Cohere Rerank o `jina-reranker`, por lo que no se pueden aportar cifras cruzadas.

## Limitaciones y advertencias

- Las etiquetas provienen de un juez LLM y contienen ruido; el modelo puede haber aprendido parte de sus errores, y no se ha medido el sesgo inducido por ese juez.
- Las métricas se calculan sobre una partición retenida de la misma distribución: fichas rusas con una única plantilla. Otros formatos de query no están cubiertos.
- Solo ruso: el 98,5 % de las letras del corpus son cirílicas y no se evaluó en inglés ni en otros idiomas; la calidad fuera del ruso es desconocida.
- El modelo está pensado exclusivamente como segunda etapa sobre candidatos ya recuperados; usarlo como recuperador de primera etapa no está validado.
- El umbral 0,5 es el de referencia de la evaluación; en producción conviene recalibrarlo sobre datos propios.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso, y no debe emplearse para tareas fuera de la clasificación de pares.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base conserva sus propios términos y conviene verificarlos antes de desplegar.
- El repositorio tiene 127 descargas y 0 likes en el momento de la consulta, sin validación independiente de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spions/bge-reranker-v2-m3-movies-lora
- Modelo base: https://huggingface.co/BAAI/bge-reranker-v2-m3
- Repositorio FlagEmbedding (formato listwise `pos/neg` mencionado en la model card): https://github.com/FlagOpen/FlagEmbedding
- Documentación de PEFT: https://huggingface.co/docs/peft
- Documentación de text-embeddings-inference: https://huggingface.co/docs/text-embeddings-inference
- Documentación de vLLM: https://docs.vllm.ai
