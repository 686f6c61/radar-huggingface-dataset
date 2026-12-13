# Xylolabs/OmniEVIE-4B-GGUF

## Resumen

OmniEVIE-4B es un modelo de embeddings multimodales desarrollado por Tencent, disenado especificamente para recuperacion (retrieval) de texto, imagenes y documentos mediante interaccion tardia multi-vector (late-interaction, estilo ColBERT). El repositorio que nos ocupa, Xylolabs/OmniEVIE-4B-GGUF, es una conversion a formato GGUF del modelo original, realizada por Xylolabs, que permite ejecutar el modelo en llama.cpp con soporte para cuantizacion desde BF16 hasta Q4_K_S.

El modelo resuelve el problema de la busqueda semantica multimodal: genera representaciones vectoriales por token (2048 dimensiones) que se puntuan con MaxSim, lo que permite indexar y recuperar paginas de documentos, imagenes y pares texto-imagen con alta precision. Segun la model card, ocupa el primer puesto en el leaderboard MMEB (categoria no-audio), lo que lo situa como referencia en retrieval multimodal.

La relevancia de esta version GGUF radica en que reduce el modelo a entre 2,57 GB y 8,43 GB, permitiendo su despliegue en GPU de consumo (cabe en 24 GB con contexto de 8K tokens) sin renunciar practicamente a precision: la variante Q8_0 mantiene un nDCG@10 de 80,01 frente al 80,11 del BF16 en ViDoRe V3. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con proyeccion densa (dense_2) y atencion multi-vector de interaccion tardia; incluye torre de vision |
| Parametros totales | 4.210.996.224 (4,21 B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la model card menciona contexto de 8K tokens para el calculo de VRAM) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q4_K_S; torre de vision en BF16 y Q8_0 (mmproj) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con NOTICE de Tencent) |
| Formato de pesos | GGUF (safetensors en el modelo base) |
| Dimension del embedding | 2048 por token (float32 normalizado) |
| Puntuacion | MaxSim sobre vectores por token |
| Entrada | Texto e imagen (video excluido en esta conversion) |

## Arquitectura y entrenamiento

El modelo base, tencent/OmniEVIE-4B, emplea una arquitectura transformer multimodal con una torre de vision que procesa imagenes y las proyecta al espacio de embeddings del modelo de lenguaje. La innovacion clave es el esquema de interaccion tardia multi-vector: en lugar de producir un unico vector por documento, genera una matriz de vectores (uno por token, 2048 dimensiones) y la puntuacion se calcula con MaxSim, sumando el maximo de similitudes por token de consulta. Esto mejora la granularidad en la recuperacion de documentos largos y paginas con contenido visual denso.

La conversion de Xylolabs mantiene la torre de vision en BF16 (o Q8_0) como fichero mmproj separado y preserva sin cambios el "query gate" de Tencent. Se ha omitido la entrada de video. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; estos datos no estan disponibles en la informacion proporcionada.

## Capacidades

- Generacion de embeddings multimodales para texto, imagenes y documentos (pipeline de feature-extraction, no generacion de texto).
- Recuperacion texto-a-imagen, imagen-a-texto y texto-a-documento mediante interaccion tardia multi-vector.
- Procesamiento conjunto de texto e imagen en una sola pasada mediante llama-mtmd-embedding.
- Puntuacion MaxSim sobre matrices de 2048 dimensiones por token.
- Soporte de plantilla de chat (chat_template.jinja) con marcador `<__media__>` para insertar imagenes.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No soporta tool calling ni razonamiento multi-paso: es un modelo de embeddings, no un modelo conversacional generativo, pese a la etiqueta "conversational" del repositorio.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar paginas de manuales y recuperar fragmentos relevantes con MaxSim, aprovechando el nDCG@10 de 80 en ViDoRe V3 sobre paginas de informatica.
- Recuperacion visual en catalogos de producto: generar embeddings de imagenes y consultas textuales para busqueda imagen-texto, con hit@1 de 79,7 en MSCOCO t2i.
- Motor de busqueda sobre bases de conocimiento internas: combinar texto e imagenes en un mismo indice vectorial para portales corporativos con contenido mixto.
- RAG multimodal: alimentar pipelines de generacion aumentada recuperando paginas escaneadas o capturas que contengan tanto texto como figuras.
- Deduplicacion y clustering de documentos: usar los vectores por token para medir similitud fina entre paginas y agrupar contenido duplicado.
- Moderacion y clasificacion de contenido visual: comparar imagenes entrantes contra un conjunto de referencia mediante similitud MaxSim.
- Busqueda cientifica sobre figuras y tablas: recuperar paginas de papers o informes tecnicos donde la informacion relevante esta en graficos, no solo en texto.

## Benchmarks y rendimiento

Datos publicados en la model card (ViDoRe V3 CS: 1.360 paginas, 1.290 consultas; MMEB MSCOCO_t2i y Wiki-SS-NQ: 1.000 consultas cada uno; MaxSim completo de 2048 dimensiones):

| Fichero | Tamano | ViDoRe V3 CS nDCG@10 | MSCOCO t2i hit@1 | Wiki-SS-NQ hit@1 | Coseno consulta vs fp32 Tencent | Coseno pagina vs fp32 Tencent |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs BF16 | 8,43 GB | 80,11 | 79,7 | 85,8 | 0,9994 | 0,9727 |
| Xylolabs Q8_0 | 4,49 GB | 80,01 | 80,2 | 85,2 | 0,9960 | 0,9706 |
| Xylolabs Q6_K | 3,47 GB | 79,84 | 79,9 | 85,5 | 0,9840 | 0,9655 |
| Xylolabs Q5_K_M | 3,10 GB | 79,91 | 80,3 | 85,5 | 0,9822 | 0,9551 |
| Xylolabs Q4_K_M | 2,74 GB | 79,55 | 80,8 | 85,5 | 0,9657 | 0,9258 |
| Xylolabs Q4_K_S | 2,57 GB | 79,56 | 80,2 | 85,8 | 0,9715 | 0,9202 |

La degradacion por cuantizacion es minima: la diferencia maxima en ViDoRe V3 entre BF16 y Q4_K_S es de 0,55 puntos de nDCG@10. La model card remite a BENCHMARKS.md para la comparacion completa con modelos rivales.

## Requisitos de hardware

- VRAM estimada: desde 2,57 GB (Q4_K_S) hasta 8,43 GB (BF16) para los pesos; anadir 0,68 GB del mmproj de vision. El conjunto BF16 con mmproj son 9,11 GB.
- Todos los ficheros caben en una GPU de 24 GB con contexto de 8K tokens, segun la model card.
- GPU recomendadas: RTX 4090 (24 GB) para cualquier cuantizacion; A100 y H100 para despliegues de mayor volumen o BF16 con contexto amplio.
- Cabe en GPU de consumo: si, practicamente cualquier GPU con 8 GB o mas puede ejecutar las variantes Q4_K_S y Q4_K_M.
- Despliegue: requiere la rama `omnievie` de llama.cpp de Xylolabs (commit 1f190c83); las builds estandar de llama.cpp fallan con "wrong number of tensors; expected 380, got 378" porque no cargan la proyeccion densa (dense_2). Compilar el objetivo `llama-mtmd-embedding` con `-DGGML_CUDA=ON` para NVIDIA.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

La informacion proporcionada no incluye resultados de modelos comparables en las mismas pruebas, salvo la referencia al leaderboard MMEB, donde OmniEVIE-4B ocupa el primer puesto en la categoria no-audio. La model card remite a BENCHMARKS.md para la comparacion completa, pero sus datos no estan disponibles en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Formato GGUF |
|---|---|---|---|---|
| OmniEVIE-4B (Xylolabs GGUF) | 4,21 B | No disponible | Apache 2.0 | Si (BF16 a Q4_K_S) |
| Alternativas de retrieval multimodal | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No es un modelo generativo: produce embeddings, no texto; no debe usarse para chat ni generacion pese a la etiqueta "conversational".
- Requiere una rama parcheada de llama.cpp; las builds estandar no cargan el modelo, lo que complica el despliegue en infraestructuras existentes.
- La entrada de video no esta soportada en esta conversion.
- Idiomas soportados no declarados: el rendimiento en castellano u otras lenguas distintas del ingles no esta documentado.
- La cuantizacion Q4_K_S reduce la similitud coseno de los vectores de pagina frente al fp32 original a 0,9202, lo que puede afectar a la precision en corpus muy grandes.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el NOTICE de Tencent incluido en el repositorio.
- Riesgo de sesgo y alucinacion: no documentado en la informacion disponible; al ser un modelo de recuperacion, los errores se manifiestan como falsos positivos o negativos en la busqueda, no como texto inventado.
- El repositorio tiene solo 2 likes y 4.831 descargas, lo que sugiere una validacion comunitaria limitada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/OmniEVIE-4B-GGUF
- Modelo base: https://huggingface.co/tencent/OmniEVIE-4B
- Repositorio de codigo de Tencent: https://github.com/Tencent/OmniEVIE
- Paper: https://arxiv.org/abs/2611.32203
- Rama de llama.cpp de Xylolabs: https://github.com/XylolabsInc/llama.cpp/tree/omnievie
- Leaderboard MMEB: https://huggingface.co/spaces/TIGER-Lab/MMEB-Leaderboard
- Benchmarks completos: https://huggingface.co/Xylolabs/OmniEVIE-4B-GGUF/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/OmniEVIE-4B-GGUF/blob/main/LICENSE.txt
