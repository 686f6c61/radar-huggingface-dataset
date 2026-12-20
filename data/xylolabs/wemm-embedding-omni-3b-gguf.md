# Xylolabs/WeMM-Embedding-Omni-3B-GGUF

## Resumen

WeMM-Embedding-Omni-3B-GGUF es la conversion a formato GGUF del modelo de embeddings multimodales tencent/WeMM-Embedding-Omni-3B, realizada por Xylolabs para su uso con llama.cpp. El modelo original, desarrollado por Tencent, genera representaciones vectoriales (embeddings) a partir de entradas de texto e imagen, lo que permite tareas de recuperacion, busqueda semantica y similitud entre modalidades dentro de un unico espacio vectorial.

La conversion esta orientada a despliegues ligeros y portables: incluye pesos cuantizados en multiples niveles (desde Q2_K hasta Q8_0-XXL) y un proyector visual separado en F16 (`WeMM-Embedding-Omni-3B-mmproj-F16.gguf`, 0,67 GB) para la entrada de imagenes. Soporta Matryoshka Representation Learning (MRL), lo que permite truncar los embeddings a dimensiones de 64 a 4096 sin reentrenar, y se distribuye bajo licencia Apache-2.0.

Con 1.881.329.472 parametros en los pesos completos y un tamano de repositorio de 13,7 GB, es una alternativa practica para sistemas de recuperacion multimodal que necesitan ejecutarse en hardware modesto o en entornos sin GPU dedicada, manteniendo una fidelidad numerica muy alta respecto al modelo BF16 original en las cuantizaciones de 5 bits o superiores.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de embeddings multimodal; el modelo base es tencent/WeMM-Embedding-Omni-3B) |
| Parametros totales | 1.881.329.472 |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | 8192 tokens (segun el ejemplo de uso con `-c 8192`) |
| Tipos de cuantizacion | Q2_K, Q4_K_M-XL, Q5_K_M, Q6_K, Q8_0, Q8_0-XL, Q8_0-XXL (con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con proyector multimodal mmproj en F16) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base tencent/WeMM-Embedding-Omni-3B (tipo de transformer, datos de entrenamiento, numero de tokens o si se aplico RLHF/DPO). Lo que si se documenta es que se trata de un modelo de embeddings multimodales con soporte de Matryoshka Representation Learning (MRL), lo que permite extraer representaciones de dimensiones variables (64 a 4096) a partir de un unico espacio latente.

La conversion a GGUF realizada por Xylolabs emplea cuantizacion con imatrix y mantiene el proyector visual en F16 de forma deliberada: segun la model card, la cuantizacion Q8_0 del proyector introduce deriva en las activaciones visuales por token que perjudica la recuperacion cross-modal. El script `wemm_embed.py` extrae el estado oculto crudo del token final `` (ID 248077), recorta a la dimension solicitada, convierte a BF16 y normaliza L2 en BF16, reproduciendo el comportamiento del modelo original.

## Capacidades

- Generacion de embeddings de texto con dimensiones configurables de 64 a 4096 (MRL).
- Generacion de embeddings de imagen mediante el proyector multimodal F16.
- Recuperacion cross-modal texto-imagen (el ejemplo de la model card consulta "Which recording contains people talking?").
- Busqueda semantica y similitud coseno sobre corpus de documentos.
- Evaluacion de recuperacion tipo SciFact (nDCG@10 y Recall@10).
- Compatible con `llama-server` y `llama.cpp` con `--embeddings --pooling last`.
- Soporte de marcador de media (`LLAMA_MEDIA_MARKER='<__media__>'`) para pasar imagenes a `llama-server`.
- No soporta audio: la model card indica que el audio requiere el runtime upstream de WeMM-Embedding.
- No es un modelo generativo: no produce texto, solo representaciones vectoriales (pipeline `feature-extraction`).

## Casos de uso

- Busqueda semantica de documentos: el modelo indexa un corpus en embeddings de 256 o 4096 dimensiones y responde consultas por similitud coseno; su contexto de 8192 tokens permite trocear documentos largos sin perder coherencia.
- Recuperacion multimodal texto-imagen: con el proyector mmproj F16 se pueden indexar imagenes y consultarlas mediante descripciones textuales, util en catalogos de producto o archivos fotograficos.
- RAG (generacion aumentada por recuperacion): sirve como componente de recuperacion en pipelines RAG que luego pasan los fragmentos a un LLM generativo, reduciendo el coste frente a usar un modelo de embeddings propietario.
- Deduplicacion y agrupacion de contenido: los embeddings de 64 dimensiones (MRL) permiten clustering rapido de articulos, tickets o imagenes para detectar duplicados.
- Filtrado de moderacion o clasificacion semantica: embeddings de baja dimension (64-256) alimentan clasificadores ligeros para etiquetar contenido sin coste de inferencia elevado.
- Despliegue en entornos con memoria limitada: la cuantizacion Q2_K (968 MB) cabe en equipos sin GPU dedicada y mantiene una similitud coseno de 0,919-0,958 respecto a BF16, adecuada para prototipos y pruebas.
- Evaluacion de recuperacion cientifica: los resultados de SciFact (nDCG@10 ~0,79-0,80 en cuantizaciones de 5 bits o superiores) permiten usarlo en tareas de recuperacion de evidencia en dominios biomedicos.

## Benchmarks y rendimiento

La model card proporciona metricas de fidelidad frente al modelo BF16 original (similitud coseno media sobre 2.170 textos en dimensiones 4096, 256 y 64, y SciFact con 300 consultas):

| Cuantizacion | Tamano (bytes) | Coseno 2048 | Coseno 256 | Coseno 64 | SciFact nDCG@10 | SciFact Recall@10 |
|---|---:|---:|---:|---:|---:|---:|
| Q8_0-XXL | 2.732.171.392 | 0,99988 | 0,99991 | 0,99994 | 0,7976 | 0,9103 |
| Q8_0-XL | 2.449.055.872 | 0,99982 | 0,99987 | 0,99991 | 0,7987 | 0,9110 |
| Q8_0 | 2.011.480.192 | 0,99964 | 0,99973 | 0,99983 | 0,7974 | 0,9110 |
| Q4_K_M-XL | 1.911.952.928 | 0,99611 | 0,99697 | 0,99803 | 0,7974 | 0,9077 |
| Q6_K | 1.555.978.784 | 0,99882 | 0,99914 | 0,99945 | 0,7942 | 0,9097 |
| Q5_K_M | 1.410.709.024 | 0,99732 | 0,99803 | 0,99875 | 0,7988 | 0,9097 |
| Q2_K | 968.130.080 | 0,91915 | 0,93684 | 0,95775 | 0,7591 | 0,8819 |

Nota de la model card: las cuantizaciones por debajo de 4,5 bpw estan pensadas para entornos con memoria limitada. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) porque el modelo no es generativo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~1 GB (Q2_K, 968 MB) y ~2,7 GB (Q8_0-XXL, 2,73 GB) para los pesos de texto; anadir 0,67 GB del proyector mmproj F16 si se procesan imagenes.
- GPU recomendadas: cualquier GPU consumer con 4-8 GB de VRAM es suficiente para las cuantizaciones superiores; en entornos de servidor, A100, H100 o L40S no son necesarias pero funcionan.
- Cabe en GPU consumer: si, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4090, e incluso en iGPU con memoria unificada para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (`llama-server` con `--embeddings --pooling last -ngl 99 -c 8192`), Ollama (formato GGUF compatible), y cualquier runtime compatible con GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| WeMM-Embedding-Omni-3B-GGUF (este) | 1.881.329.472 | 8192 | Apache-2.0 | GGUF | Multimodal texto+imagen, MRL 64-4096 |
| tencent/WeMM-Embedding-Omni-3B | no disponible | no disponible | Apache-2.0 | safetensors (BF16) | Modelo base original, mismo pipeline |
| Alternativas de embeddings multimodales | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- No soporta audio: la model card indica explicitamente que el audio requiere el runtime upstream de WeMM-Embedding.
- El proyector visual debe mantenerse en F16; cuantizarlo a Q8_0 degrada la recuperacion cross-modal.
- El modelo es de extraccion de caracteristicas, no generativo: no produce texto ni responde preguntas directamente.
- Las cuantizaciones Q2_K presentan una caida notable de fidelidad (coseno 0,919 en 2048 dims) y no se recomiendan para produccion.
- La model card no documenta sesgos, idiomas soportados ni riesgos de alucinacion (no aplica al no ser generativo).
- La licencia Apache-2.0 permite uso comercial, pero conviene revisar el NOTICE adjunto y las condiciones del modelo base.
- El contexto de 8192 tokens limita el tamano de los documentos indexados por fragmento; para documentos mas largos habra que trocear.
- Requiere configurar `LLAMA_MEDIA_MARKER='<__media__>'` al pasar imagenes a `llama-server`, un detalle de integracion que puede pasar desapercibido.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-3B-GGUF
- Modelo base: https://huggingface.co/tencent/WeMM-Embedding-Omni-3B
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/wemm-embedding-omni-3b-gguf/
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-3B-GGUF/blob/main/BENCHMARKS.md
- accuracy.csv: https://huggingface.co/Xylolabs/WeMM-Embedding-Omni-3B-GGUF/blob/main/accuracy.csv
