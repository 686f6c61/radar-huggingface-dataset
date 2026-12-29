# Xylolabs/Ling-3.2-air-MLX-6bit

## Resumen

Ling-3.2-air-MLX-6bit es una cuantizacion a 6 bits en formato MLX del modelo inclusionAI/Ling-3.2-air, publicada por Xylolabs para su uso con la libreria `mlx-lm` en hardware Apple Silicon (y tambien verificada por el autor en H200 con el backend CUDA de MLX). Se trata de una conversion de pesos text-only del modelo base, pensada para reducir el peso en disco y memoria a 104,717 GB manteniendo una fidelidad alta respecto al modelo en BF16.

El modelo base, Ling-3.2-air, es un MoE hibrido lineal de 124B parametros totales con 5,5B activados por token, con 35 capas KDA (atención lineal) y 7 capas Gated MLA en proporcion 5:1, 512 expertos enrutados, 1 compartido y 8 activados. inclusionAI lo presenta como un modelo de pesos abiertos con arquitectura nativa multimodal compartida con Ling-3.0-flash-VL, orientado a automatizacion de flujos de trabajo y razonamiento sobre documentos profesionales.

Es relevante ahora porque muestra el salto de rendimiento de la generacion 3.2 frente a la anterior en tareas de agentes y documentos (AutomationBench-AA de 15,7% a 61%, Terminal-Bench 4.0 de 0% a 27%, AA-Briefcase v1.1 de 987 a 1340 Elo) y porque esta cuantizacion de 6 bits permite ejecutarlo en entornos con memoria limitada con una divergencia media KL de 0,016242 frente a BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid-linear MoE (35 capas KDA + 7 capas Gated MLA, relacion 5:1) |
| Parametros totales | 124B (modelo base) |
| Parametros activos | 5,5B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits (MLX); el autor publica tambien variantes de 3, 4 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX), repo de 104,7 GB; sidecar MTP `model-mtp.safetensors` (1,78 GB) para oMLX |

Otros datos tecnicos del modelo base recogidos en la model card: 2 capas densas, 512 expertos enrutados, 1 experto compartido, 8 expertos activados, 32 cabezas de atencion, hidden size 2560, intermediate size de experto 768, intermediate size denso 6144 y vocabulario de 157184 tokens.

## Arquitectura y entrenamiento

Ling-3.2-air emplea una arquitectura MoE hibrida lineal: 35 capas con atencion KDA (linear attention) y 7 capas con Gated MLA, en una relacion 5:1, mas 2 capas densas. El bloque MoE tiene 512 expertos enrutados, un experto compartido y 8 expertos activados por token, con un hidden size de 2560 y expert intermediate size de 768. El autor indica que comparte la misma arquitectura nativa multimodal de Ling-3.0-flash-VL, aunque esta ficha concreta es una conversion text-only en MLX con pesos cuantizados a 6 bits.

La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplico RLHF o DPO. Si menciona que el codigo de modelo incluido en esta conversion aplica los clamps de SwiGLU definidos en `config.json`, y que la imagen SGLang de dia 0 para el modelo base incluye decodificacion especulativa MTP (NEXTN) y optimizaciones de decode en Hopper. Para este repo MLX, la decodificacion especulativa se apoya en el sidecar MTP para oMLX.

## Capacidades

- Generacion de texto conversacional y de razonamiento; el pipeline declarado es `text-generation` con tag `conversational`.
- Automatizacion de flujos de trabajo y uso como agente: el modelo base reporta 61% en AutomationBench-AA y 27% de tasa de acierto en Terminal-Bench 4.0.
- Razonamiento sobre documentos profesionales y analisis cuantitativo de datos, con 87,7% de criterios superados en Harvey LAB-AA v1.1.
- Procesamiento de tareas legales y documentales: 16% de tasa all-pass en GDP.pdf en el modelo base.
- Capacidad de ejecucion en `mlx-lm` >= 0.32.2 con `--trust-remote-code` y soporte de sidecar MTP para decodificacion especulativa en oMLX.
- Soporte multilingue: no disponible (no se declaran idiomas en la model card).
- Vision y audio: no disponibles en esta conversion; la model card describe el modelo base como multimodal nativo, pero esta version es explicitamente text-only.
- Tool calling / function calling: no disponible en la informacion proporcionada.

## Casos de uso

- Ejecucion local en Mac con Apple Silicon: la cuantizacion MLX de 6 bits y el comando directo con `mlx_lm.generate` permiten levantar el modelo en equipos Apple sin infraestructura CUDA, con 104,7 GB de pesos en disco.
- Investigacion de cuantizacion y fidelidad: util como referencia reproducible para comparar 3, 4, 6 y 8 bits de Xylolabs mediante KL y top-1 agreement sobre WikiText-2, chat y texto reservado.
- Decodificacion especulativa con MTP: instalando oMLX con el sidecar `model-mtp.safetensors` (1,78 GB) se puede evaluar el speedup de MTP (NEXTN) en local frente a decode estandar.
- Prototipado de agentes de automatizacion de flujos: el modelo base esta optimizado para AutomationBench-AA (61%), de modo que esta cuantizacion sirve para pruebas de pipelines de agentes en una sola maquina con memoria acotada.
- Analisis de documentos profesionales: los resultados en Harvey LAB-AA v1.1 (87,7% de criterios superados) y GDP.pdf justifican su uso en prototipos de revision documental, siempre con verificacion manual por la tasa de alucinacion.
- Tareas de terminal y automatizacion de sistemas: Terminal-Bench 4.0 con 27% de acierto permite usarlo en entornos acotados donde se exija supervision humana.
- Evaluacion de despliegue en CUDA via MLX: el autor valida la cuantizacion en NVIDIA H200 con el backend CUDA de MLX, lo que habilita probar tanto Apple Silicon como GPUs de datacenter con una misma carga de pesos.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion frente a BF16, medidas en NVIDIA H200 con MLX CUDA backend (`mlx 0.32.5`, `mlx-lm 0.32.3.dev27+g7b35ab571`) sobre WikiText-2, chat y texto reservado:

| Variante | Tamano | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Mean KL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 6-bit | 104,717 GB | 0,018666 | 95,15% | 0,012296 | 96,45% | 0,017765 | 95,75% | 0,016242 |
| Xylolabs MLX 3-bit | 59,418 GB | 0,158470 | 85,41% | 0,069223 | 91,07% | 0,081186 | 88,94% | 0,102960 |
| Xylolabs MLX 4-bit | 74,518 GB | 0,060078 | 91,42% | 0,028995 | 94,41% | 0,034585 | 93,30% | 0,041219 |
| Xylolabs MLX 8-bit | 134,287 GB | 0,014297 | 96,11% | 0,010946 | 96,73% | 0,015656 | 95,75% | 0,013633 |

Resultados publicados del modelo base Ling-3.2-air (no especificos de esta cuantizacion):

| Benchmark | Ling-3.2-air | Referencia previa |
|---|---:|---:|
| AutomationBench-AA | 61% | 15,7% |
| GDP.pdf all-pass | 16% | 8,4% |
| AA-Briefcase v1.1 (Elo) | 1340 | 987 |
| Terminal-Bench 4.0 | 27% | 0% |
| Artificial Analysis Intelligence Index v5.0.1 | 23 | no disponible |
| Harvey LAB-AA v1.1 (criterios superados) | 87,7% | no disponible |
| Harvey LAB-AA v1.1 all-pass | 8,3% (sin chequeo de alucinacion de material); 0,8% (con chequeo) | no disponible |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: los pesos en 6 bits ocupan 104,717 GB, por lo que la inferencia exige al menos esa capacidad de memoria unificada o VRAM mas overhead de KV cache y activaciones.
- GPU recomendadas: NVIDIA H200 es el hardware usado por el autor para validar la cuantizacion con MLX CUDA; en Apple Silicon, el repo esta pensado para Mac con memoria unificada suficiente (no se especifica el modelo concreto de Apple Silicon).
- GPU consumer: no cabe en tarjetas consumer convencionales de 24 GB como la RTX 4090. Alternativa: la variante MLX 3-bit de 59,418 GB sigue sin caber en 24 GB, aunque es la opcion indicada "for memory-limited use" por debajo de 4,5 bits por peso.
- Opciones de despliegue: `mlx-lm` >= 0.32.2 (comando `mlx_lm.generate --model Xylolabs/Ling-3.2-air-MLX-6bit --trust-remote-code`), oMLX con sidecar MTP; para el modelo base, la model card recomienda la imagen SGLang `lmsysorg/sglang:dev-Ling-3.0-flash-VL`.
- Latencia y throughput: no disponibles en la informacion proporcionada. El autor menciona que la imagen SGLang de dia 0 incluye optimizaciones de decode en Hopper y decodificacion especulativa NEXTN, pero sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Ling-3.2-air-MLX-6bit | 124B totales / 5,5B activos (base); 104,717 GB en 6 bits | no disponible | Mean KL 0,016242 vs BF16 | MIT | Hugging Face, `mlx-lm` >= 0.32.2 |
| inclusionAI/Ling-3.2-air | 124B totales / 5,5B activos | no disponible | AutomationBench-AA 61%, Terminal-Bench 4.0 27%, Intelligence Index 23 | no disponible en esta ficha (el repo derivado es MIT) | Hugging Face, ModelScope, SGLang |
| Xylolabs/Ling-3.2-air-MLX-4bit | 74,518 GB | no disponible | Mean KL 0,041219 vs BF16 | MIT | Hugging Face |
| Xylolabs/Ling-3.2-air-MLX-3bit | 59,418 GB | no disponible | Mean KL 0,102960 vs BF16 | MIT | Hugging Face |
| Xylolabs/Ling-3.2-air-MLX-8bit | 134,287 GB | no disponible | Mean KL 0,013633 vs BF16 | MIT | Hugging Face |

El contexto no aparece en la model card, de modo que no es posible compararlo numericamente con alternativas; tampoco se ofrecen modelos competitivos externos en la informacion disponible.

## Limitaciones y advertencias

- Es una cuantizacion de 6 bits: existe una divergencia medible frente a BF16, con KL media de 0,016242 y top-1 de 95,15% en WikiText-2, 96,45% en chat y 95,75% en texto reservado. No es equivalente al modelo completo.
- La conversion es text-only: si se necesita la multimodalidad nativa del modelo base, esta version no la soporta.
- Requiere `mlx-lm` >= 0.32.2 y `--trust-remote-code`; el repo incluye codigo de modelo propio que aplica clamps de SwiGLU. Debe revisarse antes de desplegar en entornos restringidos.
- Riesgo de alucinacion documentado por el propio autor en el modelo base: en Harvey LAB-AA v1.1, la tasa all-pass cae de 8,3% a 0,8% al aplicar el chequeo de alucinacion de material. En tareas legales o documentales conviene validacion humana.
- Los tamanos de pesos (104,7 GB) no se verifican y el recuento de parametros del repo no esta verificado; no deben inferirse tamanos ni VRAM a partir de el.
- Idiomas soportados, longitud de contexto, tool calling y sesgos no estan documentados en la informacion disponible; deben validarse antes de uso en produccion.
- Licencia MIT declarada en el repo derivado, con archivo NOTICE; la licencia del modelo base no se aclara en esta ficha.
- El repo la model card del modelo base usa etiquetas think y advertia de un aviso de contenido; ninguna informacion adicional sobre modo de razonamiento esta disponible para esta cuantizacion.

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-6bit
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.2-air
- Variante 3-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-3bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-4bit
- Variante 8-bit: https://huggingface.co/Xylolabs/Ling-3.2-air-MLX-8bit
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/ling-3.2-air-mlx-6bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- oMLX: https://github.com/jundot/omlx
- inclusionAI en Hugging Face: https://huggingface.co/inclusionAI
- ModelScope: https://www.modelscope.cn/models/inclusionAI/Ling-3.2-air
- Repo tensix-bfp-gptq (assets del autor): https://github.com/XylolabsInc/tensix-bfp-gptq
