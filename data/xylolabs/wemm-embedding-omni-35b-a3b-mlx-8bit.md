# Xylolabs/WeMM-Embedding-Omni-35B-A3B-MLX-8bit

## Resumen

WeMM-Embedding-Omni-35B-A3B-MLX-8bit es una cuantizacion a 8 bits para MLX del modelo de embeddings tencent/WeMM-Embedding-Omni-35B-A3B, publicada por Xylolabs. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) orientado a la generacion de embeddings de texto, pensado para ejecutarse en Apple Silicon y en entornos Linux con MLX. Esta build contiene unicamente el backbone de texto; la version original de Tencent debe usarse para entradas de imagen, audio y video.

La arquitectura declarada es qwen3_5_moe, un transformer con mezcla de expertos (MoE) segun el identificador 35B-A3B, que sugiere 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, aunque el recuento de parametros del repositorio no esta verificado. El modelo implementa embeddings con dimension reducible (MRL, Matryoshka Representation Learning), permitiendo elegir entre 64, 128, 256, 512, 1024 y 2048 dimensiones con un mismo modelo, lo que es relevante para aplicaciones de recuperacion con restricciones de almacenamiento.

La relevancia de esta publicacion radica en que demuestra que un modelo MoE de ~35B puede cuantizarse a 8 bits en MLX conservando una similitud coseno de 0.99878 frente a BF16 en 12.509 embeddings de texto, con un nDCG@10 de 0.59910 en cuatro conjuntos de NanoBEIR. El repositorio ocupa 36,3 GB y se distribuye en 16 shards.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) |
| Parametros totales | 35B (segun nomenclatura; recuento no verificado) |
| Parametros activos | ~3B (segun nomenclatura A3B; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | MLX 8 bits (build principal); builds hermanas de 4 y 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | MLX safetensors (16 shards, 36,3 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura qwen3_5_moe, un transformer de mezcla de expertos. Segun la informacion del modelo base upstream, cada embedding se deriva del estado oculto final normalizado en L2 de un token especial dedicado, etiquetado como "embedding" (en la model card original aparece entre etiquetas de tipo token, no se reproducen). El repositorio incorpora soporte de MRL (Matryoshka Representation Learning), que permite truncar la dimension del embedding a 64, 128, 256, 512, 1024 o 2048 sin reentrenamiento, usando siempre la misma anchura para consultas y documentos.

No se dispone de datos sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La cuantizacion se realizo en MLX a 8 bits con un total de 36.287.667.544 bytes y 16 shards, verificada frente a BF16 en NVIDIA H200 con 12.509 embeddings de texto y cuatro conjuntos de NanoBEIR.

## Capacidades

- Extraccion de embeddings de texto con dimension configurable (64 a 2048 via MRL).
- Recuperacion y busqueda semantica de documentos (evaluada en NanoBEIR).
- Codificacion de consultas y documentos con la misma anchura de embedding.
- Ejecucion en Apple Silicon via MLX y en Linux con MLX CUDA.
- Soporte de tokenizacion mediante tokenizers con plantilla de chat (etiquetas im_start/im_end y token especial 248077).
- No incluye capacidades de imagen, audio ni video en esta build; para modalidades no textuales debe usarse el modelo original de Tencent.
- Generacion de texto: no es una capacidad de esta build, que es de feature-extraction.

## Casos de uso

- Busqueda semantica en corpus documentales: codificar documentos y consultas con dimensiones reducidas (256 o 512) para ahorrar almacenamiento en bases vectoriales, manteniendo la similitud coseno de 0.99878 frente a BF16.
- Recuperacion aumentada en agentes (RAG): integrar el modelo como encoder en un pipeline de retrieval sobre Apple Silicon, usando MLX para evitar dependencias CUDA en portatiles con chips M.
- Clasificacion de textos por similitud: generar embeddings de 64 dimensiones para agrupar o clasificar tickets, correos o noticias en tiempo casi real con coste de memoria minimo.
- Deduplicacion y clustering de documentos: los embeddings normalizados en L2 simplifican el uso de distancia coseno para detectar duplicados en repositorios grandes.
- Recomendacion de contenido: calcular similitud entre descripciones de articulos o productos y perfiles de usuario con vectores de 1024 o 2048 dimensiones.
- Evaluacion en entornos de desarrollo locales: servir como encoder de referencia en Mac para prototipar sistemas de recuperacion antes de desplegar en servidores con el modelo BF16 original.
- Procesamiento de texto dentro de pipelines multimodales ya existentes: sustituir solo el encoder textual del modelo original por esta build cuantizada cuando las entradas sean solo texto.

## Benchmarks y rendimiento

| Build | Tamano (bytes) | Coseno 2048 | Coseno 256 | Coseno 64 | nDCG@10, 2048 |
|---|---:|---:|---:|---:|---:|
| Xylolabs MLX 8-bit | 36.287.667.544 | 0.99878 | 0.99909 | 0.99937 | 0.59910 |

Los datos provienen de la comparacion contra BF16 en NVIDIA H200 con 12.509 embeddings de texto y cuatro conjuntos de NanoBEIR. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generalistas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada; el repositorio ocupa 36,3 GB en disco y la carga incluye los 16 shards completos, por lo que se requiere al menos ese espacio en memoria unificada o VRAM para inferencia sin offload.
- GPU recomendadas: Apple Silicon con suficiente memoria unificada para alojar los 16 shards (segun la model card se ejecuta en Apple silicon con MLX; en Linux se ejecuto con MLX CUDA sobre NVIDIA H200). El modelo base de referencia fue evaluado en H200.
- Cabe en GPU de consumo: no disponible de forma confirmada; el tamano de 36,3 GB excede la VRAM de tarjetas como RTX 4090 (24 GB) sin offload o cuantizacion adicional, por lo que se recomiendan las builds hermanas de 6 y 4 bits para ese caso.
- Opciones de despliegue: MLX (mlx, mlx-lm, tokenizers); no se mencionan vLLM, llama.cpp, Ollama ni TGI para esta build.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs MLX 8-bit (esta build) | 35B totales / ~3B activos (nomenclatura) | No disponible | Coseno 0.99878 vs BF16; nDCG@10 0.59910 | Apache-2.0 | Hugging Face (MLX) |
| tencent/WeMM-Embedding-Omni-35B-A3B (original) | 35B totales / ~3B activos | No disponible | BF16 de referencia | Apache-2.0 | Hugging Face |
| Xylolabs MLX 6-bit | No disponible | No disponible | No disponible (build hermana) | Apache-2.0 | Hugging Face |
| Xylolabs MLX 4-bit | No disponible | No disponible | No disponible (build hermana) | Apache-2.0 | Hugging Face |

No se han proporcionado modelos comparables ajenos a la familia WeMM en la informacion disponible.

## Limitaciones y advertencias

- Esta build solo contiene el backbone de texto; no procesa imagen, audio ni video. Para esas modalidades debe usarse tencent/WeMM-Embedding-Omni-35B-A3B.
- El recuento de parametros del repositorio no esta verificado y no debe inferirse el tamano de pesos o VRAM a partir de el sin comprobacion.
- La cuantizacion a 8 bits introduce una pequena perdida frente a BF16 (coseno 0.99878 en 2048 dimensiones), cuantificada pero no nula; las builds de 4 y 6 bits presentan posibles perdidas mayores no detalladas aqui.
- Es requisito usar la misma anchura de embedding para consultas y documentos; mezclar dimensiones invalida la comparacion coseno.
- No hay informacion sobre sesgos conocidos, cobertura idiomatica ni limitaciones de contexto; la lista de idiomas figura como no disponible.
- Riesgo de alucinacion aplicable a la generacion de embeddings en modelos linguisticos; en recuperacion puede manifestarse como falsos positivos en dominios especializados.
- Licencia Apache-2.0 permite uso comercial segun los terminos del proyecto, pero el archivo LICENSE retiene la licencia de Tencent y atribuciones de terceros; revisar NOTICE para los cambios MLX.
- Requiere Apple Silicon o entorno MLX CUDA; no es un formato GGUF y no es directamente desplegable en ecosistemas de inferencia basados en llama.cpp, Ollama o vLLM.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B
- Revision del modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B/tree/acb01f5be808e924703c025b564910293c3ad233
- Model card upstream: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B/blob/acb01f5be808e924703c025b564910293c3ad233/README.md
- Build 4 bits: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-MLX-4bit
- Build 6 bits: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-MLX-6bit
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Logo oscuro: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup-dark.svg
- Logo claro: https://raw.githubusercontent.com/XylolabsInc/tensix-bfp-gptq/main/assets/xylolabs-lockup.svg
