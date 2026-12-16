# superbolt-labs/Qwen4-35B-A3B-EXL3

## Resumen

`superbolt-labs/Qwen4-35B-A3B-EXL3` es una familia de cuantizaciones EXL3-SC (self-calibrated QTIP lattice) publicada por superbolt-labs para ExLlamaV3, TabbyAPI y Basalt. A pesar del nombre del repositorio, la model card identifica como modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, un transformer denso de 42 capas, y no un modelo Qwen; la etiqueta del identificador y el modelo real no coinciden.

El valor diferencial no es el modelo en si, sino el proceso de cuantizacion: perfilado estatico y por forward-hooks ("Model X-Ray") sobre 643 tensores 2D de pesos, con 32 tensores outlier identificados, promocion de bloques sensibles (`[0, 1, 8, 9, 22, 23]`) un nivel de precision y preservacion de `token_embd` en BF16. La calibracion se realiza con una matriz de importancia de 120 chunks en GPU, combinando rollouts del propio modelo con un corpus multidominio disjunto verificado por SHA-256.

La verificacion se hace midiendo divergencia KL forward y acuerdo Top-1 frente a los logits de referencia en BF16 en cinco dominios (coding, chat, long_context, math, tool_use). El resultado son 10 variantes de cuantizacion entre 8,04 GiB y 4,19 GiB, con tres niveles clasificados como Platinum y uno como Gold. Es relevante ahora porque permite ejecutar el modelo base en GPUs de consumo de 16-24 GB con perdida de calidad medible y cuantificada, algo poco habitual en fichas de cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 42 capas (segun model card) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la ficha; la tabla de hardware menciona escenarios de 32K y 128K tokens |
| Tipos de cuantizacion | EXL3-SC (QTIP lattice self-calibrated): SB-Q8_0, SB-Q6_K_XL, SB-Q5_K_XL (por defecto), SB-Q4_K_XL, SB-IQ4_XS, SB-Q3_K_XL, SB-IQ3_XXS, SB-Q2_K_XL, SB-IQ2_XXS, SB-IQ1_M |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | EXL3-SC (libreria `exllamav3`); el modelo base se distribuye en BF16 (safetensors) |

## Arquitectura y entrenamiento

El modelo base es `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`, descrito en la model card como un transformer denso de 42 capas. No se proporcionan datos sobre numero de tokens de entrenamiento, composicion del dataset, ni si hubo RLHF o DPO. Tampoco se detalla si el modelo base incorpora innovaciones como decodificacion especulativa o atencion lineal; la model card menciona bloques MTP/NextN como candidatos a bloqueo de precision, lo que sugiere soporte de prediccion multi-token en el modelo base, pero el campo aparece como `None` (sin bloques bloqueados).

El proceso de cuantizacion si esta descrito con detalle. La etapa Model X-Ray escanea 643 tensores 2D de pesos, marca 32 como outliers de alta curtosis y promociona los bloques `[0, 1, 8, 9, 22, 23]` un nivel de precision. La calibracion on-policy combina rollouts autenticos del modelo con un corpus multidominio disjunto (SHA-256) para construir una matriz de importancia de 120 chunks en GPU, evitando deriva de calibracion. Finalmente, la verificacion 5-Domain KLD mide divergencia KL forward y Top-1 frente a logits de referencia BF16 sobre 8 chunks por dominio en coding, chat, long_context, math y tool_use.

## Capacidades

- Generacion de texto en el pipeline `text-generation`.
- Razonamiento, codigo, matematicas y uso de herramientas: la propia verificacion KLD cubre los dominios coding, chat, math y tool_use, lo que indica que el modelo base esta orientado a esas tareas.
- Contexto largo: la tabla de hardware planifica escenarios de 32K y 128K tokens, con KV cache en BF16, Q8_0 o Q4_0.
- Soporte de agentes y multi-step reasoning: la tabla de hardware incluye una fila "Multi-Agent Swarm / Parallel C..." (texto truncado en la informacion disponible) y calcula cuantos agentes de 128K caben en cada configuracion de VRAM.
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Chat interactivo en GPU de consumo: con la variante `SB-Q8_0` (8,04 GiB) y KV cache en Q8_0, una RTX 4090 de 24 GB soporta hasta 162K tokens de contexto, suficiente para conversaciones multi-turno largas sin salir de una GPU consumer.
- Despliegue en 16 GB de VRAM: en una RTX 4080/5080 o Mac de 16 GB, `SB-Q8_0` con KV en Q4_0 permite hasta 140K tokens, lo que habilita un agente de 128K en una sola tarjeta.
- Enjambre de agentes en paralelo: en 32 GB (RTX 5090 o Mac de 32 GB), la tabla de hardware indica hasta 3 agentes de 128K con KV en Q4_0, util para pipelines multi-agente con estado compartido.
- Generacion de codigo asistida: la variante por defecto `SB-Q5_K_XL` (6,21 GiB) mantiene un KLD de 0,0135 en coding y 96,00% de Top-1, adecuada para autocompletado y refactorizacion en entornos con VRAM limitada.
- Servidor de inferencia con TabbyAPI o Basalt: al ser un formato ExLlamaV3, se integra directamente en servidores compatibles con la API de OpenAI para exponer el modelo a aplicaciones internas.
- Evaluacion de tecnicas de cuantizacion: la matriz de 10 variantes con KLD por dominio y Top-1 permite estudiar el compromiso tamano-calidad en un modelo denso de 42 capas, util para investigacion en compresion de pesos.
- Uso en tareas de matemáticas y tool calling: la verificacion KLD incluye math y tool_use con valores de 0,0099 y 0,0107 en `SB-Q5_K_XL`, lo que respalda su uso en agentes que invocan funciones.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Lo que si se publica es la matriz de verificacion KLD frente a BF16:

| Variante | Tamano | Coding KLD | Chat KLD | Long Ctx KLD | Math KLD | Tool KLD | Mean KLD | Top-1 | Tier |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| `SB-Q8_0` | 8,04 GiB | 0,0021 | 0,0072 | 0,0086 | 0,0031 | 0,0020 | 0,00459 | 98,34% | Platinum |
| `SB-Q6_K_XL` | 6,75 GiB | 0,0039 | 0,0108 | 0,0154 | 0,0044 | 0,0046 | 0,00782 | 97,53% | Platinum |
| `SB-Q5_K_XL` | 6,21 GiB | 0,0135 | 0,0292 | 0,0315 | 0,0099 | 0,0107 | 0,01896 | 96,00% | Platinum |
| `SB-Q4_K_XL` | 5,86 GiB | 0,0302 | 0,0613 | 0,0707 | 0,0285 | 0,0356 | 0,04525 | 93,76% | Gold |
| `SB-IQ4_XS` | 5,62 GiB | 0,0456 | 0,0804 | 0,1120 | 0,0409 | 0,0515 | 0,06606 | 92,25% | Silver |
| `SB-Q3_K_XL` | 5,40 GiB | 0,3459 | 0,6103 | 0,7776 | 0,3141 | 0,3353 | 0,47662 | 79,34% | Extreme |
| `SB-IQ3_XXS` | 4,80 GiB | 0,2193 | 0,3293 | 0,4049 | 0,1579 | 0,2064 | 0,26355 | 84,38% | Extreme |
| `SB-Q2_K_XL` | 4,97 GiB | 0,3589 | 0,6500 | 0,7692 | 0,3025 | 0,4566 | 0,50745 | 78,42% | Extreme |
| `SB-IQ2_XXS` | 4,30 GiB | 1,0104 | 1,7011 | 2,3488 | 0,8373 | 1,1403 | 1,40759 | 64,11% | Extreme |
| `SB-IQ1_M` | 4,19 GiB | 1,5206 | 2,4456 | 3,2888 | 1,2439 | 1,5698 | 2,01376 | 55,36% | Extreme |

## Requisitos de hardware

- VRAM para pesos: entre 4,19 GiB (`SB-IQ1_M`) y 8,04 GiB (`SB-Q8_0`), segun la variante.
- VRAM total con KV cache: la model card detalla las siguientes combinaciones para `SB-Q8_0`:
  - 16 GB (RTX 4080/5080, Mac 16 GB): 39K tokens en BF16, 74K en Q8_0, 140K en Q4_0.
  - 24 GB (RTX 3090/4090): 86K en BF16, 162K en Q8_0, 306K en Q4_0.
  - 32 GB (RTX 5090, Mac 32 GB): 133K en BF16, 251K en Q8_0, 475K en Q4_0.
- Capacidad de agentes de 128K: 0 en 16 GB con BF16; 1 agente en 32 GB con BF16; hasta 3 agentes en 32 GB con KV en Q4_0.
- GPU recomendadas: RTX 4080/5080 (16 GB), RTX 3090/4090 (24 GB), RTX 5090 (32 GB), Apple Silicon de 16 y 32 GB.
- Opciones de despliegue: ExLlamaV3, TabbyAPI y Basalt, segun la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Las alternativas naturales serian otras cuantizaciones del mismo modelo base (`nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16`) en formatos GGUF o AWQ, pero no se han encontrado en la informacion disponible.

## Limitaciones y advertencias

- El identificador del repositorio (`Qwen4-35B-A3B-EXL3`) sugiere un modelo Qwen MoE de 35B con 3B activos, pero la model card describe el modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` como denso de 42 capas. La discrepancia entre nombre y contenido es una advertencia importante antes de usar el modelo.
- El repositorio tiene 0 descargas, 0 likes y un tamano de 0.0 GB en la informacion disponible, lo que sugiere que los pesos pueden no estar subidos o que el repo esta incompleto. Verificar antes de descargar.
- Las variantes clasificadas como Extreme (`SB-Q3_K_XL` y superiores) tienen KLD muy alto (0,26 a 2,01) y Top-1 por debajo del 85%, lo que las hace inadecuadas para produccion.
- A partir de `SB-IQ4_XS` (Silver) el KLD en long_context supera 0,11, con degradacion notable en contextos largos.
- La cuantizacion solo es compatible con ExLlamaV3, TabbyAPI y Basalt; no hay versiones GGUF ni safetensors en este repo.
- No se dispone de informacion sobre sesgos, idiomas soportados ni riesgo de alucinacion especifico del modelo base.
- La licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo base `nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16` de forma independiente.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-EXL3
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Paper de referencia (tag `arxiv:2406.11235`): https://arxiv.org/abs/2406.11235
- Recursos graficos de la model card: https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-EXL3/resolve/main/assets/banner.png y https://huggingface.co/superbolt-labs/Qwen4-35B-A3B-EXL3/resolve/main/assets/plots/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-benchmarks_bars.png
