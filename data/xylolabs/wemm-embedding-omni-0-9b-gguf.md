# Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF

## Resumen

WeMM-Embedding-Omni-0.9B-GGUF es la conversion a formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-0.9B, publicada por Xylolabs para su uso con llama.cpp. El modelo base tiene 752.145.216 parametros de pesos completos (etiquetado comercialmente como 0.9B) y genera representaciones vectoriales de texto e imagen mediante extraccion de caracteristicas (pipeline feature-extraction).

La relevancia de esta version radica en que permite ejecutar un modelo de embeddings multimodal de forma local y con cuantizacion agresiva, incluyendo soporte de Matryoshka Representation Learning (MRL) para truncar las dimensiones del embedding entre 64 y 4096 sin reentrenar. Incluye un proyector multimodal en F16 (WeMM-Embedding-Omni-0.9B-mmproj-F16.gguf, 0.20 GB) para entradas de imagen, aunque el audio no esta soportado en esta conversion y requiere el runtime upstream de WeMM-Embedding.

La licencia Apache-2.0 y el formato GGUF con soporte de imatrix la convierten en una opcion practica para pipelines de recuperacion (RAG) multimodal en entornos con recursos limitados de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings multimodal, base tencent/WeMM-Embedding-Omni-0.9B) |
| Parametros totales | 752.145.216 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8192 tokens (segun ejemplo de llama-server con `-c 8192`) |
| Tipos de cuantizacion | Q8_0-XXL, Q8_0-XL, Q6_K-XL, Q4_K_M-XL, Q8_0, Q5_K_M, Q2_K |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj F16 para imagen) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base en la informacion proporcionada. Por el pipeline declarado (feature-extraction) y los tags (multimodal-embedding, mrl), se trata de un modelo de embeddings multimodal que produce vectores de representacion para texto e imagen, con soporte de Matryoshka Representation Learning para truncar dimensiones.

La conversion GGUF se realizo con cuantizacion asistida por imatrix (tag `imatrix` en el Hub). El proceso de extraccion de embeddings, segun la model card, lee el estado oculto crudo del token final `` (ID 248077), recorta a la dimension deseada (64 a 4096), convierte a BF16 y aplica normalizacion L2 en BF16. No se detallan datos de entrenamiento, numero de tokens ni tecnicas de alineacion (RLHF/DPO) en la informacion disponible.

## Capacidades

- Generacion de embeddings de texto para recuperacion y busqueda semantica.
- Generacion de embeddings de imagen mediante el proyector multimodal F16 incluido.
- Soporte de Matryoshka Representation Learning (MRL): dimensiones truncables de 64 a 4096.
- Compatibilidad con llama.cpp y llama-server para despliegue local.
- Extraccion de caracteristicas (feature-extraction) con pooling last.
- Soporte de endpoints compatibles (tag `endpoints_compatible`).
- No soporta audio en esta conversion (requiere el runtime upstream de WeMM-Embedding).
- No disponible: tool calling, generacion de texto libre, razonamiento multi-paso o modo think (es un modelo de embeddings, no generativo).

## Casos de uso

- Recuperacion aumentada (RAG) multimodal: indexar documentos de texto y capturas de imagen en una misma base vectorial usando embeddings de 256 o 1024 dimensiones, con truncado MRL para reducir el coste de almacenamiento y busqueda.
- Busqueda semantica de imagenes por consulta textual: el proyector F16 permite codificar fotos y consultas de texto en el mismo espacio vectorial, adecuado para catalogos y bibliotecas de medios.
- Deduplicacion y clustering de contenido: calcular similitud coseno entre embeddings de 64 dimensiones para agrupar textos o imagenes similares a bajo coste computacional.
- Filtrado y moderacion de contenido: comparar embeddings de entradas de usuario contra vectores de referencia de contenido permitido o prohibido.
- Sistemas de recomendacion: generar representaciones de items (texto e imagen) para calcular afinidad con el perfil del usuario en tiempo real.
- Clasificacion zero-shot por similitud: asignar etiquetas comparando el embedding de la entrada con embeddings de descripcion de cada clase, sin entrenamiento adicional.
- Busqueda en documentacion tecnica: indexar manuales y fragmentos de codigo con SciFact como referencia de calidad de recuperacion (nDCG@10 de 0.7727 en Q8_0-XXL).

## Benchmarks y rendimiento

La model card reporta similitud coseno media frente a BF16 en 2.170 textos (dimensiones 4096, 256 y 64) y resultados en SciFact (300 consultas):

| Cuantizacion | Tamano (bytes) | Cosine 1024 | Cosine 256 | Cosine 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0-XXL | 1.112.937.728 | 0.99987 | 0.99989 | 0.99992 | 0.7727 | 0.9020 |
| Xylolabs Q8_0-XL | 1.030.362.368 | 0.99982 | 0.99985 | 0.99990 | 0.7710 | 0.9003 |
| Xylolabs Q6_K-XL | 904.843.328 | 0.99934 | 0.99947 | 0.99966 | 0.7670 | 0.8930 |
| Xylolabs Q4_K_M-XL | 848.072.768 | 0.99461 | 0.99579 | 0.99734 | 0.7706 | 0.9003 |
| Xylolabs Q8_0 | 811.574.528 | 0.99958 | 0.99967 | 0.99979 | 0.7694 | 0.8997 |
| Xylolabs Q5_K_M | 577.790.016 | 0.99622 | 0.99709 | 0.99822 | 0.7682 | 0.8936 |
| Xylolabs Q2_K | 422.118.464 | 0.88301 | 0.90772 | 0.94098 | 0.6887 | 0.8172 |

La model card advierte que las cuantizaciones por debajo de 4,5 bpw (Q2_K) estan pensadas para entornos con memoria muy limitada, con degradacion notable en similitud coseno y recuperacion.

## Requisitos de hardware

- VRAM estimada: entre ~0,42 GB (Q2_K) y ~1,11 GB (Q8_0-XXL) para los pesos cuantizados, mas ~0,20 GB del proyector multimodal F16 y el overhead de contexto (hasta 8192 tokens).
- Cabe en cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4060, RTX 4090) y en GPUs de datacenter (A100, H100) sin problema; tambien es viable en CPU.
- Despliegue con llama.cpp / llama-server (`--embeddings --pooling last -ngl 99 -c 8192`).
- Compatible con endpoints compatibles (tag `endpoints_compatible`).
- Latencia y throughput estimados: no disponible en la informacion proporcionada.
- Para imagenes, usar `LLAMA_MEDIA_MARKER='<__media__>'` al pasar imagenes a llama-server.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidad | Licencia | Formato |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-0.9B-GGUF (este) | 752 M | 8192 | Texto e imagen (audio no en GGUF) | Apache-2.0 | GGUF |
| tencent/WeMM-Embedding-Omni-0.9B (base) | 752 M | no disponible | Texto, imagen y audio | Apache-2.0 | safetensors (no disponible) |
| Alternativas de embeddings multilingues/multimodales | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada para establecer una comparativa cuantitativa adicional.

## Limitaciones y advertencias

- El audio no esta soportado en esta conversion GGUF; requiere el runtime upstream de WeMM-Embedding.
- Las cuantizaciones por debajo de 4,5 bpw (Q2_K) degradan la calidad: cosine 0.88301 en 1024 dimensiones y SciFact nDCG@10 de 0.6887 frente a 0.7727 en Q8_0-XXL.
- El modelo es de embeddings, no generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso.
- Idiomas soportados: no disponible; no se puede garantizar cobertura multilingue.
- Riesgo de alucinacion: no aplica directamente al ser un modelo de representacion, pero la calidad de recuperacion depende de la cuantizacion elegida.
- Sesgos conocidos: no disponible en la informacion proporcionada.
- Restricciones de licencia: Apache-2.0, permite uso comercial con atribucion y avisos de licencia (LICENSE, NOTICE).
- El script `wemm_embed.py` asume el token `` con ID 248077 y normalizacion L2 en BF16; cambios en el tokenizador o en el runtime pueden romper la extraccion.
- El modelo base es de Tencent; la conversion GGUF es de Xylolabs y no esta avalada oficialmente por el autor original.

## Enlaces

- Hugging Face (esta conversion): https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Repositorio de assets de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md, accuracy.csv y MANIFEST: referenciados en la model card dentro del repositorio de Hugging Face.
