# Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF

## Resumen

WeMM-Embedding-Omni-0.9B-GGUF es una cuantizacion en formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-0.9B, publicada por Xylolabs para su uso con llama.cpp. El modelo original lo desarrolla Tencent y esta disenado para generar representaciones vectoriales de textos e imagenes en un mismo espacio, lo que permite busqueda y recuperacion cross-modal (texto a imagen, imagen a texto, texto a texto, imagen a imagen). Esta cuantizacion anade un script, `wemm_embed.py`, que implementa el pooling Matryoshka (MRL) en BF16 para obtener embeddings truncables de 64 a 4096 dimensiones.

Su relevancia radica en que permite ejecutar un modelo de embedding multimodal en hardware de consumo mediante llama.cpp, manteniendo una similitud coseno frente al modelo BF16 superior a 0,999 en las cuantizaciones Q6_K y Q8_0. El repositorio incluye un proyector visual en F16 (0,20 GB) para entradas de imagen y cubre textos e imagenes; el audio no esta soportado en esta via de inferencia y requiere el runtime upstream de WeMM-Embedding.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embedding multimodal; solo se indica que es el base tencent/WeMM-Embedding-Omni-0.9B) |
| Parametros totales | 752.145.216 (metadatos del Hub) |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | 8192 tokens (configurado en el ejemplo de llama-server con `-c 8192`) |
| Tipos de cuantizacion | Q8_0-XXL, Q8_0-XL, Q6_K-XL, Q4_K_M-XL, Q8_0, Q5_K_M, Q2_K; mmproj en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj GGUF en F16; pesos base en safetensors en el repo original |

## Arquitectura y entrenamiento

No hay informacion detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO) en la informacion proporcionada. Se sabe que el modelo genera embeddings multimodales texto e imagen con dimensiones configurables mediante Matryoshka Representation Learning (MRL), lo que permite truncar el vector a 64, 256, 1024 o 4096 dimensiones y usar siempre el mismo modelo para distintos compromisos de calidad y almacenamiento.

La cuantizacion GGUF se ha realizado con imatrix (generacion de matrices de importancia para optimizar la cuantizacion) y se mantiene el proyector visual en F16 porque la cuantizacion Q8_0 del proyector introduce deriva en las activaciones visuales por token y degrada la recuperacion cross-modal. El script `wemm_embed.py` lee el estado oculto del token final `` (ID 248077), recorta a las dimensiones solicitadas (64 a 4096), convierte a BF16 y normaliza en L2.

## Capacidades

- Generacion de embeddings de texto y de imagen en un espacio vectorial compartido, con recuperacion cross-modal.
- Embeddings truncables mediante MRL entre 64 y 4096 dimensiones.
- Extraccion de caracteristicas (pipeline `feature-extraction`) en formato GGUF compatible con llama.cpp y servidor compatible con endpoints.
- Uso de imagenes mediante el proyector `WeMM-Embedding-Omni-0.9B-mmproj-F16.gguf` y la marca `LLAMA_MEDIA_MARKER='<__media__>'` en llama-server.
- Pooling de ultimo token (`--pooling last`) integrado con llama-server.
- Multilingue: no hay informacion sobre idiomas soportados.
- No es un modelo generativo de chat; no soporta tool calling, agentes ni razonamiento multi-paso.
- Audio: no soportado en esta cuantizacion (requiere el runtime upstream WeMM-Embedding).

## Casos de uso

- Busqueda de imagenes por texto: indexar embeddings de imagenes con el proyector F16 y consultar con embeddings de texto, obteniendo recuperacion cross-modal en un espacio comun.
- Motor de busqueda semantica de documentos: generar embeddings truncados a 256 o 1024 dimensiones para reducir el tamaño del indice vectorial sin perder calidad significativa (coseno > 0,999 con Q8_0-XXL).
- RAG multimodal sobre corpus mixtos: un pipeline puede indexar textos e imagenes en el mismo indice y recuperar ambos tipos de contenido para un mismo prompt.
- Deduplicacion y agrupamiento de imagenes: calcular distancia coseno entre embeddings visuales para detectar duplicados o clusterizar colecciones en equipos sin GPU de alto rango.
- Clasificacion y enrutamiento de contenido multimedia: usar embeddings como entrada a un clasificador ligero (por ejemplo, regresion logistica o kNN) para etiquetar imagenes o textos en flujos de moderacion y catalogado.
- Sistemas de recomendacion basados en contenido: representar articulos, fotos de producto y consultas de usuario en el mismo espacio para sugerir elementos similares.
- Recherche cientifica y recuperacion de evidencia: la evaluacion en SciFact (nDCG@10 de 0,7727 con Q8_0-XXL) lo hace adecuado para recuperar pasajes de soporte en dominios cientificos.
- Prototipos en portatil o estacion de trabajo sin GPU dedicada: gracias a las cuantizaciones Q4_K_M, Q5_K_M o Q8_0 (0,8 a 1,1 GB) se puede ejecutar llama-server en CPU o en GPU de consumo.

## Benchmarks y rendimiento

La model card publica similitud coseno media frente a BF16 en 2.170 textos (dimensiones 4096, 256 y 64) y resultados en SciFact (300 consultas):

| Cuantizacion | Tamano (bytes) | Coseno 1024 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0-XXL | 1.112.937.728 | 0,99987 | 0,99989 | 0,99992 | 0,7727 | 0,9020 |
| Xylolabs Q8_0-XL | 1.030.362.368 | 0,99982 | 0,99985 | 0,99990 | 0,7710 | 0,9003 |
| Xylolabs Q6_K-XL | 904.843.328 | 0,99934 | 0,99947 | 0,99966 | 0,7670 | 0,8930 |
| Xylolabs Q4_K_M-XL | 848.072.768 | 0,99461 | 0,99579 | 0,99734 | 0,7706 | 0,9003 |
| Xylolabs Q8_0 | 811.574.528 | 0,99958 | 0,99967 | 0,99979 | 0,7694 | 0,8997 |
| Xylolabs Q5_K_M | 577.790.016 | 0,99622 | 0,99709 | 0,99822 | 0,7682 | 0,8936 |
| Xylolabs Q2_K | 422.118.464 | 0,88301 | 0,90772 | 0,94098 | 0,6887 | 0,8172 |

Q2_K se marca como inferior a 4,5 bits por peso y destinada a entornos con memoria muy limitada; su coseno cae a 0,88301 en 1024 dimensiones y el nDCG@10 en SciFact baja a 0,6887.

## Requisitos de hardware

- VRAM estimada: entre ~0,42 GB (Q2_K) y ~1,11 GB (Q8_0-XXL) para los pesos del modelo de texto, mas ~0,20 GB del proyector visual F16 cuando se usan imagenes.
- Cabe en cualquier GPU de consumo actual (por ejemplo, RTX 3060 6 GB, RTX 4060 8 GB, RTX 4090 24 GB) y tambien en CPU, aunque la latencia en CPU sera mayor.
- Para un despliegue ligero en servidor, una GPU de gama media (L4, A10, T4) es suficiente dado el bajo peso.
- Opciones de despliegue: llama.cpp (llama-server recomendado por la model card), integraciones derivadas como Ollama o cualquier runtime compatible con GGUF; el repositorio no indica soporte nativo para vLLM o TGI en esta cuantizacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Modalidades | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF | 752 M | 8.192 tokens | texto e imagen | Apache-2.0 | GGUF, para llama.cpp |
| tencent/WeMM-Embedding-Omni-0.9B | ~0,9 B | no disponible | texto, imagen y audio (runtime upstream) | Apache-2.0 | safetensors, runtime WeMM |
| Otros modelos de embedding multimodal | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa con alternativas concretas no esta disponible en la informacion proporcionada; el principal contraste interno es frente al modelo original en safetensors, que soporta audio con el runtime WeMM, mientras que esta cuantizacion solo cubre texto e imagen.

## Limitaciones y advertencias

- No soporta audio en esta cuantizacion; el audio requiere el runtime upstream de WeMM-Embedding.
- La cuantizacion Q2_K pierde calidad de forma notable (coseno 0,88301 en 1024 dimensiones, nDCG@10 de 0,6887); reservarla para entornos con memoria muy restringida.
- El proyector visual debe mantenerse en F16: cuantizarlo a Q8_0 degrada la recuperacion cross-modal.
- Es un modelo de embedding, no generativo: no admite chat, tool calling ni agentes.
- Los sesgos del modelo base y la calidad multilingue no estan documentados en la informacion disponible.
- En llama-server con imagenes es obligatorio fijar `LLAMA_MEDIA_MARKER='<__media__>'`; no hacerlo hace que las imagenes no se procesen correctamente.
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar `LICENSE` y `NOTICE` del repositorio y del modelo base.
- No hay datos de latencia ni throughput publicados para la cuantizacion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-0.9B
- Guia de ejecucion: https://modelzoo.xylolabs.com/m/wemm-embedding-omni-0.9b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF/blob/main/BENCHMARKS.md
- accuracy.csv: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF/blob/main/accuracy.csv
- MANIFEST: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-0.9B-GGUF/blob/main/MANIFEST
- Repositorio Xylolabs (referencia en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
