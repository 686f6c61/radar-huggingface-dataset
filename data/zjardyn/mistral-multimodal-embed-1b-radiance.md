# zjardyn/Mistral-Multimodal-Embed-1B-Radiance

## Resumen

Mistral-Multimodal-Embed-1B-Radiance es un contenedor en formato Radiance del modelo de embeddings multimodales `mistralai/Mistral-Multimodal-Embed-1B`, conocido como "Clipstral", publicado por el usuario zjardyn. El modelo original combina una torre de texto causal de 14 capas con una torre de visión de 24 capas de estilo Pixtral, y ambas proyectan sus salidas a un espacio compartido de 1024 dimensiones para generar embeddings de texto e imagen comparables directamente.

La relevancia de esta ficha radica en que el contenedor Radiance empaqueta el checkpoint BF16 de Hugging Face en un único fichero `clipstral.rad` de 2,2 GiB, pensado para ser servido mediante el runtime `radiance` con el plugin `mistral_contrastive`. El autor reporta una paridad muy alta frente a la referencia de Hugging Face (coseno entre 0,999904 y 0,999971 en texto e imagen), lo que lo hace útil para despliegues ligeros de búsqueda multimodal y recuperación aumentada.

No obstante, se trata de un repositorio con 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado ni idiomas especificados, por lo que debe considerarse un artefacto experimental de conversión más que un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal: torre de texto causal de 14 capas + torre de visión de 24 capas estilo Pixtral, con pooling a espacio compartido de 1024 dimensiones |
| Parametros totales | 1B (según el nombre del modelo base; no se detalla el desglose por torre) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32768 tokens (según `--max-ctx 32768` en el comando de conversión) |
| Tipos de cuantizacion | BF16 (checkpoint convertido en BF16); no se documentan otras cuantizaciones |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Radiance (`.rad`), fichero único `clipstral.rad` de 2,2 GiB; checkpoint original en BF16 de Hugging Face |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de embeddings multimodales con dos torres separadas: una torre de texto causal de 14 capas y una torre de visión de 24 capas con parches de 14×14, `spatial_merge_size=2`, `temporal_patch_size=1` y 3 canales de imagen. Ambas torres hacen pooling hacia un mismo espacio vectorial de 1024 dimensiones, de modo que embeddings de texto e imagen son comparables mediante similitud coseno. El vocabulario de tokens especiales incluye `image_token_id=131068`, `video_token_id=131069`, `vision_start_token_id=131070` y `vision_end_token_id=131071`, y el modelo usa RoPE con `rope_theta` configurable y `rms_norm_eps`.

La información disponible no detalla el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. El contenedor Radiance se generó con `rad-convert` a partir del checkpoint BF16 de Hugging Face, añadiendo previamente las claves estándar al `config.json` (`num_hidden_layers`, `hidden_size`, `intermediate_size`, `num_attention_heads`, `head_dim`, `num_key_value_heads`, `vocab_size`, `rms_norm_eps`, `rope_theta`, `max_position_embeddings`). La torre temporal de vídeo no está servida por el plugin en esta versión, algo que el propio plugin anuncia al cargar.

## Capacidades

- Generación de embeddings de texto en un espacio de 1024 dimensiones.
- Generación de embeddings de imagen (entrada de 448×448 verificada) en el mismo espacio compartido.
- Recuperación multimodal texto-imagen y imagen-texto por similitud coseno.
- Servicio vía API compatible con `/v1/embeddings` en el runtime `radiance`.
- Soporte de contexto largo de hasta 32768 tokens para la torre de texto.
- La torre de vídeo/temporal está presente en el modelo base pero no se sirve en este contenedor.
- No se documentan capacidades de generación de texto, tool calling, agentes ni razonamiento multi-paso, al tratarse de un modelo de embeddings.

## Casos de uso

- Búsqueda multimodal en catálogos de producto: indexar imágenes de artículos y consultas en texto dentro del mismo espacio de 1024 dimensiones permite recuperar productos por descripción textual sin necesidad de etiquetas manuales.
- Recuperación aumentada (RAG) sobre documentos con figuras: el modelo puede embeber tanto párrafos de texto como diagramas e imágenes asociadas, de modo que un pipeline RAG recupere pasajes y figuras relevantes para una consulta.
- Moderación y deduplicación de imágenes: calcular embeddings de imagen y agrupar por similitud coseno para detectar contenido duplicado o casi duplicado en grandes corpus.
- Sistemas de recomendación visual: usar el embedding de imagen como vector de características para recuperación por vecino más cercano en un índice ANN (FAISS, HNSW) y recomendar elementos visualmente similares.
- Búsqueda semántica en bases de conocimiento internas: embeber documentación técnica con la torre de texto y servir consultas mediante `/v1/embeddings` en el runtime `radiance` para un despliegue ligero en hardware modesto.
- Clasificación zero-shot por prototipos: comparar el embedding de una imagen contra embeddings de descripciones textuales de clases para asignar categorías sin entrenamiento supervisado.
- Verificación de paridad en pipelines de migración: usar el contenedor Radiance como alternativa al checkpoint de Hugging Face cuando se necesita un único fichero de 2,2 GiB y un servidor con plugin `mistral_contrastive`, validando la paridad coseno reportada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento reportado es la paridad frente a la referencia de Hugging Face:

| Entrada | Coseno vs referencia HF |
|---|---|
| Texto, 5 entradas (3–17 tokens) | 0,999904 – 0,999971 |
| Imagen, 448×448 | 0,999973 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,2 GiB para los pesos en BF16, más overhead de activaciones y KV cache; el contexto máximo de 32768 tokens incrementa el consumo de KV cache.
- GPU recomendadas: el autor menciona kernels `libr4d`, `libavx` y `libref` sobre RDNA4, lo que indica soporte para GPUs AMD RDNA4; no se documentan requisitos para NVIDIA.
- Cabe en GPU consumer: sí, los 2,2 GiB de pesos BF16 permiten ejecutarlo en GPUs consumer con al menos 4 GB de VRAM, aunque no se especifican modelos concretos.
- Opciones de despliegue: runtime `radiance` con el plugin `mistral_contrastive` (requiere el PR del plugin en StillDeadcode/radiance); no se documentan opciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mistral-Multimodal-Embed-1B-Radiance | 1B | 32768 tokens | Texto + imagen | Apache 2.0 | Contenedor Radiance en HF (0 descargas) |
| mistralai/Mistral-Multimodal-Embed-1B (base) | 1B | No disponible en esta ficha | Texto + imagen + vídeo (torre temporal) | Apache 2.0 | Checkpoint BF16 en HF |
| Otros modelos de embeddings multimodales | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa se limita al modelo base porque la información proporcionada no incluye datos de alternativas de la misma categoría.

## Limitaciones y advertencias

- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en producción ni validación comunitaria.
- La torre de vídeo/temporal del modelo base no está servida en este contenedor; solo se cubren texto e imagen.
- El despliegue requiere el runtime `radiance` y el PR del plugin `arch/mistral_contrastive` en StillDeadcode/radiance, lo que introduce una dependencia de código externo no estándar.
- La conversión exige añadir manualmente claves estándar al `config.json` antes de ejecutar `rad-convert`; un `config.json` incompleto puede producir errores de carga.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinación; al ser un modelo de embeddings, el riesgo de alucinación se traslada a la calidad de la recuperación.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base y de los pesos originales antes de desplegar.
- No se han publicado benchmarks de recuperación (Recall@k, mAP) que permitan evaluar la calidad de los embeddings frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/zjardyn/Mistral-Multimodal-Embed-1B-Radiance
- Modelo base: https://huggingface.co/mistralai/Mistral-Multimodal-Embed-1B
- Repositorio del runtime Radiance: https://github.com/StillDeadcode/radiance
