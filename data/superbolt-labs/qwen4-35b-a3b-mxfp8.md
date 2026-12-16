# superbolt-labs/Qwen4-35B-A3B-MXFP8

## Resumen

`superbolt-labs/Qwen4-35B-A3B-MXFP8` es un repositorio de cuantizacion publicado por superbolt-labs que, segun su model card, contiene builds en formato MXFP8 y NVFP4 del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, un transformer denso de 42 capas. El trabajo consiste en una cuantizacion selectiva por tensor: en lugar de comprimir todos los pesos de forma uniforme, se asigna una precision distinta a cada tensor segun un perfilado de sensibilidad (Model X-Ray) y una matriz de importancia autocalibrada.

La relevancia del repositorio es metodologica: documenta con detalle el proceso de cuantizacion (escaneo de 643 tensores, 32 valores atipicos identificados, promocion de bloques sensibles y verificacion mediante divergencia KL en cinco dominios) y ofrece una matriz de variantes con su tamano y su degradacion medida frente a la referencia en BF16. Esta orientado a despliegue en GPU Blackwell con vLLM, SGLang y el runtime Hyperflare.

Conviene senalar una inconsistencia importante: el identificador del repositorio menciona "Qwen4-35B-A3B", mientras que el model card y los metadatos de modelo base describen un modelo denso de NVIDIA (Nemotron-3.5-Bolt-E4B). No hay informacion en los datos proporcionados que permita resolver esa discrepancia, por lo que las cifras de parametros y contexto del modelo base no se pueden confirmar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 42 capas (segun model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (el model card indica arquitectura densa, no MoE) |
| Longitud de contexto | no disponible de forma explicita; el model card menciona escenarios de 32K y agentes de 128K |
| Tipos de cuantizacion | MXFP8, NVFP4 (checkpoints ModelOpt / Compressed-Tensors); variantes listadas: Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL, IQ2_XXS, IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers); checkpoints FP8 y NVFP4 para vLLM, SGLang y Hyperflare |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 42 capas. El repositorio no aporta informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. El model card menciona bloques MTP (multi-token prediction) especulativos, lo que indica que el modelo base incorpora cabezas de prediccion especulativa, aunque en esta build no hay bloques MTP bloqueados ("None").

La innovacion del repositorio es el esquema de cuantizacion en tres etapas. Primero, Model X-Ray escanea 643 tensores de peso 2D, identifica 32 tensores con valores atipicos de curtosis alta y promueve un nivel de precision los bloques sensibles [0, 1, 8, 9, 22, 23]. Segundo, una autocalibracion on-policy combina rollouts autenticos del modelo con un corpus multidominio disjunto (verificado por SHA-256) para calcular una matriz de importancia en GPU de 120 fragmentos. Tercero, se verifica la divergencia KL forward y la coincidencia Top-1 frente a los logits de referencia en BF16 sobre 8 fragmentos en cada uno de cinco dominios: coding, chat, long_context, math y tool_use. La tabla de embeddings (`token_embd`) se mantiene en BF16 como ancla de precision.

## Capacidades

- Generacion de texto en modo decodificacion autoregresiva (pipeline `text-generation`).
- Razonamiento, codigo, matematicas, contexto largo y uso de herramientas: son los cinco dominios empleados en la verificacion KLD, lo que indica que el modelo base esta evaluado en esas areas.
- Prediccion especulativa multi-token (bloques MTP) en el modelo base.
- Compatibilidad con endpoints y con los runtimes vLLM, SGLang y Hyperflare.
- Capacidades multilingues: no disponible.
- Vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU Blackwell con vLLM o SGLang: los checkpoints MXFP8 y NVFP4 estan pensados para aprovechar los formatos de precision reducida de las GPU NVIDIA de ultima generacion, reduciendo el peso en memoria sin salir del ecosistema de inferencia estandar.
- Servicio de chat interactivo con ventana de 32K: segun la tabla de ajuste de hardware del model card, la variante SB-Q8_0 (8,04 GiB) permite ventanas de 32K en GPU de 16 GB, 24 GB y 32 GB con KV cache en BF16, Q8_0 o Q4_0.
- Agentes de contexto largo (128K): con KV cache cuantizada en Q4_0, el model card indica que caben 1 agente en 16 GB, 2 en 24 GB y 3 en 32 GB, lo que hace viable ejecutar agentes con memoria extensa en hardware de consumo.
- Generacion de codigo asistida: la variante por defecto SB-Q5_K_XL mantiene una KLD de 0,0135 en el dominio coding y un 96,00% de coincidencia Top-1, adecuada para autocompletado y generacion de codigo donde se tolera una degradacion minima.
- Uso de herramientas (tool calling): el dominio tool_use tiene KLD de 0,0107 en SB-Q5_K_XL, por lo que el modelo cuantizado conserva el comportamiento de llamada a funciones con perdida baja.
- Investigacion en cuantizacion: el repositorio sirve como referencia reproducible de un pipeline de cuantizacion selectiva con verificacion KLD multidominio, util para comparar metodologias de compresion.
- Despliegue en estaciones de trabajo con 24 GB (RTX 3090/4090): la variante SB-Q8_0 ofrece 86K tokens de KV en BF16 y 162K en Q8_0, suficiente para chat de 32K con margen amplio.

## Benchmarks y rendimiento

El model card publica la matriz de cuantizacion con KLD por dominio y coincidencia Top-1 frente a la referencia BF16:

| Variante | Tamano | Coding KLD | Chat KLD | Long Ctx KLD | Math KLD | Tool KLD | Mean KLD | Top-1 | Tier |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| SB-Q8_0 | 8,04 GiB | 0,0021 | 0,0072 | 0,0086 | 0,0031 | 0,0020 | 0,00459 | 98,34% | PLATINUM |
| SB-Q6_K_XL | 6,75 GiB | 0,0039 | 0,0108 | 0,0154 | 0,0044 | 0,0046 | 0,00782 | 97,53% | PLATINUM |
| SB-Q5_K_XL (por defecto) | 6,21 GiB | 0,0135 | 0,0292 | 0,0315 | 0,0099 | 0,0107 | 0,01896 | 96,00% | PLATINUM |
| SB-Q4_K_XL | 5,86 GiB | 0,0302 | 0,0613 | 0,0707 | 0,0285 | 0,0356 | 0,04525 | 93,76% | GOLD |
| SB-IQ4_XS | 5,62 GiB | 0,0456 | 0,0804 | 0,1120 | 0,0409 | 0,0515 | 0,06606 | 92,25% | SILVER |
| SB-Q3_K_XL | 5,40 GiB | 0,3459 | 0,6103 | 0,7776 | 0,3141 | 0,3353 | 0,47662 | 79,34% | EXTREME |
| SB-IQ3_XXS | 4,80 GiB | 0,2193 | 0,3293 | 0,4049 | 0,1579 | 0,2064 | 0,26355 | 84,38% | EXTREME |
| SB-Q2_K_XL | 4,97 GiB | 0,3589 | 0,6500 | 0,7692 | 0,3025 | 0,4566 | 0,50745 | 78,42% | EXTREME |
| SB-IQ2_XXS | 4,30 GiB | 1,0104 | 1,7011 | 2,3488 | 0,8373 | 1,1403 | 1,40759 | 64,11% | EXTREME |
| SB-IQ1_M | 4,19 GiB | 1,5206 | 2,4456 | 3,2888 | 1,2439 | 1,5698 | 2,01376 | 55,36% | EXTREME |

No se han publicado en la informacion disponible resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM para pesos: entre 4,19 GiB (SB-IQ1_M) y 8,04 GiB (SB-Q8_0), segun la variante.
- GPU de 16 GB (RTX 4080, RTX 5080 o Mac de 16 GB): SB-Q8_0 admite 39K tokens de KV en BF16, 74K en Q8_0 y 140K en Q4_0; un agente de 128K cabe solo con KV en Q4_0.
- GPU de 24 GB (RTX 3090, RTX 4090): SB-Q8_0 admite 86K tokens de KV en BF16, 162K en Q8_0 y 306K en Q4_0; 1 agente de 128K con KV en Q8_0 y 2 con Q4_0.
- GPU de 32 GB (RTX 5090 o Mac de 32 GB): SB-Q8_0 admite 133K tokens de KV en BF16, 251K en Q8_0 y 475K en Q4_0; 1 agente de 128K en BF16, 1 en Q8_0 y 3 en Q4_0.
- Opciones de despliegue: vLLM, SGLang y Hyperflare para los checkpoints MXFP8/NVFP4; el model card no detalla soporte de llama.cpp u Ollama para las variantes Q*.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| superbolt-labs/Qwen4-35B-A3B-MXFP8 | no disponible (base denso de 42 capas) | no disponible; escenarios de 32K y 128K | KLD 0,00459 en SB-Q8_0 y 0,01896 en SB-Q5_K_XL frente a BF16 | Apache 2.0 | Hugging Face, 0 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | no disponible | no disponible | referencia BF16 del repositorio | no disponible en la informacion | Hugging Face (modelo base) |
| Alternativas de cuantizacion de modelos de ~8B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Inconsistencia de identidad: el ID del repositorio indica "Qwen4-35B-A3B" (que sugiere un MoE de 35B), pero el model card y los metadatos describen un modelo denso de NVIDIA. No hay datos para resolver la discrepancia; conviene verificar los pesos antes de usarlos en produccion.
- El repositorio tiene 0 descargas, 0 likes y un tamano de 0,0 GB, lo que sugiere que los archivos de pesos pueden no estar disponibles o que el repositorio es reciente y no validado por la comunidad.
- Las variantes por debajo de Q4_K_XL muestran degradacion severa: SB-Q3_K_XL alcanza una KLD media de 0,47662 y un 79,34% de Top-1, y SB-IQ1_M cae al 55,36% de Top-1. No son recomendables para produccion.
- La verificacion KLD se realiza sobre 8 fragmentos por dominio; es una muestra limitada y no sustituye a una evaluacion de tareas completa.
- Riesgo de alucinacion: no se han publicado tasas de alucinacion ni evaluaciones de seguridad en la informacion disponible.
- Idiomas y sesgos: no disponibles.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse la licencia del modelo base NVIDIA, que no aparece en los datos proporcionados.
- Los formatos MXFP8 y NVFP4 requieren hardware Blackwell para aprovecharse; en GPU anteriores el rendimiento puede no ser el esperado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-MXFP8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
