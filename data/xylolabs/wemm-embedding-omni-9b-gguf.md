# Xylolabs/WeMM-Embedding-Omni-9B-GGUF

## Resumen

WeMM-Embedding-Omni-9B es un modelo de embeddings multimodales desarrollado originalmente por Tencent, disenado para generar representaciones vectoriales densas de texto, imagenes y audio en un espacio compartido. Esta ficha cubre la version GGUF publicada por Xylolabs, que permite ejecutar el modelo en llama.cpp con cuantizaciones que van de Q2_K (3,5 bits por peso) hasta Q8_0-XL, manteniendo una fidelidad muy alta respecto al modelo original en BF16.

El modelo emplea un transformer de aproximadamente 7.900 millones de parametros con un proyector de vision independiente (mmproj) y soporte de Matryoshka Representation Learning (MRL), lo que permite truncar los embeddings a 64, 128, 256, 512, 1024, 2048 o 4096 dimensiones sin reentrenar. Esta pensado para tareas de recuperacion, busqueda semantica y clasificacion sobre corpus multimodales.

La relevancia de esta publicacion radica en que Xylolabs demuestra que una cuantizacion Q8_0 de 8,4 GB supera en fidelidad a los Q4_K_M publicos de mayor tamano (coseno medio de 0,99963 frente a 0,99536), lo que abarata el despliegue de un modelo de embeddings multimodal de 9B en hardware de consumo sin sacrificar calidad de recuperacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con proyector de vision y torre de audio (no incluida en GGUF); pooling sobre token `` (ID 248077) |
| Parametros totales | 7.935.693.312 (7,9B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de llama-server) |
| Tipos de cuantizacion | Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_M, Q2_K; proyector en F16/F32 |
| Idiomas soportados | no disponible (la model card no lo especifica; los benchmarks incluyen pasajes en coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors BF16 |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 7,9B parametros que produce embeddings multimodales. Cada entrada se representa mediante el estado oculto final de un token especial `` que se anade al final del input. La representacion se obtiene con un pooling de prefijo en BF16 (`bf16_prefix`): se conservan las primeras N dimensiones (64, 128, 256, 512, 1024, 2048 o 4096) y se aplica normalizacion L2 en BF16. Esta truncabilidad es consecuencia directa de Matryoshka Representation Learning, que entrena el modelo para que los prefijos del vector sean representaciones utiles por si mismos.

La parte de vision se implementa mediante un proyector independiente (`mmproj-F16`, 918 MB) convertido desde el checkpoint BF16 sin modificaciones. La torre de audio no esta incluida en esta conversion GGUF y requiere el runtime original de WeMM-Embedding. Los detalles sobre volumen de tokens de entrenamiento, composicion del dataset y si hubo RLHF o DPO no estan disponibles en la informacion proporcionada. La model card detalla que la cuantizacion se genero con una importance matrix (`imatrix.gguf`) para todos los ficheros excepto Q8_0 y Q8_0-XL.

## Capacidades

- Generacion de embeddings de texto con dimensiones truncables (64 a 4096) gracias a MRL.
- Embeddings de imagen mediante el proyector de vision, alineados en el mismo espacio que los de texto.
- Recuperacion multimodal: busqueda texto-a-imagen, imagen-a-texto y texto-a-texto con similitud coseno.
- Soporte de instrucciones en el turno de usuario (formato chat `im_start`/`im_end`), lo que permite embeddings condicionados por una tarea.
- Integracion con llama.cpp mediante `llama-server` en modo embeddings con pooling `last`.
- Cliente Python (`wemm_embed.py`) que reproduce bit a bit el pooling original de PyTorch.
- No soporta generacion de texto libre ni tool calling: es un modelo de extraccion de caracteristicas.
- Audio: no soportado en esta conversion GGUF; requiere el runtime original.

## Casos de uso

- Busqueda semantica sobre documentacion tecnica: indexar parrafos con embeddings de 256 o 512 dimensiones y recuperar por similitud coseno, reduciendo el coste de almacenamiento del indice vectorial sin reentrenar.
- Recuperacion aumentada (RAG) en produccion: usar la version Q8_0 con contexto de 8192 tokens para indexar fragmentos largos y consultar con el mismo ancho Matryoshka, garantizando coherencia entre query y documento.
- Busqueda visual en catalogos de producto: generar embeddings de imagenes con el proyector F16 y permitir consultas en lenguaje natural, con Recall@1 imagen-a-texto del 98,0 % segun la model card.
- Deduplicacion y clustering de corpus multimodales: agrupar textos e imagenes por similitud en un espacio comun para eliminar duplicados o etiquetar conjuntos de datos.
- Clasificacion zero-shot de contenidos: usar los embeddings como caracteristicas de entrada a un clasificador ligero (regresion logistica, kNN) sobre textos e imagenes.
- Moderacion de contenido asistida: comparar embeddings de nuevas entradas contra un banco de ejemplos etiquetados para detectar similitud con material problematico.
- Despliegue en hardware de consumo: ejecutar Q4_K_M (5,5 GB) o Q5_K_M (5,8 GB) en una GPU de 8-12 GB para servicios de embeddings de baja latencia sin depender de la nube.

## Benchmarks y rendimiento

Resultados publicados en la model card de Xylolabs (fidelidad frente al modelo BF16 y recuperacion en SciFact):

| Cuantizacion | Tamano (bytes) | Coseno 4096 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XL | 11.345.722.176 | 0,99986 | 0,99990 | 0,99994 | 0,8053 | 0,9310 |
| Q8_0 | 8.445.754.176 | 0,99963 | 0,99975 | 0,99985 | 0,8040 | 0,9277 |
| Q6_K | 6.524.085.696 | 0,99915 | 0,99942 | 0,99966 | 0,8062 | 0,9310 |
| Q5_K_M | 5.767.882.176 | 0,99833 | 0,99888 | 0,99937 | 0,8056 | 0,9260 |
| Q4_K_M | 5.485.995.456 | 0,99702 | 0,99793 | 0,99879 | 0,8020 | 0,9277 |
| Q3_K_M | 4.185.662.912 | 0,97987 | 0,98607 | 0,99159 | 0,8031 | 0,9320 |
| IQ3_M | 3.977.520.576 | 0,97970 | 0,98641 | 0,99222 | 0,8001 | 0,9327 |
| Q2_K | 3.492.701.632 | 0,95193 | 0,96739 | 0,98119 | 0,8334 | 0,9367 |

Evaluacion de vision (Q8_0 con proyector F16 frente a BF16, 300 imagenes de Flickr30k):

| Metrica | Q8_0 | BF16 |
|---|---:|---:|
| Coseno medio de embeddings de imagen | 0,99774 | referencia |
| Recall@1 imagen-a-texto | 98,0 % | 97,7 % |
| Recall@1 texto-a-imagen | 99,0 % | 98,7 % |
| Recall@5 (ambas direcciones) | 100 % | 100 % |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,5 GB con Q4_K_M, 6,5 GB con Q6_K, 8,4 GB con Q8_0 y 11,3 GB con Q8_0-XL, mas unos 0,9 GB del proyector de vision en F16.
- GPU recomendadas: RTX 4090 (24 GB) para Q8_0-XL con vision y contexto completo; RTX 4080/4070 Ti (16 GB) para Q8_0; RTX 4060 Ti (16 GB) o RTX 3060 (12 GB) para Q5_K_M y Q4_K_M.
- Cabe en GPU de consumo desde 8 GB usando Q3_K_M o IQ3_M, con perdida acusada de fidelidad (coseno en torno a 0,98 en 4096 dimensiones).
- Opciones de despliegue: `llama-server` de llama.cpp con `--embeddings --pooling last -ngl 99 -c 8192`, mas el cliente `wemm_embed.py` para replicar el pooling original. No se documenta soporte en vLLM ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dimensiones de embedding | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-9B (GGUF, Xylolabs) | 7,9B | 8192 | 64-4096 (MRL) | Apache 2.0 | GGUF en HF |
| WeMM-Embedding-Omni-9B (base, Tencent) | 7,9B | no disponible | 64-4096 (MRL) | Apache 2.0 | safetensors en HF |
| Q4_K_M publico de WeMM-Embedding-Omni-9B | 7,9B | 8192 | 64-4096 (MRL) | Apache 2.0 | GGUF en HF |

La comparativa interna de la model card situa a los ficheros de Xylolabs por delante de los GGUF publicos de nivel igual o inferior en coseno y recuperacion SciFact. No se dispone de datos de benchmarks frente a otros modelos de embeddings de la competencia (por ejemplo, familias tipo BGE o E5) en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo no genera texto: cualquier uso que requiera generacion, razonamiento o tool calling queda fuera de su alcance.
- La torre de audio no esta incluida en la conversion GGUF; los embeddings de audio requieren el runtime original de Tencent.
- Sesgos conocidos: no documentados en la informacion proporcionada; cabe esperar los sesgos del corpus de entrenamiento original.
- Riesgo de alucinacion: no aplica a generacion, pero la recuperacion puede devolver resultados irrelevantes si se mezclan anchos Matryoshka entre query y documento.
- La normalizacion propia de `llama-server` (`embd_normalize` 2) opera en FP32 sobre las 4096 dimensiones e ignora el ancho Matryoshka; produce resultados ligeramente distintos al pooling original. Es necesario usar `wemm_embed.py` para reproducir el comportamiento del checkpoint.
- El placeholder de imagen depende de `LLAMA_MEDIA_MARKER`; sin esa variable, la build de llama.cpp elige un placeholder aleatorio y rompe la coherencia con el proyector.
- Las cuantizaciones por debajo de 4,5 bits por peso (Q3_K_M, IQ3_M, Q2_K) estan pensadas para entornos con memoria limitada y pierden fidelidad de forma notable en 4096 dimensiones (coseno 0,95-0,98).
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar `NOTICE` para las atribuciones del modelo base de Tencent.

## Enlaces

- Hugging Face (esta version GGUF): https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF
- Modelo base en Hugging Face: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Repositorio original de WeMM-Embedding (Tencent): https://github.com/Tencent/WeMM-Embedding
- Repositorio de Xylolabs (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Comparativa de cuantizaciones (BENCHMARKS.md): https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF/blob/main/BENCHMARKS.md
