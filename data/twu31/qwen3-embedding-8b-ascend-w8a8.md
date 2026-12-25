# Twu31/Qwen3-Embedding-8B-Ascend-W8A8

## Resumen

Qwen3-Embedding-8B-Ascend-W8A8 es una cuantizacion INT8 (W8A8) del modelo de embeddings Qwen/Qwen3-Embedding-8B, publicada por el usuario Twu31. El checkpoint genera embeddings de texto de 4.096 dimensiones usando cuantizacion dinamica INT8 en las 252 proyecciones de atencion y feed-forward, manteniendo en BF16 los embeddings de tokens y las capas de normalizacion. Esta pensado para cargarse en vLLM-Ascend sobre hardware Huawei Ascend 910B2.

El modelo resuelve el problema de servir un encoder de 8B en produccion con menor coste de memoria y latencia que la version BF16 original. Segun las mediciones del autor sobre un solo Ascend 910B2, reduce el tiempo por grupo de candidatos un 23,8% (de 191,70 a 146,07 ms) y el pico de memoria HBM un 31,7% (de 20,32 a 13,88 GiB), con una perdida minima de calidad de recuperacion (NDCG@10 de 0,75767 frente a 0,75873 en BF16).

Es relevante ahora porque la cuantizacion W8A8 sin calibracion permite desplegar embeddings de alta dimension en aceleradores Ascend con vLLM-Ascend, un nicho donde las alternativas cuantizadas escasean. El repositorio ocupa 8,2 GB y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (derivado de Qwen3), cuantizacion W8A8 en 252 proyecciones de atencion y feed-forward |
| Parametros totales | No disponible (nombre comercial de 8B; recuento no verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 dinamico W8A8 (pesos INT8 simetricos, activaciones cuantizadas dinamicamente por token), capas de embedding y normalizacion en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (17 shards, formato compatible con Ascend ModelSlim, con quant_model_description.json) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3-Embedding-8B y aplica una cuantizacion post-entrenamiento de solo pesos y activaciones (W8A8) en las 252 proyecciones de atencion y feed-forward. Los embeddings de tokens y las capas de normalizacion permanecen en BF16. La conversion se realiza con un script sobre CPU: por cada fila de pesos se divide el maximo valor absoluto entre 127 (con un suelo minimo para filas nulas), se redondea a INT8 con signo en el rango [-127, 127] y se almacena la escala en FP32 con offset cero. Las activaciones se cuantizan dinamicamente por token, por lo que no requiere corpus de calibracion.

El autor probo tambien una variante mixta W4A8 (proyecciones feed-forward en W4A8 en capas 4 a 31), pero no la distribuye: W8A8 resulto mas rapida y retuvo mas calidad de recuperacion. El repositorio incluye el script de conversion (recipe/convert.py), un fetcher con ficheros fuente fijados y verificados por SHA-256, un manifiesto de pesos y una plantilla de runtime probada.

## Capacidades

- Generacion de embeddings de texto de 4.096 dimensiones (pipeline feature-extraction).
- Similitud semantica de frases (sentence-similarity).
- Recuperacion de informacion y busqueda semantica sobre corpus (retrieval).
- Soporte de instrucciones de tarea: las consultas admiten un prefijo de instruccion (por ejemplo, "Given a web search query, retrieve relevant passages that answer the query"), mientras que los documentos se codifican como texto plano.
- Pooling de ultimo token (LAST pooling) con normalizacion L2 en FP32, con preservacion del token terminal (ID 151643) con add_special_tokens=True.
- Compatibilidad con vLLM-Ascend mediante backend de cuantizacion Ascend (runner="pooling").
- Capacidades multilingues: no disponibles (no se documentan en la informacion proporcionada).

## Casos de uso

- Busqueda semantica sobre catalogos de productos: el autor valido el checkpoint sobre 100.902 productos y 1.000 consultas del dataset C-MTEB EcomRetrieval con busqueda coseno exacta en 4.096 dimensiones, obteniendo Recall@10 del 87,2% y NDCG@10 de 0,7159, muy cerca del BF16 original.
- Recuperacion aumentada por generacion (RAG): codificar documentos como texto plano y consultas con prefijo de instruccion para alimentar pipelines de QA sobre corpus propios, gracias a los 4.096 dimensiones de representacion.
- Clasificacion y agrupacion semantica: usar la similitud coseno entre embeddings para agrupar tickets, reseñas o documentos por tematica sin entrenamiento adicional.
- Re-ranking de candidatos en motores de busqueda: el modelo embebe consulta y pasajes en un lote y ordena por similitud coseno; con 146 ms por grupo en Ascend 910B2 es adecuado para produccion con baja latencia.
- Deduplicacion de documentos: detectar duplicados o casi-duplicados en corpus grandes comparando similitud coseno entre embeddings normalizados.
- Servicio de embeddings en infraestructura Huawei Ascend: despliegue en vLLM-Ascend con tensor parallelism 1 en una sola tarjeta 910B2 de 64 GB, reduciendo el pico de HBM de 20,32 a 13,88 GiB frente a BF16.
- Filtrado semantico previo a busqueda exacta: usar embeddings INT8 para cribar candidatos y re-ordenar con el modelo BF16 si la calidad de top-1 es critica (el autor reporta 874 de 1.000 consultas con el mismo producto top-1).

## Benchmarks y rendimiento

Mediciones del autor en un Ascend 910B2 de 64 GB, tensor parallelism 1, ejecucion eager de vLLM-Ascend. Menor latencia y memoria es mejor; mayor NDCG@10 es mejor.

| Pesos | Media por grupo | P95 por grupo | Pico HBM muestreado | NDCG@10 |
|---|---:|---:|---:|---:|
| BF16 original | 191,70 ms | 271,25 ms | 20,32 GiB | 0,75873 |
| W8A8 (este checkpoint) | 146,07 ms | 214,56 ms | 13,88 GiB | 0,75767 |
| W4A8 mixto (no distribuido) | 164,22 ms | 220,32 ms | 12,10 GiB | 0,75444 |

Recuperacion sobre corpus completo (100.902 productos y 1.000 consultas de C-MTEB EcomRetrieval, busqueda coseno exacta en 4.096 dimensiones):

| Pesos | Recall@1 | Recall@5 | Recall@10 | NDCG@10 |
|---|---:|---:|---:|---:|
| BF16 original | 56,5% | 81,3% | 87,5% | 0,7204 |
| W8A8 (este checkpoint) | 56,2% | 80,4% | 87,2% | 0,7159 |
| W4A8 mixto (no distribuido) | 53,9% | 78,7% | 85,8% | 0,6958 |

En el conjunto de 1.000 consultas para recuperacion top-10, el checkpoint W8A8 encontro el producto etiquetado en 872 casos frente a 875 en BF16 (858 con W4A8). Ganancia de 12 aciertos top-10 y perdida de 15 respecto a BF16. En 874 consultas el producto top-1 fue identico.

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otros benchmarks de generacion, ya que el modelo es un encoder de embeddings.

## Requisitos de hardware

- VRAM/HBM estimada: pico muestreado de 13,88 GiB en HBM para el checkpoint W8A8 en Ascend 910B2 con lotes de grupos candidatos; el BF16 original requiere 20,32 GiB. El repositorio ocupa 8,2 GB en disco.
- GPU/NPU recomendadas: Ascend 910B2 de 64 GB, una sola tarjeta con tensor parallelism 1; no se documenta soporte para GPUs NVIDIA en la informacion disponible.
- Cabe en GPU consumer: no disponible (el checkpoint esta orientado a Ascend y no se documenta soporte para GPUs consumer).
- Opciones de despliegue: vLLM-Ascend 0.32.0rc1 con vLLM 0.32.0, PyTorch 2.10.0, torch-npu 2.10.0.post7 y Transformers 5.19.0 (version preset en examples/runtime.json); backend de cuantizacion Ascend; no se documenta soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: 146,07 ms de media por grupo (P95 214,56 ms) y NDCG@10 de 0,75767 en el protocolo de prueba del autor; throughput no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Rendimiento de recuperacion | Licencia | Hardware de destino |
|---|---|---|---|---|---|---|
| Qwen3-Embedding-8B-Ascend-W8A8 (este) | No disponible (nombre 8B) | No disponible | W8A8 INT8 dinamico | NDCG@10 0,7159; Recall@10 87,2% (EcomRetrieval) | Apache 2.0 | Ascend 910B2 |
| Qwen/Qwen3-Embedding-8B (BF16) | No disponible | No disponible | BF16 | NDCG@10 0,7204; Recall@10 87,5% (EcomRetrieval) | Apache 2.0 (segun base model) | General / Ascend 910B2 |
| Variante W4A8 mixta del autor | No disponible | No disponible | W4A8 mixto | NDCG@10 0,6958; Recall@10 85,8% | No disponible | Ascend 910B2 |

Las diferencias clave frente al BF16 son un 23,8% menos de tiempo por grupo, un 31,7% menos de pico HBM y una perdida de NDCG@10 de 0,00106 en el test de recuperacion de productos.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no se documentan analisis de sesgo.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings, pero la cuantizacion INT8 introduce desviaciones numericas: 15 consultas perdidas top-10 respecto a BF16 en el test del autor.
- Recomendacion explicita del autor: re-embeder el corpus y verificar los umbrales de ranking antes de sustituir un indice existente.
- Limitaciones de contexto e idioma: no disponibles; el checkpoint solo documenta evaluacion en chino (C-MTEB EcomRetrieval) y el modelo base no declara idiomas soportados.
- Restricciones de licencia: Apache 2.0 permitiria uso comercial, pero el checkpoint es una derivacion de Qwen3-Embedding-8B y conviene verificar la licencia del modelo base antes de uso en produccion.
- Compatibilidad: requiere backend de cuantizacion Ascend en vLLM-Ascend; no se documenta soporte en GPUs NVIDIA, llama.cpp, Ollama ni TGI.
- El formato de pesos es compatible con Ascend ModelSlim y depende de la version de serializacion de safetensors; diferencias en hashes deben inspeccionarse antes de usar el checkpoint.
- El repositorio tiene 0 descargas y 0 likes, y fue creado el 2026-12-25: es un checkpoint recien publicado y sin validacion externa.
- La recomendacion de pooling (ultimo token con token ID 151643, una sola vez con add_special_tokens=True) y la normalizacion L2 en FP32 son parte del protocolo probado; desviarse de ellas cambia los resultados.

## Enlaces

- Hugging Face: https://huggingface.co/Twu31/Qwen3-Embedding-8B-Ascend-W8A8
- Modelo base: https://huggingface.co/Qwen/Qwen3-Embedding-8B
- Dataset de evaluacion: https://huggingface.co/datasets/C-MTEB/EcomRetrieval
- Clon en ModelScope: royray31/Qwen3-Embedding-8B-Ascend-W8A8 (comando modelscope download documentado en la model card)
- Script de conversion y receta: recipe/convert.py, recipe/fetch.py, recipe/sources.json, recipe/layout.json y recipe/weights.sha256 dentro del repositorio
- Ejemplo y preset de runtime: examples/embed.py y examples/runtime.json dentro del repositorio
- Paper, blog, repositorio de codigo independiente y demo: no disponibles en la informacion proporcionada.
