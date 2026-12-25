# Xylolabs/OmniEVIE-4B-GGUF

## Resumen
OmniEVIE-4B es un modelo de recuperación multimodal y multi-vector desarrollado por Tencent IMA Product Center y Tencent Youtu Lab, construido sobre Qwen3.5 y con aproximadamente 4,21 mil millones de parámetros. Resuelve el problema de la búsqueda fine-grained en corpus heterogéneos: documentos con tablas densas, páginas escaneadas, capturas y vídeo, donde los embeddings de un solo vector pierden detalle. Para ello emplea representaciones multi-vector con interacción tardía (late interaction) y puntuación MaxSim, de forma análoga a ColBERT.

Esta ficha describe la conversión a GGUF publicada por Xylolabs, pensada para ejecutar recuperación de texto, imagen y documento con llama.cpp. La cuantización mantiene los proyectores de visión Q8_0 o BF16 y la query gate de Tencent sin modificar, y requiere una rama específica de llama.cpp (omnievie) para cargar la proyección densa dense_2. Los cinco ficheros cuantizados (Q4_K_S a Q8_0) preservan entre el 79,55 y el 80,01 de nDCG@10 en ViDoRe V3 CS, con una similitud coseno de 0,93 a 0,97 frente a los tensores de página en fp32 originales.

La relevancia actual está en que permite desplegar un recuperador multimodal de nivel top-1 en MMEB (excluyendo audio) en hardware de consumo, con ficheros de entre 2,57 y 4,49 GB, y sin depender de API externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer bidireccional de atención completa sobre Qwen3.5, con proyección Prefix-MRL, clustering espacio-temporal Ward (ST-HAC) y multi-vector con late interaction |
| Parametros totales | 4.210.996.224 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S; proyectores de visión en Q8_0 o BF16 |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) con mmproj separado |

| Parametro adicional | Valor |
|---|---|
| Dimension del embedding por token | 2048 |
| Fichero de visión | mmproj-OmniEVIE-4B-Q8_0.gguf (0,37 GB) o BF16 (0,68 GB) |
| Tamano del repo | 17,4 GB |
| Pipeline | feature-extraction |
| Modelo base | tencent/OmniEVIE-4B |
| Token de imagen en prompt | marcador de media nativo del chat template |

## Arquitectura y entrenamiento
El modelo se construye sobre Qwen3.5 con capas de atención completa bidireccional, lo que permite representar la secuencia completa en lugar de solo el prefijo causal. Introduce tres componentes diferenciales: proyección Prefix-MRL para truncar o seleccionar dimensiones del embedding de forma jerárquica, clustering espacio-temporal Ward (ST-HAC) para agrupar y reducir tokens, y una query gate aprendida que modula la consulta. El resultado es un espacio multi-vector con interacción tardía: cada texto, imagen o página se convierte en una matriz de N filas por 2048 dimensiones, y la relevancia se calcula con MaxSim (máximo producto escalar por token de consulta, sumado).

No consta en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO. La ficha de Xylolabs solo documenta el proceso de conversión a GGUF y cuantización: tensor de proyección densa dense_2 añadido, query gate de Tencent preservada y proyectores de visión convertidos a Q8_0 o BF16. Los autores originales publican un artículo en arXiv (2611.32203) y un repositorio en Tencent/OmniEVIE, con la descripción de entrenamiento, pero esos datos no están incluidos en la información proporcionada.

## Capacidades
- Recuperación multimodal de texto, imagen, documento y vídeo dentro de un mismo espacio vectorial.
- Recuperación de página completa y documento con tablas densas, gracias a la interacción tardía por token.
- Recuperación texto-a-imagen y imagen-a-imagen (MSCOCO_t2i).
- Recuperación de preguntas y respuestas con evidencia de wiki (Wiki-SS-NQ).
- Representación de consultas y documentos en modo one-pass mediante llama-mtmd-embedding.
- Embeddings normalizados de 2048 dimensiones por token, con salida float32 y puntuación MaxSim.
- Aparición en pipelines de agentes (la métrica Agent de la ficha original).
- No se documentan capacidades de generación libre de texto, tool calling ni razonamiento multi-paso: el uso declarado es feature-extraction.

## Casos de uso
- Recuperación documental RSA en empresa: indexar manuales, PDFs con tablas y actas escaneadas como matrices por token y puntuar con MaxSim. Q8_0 mantiene 80,01 de nDCG@10 en ViDoRe V3 CS, nivel adecuado para filtros de primera fase y reordenación.
- Búsqueda visual en catálogos: indexar fotos de producto y consultar con texto (MSCOCO t2i hit@1 de 80,2 en Q8_0) para búsquedas por descripción o por imagen candidata.
- Asistente sobre corpus de noticias y wiki: Wiki-SS-NQ hit@1 de 85,2 con Q8_0 permite responder preguntas apuntando a pasajes concretos como evidencia.
- Recuperación de evidencia para agentes: exponer el modelo como servicio de embeddings detrás de un orquestador y devolver chunks y páginas con su puntuación MaxSim antes de la generación.
- Indexación en hardware de consumo: Q4_K_M ocupa 2,74 GB y conserva 79,55 de nDCG@10, adecuado para portátiles con GPU de 8 GB o para estaciones CPU con CUDA opcional.
- Pruebas de concepto offline y auditoría: ejecución completamente local con llama.cpp, sin llamadas a API, para entornos con requisitos de confidencialidad.
- Comparación de corpus bilingües o multilingües: no confirmado por los idiomas declarados, que no están disponibles; debe validarse por el usuario antes de producción.

## Benchmarks y rendimiento
Retrieval evaluado por Xylolabs con MaxSim completo de 2048 dimensiones: ViDoRe V3 CS (1.360 páginas, 1.290 consultas), MSCOCO_t2i y Wiki-SS-NQ (1.000 consultas cada uno).

| Fichero | Tamano | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 | Wiki-SS-NQ hit@1 | Coseno consulta vs fp32 | Coseno página vs fp32 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0 | 4,49 GB | 80,01 | 80,2 | 85,2 | 0,9960 | 0,9706 |
| Q6_K | 3,47 GB | 79,84 | 79,9 | 85,5 | 0,9840 | 0,9655 |
| Q5_K_M | 3,10 GB | 79,91 | 80,3 | 85,5 | 0,9822 | 0,9551 |
| Q4_K_M | 2,74 GB | 79,55 | 80,8 | 85,5 | 0,9657 | 0,9258 |
| Q4_K_S | 2,57 GB | 79,56 | 80,2 | 85,8 | 0,9715 | 0,9202 |

El modelo base declara el puesto 1 en MMEB-Leaderboard (excluyendo audio) sobre 190 tareas, con Visual Doc 84,70, Text 52,97 y Agent 54,14, y también el puesto 1 en MMEB-v3 y ViDoRe V3 según los badges del repositorio. No hay comparativa en la información con resultados de MMLU, HumanEval o GSM8K, que no aplican al pipeline de feature-extraction.

## Requisitos de hardware
- VRAM estimada: entre 3 y 5 GB para el GGUF (2,57-4,49 GB) más 0,37-0,68 GB del proyector de visión; el pico real depende del número de tokens por página y de la longitud de secuencia.
- GPU recomendadas: cualquier NVIDIA con soporte CUDA desde 8 GB de VRAM para Q4_K_S o Q4_K_M; Q8_0 con comodidad en 16 GB.
- Compatibilidad de consumo: sí, en un RTX 3060 Ti/4060 de 8 GB con Q4_K_M, y en RTX 4090 con Q8_0 y páginas largas.
- Despliegue: exclusivamente con la rama omnievie de Xylolabs de llama.cpp (commit 1f190c83), compilando el objetivo llama-mtmd-embedding con -DGGML_CUDA=ON si hay GPU. Las compilaciones estándar fallan con "wrong number of tensors; expected 380, got 378" al no cargar dense_2. No hay soporte declarado en vLLM, TGI ni Ollama básicos.
- Latencia y throughput: no disponibles en la información proporcionada. El cómputo es one-pass por documento, pero la puntuación MaxSim requiere guardar una matriz de 2048 dimensiones por token.

## Comparativa con modelos similares
No se han publicado en la información disponible comparativas numéricas con modelos alternativos de la misma categoría; BENCHMARKS.md del repositorio menciona "rivals", pero sus cifras no aparecen en la información proporcionada.

| Modelo | Parametros | Dimension embedding | Contexto | Licencia | Despliegue local | Datos disponibles |
|---|---|---|---|---|---|---|
| OmniEVIE-4B GGUF (Xylolabs) | 4,21B | 2048 por token, multi-vector | No disponible | Apache 2.0 | llama.cpp rama omnievie | Sí, detallados |
| tencent/OmniEVIE-4B (base) | 4,5B aprox. según ficha | 2048 por token, multi-vector | No disponible | Apache 2.0 | Hugging Face + repo Tencent | Puesto 1 MMEB (excl. audio) |
| Alternativas de recuperación multimodal | No disponible | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias
- Dependencia de una rama no oficial de llama.cpp: sin el parche omnievie y dense_2 el modelo no carga; cualquier actualización aguas arriba de ggml puede romper la integración.
- El almacenamiento de embeddings multi-vector crece de forma lineal con el número de tokens indexados: una matriz por token en lugar de un único vector, lo que multiplica el tamaño del índice y la complejidad del cálculo MaxSim.
- No se documentan los idiomas soportados; el uso en castellano debe validarse empíricamente antes de producción.
- No se ha publicado información sobre sesgos del modelo, datos de entrenamiento ni evaluaciones de alucinación; al ser un modelo de recuperación no genera texto, pero puede devolver evidencia irrelevante con puntuaciones altas.
- Licencia Apache 2.0 con aviso de Tencent incluido en LICENSE.txt y NOTICE; los pesos originales marcados como "copiados del modelo fuente". Confirmar los términos de uso de la ficha original antes de explotar comercialmente.
- La inferencia es exclusivamente GGUF vía llama.cpp; para integrar el modelo en un stack de RAG con generación hay que combinar un modelo generativo separado y gestionar dos pipelines.
- Ámbito temporal: la conversión se actualizó el 24 de diciembre de 2026; la información puede quedar obsoleta si Xylolabs cambia la rama o los ficheros.

## Enlaces
- Modelo GGUF en Hugging Face: https://huggingface.co/Xylolabs/OmniEVIE-4B-GGUF
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Repositorio Tencent: https://github.com/Tencent/OmniEVIE
- Artículo arXiv: https://arxiv.org/abs/2611.32203
- Rama llama.cpp omnievie: https://github.com/XylolabsInc/llama.cpp/tree/omnievie
- llama.cpp principal: https://github.com/ggml-org/llama.cpp
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/omnievie-4b-gguf/
- Leaderboard MMEB: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
- Fichero de benchmarks: https://huggingface.co/Xylolabs/OmniEVIE-4B-GGUF/blob/main/BENCHMARKS.md
- Badge MMEB-v3 de Papers with Code: https://paperswithcode.co/api/v1/papers/133834/leaderboard-badge-link?eval=50841
- Badge ViDoRe V3 de Papers with Code: https://paperswithcode.co/api/v1/papers/133834/leaderboard-badge-link?eval=50842
