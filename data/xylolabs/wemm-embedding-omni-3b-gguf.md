# Xylolabs/WeMM-Embedding-Omni-3B-GGUF

## Resumen

WeMM-Embedding-Omni-3B-GGUF es la conversion a formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-3B, publicada por Xylolabs para su uso con llama.cpp. Se trata de un modelo de extraccion de caracteristicas (pipeline `feature-extraction`) que genera embeddings de texto e imagen, con soporte de Matryoshka Representation Learning (MRL) para truncar la dimension del vector entre 64 y 4096 sin reentrenar.

La relevancia de esta ficha radica en que permite ejecutar un modelo multimodal de embeddings de aproximadamente 1.880 millones de parametros en infraestructura local mediante llama-server, con un proyector de vision separado en F16 (0,67 GB) para entradas de imagen. La model card incluye datos de fidelidad frente a BF16 (similitud coseno por encima de 0,999 en Q8_0) y resultados de recuperacion en SciFact, lo que facilita evaluar el compromiso entre tamano y calidad antes de desplegarlo.

La licencia Apache-2.0, heredada del modelo base de Tencent, permite uso comercial. El repositorio ocupa 13,7 GB e incluye multiples cuantizaciones (Q2_K hasta Q8_0-XXL), con 4.509 descargas registradas en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (modelo base tencent/WeMM-Embedding-Omni-3B; cuantizado en GGUF para llama.cpp) |
| Parametros totales | 1.881.329.472 |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 8192 tokens (valor usado en el ejemplo de llama-server con `-c 8192`) |
| Tipos de cuantizacion | Q2_K, Q5_K_M, Q6_K, Q4_K_M-XL, Q8_0, Q8_0-XL, Q8_0-XXL; proyector de vision en F16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal en GGUF F16 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base mas alla de su naturaleza de modelo de embeddings multimodales con soporte MRL. La conversion a GGUF mantiene el token de embedding final (ID 248077), cuya hidden state se extrae, se recorta a la dimension deseada (64 a 4096), se convierte a BF16 y se normaliza L2 en BF16. El ejemplo de despliegue utiliza pooling `last` sobre el ultimo token.

El componente de vision se distribuye como `WeMM-Embedding-Omni-3B-mmproj-F16.gguf` (0,67 GB) y se mantiene en F16 deliberadamente: segun la model card, la cuantizacion Q8_0 del proyector introduce deriva en las activaciones visuales por token que degrada la recuperacion cross-modal. No se dispone de datos sobre volumen de entrenamiento, composicion del dataset ni si se aplico RLHF o DPO. La cuantizacion emplea `imatrix` segun las etiquetas del Hub. El soporte de audio no esta incluido: solo texto e imagen.

## Capacidades

- Generacion de embeddings de texto con dimension configurable (64 a 4096) mediante truncado MRL.
- Generacion de embeddings de imagen mediante el proyector F16 (`--mmproj`).
- Recuperacion cross-modal texto-imagen y busqueda semantica.
- Pooling `last` sobre el token `` final (ID 248077).
- Compatible con `llama-server --embeddings` y con el script auxiliar `wemm_embed.py`.
- Uso con marcador de medio `LLAMA_MEDIA_MARKER='<__media__>'` al pasar imagenes a llama-server.
- Sin soporte de audio (requiere el runtime upstream de WeMM-Embedding).
- Sin capacidades de generacion de texto, razonamiento, codigo ni tool calling (es un modelo de extraccion de caracteristicas).

## Casos de uso

- Busqueda semantica en local: desplegar llama-server con `--embeddings --pooling last` y consultar `wemm_embed.py` para indexar y recuperar documentos por similitud coseno, con dimensiones reducidas (256) en Q8_0 y fidelidad superior a 0,999 frente a BF16.
- Recuperacion aumentada (RAG) en entornos sin GPU de datacenter: usar las cuantizaciones Q5_K_M o Q6_K (1,4 y 1,5 GB) para construir un indice vectorial de bajo consumo manteniendo Recall@10 de 0,9097 en SciFact.
- Recuperacion cross-modal imagen-texto: combinar el modelo GGUF con el proyector F16 para buscar fotos a partir de descripciones textuales o viceversa, evitando la perdida de calidad que produce cuantizar el proyector.
- Clasificacion zero-shot mediante embeddings: generar vectores de consulta y prototipos de clase, y asignar etiquetas por similitud coseno sin entrenamiento adicional.
- Deduplicacion y agrupacion de contenido multimedia: calcular embeddings de imagenes y textos para detectar duplicados o clusters tematicos en pipelines de curaduria de datos.
- Filtrado de modulos de memoria en agentes: usar el modelo como recuperador de contexto en aplicaciones de agentes que necesitan seleccionar fragmentos relevantes antes de invocar a un LLM generativo.
- Evaluacion de calidad de cuantizacion: emplear la tabla comparativa incluida y `accuracy.csv` para elegir el punto de operacion (Q2_K para memoria limitada, Q8_0-XXL para maxima fidelidad) segun los requisitos de un pipeline de recuperacion.
- Despliegue en entornos con memoria restringida: Q2_K ocupa aproximadamente 968 MB, adecuado para dispositivos edge, aunque con cosine de 0,919 a 2048 dimensiones y nDCG@10 de 0,7591 en SciFact.

## Benchmarks y rendimiento

Los datos disponibles corresponden a calidad de cuantizacion frente a BF16 y a recuperacion en SciFact (300 consultas). No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

| Cuantizacion | Tamano (bytes) | Cosine 2048 | Cosine 256 | Cosine 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Xylolabs Q8_0-XXL | 2.732.171.392 | 0,99988 | 0,99991 | 0,99994 | 0,7976 | 0,9103 |
| Xylolabs Q8_0-XL | 2.449.055.872 | 0,99982 | 0,99987 | 0,99991 | 0,7987 | 0,9110 |
| Xylolabs Q8_0 | 2.011.480.192 | 0,99964 | 0,99973 | 0,99983 | 0,7974 | 0,9110 |
| Xylolabs Q4_K_M-XL | 1.911.952.928 | 0,99611 | 0,99697 | 0,99803 | 0,7974 | 0,9077 |
| Xylolabs Q6_K | 1.555.978.784 | 0,99882 | 0,99914 | 0,99945 | 0,7942 | 0,9097 |
| Xylolabs Q5_K_M | 1.410.709.024 | 0,99732 | 0,99803 | 0,99875 | 0,7988 | 0,9097 |
| Xylolabs Q2_K | 968.130.080 | 0,91915 | 0,93684 | 0,95775 | 0,7591 | 0,8819 |

La nota de la model card indica que Q2_K esta por debajo de 4,5 bpw y se destina a configuraciones con memoria limitada.

## Requisitos de hardware

- VRAM estimada: entre aproximadamente 0,97 GB (Q2_K) y 2,73 GB (Q8_0-XXL) solo para los pesos; sumar alrededor de 0,67 GB del proyector F16 si se procesan imagenes y la memoria de activaciones y KV cache segun el contexto.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM puede ejecutar las variantes Q5_K_M o Q6_K; Q8_0-XXL con proyector requiere en torno a 3,5-4 GB. GPUs de datacenter como A100 o H100 no son necesarias para el tamano del modelo.
- Cabe en GPU de consumo: si, incluidas RTX 3060 (12 GB), RTX 4060, RTX 4090 y GPUs integradas con suficiente memoria unificada; la opcion de descarga completa a CPU via `-ngl` es viable.
- Opciones de despliegue: llama.cpp (`llama-server` con `--embeddings --pooling last`), GGUF compatible con el ecosistema llama.cpp; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput: no disponibles. El ejemplo limita el contexto a 8192 tokens con `-ngl 99` para descargar todas las capas en GPU.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos de embeddings en la informacion proporcionada. La siguiente tabla recoge los unicos puntos de comparacion internos del propio repositorio (variantes de cuantizacion del mismo modelo).

| Modelo / variante | Parametros | Contexto | Rendimiento (SciFact Recall@10) | Licencia | Disponibilidad |
|---|---|---|---|---:|---|
| WeMM-Embedding-Omni-3B-GGUF Q8_0-XXL | 1.881.329.472 | 8192 | 0,9103 | Apache-2.0 | Hugging Face (Xylolabs) |
| WeMM-Embedding-Omni-3B-GGUF Q5_K_M | 1.881.329.472 | 8192 | 0,9097 | Apache-2.0 | Hugging Face (Xylolabs) |
| WeMM-Embedding-Omni-3B-GGUF Q2_K | 1.881.329.472 | 8192 | 0,8819 | Apache-2.0 | Hugging Face (Xylolabs) |
| Otras alternativas de la misma categoria | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sin soporte de audio: la model card indica explicitamente que solo se cubren embeddings de texto e imagen, y que el audio requiere el runtime upstream de WeMM-Embedding.
- El proyector de vision no debe cuantizarse en Q8_0: la deriva en las activaciones visuales por token perjudica la recuperacion cross-modal segun la model card.
- Quality degradation notable en Q2_K: cosine baja a 0,919 en 2048 dimensiones y SciFact Recall@10 cae a 0,8819, por lo que no es recomendable para tareas sensibles a la calidad.
- El ejemplo de despliegue requiere pasar `LLAMA_MEDIA_MARKER='<__media__>'` al enviar imagenes a llama-server; omitirlo puede impedir el procesamiento correcto de medios.
- La extraccion del vector requiere usar el script `wemm_embed.py` con la hidden state del token `` (ID 248077); no es un modelo de generacion y no acepta prompts convencionales.
- Idiomas soportados no documentados en el Hub ni en la model card.
- Riesgo de sesgos y alucinacion: no documentado especificamente para este modelo; al ser un modelo de embeddings, el riesgo se manifiesta en sesgos de recuperacion y en falsos positivos por similitud coseno.
- La longitud de contexto de 8192 proviene del ejemplo de despliegue, no de una especificacion formal del modelo base.
- Licencia Apache-2.0 permite uso comercial, pero conviene revisar `NOTICE` y la licencia del modelo base de Tencent antes de redistribuir.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-3B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B
- Model Zoo run guide: https://modelzoo.xylolabs.com/m/wemm-embedding-omni-3b-gguf/
- llama.cpp (ggml-org): https://github.com/ggml-org/llama.cpp
- Repositorio de assets y herramientas de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tabla de benchmarks: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-3B-GGUF/blob/main/BENCHMARKS.md
- CSV de precision: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-3B-GGUF/blob/main/accuracy.csv
