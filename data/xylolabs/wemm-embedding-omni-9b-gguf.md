# Xylolabs/WeMM-Embedding-Omni-9B-GGUF

## Resumen

WeMM-Embedding-Omni-9B-GGUF es la version cuantizada en formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-9B, publicada por Xylolabs. Se trata de un modelo de extraccion de caracteristicas (feature-extraction) disenado para generar representaciones vectoriales de textos e imagenes en un espacio compartido, lo que permite busqueda semantica y recuperacion cross-modal (texto a imagen, imagen a texto, texto a texto).

El modelo cuenta con aproximadamente 7.935 millones de parametros en los pesos completos y soporta Matryoshka Representation Learning (MRL), es decir, embeddings truncables a dimensiones arbitrarias entre 64 y 4096 sin reentrenamiento. Esta publicacion anade pesos GGUF optimizados con imatrix para su uso en llama.cpp, junto con un proyector visual en F16 (mmproj, 0,92 GB) y un script auxiliar `wemm_embed.py` para el pooling de prefijos BF16.

Su relevancia radica en que ofrece una alternativa ejecutable en local (llama.cpp) para pipelines RAG y busqueda multimodal, con cuantizaciones desde Q2_K hasta Q8_0-XL y datos de fidelidad frente al modelo BF16 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings multimodal basado en transformer; detalles arquitectonicos del modelo base no especificados en la model card) |
| Parametros totales | 7.935.693.312 (pesos completos, metadatos Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 8192 tokens (valor usado en el ejemplo de llama-server) |
| Tipos de cuantizacion | Q8_0-XL, Q8_0, Q6_K, Q5_K_M, Q4_K_M, Q3_K_M, IQ3_M, Q2_K; proyector visual en F16 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp), con mmproj F16 separado para imagenes |

## Arquitectura y entrenamiento

La model card de esta publicacion no describe la arquitectura interna ni el proceso de entrenamiento del modelo base tencent/WeMM-Embedding-Omni-9B. Se sabe que es un modelo de embeddings multimodales con soporte de Matryoshka Representation Learning (MRL), que permite truncar el vector de salida a dimensiones entre 64 y 4096, y que produce embeddings en un espacio compartido para texto e imagen. La parte de audio no esta soportada en esta distribucion GGUF y requiere el runtime upstream de WeMM-Embedding.

El trabajo de Xylolabs se centra en la cuantizacion: pesos GGUF generados con imatrix (importancia matricial) para llama.cpp, y un script `wemm_embed.py` que lee el estado oculto crudo del token `` final (ID 248077), recorta a la dimension solicitada, convierte a BF16 y normaliza L2 en BF16. El proyector visual se mantiene en F16 deliberadamente, ya que la cuantizacion Q8_0 introduce deriva en las activaciones visuales por token que degrada la recuperacion cross-modal. No se indican datos sobre el numero de tokens de entrenamiento, composicion del dataset ni si hubo RLHF/DPO.

## Capacidades

- Generacion de embeddings de texto e imagen en un espacio vectorial compartido.
- Recuperacion cross-modal: texto a imagen (I2C/C2I) y texto a texto.
- Matryoshka Representation Learning: truncado del embedding a dimensiones entre 64 y 4096.
- Busqueda semantica y similitud coseno para pipelines RAG.
- Extraccion de caracteristicas (pipeline feature-extraction) compatible con endpoints.
- Soporte de entrada de imagenes mediante proyector mmproj F16 (marcador `<__media__>` en llama-server).
- No soporta audio en esta distribucion GGUF.
- No es un modelo generativo: no realiza tool calling, agentes ni razonamiento multi-paso.

## Casos de uso

- Busqueda semantica en documentacion tecnica: indexar articulos y consultar por similitud coseno usando embeddings de 256 o 64 dimensiones (MRL) para reducir memoria y latencia en el indice.
- Recuperacion multimodal en catalogos de producto: generar embeddings de imagenes y descripciones textuales en el mismo espacio para busqueda "texto a imagen" y "imagen a texto" con llama.cpp en local.
- RAG sobre corpus cientifico: la model card reporta evaluacion en SciFact (nDCG@10 en torno a 0,80), lo que lo hace adecuado para recuperacion de evidencia en dominios cientificos.
- Deduplicacion y clustering de contenidos: embeddings truncados a 64 dimensiones permiten agrupar documentos o imagenes con coste reducido en almacenamiento y comparacion.
- Filtrado de imagenes por contenido: usar el proyector visual para clasificar o recuperar imagenes por consulta textual (por ejemplo, "grabaciones con personas hablando").
- Despliegue en entornos con memoria limitada: las cuantizaciones Q3_K_M, IQ3_M y Q2_K (por debajo de 4,5 bpw) permiten ejecutar el modelo en equipos con poca VRAM o RAM, a costa de menor fidelidad.
- Sistemas de recomendacion basados en similitud: comparar embeddings de usuario y de item en el mismo espacio vectorial.

## Benchmarks y rendimiento

La model card publica fidelidad frente al modelo BF16 original (similitud coseno media sobre 2.170 textos en dimensiones 4096, 256 y 64, y SciFact con 300 consultas):

| Cuantizacion | Tamano (bytes) | Coseno 4096 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0-XL | 11.345.722.176 | 0,99986 | 0,99990 | 0,99994 | 0,8053 | 0,9310 |
| Xylolabs Q8_0 | 8.445.754.176 | 0,99963 | 0,99975 | 0,99985 | 0,8040 | 0,9277 |
| Xylolabs Q6_K | 6.524.085.696 | 0,99915 | 0,99942 | 0,99966 | 0,8062 | 0,9310 |
| Xylolabs Q5_K_M | 5.767.882.176 | 0,99833 | 0,99888 | 0,99937 | 0,8056 | 0,9260 |
| Xylolabs Q4_K_M | 5.485.995.456 | 0,99702 | 0,99793 | 0,99879 | 0,8020 | 0,9277 |
| Xylolabs Q3_K_M* | 4.185.662.912 | 0,97987 | 0,98607 | 0,99159 | 0,8031 | 0,9320 |
| Xylolabs IQ3_M* | 3.977.520.576 | 0,97970 | 0,98641 | 0,99222 | 0,8001 | 0,9327 |
| Xylolabs Q2_K* | 3.492.701.632 | 0,95193 | 0,96739 | 0,98119 | 0,8334 | 0,9367 |

(*) Por debajo de 4,5 bpw; pensadas para configuraciones con memoria limitada.

En imagenes (300 imagenes de Flickr30k, Q8_0 + mmproj-F16): similitud coseno media frente a BF16 de 0,99774, con I2C R@1 del 98,0 % y C2I R@1 del 99,0 %. No se reportan resultados de benchmarks generativos (MMLU, HumanEval, GSM8K), ya que el modelo no es generativo.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q8_0-XL ~11,3 GB; Q8_0 ~8,4 GB; Q6_K ~6,5 GB; Q5_K_M ~5,8 GB; Q4_K_M ~5,5 GB; Q3_K_M ~4,2 GB; IQ3_M ~4,0 GB; Q2_K ~3,5 GB. Anadir ~0,92 GB para el proyector visual F16 si se procesan imagenes.
- GPU recomendadas: A100, H100 o L40S para despliegues de alta concurrencia; RTX 4090 (24 GB) para Q8_0-XL con margen amplio; RTX 3090/4080 (16-24 GB) para Q6_K o Q8_0.
- Cabe en GPU de consumo: si, desde Q4_K_M hacia abajo en GPUs de 8-12 GB (por ejemplo RTX 4070 o RTX 3060 12 GB); Q2_K y Q3_K_M permiten incluso GPUs de 6-8 GB.
- Opciones de despliegue: llama.cpp (`llama-server` con `--embeddings --pooling last -ngl 99 -c 8192` y `--mmproj` para imagenes), y el script `wemm_embed.py` para extraer y normalizar embeddings. Compatible con endpoints (tag `endpoints_compatible`).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-9B-GGUF (esta ficha) | ~7,9 B | 8192 | Embedding multimodal (texto+imagen) | Apache-2.0 | Hugging Face (GGUF, llama.cpp) |
| tencent/WeMM-Embedding-Omni-9B (base) | ~7,9 B | no disponible | Embedding multimodal (texto+imagen+audio) | Apache-2.0 | Hugging Face (pesos originales) |
| Alternativas de embedding multimodal de ~8-9 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos con otros modelos de embedding multimodal en la informacion proporcionada. La comparacion directa mas relevante es con el modelo base tencent/WeMM-Embedding-Omni-9B, del que esta publicacion es una conversion GGUF con perdida de fidelidad controlada (medida en las tablas de similitud coseno y SciFact).

## Limitaciones y advertencias

- No soporta audio: la entrada de audio requiere el runtime upstream de WeMM-Embedding, no incluido en esta distribucion GGUF.
- El proyector visual debe mantenerse en F16; cuantizarlo en Q8_0 degrada la recuperacion cross-modal por deriva en las activaciones visuales.
- Las cuantizaciones por debajo de 4,5 bpw (Q3_K_M, IQ3_M, Q2_K) reducen la similitud coseno frente a BF16 hasta ~0,95 en 4096 dimensiones, aunque el rendimiento en SciFact se mantiene; usarlas solo en entornos con memoria muy limitada.
- No es un modelo generativo: no produce texto, no soporta tool calling ni razonamiento multi-paso; su unico uso es la extraccion de embeddings.
- Riesgo de alucinacion no aplica en el sentido generativo, pero la recuperacion puede devolver resultados poco relevantes si los embeddings se truncan demasiado o si el dominio esta fuera de la distribucion de entrenamiento.
- Idiomas soportados no disponibles en la model card; no se garantiza cobertura multilingue.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero se deben conservar `LICENSE` y `NOTICE` del repositorio.
- El modelo base tiene ~7,9 B de parametros; el repo ocupa 50,2 GB por incluir todas las cuantizaciones.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-9B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/wemm-embedding-omni-9b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- BENCHMARKS.md: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF/blob/main/BENCHMARKS.md
- accuracy.csv: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF/blob/main/accuracy.csv
- MANIFEST: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-9B-GGUF/blob/main/MANIFEST
