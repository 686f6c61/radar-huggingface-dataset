# Xylolabs/Qwen3-8B-GGUF

## Resumen

Xylolabs/Qwen3-8B-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3-8B, publicada por Xylolabs para su uso con llama.cpp en CUDA, Metal o CPU. El modelo base es un transformer denso de Qwen con 8.190.735.360 parametros, orientado a generacion de texto conversacional y razonamiento, y esta distribuido bajo licencia Apache 2.0. Esta ficha se centra en el paquete cuantizado, no en el modelo original.

El interes de esta publicacion reside en la calidad de sus cuantizaciones: el autor documenta la divergencia KL frente a los pesos de referencia en BF16 sobre WikiText-2 y sobre un conjunto de chat, con resultados que permiten elegir el fichero adecuado segun el compromiso entre tamano y fidelidad. Las versiones Q8_0 y Q6_K mantienen una concordancia top-1 superior al 96,7 %, mientras que Q2_K cae hasta el 82,5 % en WikiText-2, lo que marca un limite claro de uso.

El paquete incluye siete cuantizaciones (Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat y Q2_K) mas dos ficheros imatrix, con tamanos que van de 3,28 GB a 8,71 GB. Esto lo hace util para desplegar un modelo de 8B en GPUs de consumo como la RTX 4090 o la RTX 3090 con contexto de hasta 32K, o incluso en equipos con memoria unificada como los Mac Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo base Qwen3-8B) |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 32K (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ4_XS-imat, Q2_K |
| Idiomas soportados | en, ko (segun los tags del repositorio) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para llama.cpp); pesos de referencia en BF16 |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-8B, un transformer denso de la familia Qwen3. La model card de esta publicacion no describe la arquitectura interna, los datos de entrenamiento ni el proceso de alineacion (RLHF/DPO); esa informacion corresponde al modelo original Qwen/Qwen3-8B, al que el autor remite para el informe tecnico y la citacion. Los pesos de referencia con los que se comparan las cuantizaciones estan en BF16.

La innovacion tecnica de esta publicacion es el proceso de cuantizacion. Segun el registro de actualizaciones, las versiones Q5_K_M, IQ4_XS y Q2_K se regeneraron el 2026-12-06 mediante Full-Hessian Block-OBS combinado con GPTQ intra-bloque, y se publican dos ficheros imatrix (Qwen3-8B-2m.imatrix y Qwen3-8B-imat.imatrix, de 10,70 MB cada uno) para guiar la cuantizacion. El autor exige llama.cpp en el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior, y recomienda el flag --jinja para el chat template.

## Capacidades

- Generacion de texto y conversacion multi-turno, con el chat template del modelo base (requiere --jinja en llama.cpp).
- Razonamiento y respuesta a instrucciones heredados de Qwen3-8B; la model card no detalla capacidades especificas adicionales.
- Ejecucion en llama.cpp sobre CUDA, Metal o CPU, con soporte de llama-cli y llama-server.
- Compatibilidad con endpoints (tag endpoints_compatible en el repositorio).
- Capacidades multilingues limitadas segun los tags del repositorio a ingles y coreano; el modelo base Qwen3 es multilingue, pero esta publicacion no documenta el resto de idiomas.
- No se documentan en esta model card capacidades de tool calling, agentes, vision ni audio; deben consultarse en la model card del modelo base.

## Casos de uso

- Despliegue local en estacion de trabajo: con Q8_0 (8,71 GB) en una RTX 4090 o RTX 3090 de 24 GB se puede servir el modelo con contexto de 32K, adecuado para asistentes de codigo o documentacion en local sin dependencia de la nube.
- Servicio de chat en produccion con llama-server: Q5_K_M (5,85 GB, KL 0,0076 en WikiText-2) ofrece un buen equilibrio entre calidad y memoria para atender conversaciones multi-turno en una sola GPU.
- Inferencia en equipos con memoria unificada: en un Mac Studio con 128 GB o en un DGX Spark, el autor indica Q8_0 con contexto de 32K, lo que permite prototipado y evaluacion sin GPU dedicada.
- Entornos con VRAM ajustada: IQ4_XS (4,59 GB) o Q4_K_M (5,03 GB) permiten ejecutar el modelo en GPUs de 8-12 GB, con una concordancia top-1 del 93 % frente a BF16.
- Evaluacion comparativa de cuantizaciones: los ficheros imatrix y las tablas de KL permiten a un equipo medir el impacto de la cuantizacion en su propio corpus antes de fijar una version en produccion.
- Procesamiento por lotes en CPU: con llama.cpp y Q4_K_M o IQ4_XS se puede ejecutar generacion de texto en servidores sin GPU, a costa de mayor latencia.
- Fine-tuning o destilacion sobre el modelo base: los pesos originales en BF16 de Qwen/Qwen3-8B siguen siendo la referencia; estas cuantizaciones sirven para inferencia, no para reentrenar.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion (divergencia KL y concordancia top-1) frente a los pesos BF16, no benchmarks de tareas como MMLU o HumanEval.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 8,710 GB | 0,001430 | 98,235 % | 0,001289 | 98,431 % |
| Q6_K | 6,726 GB | 0,004610 | 96,735 % | 0,004184 | 97,343 % |
| Q5_K_M | 5,851 GB | 0,007599 | 96,255 % | 0,005816 | 96,804 % |
| Q4_K_M | 5,028 GB | 0,025368 | 93,402 % | 0,023066 | 93,833 % |
| IQ4_XS | 4,581 GB | 0,027581 | 93,039 % | 0,024024 | 93,765 % |
| IQ4_XS-imat | 4,562 GB | 0,035033 | 92,353 % | 0,032134 | 92,863 % |
| Q2_K | 3,282 GB | 0,194131 | 82,554 % | 0,184509 | 83,667 % |

| Cuantizacion | Tamano | Chat KL | Chat top-1 |
|---|---:|---:|---:|
| Q8_0 | 8,710 GB | 0,001321 | 98,696 % |
| Q6_K | 6,726 GB | 0,004262 | 97,902 % |
| Q4_K_M | 5,028 GB | 0,023227 | 95,157 % |
| Q2_K | 3,282 GB | 0,287853 | 84,363 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta publicacion.

## Requisitos de hardware

- VRAM estimada: de 3,28 GB (Q2_K) a 8,71 GB (Q8_0) solo para los pesos; hay que sumar la memoria de la cache KV para el contexto deseado.
- El autor indica Q8_0 con contexto de 32K para RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, H100, RTX PRO 6000 Blackwell, DGX Spark, Mac Studio M5 Max/Ultra, B200 y B300.
- Cabe en GPU de consumo: Q4_K_M (5,03 GB) e IQ4_XS (4,59 GB) son las opciones razonables para GPUs de 8-12 GB; Q8_0 requiere al menos 24 GB para el contexto indicado.
- Despliegue: llama.cpp (llama-cli y llama-server) en el commit cd959bae99ff4bed22bef2604f45241c09bbb8c8 o posterior, con soporte CUDA, Metal y CPU. No se documentan otras opciones como vLLM u Ollama en esta model card.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-8B-GGUF | 8,19B | 32K | GGUF | Apache 2.0 | Cuantizaciones con metricas KL publicadas |
| Qwen/Qwen3-8B | 8,19B | no disponible en esta ficha | safetensors (BF16) | Apache 2.0 | Modelo base de referencia |
| Otras cuantizaciones de Qwen3-8B (bartowski, Unsloth, MaziyarPanahi, Aldaris, lmstudio-community) | 8,19B | 32K | GGUF | Apache 2.0 | El autor incluye comparaciones en BENCHMARKS.md |

## Limitaciones y advertencias

- Q2_K presenta una degradacion notable (KL 0,194 en WikiText-2, top-1 82,6 %); no es recomendable para tareas sensibles a la fidelidad.
- IQ4_XS-imat obtiene peor KL que IQ4_XS en las tablas publicadas, a pesar de estar guiado por imatrix; conviene validar en el corpus propio.
- Las metricas publicadas son de fidelidad de cuantizacion, no de calidad en tareas; no sustituyen a una evaluacion con MMLU, HumanEval o GSM8K.
- Los tags del repositorio limitan los idiomas a ingles y coreano; el rendimiento en castellano no esta documentado en esta publicacion.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones especificas en esta model card.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y citarse el modelo base segun indique su model card.
- Requiere una version concreta de llama.cpp; versiones anteriores pueden no cargar correctamente los ficheros o el chat template.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Licencia: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF/blob/main/LICENSE
- Benchmarks completos: https://huggingface.co/Xylolabs/Qwen3-8B-GGUF/blob/main/BENCHMARKS.md
- llama.cpp (commit de referencia): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
