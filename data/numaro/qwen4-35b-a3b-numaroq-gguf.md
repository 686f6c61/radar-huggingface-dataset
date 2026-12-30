# Numaro/Qwen4-35B-A3B-NumaroQ-GGUF

## Resumen

NumaroQ-GGUF es una coleccion de cuantizaciones en formato GGUF estandar de llama.cpp del modelo base Qwen/Qwen4-35B-A3B, un modelo de arquitectura MoE (mixture of experts) de 35.037.609.088 parametros totales. La publica el usuario Numaro bajo licencia Apache 2.0, con el objetivo de ofrecer versiones cuantizadas de alta fidelidad respecto al modelo en BF16 sin requerir kernels personalizados ni forks de motor: los ficheros funcionan directamente en llama.cpp upstream, LM Studio, Ollama y cualquier runtime compatible con GGUF.

El interes practico de esta publicacion reside en que el autor reporta, mediante evaluacion con llama-perplexity --kl-divergence frente a logits de referencia en BF16, que sus niveles Q4_K_M e IQ4_XS son mas pequenos y presentan menor divergencia KL que los releases equivalentes de Unsloth Dynamic v3.5, tanto en WikiText-2 como en codigo fuente OOD. La publicacion acumula 46.176 descargas y 84 likes desde el 20 de diciembre de 2026, con actualizacion el 29 de diciembre de 2026, y el repositorio ocupa 340,7 GB en total, lo que indica la presencia de multiples niveles de cuantizacion (etiquetados de 1 a 4 bits) y, segun la model card, un shard MTP en blk.40.

Dado que se trata de una cuantizacion y no de un modelo entrenado de cero, las capacidades, el contexto y los idiomas dependen integramente del modelo base Qwen4-35B-A3B; la informacion disponible en la ficha del Hub no detalla esos datos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) heredada del modelo base Qwen/Qwen4-35B-A3B; el detalle de capas, atencion y expertos no esta disponible |
| Parametros totales | 35.037.609.088 (segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF cuantizado con el metodo propio Numaro-Q; niveles etiquetados como 4-bit, 3-bit, 2-bit y 1-bit, con tiers publicados como Q4_K_M (23,591 GB) e IQ4_XS (20,490 GB) e IQ3_S mencionado |
| Idiomas soportados | no disponible (la etiqueta multilingual aparece en los tags, sin detalle de idiomas) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp estandar, sin kernels personalizados) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del base Qwen/Qwen4-35B-A3B, por lo que no incorpora entrenamiento adicional: la model card no describe datasets, numero de tokens, fases de RLHF o DPO ni tecnicas de entrenamiento. La arquitectura subyacente es un transformer MoE de 35.037.609.088 parametros totales, aunque la informacion proporcionada no detalla el numero de capas, el numero de expertos ni el parametro activo por token.

En el plano tecnico, la cuantizacion Numaro-Q se presenta como GGUF 100% estandar compatible con llama.cpp upstream, con un shard MTP identificado como blk.40 presente en los tiers dos-shard Q4_K_M e IQ4_XS. El autor evalua la fidelidad de cada tier con llama-perplexity --kl-divergence contra logits BF16 de referencia sobre WikiText-2 y codigo fuente OOD, y publica tambien la coincidencia de Top-1 frente a BF16.

## Capacidades

- Generacion de texto conversacional, segun las etiquetas conversational y text-generation.
- Generacion y asistencia en codigo, segun la etiqueta coding.
- Multilingue, segun la etiqueta multilingual (idiomas concretos no disponibles).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponible.
- Capacidades especiales: la model card menciona soporte MTP (shard blk.40), asociado habitualmente a decodificacion especulativa, sin detalle adicional.

## Casos de uso

- Despliegue local en estaciones de trabajo: los tiers Q4_K_M (23,591 GB) e IQ4_XS (20,490 GB) permiten ejecutar un modelo MoE de 35.000 millones de parametros en una unica GPU consumer de 24 GB con llama.cpp, LM Studio u Ollama, sin necesidad de servidores de inferencia adicionales.
- Asistencia de codigo en entornos de desarrollo: la model card reporta menor divergencia KL frente a BF16 en codigo fuente OOD (0,02821 en Q4_K_M), lo que justifica el uso como autocompletado y generacion de codigo donde la fidelidad frente al modelo original es critica.
- Pipelines de CI/CD para revision de codigo: al ser GGUF estandar compatible con llama.cpp upstream, los cuantizados se integran en contenedores existentes sin compilar forks ni motores personalizados.
- Evaluacion e investigacion comparativa de tecnicas de cuantizacion: el repositorio publica metricas KLD y coincidencia Top-1 frente a BF16 y frente a Unsloth Dynamic v3.5, lo que lo convierte en material de referencia para estudiar el compromiso tamano-fidelidad en modelos MoE.
- Prototipado rapido con hardware limitado: los tiers de 3, 2 y 1 bits permiten alojar el modelo en GPUs de 8-12 GB o en CPU con llama.cpp, a costa de mayor divergencia respecto a BF16.
- Ejecucion en entornos de escritorio con Ollama o LM Studio: las etiquetas lm-studio y ollama y el formato GGUF habilitan carga directa por usuarios finales sin configuracion manual de motores.

## Benchmarks y rendimiento

La model card publica comparativas de fidelidad de cuantizacion (divergencia KL frente a BF16 y coincidencia Top-1), no benchmarks de tareas como MMLU o HumanEval.

| Tier | Release | Shard principal | MTP (blk.40) | WikiText-2 KLD | OOD Code KLD | Same Top-1 (WT2 / Code) |
|---|---|---|---|---|---|---|
| Q4_K_M | Unsloth UD-Q4_K_M (v3.5) | 23,664 GB | Si | 0,04626 | 0,02961 | 91,47% / 96,08% |
| Q4_K_M | NumaroQ-Q4_K_M | 23,591 GB | Si | 0,04169 (-9,9%) | 0,02821 (-4,7%) | 91,50% / 96,31% |
| IQ4_XS | Unsloth UD-IQ4_XS (v3.5) | 20,516 GB | Si | 0,06338 | 0,04234 | 90,20% / 95,39% |
| IQ4_XS | NumaroQ-IQ4_XS | 20,490 GB | Si | 0,05462 (-13,8%) | 0,03801 (-10,2%) | 90,36% / 95,39% |
| IQ3_S | Unsloth (v3.5) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para Q4_K_M: aproximadamente 23,6 GB de pesos; con overhead de contexto y cache KV, se recomienda una GPU de 24 GB (RTX 4090, RTX 3090) para ejecucion completa en una sola tarjeta.
- VRAM para IQ4_XS: aproximadamente 20,5 GB de pesos; cabe en GPU de 24 GB con margen para contexto, o en 2x12 GB con offloading por capas.
- Tiers de 3, 2 y 1 bits: el repositorio ocupa 340,7 GB en total y contiene multiples niveles; los tiers inferiores se situan por debajo de 20 GB, aunque la informacion no detalla sus tamanos exactos. En funcion del tier pueden caber en GPUs de 8-16 GB o ejecutarse parcialmente en CPU.
- GPUs recomendadas: RTX 4090 o RTX 3090 de 24 GB para los tiers de 4 bits; A100/H100 sobran para cualquier tier y permiten contextos mayores o paralelismo.
- Opciones de despliegue: llama.cpp upstream (llama-perplexity, llama-cli, llama-server), LM Studio, Ollama y cualquier runner GGUF compatible. La model card enfatiza que no se requieren kernels personalizados ni forks.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- El shard MTP (blk.40) presente en los tiers de 4 bits permite en principio decodificacion especulativa, aunque la model card no publica cifras de aceleracion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NumaroQ-Q4_K_M / IQ4_XS (esta ficha) | 35.037.609.088 (MoE) | no disponible | KLD WikiText-2 0,04169 / 0,05462; OOD Code 0,02821 / 0,03801 | apache-2.0 | Hugging Face (Numaro), GGUF |
| Unsloth Dynamic v3.5 UD-Q4_K_M / UD-IQ4_XS | mismo modelo base (35B-A3B) | no disponible | KLD WikiText-2 0,04626 / 0,06338; OOD Code 0,02961 / 0,04234 | apache-2.0 | Hugging Face (Unsloth), GGUF |
| Qwen/Qwen4-35B-A3B (BF16 original) | 35.037.609.088 | no disponible | referencia BF16 | apache-2.0 | Hugging Face (Qwen) |
| Otras alternativas de cuantizacion GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Al ser una cuantizacion post-entrenamiento, introduce perdida de fidelidad frente a los pesos BF16; la model card reporta coincidencia Top-1 de 91,50% en WikiText-2 y 96,31% en codigo para Q4_K_M, lo que implica divergencias de prediccion en un porcentaje no trivial de tokens.
- Los tiers de 3, 2 y 1 bits no publican metricas completas en la informacion disponible; la degradacion de calidad puede ser sustancial, especialmente por debajo de 4 bits.
- La informacion sobre idiomas soportados, longitud de contexto y parametros activos del MoE no esta disponible en la ficha del Hub; hay que consultar la documentacion del modelo base Qwen/Qwen4-35B-A3B antes de usarlo en produccion.
- No se han publicado resultados de benchmarks de tareas (razonamiento, matematicas, codigo funcional), por lo que las metricas KLD no permiten estimar el rendimiento real en aplicaciones.
- Riesgo de alucinacion y sesgos: no evaluado en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial y modificaciones con atribucion y redistribucion de la licencia; no obstante, el modelo base Qwen/Qwen4-35B-A3B tambien declara apache-2.0 en la metadata, requisito que debe verificarse.
- El tamano total del repositorio (340,7 GB) es elevado; descargar todos los tiers puede no ser necesario y conviene seleccionar solo el fichero GGUF del nivel deseado.
- Los metadatos del Hub indican que el modelo es compatible con endpoints, pero no se detalla el formato de prompt ni la plantilla de chat en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Numaro/Qwen4-35B-A3B-NumaroQ-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Sitio del autor: https://numaro.tech
