# Tiendat88/paraphrase-multilingual-mpnet-base-v2-mlx-8bit

## Resumen

`Tiendat88/paraphrase-multilingual-mpnet-base-v2-mlx-8bit` es una cuantizacion de 8 bits en formato MLX del modelo de embeddings `sentence-transformers/paraphrase-multilingual-mpnet-base-v2`, preparada por el usuario de la comunidad Tiendat88 para ejecutar busqueda semantica sobre chips de Apple (Apple Silicon) mediante la libreria `mlx-embeddings`. El modelo base es un encoder XLM-RoBERTa orientado a similitud de frases y recuperacion semantica multilingue, con aproximadamente 278 millones de parametros en su version original.

La conversion reduce el tamano del repositorio a unos 296 MB (0,3 GB), frente a los 1,11 GB de la version original, manteniendo una similitud coseno de 0,9999 con los embeddings del modelo sin cuantizar. El caso de uso principal es la comparacion de frases cortas y la busqueda semantica multilingue en local, con especial enfasis en vietnamita segun las mediciones publicadas por el autor.

Se trata de una conversion comunitaria, no afiliada a los autores originales de Sentence Transformers. La relevancia actual reside en que permite desplegar recuperacion semantica densa en portatiles Mac sin GPU dedicada, con una perdida de calidad practicamente nula respecto al modelo original en las tareas medidas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | XLM-RoBERTa (encoder transformer, base) |
| Parametros totales | No disponible (el recuento del Hub figura sin verificar; el modelo base de sentence-transformers es de ~278 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 512 tokens en inferencia; la model card del autor original indica un limite recomendado de 128 tokens para comparacion de frases |
| Tipos de cuantizacion | 8 bits (MLX); existe tambien una variante comunitaria de 6 bits |
| Idiomas soportados | Multilingue: 50 idiomas declarados (ar, bg, ca, cs, da, de, el, en, es, et, fa, fi, fr, gl, gu, he, hi, hr, hu, hy, id, it, ja, ka, ko, ku, lt, lv, mk, mn, mr, ms, my, nb, nl, pl, pt, ro, ru, sk, sl, sq, sr, sv, th, tr, uk, ur, vi) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (cuantizacion MLX) |
| Tamano del repositorio | 0,3 GB (296 MB segun la model card) |
| Libreria | mlx / mlx-embeddings |
| Pipeline | sentence-similarity |
| Pooling | Mean pooling sobre los tokens (segun el ejemplo de uso) |

## Arquitectura y entrenamiento

El modelo base es un encoder transformer XLM-RoBERTa de tamano base, entrenado por Sentence Transformers para producir embeddings de frase comparables mediante similitud coseno. La cuantizacion a 8 bits se ha realizado con el framework MLX de Apple, que permite ejecutar operaciones en los SoC Apple Silicon (M1, M2, M3, M4) aprovechando la memoria unificada.

No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del corpus, ni la existencia de fases de RLHF o DPO del modelo base. La model card remite a la ficha de `sentence-transformers/paraphrase-multilingual-mpnet-base-v2` para conocer los detalles de entrenamiento, limitaciones y cita. La innovacion tecnica destacable de esta ficha es la propia conversion: una compresion de 8 bits que mantiene una correlacion de 0,9999 en coseno con los embeddings originales, lo que la hace practicamente equivalente en recuperacion densa.

## Capacidades

- Generacion de embeddings de frases y parrafos para similitud semantica (pipeline `sentence-similarity`).
- Recuperacion semantica densa multilingue sobre 50 idiomas, incluidos espanol, catalan, gallego, ingles, frances, aleman, portugues, arabe, chino, japones o vietnamita, entre otros.
- Comparacion de frases cortas: parafrasis, duplicados y preguntas-respuesta sobre pasajes breves.
- Busqueda vectorial: el vector resultante se normaliza a norma 1 y se compara con producto escalar o coseno.
- Pooling por media de tokens, segun el ejemplo de uso de la model card.
- Compatible con tokenizador de Hugging Face (`AutoTokenizer`) en el flujo de MLX.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es un encoder, no un modelo generativo.
- No dispone de modo de razonamiento ni capacidades de vision o audio.

## Casos de uso

- Busqueda semantica local en portatiles Mac: se indexan frases o parrafos con embeddings de 8 bits y se consulta por similitud coseno sin salir de la maquina, aprovechando la cuantizacion de 296 MB.
- Deteccion de duplicados y parafrasis en catalogos multilingues: el modelo compara frases cortas en los 50 idiomas declarados, lo que sirve para consolidar entradas repetidas de productos o noticias en varios idiomas.
- Agrupacion de preguntas frecuentes en soporte: se embebe cada consulta de usuario y se agrupa por similitud coseno para detectar temas recurrentes en tickets en distintos idiomas.
- Enrutado de consultas a secciones de la base de conocimiento: dado un mensaje breve, se recupera la seccion mas cercana y se enlaza con un modelo generativo que redacta la respuesta.
- Recomendacion de contenido por similitud de titulos: para un articulo o video, se buscan los cinco mas cercanos en el indice de embeddings.
- Filtrado previo de candidatos en pipelines RAG: se utiliza como etapa de recuperacion sobre documentos de hasta 512 tokens, dejando para un reranker o un LLM las fases posteriores.
- Sistema de moderacion basado en similitud con frases conocidas: se compara el texto contra una lista de ejemplos por coseno y se decide por umbral.

## Benchmarks y rendimiento

La model card del autor publica resultados solo en vietnamita, comparando la cuantizacion de 8 bits, la de 6 bits y el modelo original:

| Modelo | Tamano | XQuAD vi nDCG@10 | Zalo Legal nDCG@10 | Coseno con el original |
|---|---|---|---|---|
| Original | 1,11 GB | 88,1 | 46,0 | – |
| 8 bits (este modelo) | 296 MB | 88,0 | 45,6 | 0,9999 |
| 6 bits | 226 MB | 88,0 | 47,3 | 0,9985 |

Notas del autor: XQuAD vi mide 600 consultas sobre 240 pasajes; Zalo Legal mide 400 consultas sobre una muestra de 2.000 articulos legales de un corpus de 61.425, por lo que los valores no son comparables con leaderboards sobre el corpus completo. Los textos se truncan a 512 tokens y solo se han medido resultados en vietnamita.

No hay benchmarking publicado para otras tareas, ni para MMLU, HumanEval o GSM8K, que no aplican a un modelo de embeddings. No se han publicado resultados en castellano en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria: unos 296 MB para los pesos en 8 bits, mas el espacio de activaciones (pocos cientos de MB para lotes moderados). En Apple Silicon se ejecuta en la memoria unificada.
- GPU recomendadas: no requiere GPU dedicada; esta pensado para chips Apple (M1, M2, M3, M4). En GPU NVIDIA/AMD solo es utilizable de forma indirecta reexportando el modelo a otro formato; MLX no ejecuta en esas plataformas.
- Compatibilidad con GPU de consumo: si, en los SoC Apple Silicon con memoria unificada de 8 GB o superior; el uso real es de unos pocos cientos de MB.
- Despliegue: `mlx-embeddings` con el ejemplo de la model card (tokenizador de `transformers` + inferencia en MLX). Para NVIDIA u otras plataformas equivalentes, usar el modelo base original con `sentence-transformers`, vLLM (modo embedding), TGI, o exportar a GGUF y usar Ollama o llama.cpp.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato/plataforma |
|---|---|---|---|---|---|
| Este modelo | No disponible (base ~278 M) | 512 tokens (128 recomendados) | 50 idiomas | Apache 2.0 | MLX, 8 bits |
| Modelo original `sentence-transformers/paraphrase-multilingual-mpnet-base-v2` | ~278 M | 512 tokens | 50 idiomas | Apache 2.0 | safetensors, 32 bits |
| 6-bit (Tiendat88) | No disponible (226 MB) | 512 tokens | 50 idiomas | Apache 2.0 | MLX, 6 bits |
| `Tiendat88/Vietnamese_Embedding_v2-mlx-8bit` | No disponible | No disponible | Vietnamita | No disponible | MLX, 8 bits |

Respecto al original: el modelo de 8 bits ocupa ~25 % del espacio y pierde 0,1 puntos en XQuAD vi, con coseno 0,9999 frente al original. La 6 bits pierde algo mas de calidad (coseno 0,9985) a cambio de 70 MB menos. El modelo `Vietnamese_Embedding_v2` del mismo autor esta recomendado para busqueda sobre documentos legales largos en vietnamita, donde el modelo que nos ocupa rinde peor.

## Limitaciones y advertencias

- Es una conversion comunitaria: no la mantiene el autor ni Sentence Transformers. Conviene fijar una revision del repositorio.
- La model card advierte de que el modelo base esta pensado para comparar frases cortas y recomienda no superar los 128 tokens para tareas de comparacion; en documentos largos como normativa rende peor (caso Zalo Legal, 45,6 de nDCG@10).
- No hay benchmark publicado fuera del vietnamita: las cifras no dicen nada directamente sobre calidad en castellano ni en los demas idiomas.
- Riesgo de alucinacion y sesgos: es un modelo de embeddings, no responde a preguntas. Los sesgos del modelo base no se han caracterizado en la informacion disponible.
- La cuantizacion introduccion de una deriva de 0,0001 en el coseno frente al original y un pequeno descenso en recuperacion (88,1 a 88,0 en XQuAD vi); debe validarse en el dominio de uso antes de produccion.
- No funciona en GPU NVIDIA/AMD ni en CPU x86: depende de MLX, que solo se ejecuta en Apple Silicon. Para esas plataformas, usar el modelo base original.
- Limitacion de generacion: no es un modelo de texto generativo, no hace tool calling ni agentes; no usarlo como LLM.
- Licencia Apache 2.0: uso comercial permitido, con las obligaciones habituales de la licencia.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Tiendat88/paraphrase-multilingual-mpnet-base-v2-mlx-8bit
- Modelo base original: https://huggingface.co/sentence-transformers/paraphrase-multilingual-mpnet-base-v2
- Variante de 6 bits: https://huggingface.co/Tiendat88/paraphrase-multilingual-mpnet-base-v2-mlx-6bit
- Modelo alternativo recomendado para vietnamita: https://huggingface.co/Tiendat88/Vietnamese_Embedding_v2-mlx-8bit
- Libreria mlx-embeddings: https://github.com/Blaizzy/mlx-embeddings
