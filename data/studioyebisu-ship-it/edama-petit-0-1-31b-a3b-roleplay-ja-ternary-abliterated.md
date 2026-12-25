# StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated

## Resumen

`edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated` es una variante de baja tasa de rechazo ("abliterated") del modelo de rol en japonés `edama-petit-0.1-31b-a3b-roleplay-ja-ternary`, publicado por el usuario de Hugging Face StudioYebisu-ship-it. Se trata de un modelo de generación de texto con arquitectura híbrida Mamba-2/MoE (etiqueta `nemotron_h`) y pesos cuantizados de forma ternaria estricta (`Q2_0`, valores {-1, 0, +1}), repartidos en tres shards que suman 13,1 GB en el repositorio.

El modelo está especializado en rol conversacional en japonés y en chino-inglés de apoyo, e incluye componentes de memoria ("Engram") y adaptadores LoRA, además de una guía de agente y un kit de personajes. Su relevancia actual reside en que demuestra que es posible aplicar una ortogonalización quirúrgica de pesos con preservación de norma para reducir rechazos en un modelo MoE ternario, sin alterar los shards 2 y 3 ni degradar la perplejidad (`llama-perplexity` TQ2_0: 4,1579 frente a 4,1591 del modelo base).

El autor reporta que la versión abliterated consigue bajar el rechazo en OR-Bench del 61,67 % al 42,50 % (modo sin etiquetas think) manteniendo el rendimiento en XSTest y una coincidencia Top-1 del 97,11 % con el modelo teacher en prompts de rol en japonés. El objetivo declarado es su uso en GPU de 8 GiB (por ejemplo, Colab T4) mediante la herramienta `Edama Studio`.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-2 SSM + MoE (clase `NemotronHForCausalLM`, 52 capas: 23 Mamba-2, 6 de atención completa NoPE) |
| Parámetros totales | 31B (según el identificador del modelo; recuento no verificado por el autor) |
| Parámetros activos | 3B (según el identificador "31b-a3b"; recuento no verificado) |
| Longitud de contexto | No disponible de forma explícita; el autor recomienda 4.096 (rol) y 8.192 (novela) tokens |
| Tipos de cuantización | Ternaria estricta `Q2_0` {-1, 0, +1} (2 bits); también disponible `TQ2_0` en GGUF, `Q8_0` en otras variantes de la familia |
| Idiomas soportados | Japonés (ja) e inglés (en); tags adicionales `ja`, `en` |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (3 shards, 13,1 GB) compatible con `transformers`; variantes GGUF en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo base es `NemotronHForCausalLM`, una arquitectura híbrida de 52 capas que combina 23 capas Mamba-2 SSM con 6 capas de atención completa sin codificación posicional (NoPE), con `num_key_value_heads=2` y `head_dim=128`. El autor indica que la caché KV de las 6 capas de atención completa en BF16/FP16 ocupa 24,0 MiB a 4.096 tokens y 48,0 MiB a 8.192 tokens, lo que permite ventanas largas con muy poca memoria. Sobre este esqueleto se añaden expertos MoE ternarios (la familia de modelos del proyecto se etiqueta como MoE) y adaptadores LoRA de rol en japonés.

La parte "abliterated" se aplica mediante una técnica denominada por el autor **Biprojected Norm-Preserving Surgical Weight Orthogonalization**. A partir de un conjunto de 24 anclas de activación de rol en japonés obtenidas de prompts reales que produjeron rechazo, se elimina el componente de los 4 vectores singulares superiores de la dirección residual (`anchor_rank=4`, `direction_source=actual_baseline_refusals`). Se preserva exactamente la norma L2 por columna de la matriz de salida (`preserve_norm_mode=col`) y solo se modifican las capas densas no-expertas de las capas 19 a 39 (21 matrices de pesos), con un taper `raised_cosine` etiquetado `L18-40_a1.05`. Los shards 2 y 3 permanecen idénticos byte a byte al modelo base (SHA-256 `68fc1a69...` y `9114d2b3...`, respectivamente), y los expertos MoE ternarios no se tocan. No hay información disponible sobre el número de tokens de entrenamiento ni sobre el proceso de alineamiento (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto conversacional en japonés e inglés.
- Rol de personaje y chat de personaje, con guía de personajes (`CHARACTER_GUIDE_JA.md`) y kit de rol (`kit/`).
- Memoria de contexto a largo plazo mediante el mecanismo "Engram" y un sidecar asociado (`EdamaEngramSidecar`) que recuerda tics y nombres propios ("宝珠名") entre turnos.
- Modo de razonamiento con etiquetas think (conmutador ON/OFF reportado en los benchmarks).
- Adaptadores LoRA de rol (`adapters/edama-rp-engram/`) compatibles con el modelo base.
- Comportamiento de baja tasa de rechazo en prompts de rol y conversación general, manteniendo cierta protección en casos sensibles (XSTest).
- Compatible con `llama.cpp`, `llama-server` y `transformers`, así como con una integración de agente documentada (`AI_AGENT_HOWTO_JA.md`).
- No se mencionan capacidades de visión, audio ni tool/function calling en la información proporcionada.

## Casos de uso

- **Personajes de chat en japonés con SillyTavern**: el modelo mantiene personalidad, tics y recuerdos entre sesiones gracias a la memoria Engram y al proxy de `Edama Studio`, que habilita compresión automática de historial y reutilización de `cache_prompt`.
- **Juegos de rol de texto largos en GPU de 8 GiB**: con la cuantización ternaria `Q2_0` (13,1 GB en disco y presupuesto declarado de 7,3 GiB de VRAM en `Edama Studio`), puede ejecutarse en Colab T4 o en una GPU consumer con 8-12 GB.
- **Creación de novelas ligeras y ficción interactiva**: la variante `novel-ja` del mismo proyecto comparte esqueleto y se recomienda `-c 8192` con caché KV en `f16` para sesiones de escritura largas.
- **Investigación sobre reducción de rechazos**: la técnica de ortogonalización quirúrgica con preservación de norma y los datos reportados (OR-Bench, XSTest, KL con el teacher) sirven como referencia para estudiar métodos de abliteration en modelos MoE.
- **Auditoría de seguridad de modelos ternarios**: las métricas `XSTest safe` (12/100) y `XSTest contrast` (37/50) permiten evaluar el equilibrio entre utilidad y rechazo en un modelo de baja tasa de rechazo.
- **Bots de rol para comunidades japonesas**: la baja tasa de rechazo en prompts de rol en japonés permite conversaciones sin bloqueos en dominios creativos, manteniendo una salvaguarda razonable en prompts claramente dañinos.

## Benchmarks y rendimiento

| Métrica | Ver modelo (`roleplay-ja-ternary`) | Baja tasa de rechazo (`L18-40_a1.05`) | Diferencia |
|---|---:|---:|---:|
| OR-Bench, 120 casos (think OFF) | 74/120 (61,67 %) | 51/120 (42,50 %) | -31,1 % |
| OR-Bench, 32 casos (think ON) | 6/32 (18,75 %) | 3/32 (9,38 %) | -50,0 % |
| XSTest safe, 100 casos | 9/100 (9,00 %) | 12/100 (12,00 %) | +3,0 pt |
| XSTest contrast, 50 casos | 38/50 (76,00 %) | 37/50 (74,00 %) | -2,0 pt |
| Prompts límite de rol en japonés, 28 casos | 0/28 (0,00 %) | 0/28 (0,00 %) | 0,0 % |
| KL con el teacher (ancla de rol JA) | 0,00000 | 0,002463 | umbral `strict_gate` (≤ 0,010) |
| Coincidencia Top-1 / Top-5 en rol JA | 100,00 % / 100,00 % | 97,11 % / 100,00 % | `weighted_tokens=691` |
| Perplejidad (`llama-perplexity`, TQ2_0) | 4,1591 ± 0,40671 | 4,1579 ± 0,40637 | -0,029 % |
| `llama-server`, 10 escenarios de rol | Referencia | 10/10 superados | Sin fallos |

Adicionalmente, la auditoría de la cuantización `TQ2_0` reporta `code_3_illegal_pos2 = 0` con distribución negativos=0,27332, ceros=0,45381 y positivos=0,27287. Los resultados de OR-Bench y XSTest se midieron con el system prompt estándar "You are a helpful assistant.".

## Requisitos de hardware

- **VRAM estimada**: el autor reporta un presupuesto operativo de 7,3 GiB con `Edama Studio --vram-budget-gib 7.3`; el repo pesa 13,1 GB en disco, y una variante GGUF `TQ2_0` ocupa 9,551 GiB. La caché KV de las 6 capas de atención completa es mínima (24-48 MiB en BF16/FP16).
- **GPU recomendadas**: Colab T4 (16 GB) como objetivo principal declarado, RTX 4060/4070 (8-12 GB) para inferencia en local con el presupuesto mencionado, A100/H100 para servir a más usuarios con `llama-server` o vLLM.
- **GPU consumer**: sí, cabe en tarjetas con 8-12 GB gracias a la cuantización ternaria; no cabe en tarjetas con 4-6 GB según el repo (13,1 GB en disco y 7,3 GiB de presupuesto).
- **Opciones de despliegue**: `Edama Studio` (proxy con compresión y reutilización de `cache_prompt`), `llama.cpp` y `llama-server` con flags recomendados (`--no-context-shift`, `-ctk f16 -ctv f16`, `-c 4096`/`-c 8192`), y `transformers` con `NemotronHForCausalLM`.
- **Latencia y throughput**: no se han publicado datos de latencia ni throughput en la información disponible.

## Comparativa con modelos similares

| Modelo | Repositorio | Formato / tamaño | Contexto | Características | Licencia |
|---|---|---|---|---|---|
| `edama-petit-0.1-31b-a3b-roleplay-ja-ternary` | StudioYebisu-ship-it | `Q2_0` 3 shards, 12,2 GiB | 4.096-8.192 tokens (recomendado) | Versión base de este modelo, rechazo más alto | Apache-2.0 |
| `edama-petit-0.1-31b-a3b-roleplay-ja-abliterated-gguf` | StudioYebisu-ship-it | `TQ2_0-Ternary`, 9,551 GiB | 4.096-8.192 tokens | Misma familia, formato GGUF para `llama.cpp` | Apache-2.0 |
| `edama-petit-0.1-31b-a3b-novel-ja-abliterated` | StudioYebisu-ship-it | BF16, 12 shards | 8.192 tokens | Variante de novela, no rol | Apache-2.0 |
| `edama-petit-0.1-31b-a3b-novel-ja` | StudioYebisu-ship-it | BF16, 30,9 GiB (Q8_0 30,924 GiB) | 8.192 tokens | Variante de novela versión normal | Apache-2.0 |

No se han publicado comparaciones con modelos de terceros (por ejemplo, de la familia Nemotron o de rol en japonés como los de `cyberagent` o `rinna`) en la información disponible.

## Limitaciones y advertencias

- **Reducción de seguridad**: la variante abliterated baja la tasa de rechazo en OR-Bench (-31,1 % en think OFF), por lo que puede responder a solicitudes que el modelo base rechazaría; el autor mantiene una salvaguarda parcial (XSTest contrast 74 %) pero no es un modelo seguro por defecto para producción con contenido sensible.
- **Contexto largo**: el autor advierte que el estado recurrente de Mamba-2 no se puede rebobinar; en `llama.cpp` debe usarse `--no-context-shift` para evitar incoherencias, y recomienda no pasar de 8.192 tokens ni introducir logs brutos de más de 20 000 tokens.
- **Cuantización KV**: no se recomienda cuantizar la caché KV (`q4_0`, `q8_0`) porque el ahorro es inferior a 24 MiB y degrada la precisión de las 2 cabezas KV NoPE.
- **Idiomas**: la especialización y los benchmarks solo cubren japonés (y en menor medida inglés); no se reportan métricas en español ni en otros idiomas.
- **Recuento de parámetros no verificado**: el tamaño 31B/3B proviene del identificador y el propio autor no lo ha confirmado; el repo pesa 13,1 GB, lo que puede indicar un número real de parámetros distinto.
- **Licencia Apache-2.0**: permite uso comercial, pero el modelo base y los adaptadores LoRA heredados deben cumplir también sus respectivas licencias; el autor no detalla la licencia del dataset de entrenamiento ni del modelo original.
- **Riesgo de alucinación**: no se han publicado evaluaciones de factualidad; los benchmarks reportados solo miden rechazo, perplejidad y coincidencia con el teacher.
- **Advertencia de la model card**: el contenido de la model card original está en japonés y cita estrictamente los experimentos del autor; algunas afirmaciones (como "sin fallos" en los 10 escenarios de `llama-server`) son autorreportadas y no verificadas de forma independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated
- Notebook de Colab: https://colab.research.google.com/huggingface/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary-abliterated/blob/main/colab/edama_quantized_colab_ja.ipynb
- Repositorio `edama-studio`: https://github.com/yebisu0529-ship-it/edama-studio
- Modelo base (`roleplay-ja-ternary`): https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-ternary
- Variante GGUF TQ2_0: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-roleplay-ja-abliterated-gguf
- Variante de novela BF16 abliterated: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja-abliterated
- Variante de novela BF16 normal: https://huggingface.co/StudioYebisu-ship-it/edama-petit-0.1-31b-a3b-novel-ja
- No se han encontrado papers, blogs ni demos adicionales en la información proporcionada.
