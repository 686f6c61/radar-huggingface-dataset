# Tiendat88/Vietnamese_Embedding_v2-mlx-6bit

## Resumen
`Tiendat88/Vietnamese_Embedding_v2-mlx-6bit` es una cuantizacion en 6 bits del modelo de embeddings en vietnamita `AITeamVN/Vietnamese_Embedding_v2`, convertida a MLX para ejecutarse en Apple Silicon. La variante tiene un repo de 0,5 GB (462 MB segun la model card) segun la model card, resultado de comprimir la original de 2,27 GB. El modelo resuelve tareas de similitud semantica por coseno, tarea clave en busqueda de texto, deduplicacion y sistemas de recuperacion aumentada (RAG).

Los tags de Hugging Face identifican la arquitectura base como XLM-RoBERTa y el pipeline como `sentence-similarity`. El idioma declarado es unicamente vietnamita. La cuantizacion es comunidad: `Tiendat88` y no los autores originales de `AITeamVN/Vietnamese_Embedding_v2`. El repo esta bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (segun tags del repo) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (la model card trunca a 512) |
| Tipos de cuantizacion | 6 bits (MLX) |
| Idiomas soportados | vietnamita (`vi`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo MLX; la model card menciona 462 MB) |

Otros datos de empaquetado: tamanio de repo 0,5 GB en Hugging Face, libreria MLX (`mlx-embeddings`), licencia Apache 2.0 heredada del modelo base.

## Arquitectura y entrenamiento
El modelo base es un XLM-RoBERTa orientado a embeddings de oraciones por similitud semantica. La model card de la variante no aporta informacion sobre proceso de entrenamiento, composicion del dataset, numero de tokens, ni uso de tecnicas de alineacion como RLHF o DPO. Para esos datos remite a la model card original de `AITeamVN/Vietnamese_Embedding_v2`.

El cambio tecnico relevante esta en el post-procesado: la API `mlx-embeddings` promedia por defecto los estados ocultos (`text_embeds`), pero esta arquitectura requiere el token inicial (CLS). La model card indica explicitamente usar el vector de la posicion 0 (`h[:, 0]`) tras normalizar la norma L2. La cuantizacion aplicada es lineal por bloques a 6 bits (MLX), sin fine-tuning posterior segun la informacion disponible.

## Capacidades
- Generacion de embeddings de texto en vietnamita para similitud semantica por producto escalar o coseno.
- Recuperacion de documentos por consulta (semantic search).
- Clustering y deduplicacion semantica de textos breves o parrafos truncados a 512 tokens.
- Indexado para RAG: la salida es un vector float32 normalizado listo para motores como FAISS o Annoy.
- Uso en CPU/GPU unificada de Apple Silicon mediante MLX (`mx.array`), con ejecucion en aplicaciones python en Mac.
- No soportado (segun la informacion disponible): tool calling, agentes, razonamiento multi-paso, vision, audio, modo thinking.

## Casos de uso
- Busqueda semantica en corpus vietnamitas: vectorizar cada documento y consulta con el modelo, indexar los embeddings normalizados y recuperar por coseno. La variante reduce huella respecto al original (462 MB frente a 2,27 GB) manteniendo XQuAD vi nDCG@10 de 95,9 frente a 96,1.
- RAG sobre normativa y jurisprudencia: usar la particion de 512 tokens como sugiere la model card y un indice vectorial. La evaluacion en Zalo Legal con 2.000 articulos dio 94,2 de nDCG@10 (coherente, aunque no estrictamente comparable con el corpus completo de 61.425 articulos).
- Clasificacion y agrupacion de tickets de soporte: convertir mensajes a embeddings y aplicar kNN o prototipos por categoria sin entrenar un clasificador nuevo.
- Deduplicacion de contenidos web en vietnamita: los embeddings cercanos (coseno superior a un umbral) identifican articulos casi identicos para pipelines de crawl.
- Recomendacion de noticias o productos: indexado de catalogo y consulta por coseno para "coincidencias" en superficies Laravel/PHP y demos.
- Analisis de similitud entre frases para evaluacion de traduccion o QA: matriz de cosenos entre pares de frase como ejemplo en la model card.
- Aplicaciones offline en Mac: la ejecucion en Apple Silicon permite vectorizar en local sin enviar textos a servicios en la nube.

## Benchmarks y rendimiento
La model card aporta tres metricas, todas en vietnamita y con truncado a 512 tokens:

| Modelo | Tamaño | XQuAD vi nDCG@10 | Zalo Legal nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 2,27 GB | 96,1 | 94,5 | – |
| 8-bit | 604 MB | 96,1 | 94,4 | 0,9997 |
| 6-bit (este) | 462 MB | 95,9 | 94,2 | 0,9948 |

Detalles de evaluacion segun la model card: XQuAD vi con 600 preguntas sobre 240 parrafos; Zalo Legal con 400 preguntas sobre una muestra de 2.000 articulos de un corpus de 61.425. Estos resultados de Zalo Legal no son comparables directamente con rankings publicos. No hay resultados adicionales (MMLU, HumanEval u otras tareas no aplicables a un encoder) en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible en la model card. El tamanio de los pesos indicado es 462 MB; la RAM depende del runtime MLX y del lotes (`batch_size`). Con el modelo en float32 en memoria tras la inferencia se puede procesar en memoria unificada.
- Ejecucion en Apple Silicon: es el objetivo declarado (`mlx-embeddings`, libreria MLX). No es un formato de GGUF para CUDA, por lo que el uso recomendado es con `mlx` en Mac con chip Apple (M1 y posteriores compatibles con MLX).
- CUDA/Nvidia: no hay pesos GGUF ni safetensors estandar anunciados en esta variante; para inferencia en GPU Nvidia seria necesario desconvertir o usar el modelo original `AITeamVN/Vietnamese_Embedding_v2`.
- GPU de servidor (A100, H100, RTX 4090): no aplica a esta variante MLX; no hay datos en la model card.
- Librerias: `mlx-embeddings`, `mlx.core`, `transformers.AutoTokenizer`, `numpy`. No se ofrecen recetas de vLLM, TGI u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tamano | Rendimiento |
|---|---|---|---|---|---|---|
| Vietnamese_Embedding_v2 original | no disponible | 512 tokens (uso en la model card) | vi | Apache 2.0 | 2,27 GB | XQuAD vi 96,1, Zalo 94,5 |
| Vietnamese_Embedding_v2-mlx-8bit | no disponible | 512 tokens | vi | Apache 2.0 | 604 MB | XQuAD vi 96,1, Zalo 94,4 |
| Vietnamese_Embedding_v2-mlx-6bit (este) | no disponible | 512 tokens | vi | Apache 2.0 | 462 MB | XQuAD vi 95,9, Zalo 94,2 |
| Alternativas generales multilingues | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa interesa con otras alternativas mas alla de la familia: no hay datos de otros modelos competidores en la informacion proporcionada.

## Limitaciones y advertencias
- Solo vietnamita: la model card no garantiza uso en otros idiomas y no se han medido resultados fuera del vietnamita.
- Truncado a 512 tokens: textos mas largos se cortan (la model card usa `truncation=True, max_length=512`), lo que puede perder informacion en documentos extensos.
- Esta cuantizado: el coseno medio con el original es 0,9948, y las metricas caen ligeramente frente al original (XQuAD 95,9 frente a 96,1). En tareas sensibles a variaciones pequenas de similitud conviene evaluar el original.
- Es un modelo de embeddings, no un generador: no genera texto ni responde preguntas; solo produce vectores.
- API MLX especial: usar `h[:, 0]` (primer token) y no `text_embeds` de la libreria, que en esta arquitectura promedia los estados ocultos y degrada la similitud.
- Conversion comunitaria: `Tiendat88`, no los autores originales; su calidad depende de la cuantizacion realizada.
- Riesgo de alucinacion: no aplica como generador, aunque los resultados de recuperacion dependen de la calidad del indice y de los umbrales de coseno.
- Restricciones de licencia: Apache 2.0, uso comercial permitido con atribucion y conservacion de notices; obligaciones del modelo base segun su model card.
- En descargas y likes, 0 en el momento de la informacion; sin garantia de mantenimiento por parte del autor de la cuantizacion.
- Zalo Legal con muestra de 2.000 articulos (no de los 61.425 completos), por lo que las cifras no son directamente comparables con rankings externos.

## Enlaces
- Repo Hugging Face: https://huggingface.co/Tiendat88/Vietnamese_Embedding_v2-mlx-6bit
- Modelo base: https://huggingface.co/AITeamVN/Vietnamese_Embedding_v2
- Variante 8-bit: https://huggingface.co/Tiendat88/Vietnamese_Embedding_v2-mlx-8bit
- Libreria `mlx-embeddings`: https://github.com/Blaizzy/mlx-embeddings
