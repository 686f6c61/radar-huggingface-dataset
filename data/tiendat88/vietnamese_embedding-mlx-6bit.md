# Tiendat88/Vietnamese_Embedding-mlx-6bit

## Resumen

Vietnamese_Embedding-mlx-6bit es una cuantizacion de 6 bits en formato MLX del modelo de embeddings AITeamVN/Vietnamese_Embedding, pensada para ejecutar busqueda semantica en espanol de Vietnam sobre chips de Apple (Apple silicon). La conversion la ha realizado el usuario Tiendat88 de forma comunitaria, sin afiliacion con los autores originales del modelo base.

El modelo resuelve el problema de calcular representaciones vectoriales de textos en vietnamita para tareas de similitud semantica y recuperacion de informacion (retrieval), reduciendo el peso de 2,27 GB del original a 462 MB (un 80 % menos). Esta orientado a despliegues locales en Mac con la libreria mlx-embeddings, y su relevancia actual radica en que permite ejecutar un modelo de embeddings vietnamita de calidad cercana al original en hardware de consumo sin GPU dedicada.

La arquitectura subyacente es xlm-roberta, con contexto de trabajo de 512 tokens en los ejemplos de la model card, licencia Apache 2.0 y pesos en safetensors en formato MLX. Solo se ha evaluado en vietnamita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | xlm-roberta (encoder transformer) |
| Parametros totales | no disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens (valor usado en los ejemplos de la model card; no se declara maximo oficial) |
| Tipos de cuantizacion | 6 bits (MLX); existe tambien una variante de 8 bits del mismo autor |
| Idiomas soportados | vietnamita (vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX), tamano de repo 0,5 GB (462 MB) |

## Arquitectura y entrenamiento

El modelo base AITeamVN/Vietnamese_Embedding emplea una arquitectura xlm-roberta orientada a generacion de embeddings de frases para vietnamita. Esta version es una cuantizacion de 6 bits realizada con MLX, la libreria de Apple para inferencia en Apple silicon, que reduce el peso de 2,27 GB a 462 MB.

Un detalle tecnico importante es el pooling: el modelo utiliza el vector del token inicial (CLS), no el pooling por media que ofrece por defecto la libreria mlx-embeddings a traves de `text_embeds`. La model card advierte explicitamente de que no debe usarse `text_embeds` con esta arquitectura. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo tecnicas de ajuste como RLHF o DPO; la model card remite a la ficha del modelo original para esos detalles.

## Capacidades

- Generacion de embeddings de texto en vietnamita para similitud semantica (pipeline sentence-similarity).
- Recuperacion de informacion y busqueda semantica por similitud coseno entre consultas y documentos.
- Normalizacion de vectores incluida en el ejemplo de uso (division por norma L2).
- Procesamiento por lotes con padding y truncado a 512 tokens.
- Ejecucion en Apple silicon mediante MLX y mlx-embeddings.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un modelo exclusivamente de embeddings.

## Casos de uso

- Busqueda semantica local en Mac: indexar documentos en vietnamita y recuperar los mas relevantes para una consulta mediante similitud coseno, aprovechando el peso reducido (462 MB) para ejecutarlo en un portatil Apple sin GPU dedicada.
- Recuperacion aumentada por generacion (RAG) en vietnamita: usar el modelo como recuperador de fragmentos de documentos legales, tecnicos o de soporte antes de pasarlos a un LLM generador; el modelo base obtuvo 94,4 de nDCG@10 en el conjunto Zalo Legal segun la model card.
- Duplicados y clustering de documentos: calcular embeddings de articulos o registros y agrupar por similitud para detectar contenido repetido o casi identico.
- Busqueda en bases de conocimiento legales: la evaluacion sobre 2.000 articulos legales de Zalo (nDCG@10 de 94,4) sugiere un uso adecuado para consulta de normativa vietnamita en local.
- Sistemas de preguntas frecuentes: emparejar preguntas de usuarios con respuestas existentes midiendo la similitud entre embeddings, con XQuAD vi nDCG@10 de 96,6 en el benchmark de la model card.
- Motores de recomendacion basados en contenido: representar textos de catalogo y perfiles de usuario para calcular afinidad semantica en vietnamita.
- Filtrado y moderacion de contenido: comparar mensajes contra una lista de referencias para detectar temas sensibles por similitud textual.

## Benchmarks y rendimiento

La model card publica resultados de recuperacion en vietnamita (nDCG@10) comparando con el modelo original y la variante de 8 bits del mismo autor. Textos truncados a 512 tokens; solo se midio vietnamita.

| Modelo | Tamano | XQuAD vi nDCG@10 | Zalo Legal nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original (AITeamVN/Vietnamese_Embedding) | 2,27 GB | 96,4 | 94,5 | - |
| MLX 8-bit | 604 MB | 96,5 | 94,4 | 0,9997 |
| MLX 6-bit (este modelo) | 462 MB | 96,6 | 94,4 | 0,9950 |

Notas de la model card: XQuAD vi usa 600 preguntas sobre 240 parrafos; Zalo Legal usa 400 preguntas sobre una muestra de 2.000 articulos de un corpus de 61.425, por lo que las puntuaciones son mas altas que sobre el corpus completo y no son comparables con rankings publicos.

## Requisitos de hardware

- VRAM/unified memory estimada: el repo ocupa 462 MB en disco, por lo que la huella de inferencia en memoria es del orden de medio gigabyte mas los overhead de runtime de MLX (no se publica cifra exacta de VRAM).
- GPU recomendadas: chips de Apple silicon (M-series), que es el unico backend soportado por MLX; no esta pensado para GPU NVIDIA.
- Cabe en hardware de consumo: si, en cualquier Mac con Apple silicon, incluidos equipos con 8 GB de memoria unificada.
- Opciones de despliegue: mlx-embeddings con `pip install mlx-embeddings`; no se indica soporte para vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponible (no se publican cifras de latencia o throughput).

## Comparativa con modelos similares

| Modelo | Tamano | Formato/backend | Benchmarks publicados | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (MLX 6-bit) | 462 MB | MLX, safetensors | XQuAD vi 96,6; Zalo Legal 94,4 nDCG@10 | Apache 2.0 | Hugging Face (repo comunitario) |
| MLX 8-bit (mismo autor) | 604 MB | MLX, safetensors | XQuAD vi 96,5; Zalo Legal 94,4 | Apache 2.0 | Hugging Face |
| AITeamVN/Vietnamese_Embedding (original) | 2,27 GB | no disponible en la informacion | XQuAD vi 96,4; Zalo Legal 94,5 | Apache 2.0 | Hugging Face |

No se dispone de informacion sobre otros modelos de embeddings vietnamitas comparables en el material proporcionado; los puntos de comparacion se limitan a las dos variantes del mismo modelo base.

## Limitaciones y advertencias

- Es una conversion comunitaria: no pertenece ni esta respaldada por los autores originales (AITeamVN).
- Solo se ha evaluado en vietnamita; no hay datos de rendimiento en otros idiomas, aunque el backbone xlm-roberta sea multilingue.
- Los ejemplos truncan a 512 tokens; documentos mas largos deben dividirse en fragmentos.
- Hay que usar el pooling del token CLS: usar `text_embeds` de la libreria (que hace media) daria resultados incorrectos.
- El modelo es exclusivamente de embeddings; no genera texto ni responde preguntas por si mismo.
- Riesgo de alucinacion no aplica de forma directa, pero los rankings de recuperacion pueden recuperar pasajes semanticamente proximos pero incorrectos para la consulta.
- La licencia Apache 2.0 permite uso comercial, pero las limitaciones y sesgos del modelo base no estan detallados en esta ficha; la model card remite a la del modelo original.
- El repo tiene 0 descargas y 0 likes, por lo que no hay validacion comunitaria adicional.
- El recuento de parametros no esta verificado y no debe inferirse del tamano de los pesos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Tiendat88/Vietnamese_Embedding-mlx-6bit
- Modelo base: https://huggingface.co/AITeamVN/Vietnamese_Embedding
- Variante de 8 bits: https://huggingface.co/Tiendat88/Vietnamese_Embedding-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
