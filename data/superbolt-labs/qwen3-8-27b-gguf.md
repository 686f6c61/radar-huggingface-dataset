# superbolt-labs/Qwen3.8-27B-GGUF

## Resumen

SuperBolt Qwen3.8-27B-GGUF es una familia de cuantizaciones GGUF no uniformes del modelo denso Qwen/Qwen3.8-27B, publicada por superbolt-labs. El modelo base tiene 27.320.697.856 parametros y 64 capas, y esta orientado a generacion de texto conversacional. La relevancia de esta publicacion no esta en el modelo base, sino en el metodo de cuantizacion: en lugar de aplicar el mismo tipo de cuantizacion a todos los tensores, cada build asigna precision por tensor segun un perfilado de sensibilidad denominado Model X-Ray y una matriz de importancia autocalibrada.

El repositorio ofrece 10 variantes GGUF verificadas con KLD (divergencia de Kullback-Leibler) frente a los logits de referencia en BF16, desde SB-Q8_0 (28,16 GiB, tier PLATINUM) hasta SB-IQ1_M (11,18 GiB, tier EXTREME), ademas de una rama complementaria en ExLlamaV3 (EXL3-SC) con pesos de 8,02 a 12,27 GiB. La licencia es Apache 2.0 y el formato es compatible con llama.cpp, ik_llama.cpp, Ollama, LM Studio, vLLM y SGLang.

La propuesta resulta interesante para desarrolladores que necesitan desplegar un modelo de 27B en GPU de consumo o en hardware con VRAM limitada sin perder demasiada fidelidad respecto al modelo original, ya que el autor publica metricas de degradacion por dominio (codigo, chat, contexto largo, matematicas y uso de herramientas) para cada nivel de compresion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 64 capas (modelo base Qwen3.8-27B) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada (la tabla de hardware menciona escenarios de 32K y 128K tokens) |
| Tipos de cuantizacion | GGUF: SB-Q8_0, SB-Q6_K_XL, SB-Q5_K_XL, SB-Q4_K_XL, SB-IQ4_XS, SB-Q3_K_XL, SB-IQ3_XXS, SB-Q2_K_XL, SB-IQ2_XXS, SB-IQ1_M; ExLlamaV3: EXL3-SC a 4.00, 3.50, 3.00 y 2.50 bpw |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) y EXL3 (ExLlamaV3) |

## Arquitectura y entrenamiento

El modelo subyacente es un transformer denso de 64 capas con 27.320.697.856 parametros. El repositorio no documenta el entrenamiento del modelo base (datos, numero de tokens, RLHF/DPO); esa informacion corresponde a Qwen/Qwen3.8-27B y no aparece en la informacion proporcionada.

La innovacion tecnica del repositorio esta en el proceso de cuantizacion, que consta de tres etapas. La primera, Model X-Ray, escanea 665 tensores de pesos 2D, identifica 32 tensores atipicos por curtosis alta y promueve un nivel de precision las capas sensibles [0, 1, 3, 21, 50, 51, 54, 58, 59, 63], ademas de bloquear los bloques MTP especulativos (bloque 64) en Q4_K o superior. La segunda, autocalibracion on-policy, combina rollouts autenticos del modelo con un corpus multidominio disjunto verificado por SHA-256 para calcular una matriz de importancia de 120 fragmentos en GPU. La tercera es una verificacion KLD en cinco dominios (coding, chat, long_context, math, tool_use) con 8 fragmentos por dominio frente a logits de referencia en BF16. Como anclas de precision, token_embd se mantiene en BF16 y las proyecciones sensibles de atencion y estado se elevan dinamicamente.

## Capacidades

- Generacion de texto conversacional en formato GGUF, con pipeline text-generation.
- Razonamiento y matematicas: el autor mide KLD especifico en el dominio math para cada variante.
- Generacion de codigo: dominio coding evaluado de forma independiente en la matriz KLD.
- Contexto largo: dominio long_context evaluado; la tabla de hardware contempla escenarios de 32K y 128K tokens.
- Uso de herramientas: dominio tool_use evaluado en la matriz KLD.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Bloques MTP especulativos presentes en el modelo base (bloque 64), lo que sugiere soporte de decodificacion especulativa en el modelo original.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Despliegue en GPU de consumo de 16 GB: con SB-Q2_K_XL (13,39 GiB) o SB-IQ2_XXS (11,76 GiB) el modelo cabe en una RTX 4080 o 5080, permitiendo chat interactivo con contexto de hasta 63K tokens usando cache KV en Q4_0. La tabla del autor indica que las variantes de 16 GB no alcanzan 128K de contexto en agentes, por lo que este perfil es adecuado para chat y no para agentes de contexto largo.
- Servidor de inferencia con alta fidelidad: SB-Q8_0 (28,16 GiB, tier PLATINUM, KLD medio 0,00496, Top-1 99,03%) es la opcion para entornos con 32-48 GB de VRAM donde se necesita una degradacion minima respecto a BF16, por ejemplo en evaluaciones comparativas o generacion de datos sinteticos.
- Pipelines de generacion de codigo: la variante por defecto SB-Q4_K_XL (18,95 GiB, KLD de coding 0,0263) ofrece un equilibrio razonable para asistentes de codigo en produccion con una GPU de 24 GB, dado que el autor publica la degradacion especifica del dominio coding.
- Agentes con uso de herramientas: las variantes PLATINUM (Q8_0 a Q4_K_XL) mantienen KLD de tool_use entre 0,0022 y 0,0063, lo que las hace aptas para flujos de function calling donde los errores de formato son costosos.
- Razonamiento matematico en entornos con restricciones de memoria: SB-Q6_K_XL (24,87 GiB, KLD math 0,0214) o SB-Q5_K_XL (20,82 GiB, KLD math 0,0426) para cargas de trabajo matematicas donde se requiere mayor fidelidad que en Q4.
- Despliegue con ExLlamaV3: la rama EXL3-SC a 4.00 bpw (12,27 GiB, KLD medio 0,00596, PPL 1,687 a 1,698) permite servir el modelo en GPUs de 16 GB con una fidelidad cercana a la de un GGUF Q8, segun las metricas del autor.
- Evaluacion de tecnicas de cuantizacion: el repositorio sirve como referencia metodologica para investigadores que quieran reproducir el perfilado Model X-Ray o comparar KLD por dominio entre esquemas de cuantizacion.

## Benchmarks y rendimiento

El autor publica una matriz de verificacion KLD por dominio frente a logits de referencia en BF16 (8 fragmentos por dominio):

| Variante | Tamano | Coding KLD | Chat KLD | Long Ctx KLD | Math KLD | Tool KLD | Mean KLD | Top-1 | Tier |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| SB-Q8_0 | 28,16 GiB | 0,0068 | 0,0009 | 0,0006 | 0,0144 | 0,0022 | 0,00496 | 99,03% | PLATINUM |
| SB-Q6_K_XL | 24,87 GiB | 0,0074 | 0,0016 | 0,0011 | 0,0214 | 0,0014 | 0,00657 | 98,64% | PLATINUM |
| SB-Q5_K_XL | 20,82 GiB | 0,0082 | 0,0036 | 0,0031 | 0,0426 | 0,0054 | 0,01257 | 97,98% | PLATINUM |
| SB-Q4_K_XL (por defecto) | 18,95 GiB | 0,0263 | 0,0205 | 0,0089 | 0,0543 | 0,0063 | 0,02326 | 96,98% | PLATINUM |
| SB-IQ4_XS | 17,73 GiB | 0,0325 | 0,0380 | 0,0131 | 0,0676 | 0,0158 | 0,03339 | 96,28% | GOLD |
| SB-Q3_K_XL | 16,11 GiB | 0,0614 | 0,0363 | 0,0316 | 0,0947 | 0,0251 | 0,04982 | 94,53% | GOLD |
| SB-IQ3_XXS | 14,84 GiB | 0,1082 | 0,0710 | 0,0601 | 0,1286 | 0,0374 | 0,08105 | 93,45% | SILVER |
| SB-Q2_K_XL | 13,39 GiB | 0,1411 | 0,1176 | 0,1051 | 0,2177 | 0,0621 | 0,12871 | 90,66% | EXTREME |
| SB-IQ2_XXS | 11,76 GiB | 0,2702 | 0,2494 | 0,2277 | 0,2959 | 0,1199 | 0,23263 | 86,36% | EXTREME |
| SB-IQ1_M | 11,18 GiB | 0,4120 | 0,3740 | 0,3590 | 0,4612 | 0,2017 | 0,36159 | 82,72% | EXTREME |

Rama complementaria ExLlamaV3 (EXL3-SC), medida con exllamav3/eval/qbench.py (noise_floor: true) frente a referencia BF16 (PPL 1,6867, ruido de BF16 0,000086 nats):

| Rama EXL3-SC | Peso | Mean KLD (nats) | Median KLD | P90 KLD | PPL (BF16 a cuantizado) | Tier |
|---|---:|---:|---:|---:|---:|---|
| 4.00bpw_sc | 12,27 GiB | 0,00596 | 0,00167 | 0,01549 | 1,687 a 1,698 | PLATINUM |
| 3.50bpw_sc | 10,86 GiB | 0,01079 | 0,00306 | 0,02816 | 1,687 a 1,705 | GOLD |
| 3.00bpw_sc | 9,44 GiB | 0,02118 | 0,00608 | 0,05528 | 1,687 a 1,726 | GOLD |
| 2.50bpw_sc | 8,02 GiB | 0,04561 | 0,01326 | 0,11871 | 1,687 a 1,773 | GOLD |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: desde 11,18 GiB (SB-IQ1_M) hasta 28,16 GiB (SB-Q8_0) solo en pesos; a ello hay que sumar la cache KV, que depende de la longitud de contexto y de su cuantizacion (BF16, Q8_0 o Q4_0).
- Perfil de 16 GB VRAM (RTX 4080, RTX 5080 o Mac de 16 GB): el autor recomienda SB-Q2_K_XL (13,39 GiB) para chat interactivo de 32K, con maxima de contexto de 17K en BF16, 33K en Q8_0 y 63K en Q4_0; no alcanza 128K en agentes con ninguna cuantizacion de cache KV.
- GPU de 24 GB (RTX 4090, A10G): caben SB-Q4_K_XL (18,95 GiB) y SB-IQ4_XS (17,73 GiB) con margen para cache KV moderada.
- GPU de 32-48 GB (A100 40GB, L40S): SB-Q6_K_XL (24,87 GiB) y SB-Q8_0 (28,16 GiB) con contexto amplio.
- Opciones de despliegue: llama.cpp, ik_llama.cpp, Ollama, LM Studio, vLLM y SGLang para GGUF; ExLlamaV3 para las ramas EXL3-SC.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia interna, la comparativa mas directa es entre las propias variantes del repositorio y el modelo base Qwen/Qwen3.8-27B en BF16:

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen/Qwen3.8-27B (BF16) | 27.320.697.856 | No disponible | Apache 2.0 | safetensors (formato del modelo base) | Referencia de fidelidad; PPL 1,6867 segun el autor |
| SuperBolt Qwen3.8-27B-GGUF SB-Q4_K_XL | 27.320.697.856 | No disponible | Apache 2.0 | GGUF | 18,95 GiB, KLD medio 0,02326, Top-1 96,98% |
| SuperBolt Qwen3.8-27B EXL3-SC 4.00bpw | 27.320.697.856 | No disponible | Apache 2.0 | EXL3 | 12,27 GiB, KLD medio 0,00596, PPL 1,698 |

## Limitaciones y advertencias

- Riesgo de alucinacion: no evaluado en la informacion disponible; las metricas publicadas miden fidelidad respecto a logits de BF16 (KLD y Top-1), no calidad factual.
- Degradacion abrupta en cuantizaciones extremas: SB-IQ2_XXS (KLD medio 0,23263, Top-1 86,36%) y SB-IQ1_M (KLD medio 0,36159, Top-1 82,72%) presentan una perdida de fidelidad muy superior a la de los tiers PLATINUM y GOLD; el autor las clasifica como EXTREME.
- El dominio math es el mas sensible a la cuantizacion en todos los niveles (KLD de 0,0144 en Q8_0 frente a 0,0009 en chat), por lo que conviene elegir variantes altas para cargas matematicas.
- Contexto: la tabla de hardware indica que las variantes de 16 GB no soportan 128K tokens en escenarios de agentes; el limite real depende de la cuantizacion de la cache KV.
- Idiomas soportados: no disponibles; no se puede garantizar cobertura multilingue sin consultar la model card del modelo base.
- Licencia Apache 2.0: permite uso comercial, pero las condiciones del modelo base Qwen/Qwen3.8-27B deben verificarse en su propia model card.
- El repositorio ocupa 191,9 GB, lo que implica descargar solo la variante necesaria en lugar del repositorio completo.
- Las metricas KLD y PPL son mediciones del autor con protocolos propios (120 fragmentos de calibracion, 8 fragmentos por dominio); no equivalen a evaluaciones independientes de calidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/Qwen3.8-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Recursos graficos del repositorio (banner, graficas de benchmarks y perfil X-Ray): https://huggingface.co/superbolt-labs/Qwen3.8-27B-GGUF/resolve/main/assets/
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion proporcionada.
