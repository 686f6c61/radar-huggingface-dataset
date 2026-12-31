# Xylolabs/Ornith-1.5-9B-GGUF

## Resumen

Ornith-1.5-9B-GGUF es la version cuantizada en formato GGUF del modelo Ornith-1.5-9B, publicada por Xylolabs para su uso con llama.cpp. El modelo base, desarrollado por ornith-ai, es un transformer denso de 9B parametros disenado para despliegue eficiente en una sola GPU; esta distribucion ofrece pesos desde IQ1_S hasta Q8_0, permitiendo ejecutarlo desde 2,74 GB hasta 9,79 GB de memoria.

El modelo base tiene 8.953.803.264 parametros (aproximadamente 8,95B) y se distribuye bajo licencia MIT con SDK de llama.cpp, con compatibilidad con endpoints y plantilla de chat propia. Su relevancia radica en combinar un tamano de 9B con una amplia gama de cuantizaciones documentadas con metricas de divergencia KL frente a BF16, lo que facilita seleccionar el equilibrio precision-memoria segun el hardware disponible.

La ficha original no proporciona datos sobre ventriculo de contexto, idiomas soportados, arquitectura interna detallada ni benchmarks de tarea (MMLU, HumanEval, etc.), por lo que esos apartados se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (segun descripcion del modelo base: modelo denso de 9B) |
| Parametros totales | 8.953.803.264 (8,95B) |
| Parametros activos | No disponible (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF: IQ1_S, IQ2_XXS, IQ1_M, IQ2_XS, IQ2_S, IQ2_M, IQ3_XXS, Q2_K, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, IQ4_NL, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (safetensors solo en el modelo base ornith-ai/Ornith-1.5-9B) |

## Arquitectura y entrenamiento

La informacion disponible indica que el modelo base Ornith-1.5-9B es un modelo denso de 9B parametros orientado a despliegue eficiente en una sola GPU. No se han publicado en la documentacion proporcionada detalles sobre la arquitectura interna (capas, atencion, GQA, ventana de contexto), la composicion del dataset de entrenamiento, el numero de tokens procesados ni si se aplicaron tecnicas de RLHF, DPO u otras fases de alineamiento.

La innovacion destacable de esta distribucion reside en el esquema de cuantizacion: los archivos se generan con llama.cpp y varios de ellos incorporan matrices de importancia (imatrix), segun los tags del repositorio. La model card incluye una tabla de precision frente a BF16 medida en NVIDIA H200 usando WikiText-2, texto en prosa reservado y chat, con metricas de divergencia KL y top-1 accuracy. El 31 de diciembre de 2026 se reconstruyeron IQ4_NL, Q4_K_S, IQ2_XXS e IQ1_M con la plantilla de chat independiente de Ornith.

## Capacidades

- Generacion de texto conversacional y de proposito general (pipeline text-generation, tag conversational).
- Compatibilidad con llama.cpp: ejecutable via `llama-cli` e integrable en servidores llama.cpp.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Uso de plantilla de chat propia del modelo base (mencionada en el changelog).
- No se documentan capacidades especificas de razonamiento, codigo, matematicas, vision, audio, tool calling, agentes ni modo thinking en la informacion disponible; por tanto, no pueden confirmarse desde esta ficha.
- Soporte multilingue: no disponible.

## Casos de uso

- Despliegue en portatiles y equipos de escritorio con GPU de consumo: la version Q4_K_M (5,78 GB) o IQ4_XS (5,33 GB) permite ejecutar un modelo de 9B en tarjetas con 8 GB de VRAM o en CPU con RAM suficiente mediante llama.cpp.
- Inferencia en servidores con VRAM limitada: las cuantizaciones IQ2_XXS, IQ1_M, IQ2_XS, IQ2_S e IQ2_M (entre 2,81 y 3,61 GB) habilitan ejecucion en GPUs de 4 GB, con precision top-1 documentada entre 70,24% y 77,05% en la evaluacion de los autores.
- Asistentes conversacionales ligeros: el modelo incluye plantilla de chat propia y esta orientado a generacion de texto, por lo que puede integrarse en aplicaciones de chat single-turno y multi-turno con llama.cpp como backend.
- Prototipado de pipelines de IA generativa: la disponibilidad de 18 cuantizaciones con metricas de divergencia KL frente a BF16 permite comparar el impacto de la cuantizacion en calidad antes de decidir el despliegue.
- Generacion de texto en entornos embebidos o de bajo consumo: los archivos de 2,74-3,91 GB (IQ1_S a Q2_K) estan marcados explicitamente como "intended for memory-limited setups".
- Servicios de inferencia compatibles con endpoints: el tag endpoints_compatible indica uso en servidores que exponen una API compatible, util para integrar con aplicaciones existentes.

## Benchmarks y rendimiento

Los unicos datos publicados en la informacion disponible son las metricas de cuantizacion de los autores (H200, llama.cpp, comparacion frente a BF16). Se presentan a continuacion con tamano, KL y top-1 accuracy:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 | Chat KL |
|---|---:|---:|---:|---:|---:|---:|
| IQ1_S | 2,74 GB | 1,618774 | 47,68% | 1,907364 | 43,84% | 1,815049 |
| IQ2_XXS | 2,81 GB | 0,330715 | 75,28% | 0,310524 | 76,35% | 0,260743 |
| IQ1_M | 2,88 GB | 0,310255 | 75,61% | 0,293997 | 77,05% | 0,243341 |
| IQ2_XS | 3,29 GB | 0,482274 | 70,24% | 0,498887 | 70,73% | 0,440356 |
| IQ2_S | 3,38 GB | 0,381608 | 72,86% | 0,371429 | 74,44% | 0,304188 |
| IQ2_M | 3,61 GB | 0,330171 | 75,41% | 0,331447 | 76,45% | 0,293081 |
| IQ3_XXS | 3,83 GB | 0,238964 | 79,28% | 0,239151 | 79,37% | 0,206172 |
| Q2_K | 3,91 GB | 0,184616 | 81,71% | 0,187003 | 81,90% | 0,156665 |
| IQ3_S | 4,29 GB | 0,147099 | 84,02% | 0,140883 | 84,47% | 0,128401 |
| IQ3_M | 4,41 GB | 0,119687 | 85,01% | 0,099727 | 86,05% | 0,098149 |
| Q3_K_M | 4,74 GB | 0,051002 | 90,71% | 0,050519 | 90,75% | 0,047297 |
| IQ4_XS | 5,33 GB | 0,032080 | 92,91% | 0,026674 | 93,10% | 0,026511 |
| IQ4_NL | 5,42 GB | 0,027965 | 93,11% | 0,021013 | 93,47% | 0,023201 |
| Q4_K_S | 5,49 GB | 0,025267 | 93,41% | 0,023801 | 93,35% | 0,025290 |
| Q4_K_M | 5,78 GB | 0,024946 | 94,08% | 0,017789 | 94,25% | 0,020914 |
| Q5_K_M | 6,64 GB | 0,015203 | 95,40% | 0,010532 | 95,75% | 0,016968 |
| Q6_K | 7,56 GB | 0,008373 | 97,01% | 0,003932 | 97,38% | 0,007218 |
| Q8_0 | 9,79 GB | 0,005353 | 97,90% | 0,002106 | 98,13% | 0,003158 |

Nota: los archivos marcados en la model card con asterisco como "below 4.5 bpw" (IQ1_S hasta Q3_K_M) estan destinados a entornos con memoria limitada. No se han publicado resultados de benchmarks de tarea (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del archivo GGUF mas overhead. IQ1_S (2,74 GB) cabe en 4 GB; Q4_K_M (5,78 GB) cabe en 8 GB; Q8_0 (9,79 GB) requiere 12-16 GB.
- GPU recomendadas: NVIDIA H200 es la referencia de la que proceden las medidas de precision; no se han publicado mediciones de latencia o throughput para otras GPU.
- Compatibilidad con GPU de consumo: si, las cuantizaciones IQ4_XS a Q4_K_M caben en tarjetas de 8 GB (RTX 3060/4060/4070, entre otras). Las versiones de 2,74-3,91 GB pueden ejecutarse en GPU de 4 GB o en CPU con RAM equivalente.
- Opciones de despliegue: llama.cpp (documentado explicitamente, `llama-cli -hf Xylolabs/Ornith-1.5-9B-GGUF:Q4_K_M`), servidores compatibles con endpoints y cualquier runtime que consuma GGUF (Ollama, llama-server, etc., aunque solo llama.cpp esta documentado en la informacion disponible).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la informacion proporcionada no incluye modelos comparables de la misma categoria ni datos de rendimiento frente a otras alternativas.

## Limitaciones y advertencias

- Las cuantizaciones por debajo de 4,5 bits por peso (IQ1_S a Q3_K_M) degradan considerablemente la precision: IQ1_S alcanza solo 47,68% de top-1 en WikiText-2 y 43,84% en el conjunto reservado, con KL de 1,62 frente a BF16.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion del modelo base; debe validarse en el caso de uso concreto.
- No se dispone de informacion sobre sesgos del modelo base ni de su dataset de entrenamiento.
- No se documentan la longitud de contexto ni los idiomas soportados, lo que limita la evaluacion de aplicaciones con contextos largos o multilenguaje.
- Licencia: el repositorio GGUF se distribuye bajo MIT, pero el modelo base procede de ornith-ai/Ornith-1.5-9B y la model card remite a UPSTREAM_QWEN_LICENSE, por lo que deben revisarse LICENSE, NOTICE y la licencia Qwen upstream antes de un uso comercial o redistribucion.
- Las cuantizaciones IQ4_NL, Q4_K_S, IQ2_XXS e IQ1_M fueron reconstruidas el 31 de diciembre de 2026 con la plantilla de chat independiente de Ornith; si se emplean versiones anteriores, pueden existir diferencias en el rendimiento de chat.
- El repositorio ocupa 85,9 GB en total; descargar todos los archivos no es necesario si solo se requiere una cuantizacion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ornith-1.5-9B-GGUF
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Model card upstream (revision 489cb979): https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/489cb979/README.md
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/ornith-1.5-9b-gguf/
- Detalles de benchmark (BENCHMARKS.md en el repositorio): ./BENCHMARKS.md
- CSV de precision por tamano: ./accuracy-by-size.csv
