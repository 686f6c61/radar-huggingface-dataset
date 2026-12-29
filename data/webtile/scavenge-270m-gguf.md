# webtile/scavenge-270m-GGUF

## Resumen

`webtile/scavenge-270m-GGUF` es la coleccion de cuantizaciones GGUF del modelo de embeddings `webtile/scavenge-270m`, un encoder de 271 millones de parametros especializado en recuperacion de codigo (code retrieval) y extraccion de caracteristicas, derivado de `google/embeddinggemma-2`. Lo publica el usuario `webtile` bajo licencia Apache 2.0 y esta pensado para ejecutarse en `llama.cpp`, Ollama o LM Studio sin necesidad de Python.

El modelo resuelve el problema de indexar y recuperar fragmentos de codigo mediante similitud semantica: genera embeddings de 768 dimensiones con soporte Matryoshka (MRL) truncables a 512, 256 y 128 dimensiones, con una ventana de contexto de 8.192 tokens que permite embeber ficheros de codigo completos en una sola pasada bidireccional. Frente al checkpoint original, esta variante GGUF reduce el peso a 296 MiB en Q8_0 (o 173 MiB en Q4_K_M) manteniendo una similitud coseno de 0,99970 respecto al FP32 de PyTorch.

Su relevancia actual radica en que permite montar un indice de recuperacion de codigo local con latencia baja y sin GPU dedicada, algo util para asistentes de codigo autohospedados, busqueda interna en repositorios y pipelines de RAG sobre documentacion tecnica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder tipo transformer bidireccional (`gemma-embedding2` en llama.cpp), derivado de `google/embeddinggemma-2` |
| Parametros totales | 271.002.648 (271M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 8.192 tokens |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M |
| Idiomas soportados | No disponible (la model card no declara lista de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (convertido con llama.cpp b13335) |
| Dimension de embedding | 768 (MRL: 768, 512, 256, 128) |
| Tamano del repositorio | 3,0 GB |
| Pipeline | `feature-extraction` |
| Descargas / likes | 1.614 descargas / 0 likes |
| Fecha de creacion / actualizacion | 2026-12-15 / 2026-12-28 |

Tabla de cuantizaciones publicada por el autor:

| Fichero | Cuantizacion | Tamano | Coseno medio vs PyTorch FP32 | Coseno corto / 2.554 tokens | Notas |
|---|---|---:|---:|---:|---|
| `scavenge-270m-BF16.gguf` | BF16 | 532 MiB | 0,99998 | 0,99998 / 0,99998 | Referencia sin perdida; evitar F16 en EmbeddingGemma 2 |
| `scavenge-270m-Q8_0.gguf` | Q8_0 | 296 MiB | 0,99970 | 0,99972 / 0,99959 | Recomendada |
| `scavenge-270m-Q6_K.gguf` | Q6_K | 234 MiB | 0,99750 | 0,99759 / 0,99717 | Equilibrio calidad/tamano |
| `scavenge-270m-Q5_K_M.gguf` | Q5_K_M | 203 MiB | 0,99456 | 0,99505 / 0,99257 | Opcion para escritorio/portatil |
| `scavenge-270m-Q4_K_M.gguf` | Q4_K_M | 173 MiB | 0,98325 | 0,98478 / 0,97714 | Descarga de un solo fichero mas pequena |

## Arquitectura y entrenamiento

El modelo base es un encoder bidireccional de 271M de parametros con arquitectura `gemma-embedding2`, identificado por el autor como derivado modificado de `google/embeddinggemma-2`. Produce representaciones de 768 dimensiones con soporte Matryoshka Representation Learning (MRL), de modo que el vector puede truncarse a 512, 256 o 128 dimensiones segun el compromiso entre coste de almacenamiento y calidad de recuperacion. La ventana de contexto es de 8.192 tokens y el procesamiento es bidireccional sobre el codigo de entrada, lo que permite embeber un fichero completo en un unico micro-batch si se configura `-b 8192 -ub 8192`.

La model card de esta variante no detalla el corpus de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron etapas de RLHF o DPO; esa informacion remite a la ficha del modelo base `webtile/scavenge-270m`, que no se ha proporcionado. La unica informacion tecnica verificable de esta conversion es el proceso de cuantizacion con llama.cpp b13335 y la validacion frente al checkpoint float32 de PyTorch mediante `llama-server --embeddings`, con evaluacion sobre consultas cortas de codigo y un fichero de 2.554 tokens. La revision del modelo base es la v2.

## Capacidades

- Generacion de embeddings de texto y codigo para extraccion de caracteristicas (`feature-extraction`).
- Recuperacion de codigo (code retrieval) mediante similitud semantica entre consulta y fragmento.
- Embeddings con truncado Matryoshka a 768, 512, 256 y 128 dimensiones sin reentrenamiento.
- Ventana de contexto de 8.192 tokens, suficiente para ficheros de codigo completos en una pasada bidireccional.
- Prompts con prefijos diferenciados: `task: code retrieval | query: <consulta>` para consultas y `title: none | text: <codigo>` para documentos.
- Servidor compatible con la API `/v1/embeddings` de estilo OpenAI en `llama-server`.
- Exportacion directa a entornos sin Python: `llama.cpp` (b11454+), Ollama y LM Studio.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un modelo de embeddings.

## Casos de uso

- Busqueda semantica dentro de un repositorio: indexar ficheros y funciones con Q8_0 y consultar por lenguaje natural o por descripcion de tarea; los 8.192 tokens de contexto permiten indexar ficheros completos sin trocear en exceso.
- Asistente de codigo autohospedado: como capa de recuperacion previa a un LLM generador, devolviendo los fragmentos relevantes del proyecto con prefijos `query:` y `text:` para alimentar el contexto del generador.
- Deteccion de codigo duplicado o casi duplicado: comparar embeddings truncados a 256 o 128 dimensiones entre ficheros para localizar clones semantica y sintacticamente parecidos.
- Documentacion tecnica y RAG sobre manuales: embeber fragmentos de guias y referencias de API con el formato de documento para responder preguntas sobre una base interna.
- Soporte a revisiones de codigo: recuperar implementaciones existentes de una misma funcionalidad en el repositorio para que el revisor compare patrones y convenciones.
- Deduplicacion y clasificacion de issues o tickets tecnicos: embeber descripciones de incidencias y agrupar por similitud coseno para enrutarlas al equipo adecuado.
- Despliegue en portatiles o entornos sin GPU: con Q4_K_M (173 MiB) o Q5_K_M (203 MiB) es viable embeber lotes pequenos en CPU para herramientas de desarrollador locales.

## Benchmarks y rendimiento

La model card de esta variante GGUF solo publica metricas de fidelidad de la cuantizacion (similitud coseno frente al checkpoint FP32 de PyTorch), reflejadas en la tabla de especificaciones: de 0,99998 en BF16 hasta 0,98325 en Q4_K_M en la media, y de 0,99998 a 0,97714 en el caso de 2.554 tokens.

No se han publicado resultados de benchmarks en la informacion disponible (no hay puntuaciones de tareas como MMLU, HumanEval, GSM8K ni metricas especificas de code retrieval tipo MTEB, que la model card remite al modelo base `webtile/scavenge-270m`).

## Requisitos de hardware

- VRAM/consumo para inferencia (estimado a partir del tamano de los ficheros): Q4_K_M ~173 MiB de pesos, Q5_K_M ~203 MiB, Q6_K ~234 MiB, Q8_0 ~296 MiB, BF16 ~532 MiB; hay que anadir la memoria del contexto de hasta 8.192 tokens y los buffers de `llama-server`.
- GPU recomendadas: al ser un modelo de 271M en formato GGUF, funciona en cualquier GPU compatible con llama.cpp; para cargas de indexacion masivas son adecuadas A100, H100 y L40S, aunque no se publican latencias ni throughput para esas tarjetas.
- Cabe en GPU de consumo: si, en cualquier RTX de gama media o superior (por ejemplo RTX 3060, RTX 4060, RTX 4090), y tambien en CPU moderada con cuantizaciones Q4_K_M o Q5_K_M.
- Opciones de despliegue: `llama.cpp` (b11454+ para el servidor; la conversion se hizo con b13335), Ollama (requiere una version cuyo llama.cpp incluya `gemma-embedding2`) y LM Studio. En `llama-server` conviene lanzar `-hf webtile/scavenge-270m-GGUF:Q8_0 --embeddings -c 8192 -b 8192 -ub 8192` para embeber ficheros largos en un solo lote.
- Latencia y throughput: no disponible; el autor no publica medidas de rendimiento, solo fidelidad de embeddings.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo base `webtile/scavenge-270m` ni de alternativas evaluadas en la misma informacion, por lo que la comparacion cuantitativa de rendimiento no esta disponible. A continuacion se comparan solo caracteristicas estructurales verificables.

| Modelo | Parametros | Contexto | Dimension de embedding | Licencia | Formato de pesos |
|---|---|---|---|---|---|
| `webtile/scavenge-270m-GGUF` (Q8_0) | 271M | 8.192 | 768 (MRL 768/512/256/128) | Apache 2.0 | GGUF |
| `webtile/scavenge-270m` (base, FP32 PyTorch) | 271M | 8.192 | 768 (MRL 768/512/256/128) | Apache 2.0 | PyTorch |
| `google/embeddinggemma-2` (origen declarado) | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion | No disponible en esta informacion |

## Limitaciones y advertencias

- Es un modelo exclusivamente de embeddings: no genera texto ni admite tool calling, agentes o razonamiento; no debe emplearse como sustituto de un LLM en tareas generativas.
- Las metricas publicadas miden fidelidad frente a FP32, no calidad de recuperacion; no hay evidencia publicada de su rendimiento en tareas de code retrieval frente a alternativas.
- El uso de Q4_K_M degrada la similitud coseno media a 0,98325 (y a 0,97714 en el caso de 2.554 tokens); para indices grandes o recuperacion sensible conviene Q8_0 o Q6_K.
- El autor advierte de evitar F16 en EmbeddingGemma 2; la referencia segura es BF16.
- Los prefijos de prompt (`task: code retrieval | query:` y `title: none | text:`) son obligatorios para replicar el comportamiento esperado; su omision puede degradar la calidad de los vectores.
- La cuantizacion solo se ha validado en llama.cpp b13335 con `llama-server --embeddings`; en Ollama depende de que la version incluya `gemma-embedding2`, por lo que versiones antiguas fallaran.
- No se declara lista de idiomas soportados; el entrenamiento documentado en esta ficha se orienta a codigo y consultas, no se puede asumir calidad multilingue en texto natural.
- Licencia Apache 2.0: permite uso comercial, pero al ser un derivado modificado de `google/embeddinggemma-2` deben conservarse `LICENSE` y `NOTICE` y las atribuciones correspondientes.
- No hay datos publicados sobre sesgos, tasa de alucinacion (aplicable solo de forma indirecta a falsos positivos en la recuperacion) ni comportamiento en contextos cercanos a 8.192 tokens fuera del caso de prueba citado.

## Enlaces

- Repositorio Hugging Face de la version cuantizada: https://huggingface.co/webtile/scavenge-270m-GGUF
- Modelo base en Hugging Face: https://huggingface.co/webtile/scavenge-270m
- Modelo de origen declarado: https://huggingface.co/google/embeddinggemma-2
- Descarga directa via Ollama: `ollama pull hf.co/webtile/scavenge-270m-GGUF:Q8_0`
- Descarga directa via llama.cpp: `llama-server -hf webtile/scavenge-270m-GGUF:Q8_0 --embeddings -c 8192 -b 8192 -ub 8192`
