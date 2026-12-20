# Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF

## Resumen

WeMM-Embedding-Omni-35B-A3B-GGUF es una cuantizacion en formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-35B-A3B, publicada por Xylolabs para su uso con llama.cpp. El modelo base es una arquitectura MoE (Mixture of Experts) de 35B parametros totales con aproximadamente 3B activos, disenada para extraer representaciones vectoriales (embeddings) de texto e imagenes, no para generacion de texto. La cuantizacion permite ejecutar un modelo de embeddings de gran escala en hardware mas modesto, manteniendo una alta fidelidad respecto al modelo original en BF16.

La relevancia de esta ficha radica en que ofrece una via practica para desplegar un modelo de embeddings multimodal de 35B en entornos con VRAM limitada, con soporte para Matryoshka Representation Learning (MRL), lo que permite truncar los embeddings a dimensiones tan bajas como 64 sin reentrenar. El repositorio incluye un proyector visual en F16 (0,90 GB) para entradas de imagen, y scripts de utilidad (`wemm_embed.py`) para el pooling y normalizacion de los vectores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts), transformer; modelo base tencent/WeMM-Embedding-Omni-35B-A3B |
| Parametros totales | 34.151.555.712 (~34,15B) |
| Parametros activos | ~3B (segun el sufijo A3B del nombre; dato exacto no disponible) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de uso emplea `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M-XL, IQ4_XS, Q3_K_M (GGUF); proyector visual en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector visual en GGUF F16 |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura MoE de 35B parametros totales y aproximadamente 3B activos, orientado a la extraccion de caracteristicas (pipeline `feature-extraction`). No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

La cuantizacion GGUF realizada por Xylolabs emplea imatrix (matriz de importancia) para preservar la calidad de los embeddings tras la cuantizacion. Una innovacion destacable es el soporte de Matryoshka Representation Learning (MRL): el script `wemm_embed.py` lee el estado oculto crudo del token `` final (ID 248077), lo recorta a la dimension deseada (de 64 a 4096), lo convierte a BF16 y lo normaliza L2 en BF16. El proyector visual se mantiene en F16 porque la cuantizacion Q8_0 introduce deriva en las activaciones visuales por token que perjudica la recuperacion cross-modal.

## Capacidades

- Extraccion de embeddings de texto e imagen (no de audio; el audio requiere el runtime upstream de WeMM-Embedding).
- Soporte de Matryoshka Representation Learning (MRL): dimensiones de embedding truncables de 64 a 4096.
- Recuperacion cross-modal texto-imagen mediante el proyector visual incluido (`WeMM-Embedding-Omni-35B-A3B-mmproj-F16.gguf`).
- Compatibilidad con llama.cpp y llama-server para despliegue local.
- Pooling de tipo "last" sobre el token de embedding final.
- No es un modelo generativo: no soporta generacion de texto, tool calling ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica y recuperacion de documentos: el modelo genera embeddings de alta calidad (cosine 0,997 frente a BF16 en Q4_K_M-XL) que pueden indexarse en bases vectoriales para busqueda por similitud semantica en corpus de texto.
- Recuperacion cross-modal texto-imagen: gracias al proyector visual F16 incluido, permite buscar imagenes a partir de consultas textuales o viceversa, adecuado para catalogos de productos, archivos multimedia o sistemas de recomendacion visual.
- Clasificacion y agrupamiento de contenido: los embeddings de 4096 dimensiones (o truncados a 256/64) sirven para clustering, deduplicacion y clasificacion de textos e imagenes en pipelines de datos.
- Sistemas RAG (Retrieval-Augmented Generation): integrable como componente de recuperacion en arquitecturas RAG, con la ventaja de que el truncado MRL permite ajustar el coste de almacenamiento y la latencia de busqueda segun el caso.
- Deteccion de duplicados y moderacion de contenido: la similitud coseno entre embeddings permite identificar contenido duplicado o casi duplicado en grandes volumenes de texto e imagenes.
- Evaluacion de calidad de recuperacion: el modelo se ha validado en SciFact (nDCG@10 de 0,8402 y Recall@10 de 0,9567 en Q4_K_M-XL), lo que lo hace adecuado para tareas de recuperacion cientifica y verificacion de afirmaciones.

## Benchmarks y rendimiento

Los datos de precision de la cuantizacion respecto al modelo BF16 son los siguientes (similitud coseno media sobre 2.170 textos en dimensiones 4096, 256 y 64, y SciFact con 300 consultas):

| Cuantizacion | Tamano (bytes) | Cosine 2048 | Cosine 256 | Cosine 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q4_K_M-XL | 22.662.696.864 | 0,99723 | 0,99787 | 0,99851 | 0,8402 | 0,9567 |
| Xylolabs IQ4_XS | 18.458.193.824 | 0,99109 | 0,99295 | 0,99518 | 0,8339 | 0,9500 |
| Xylolabs Q3_K_M | 16.545.830.816 | 0,97760 | 0,98294 | 0,98804 | 0,8363 | 0,9533 |

No se han publicado en la informacion disponible resultados de benchmarks del modelo base frente a otros modelos de embeddings (MMLU, MTEB, etc.).

## Requisitos de hardware

- VRAM estimada para inferencia: Q4_K_M-XL ocupa ~22,7 GB; IQ4_XS ~18,5 GB; Q3_K_M ~16,5 GB. A esto hay que sumar el proyector visual F16 (~0,90 GB) si se procesan imagenes.
- GPU recomendadas: para Q4_K_M-XL, una GPU con 24 GB de VRAM (RTX 4090, A5000) o superior; para IQ4_XS y Q3_K_M, GPUs de 20-24 GB. En entornos de servidor, A100 (40/80 GB) o H100 ofrecen margen amplio.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) con Q4_K_M-XL o cuantizaciones menores; en GPUs de 16 GB solo con Q3_K_M y margen ajustado.
- Opciones de despliegue: llama.cpp / llama-server (con flag `--embeddings --pooling last`), y el script `wemm_embed.py` para pooling MRL. Compatible con endpoints.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros modelos de embeddings multimodales. Como referencia estructural, el modelo base tencent/WeMM-Embedding-Omni-35B-A3B comparte arquitectura y licencia Apache-2.0 con esta cuantizacion, pero no se han incluido en la informacion disponible metricas de terceros (por ejemplo, modelos de embeddings como BGE, E5 o CLIP) para establecer una comparativa cuantitativa.

| Modelo | Parametros | Contexto | Licencia | Formato |
|---|---|---|---|---|
| WeMM-Embedding-Omni-35B-A3B-GGUF (este) | ~34,15B (MoE, ~3B activos) | No disponible | Apache-2.0 | GGUF |
| tencent/WeMM-Embedding-Omni-35B-A3B (base) | ~34,15B (MoE) | No disponible | Apache-2.0 | Safetensors (presumible) |
| Otros modelos de embeddings | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No soporta audio: solo texto e imagen; el audio requiere el runtime upstream de WeMM-Embedding.
- No es un modelo generativo: no debe usarse para generacion de texto, razonamiento ni tool calling.
- El proyector visual debe mantenerse en F16; cuantizarlo a Q8_0 degrada la recuperacion cross-modal.
- Las cuantizaciones por debajo de 4,5 bpw (como Q3_K_M) estan pensadas para entornos con memoria limitada y presentan mayor deriva respecto a BF16 (cosine 0,97760 en 2048 dimensiones frente a 0,99723 de Q4_K_M-XL).
- Riesgo de alucinacion: no aplica directamente al ser un modelo de embeddings, pero la calidad de recuperacion depende de la cuantizacion elegida.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; consultar `LICENSE` y `NOTICE` del repositorio.
- El contexto maximo no esta documentado en la informacion disponible; el ejemplo de uso emplea 8192 tokens.
- Los idiomas soportados no estan documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-35B-A3B
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/wemm-embedding-omni-35b-a3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF/blob/main/BENCHMARKS.md
- accuracy.csv: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-35B-A3B-GGUF/blob/main/accuracy.csv
