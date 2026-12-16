# oneiron-dev/Qwen3-4B-DFlash2-GGUF

## Resumen

Qwen3-4B-DFlash2-GGUF es un modelo borrador (draft model) para decodificacion especulativa sobre `Qwen/Qwen3-4B`, publicado por el usuario `oneiron-dev`. No es un modelo generativo autonomo: es un drafter de 5 capas que acelera la inferencia del modelo objetivo Qwen3-4B en `llama.cpp` mediante el tipo de especulacion `draft-dflash2`. El autor reporta 464,16 tok/s en una RTX 4090 con el objetivo cuantizado en Q4_K_M, frente a 242,99 tok/s sin especulacion (1,910x).

La relevancia practica reside en que permite casi duplicar el throughput de decodificacion de un modelo de 4B en una GPU de consumo, con un coste de VRAM adicional de 1.174 MiB y sin parches en el motor: solo requiere `llama.cpp` b12377 o superior. La version v2 introduce un backbone ALL-SWA-2048 (sliding window de 2048) adaptado en BF16 on-policy, cuantizacion mixta Q4_0-mix/Q4_0_D2 y cabezas de vocabulario recortado (VocaTrim `d2t` de 65K y 98K tokens).

Los pesos completos del repositorio suman 632.360.192 parametros de drafter, con un tamano total de repo de 5,4 GB repartido en varios ficheros GGUF. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer draft de 5 capas con ALL-SWA (sliding window de 2048), `block_size=16`, 5 target taps `[1, 9, 17, 25, 33]`, `mask_token_id=151669` |
| Parametros totales | 632.360.192 (drafter); el modelo objetivo Qwen3-4B es aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | Ventana deslizante de 2048 tokens en el drafter; el contexto efectivo lo fija el modelo objetivo (ejemplo de referencia con `-c 4096`) |
| Tipos de cuantizacion | Q4_0-mix (selector y convolucion causal en Q8_0), Q4_0_D2 (selector y convolucion en F16), Q4_0, Q8_0, Q4_K_M (variantes del drafter); cabezas VocaTrim d2t en Q4_0 y Q8_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El drafter es un transformer de 5 capas con atencion de ventana deslizante de 2048 tokens en todas las capas (ALL-SWA), lo que mantiene constante el KV cache del borrador incluso a contextos largos. Emite bloques de 16 tokens candidatos por paso (`block_size=16`) y condiciona la prediccion a 5 taps del modelo objetivo en las posiciones `[1, 9, 17, 25, 33]`. La cabeza de salida original cubre 151.936 tokens; las variantes VocaTrim `d2t` la recortan a 65.536 o 98.304 tokens para reducir el coste de la `lm_head`.

El entrenamiento parte de `RedHatAI/Qwen3-4B-speculator.dflash2` (ALL-SWA-2048) y se adapta a `block_size=16` sobre trayectorias on-policy generadas con `Qwen/Qwen3-4B` en BF16 completo. Se emplea un selector de candidatos residual con delta atado (tied-delta) y destilacion KL dispersa top-64. La cuantizacion mixta mantiene los codebooks del selector y las proyecciones de convolucion causal en Q8_0 (Q4_0-mix) o F16 (Q4_0_D2) mientras el backbone del drafter se cuantiza a Q4_0.

## Capacidades

- Decodificacion especulativa como modelo borrador para `Qwen/Qwen3-4B` en `llama.cpp` con `--spec-type draft-dflash2`.
- Generacion de bloques de 16 tokens candidatos por paso, con profundidad configurable (`--spec-draft-n-max`, valor recomendado 11).
- Soporte de muestreo probabilistico del borrador mediante `--spec-draft-sampling probabilistic` (por defecto, greedy).
- Compatibilidad con KV cache cuantizado `q8_0` en el modelo objetivo.
- No es un modelo conversacional autonomo: hereda las capacidades de Qwen3-4B (razonamiento, codigo, matematicas, tool calling) solo en la medida en que el objetivo las ejecuta; el drafter unicamente propone tokens.
- Capacidades multilingues: limitadas al modelo objetivo; el drafter declara solo `en`.

## Casos de uso

- Servicio de inferencia de baja latencia en GPU de consumo: desplegar `Qwen3-4B-Q4_K_M.gguf` con el drafter `d2t98k-Q4_0` en una RTX 4090 permite pasar de 242,99 a 464,16 tok/s en decodificacion greedy, util para chat interactivo con un solo usuario.
- Generacion de codigo en produccion: la categoria `coding` alcanza 489,51 tok/s (2,013x) con longitud de aceptacion 3,96, adecuado para asistentes de autocompletado o generacion de parches en pipelines de CI/CD.
- Razonamiento matematico y extraccion estructurada: `math` llega a 700,83 tok/s (2,882x) y `extraction` a 604,03 tok/s (2,493x), escenarios donde la salida es muy predecible y la aceptacion del borrador es alta.
- Despliegue en servidor local con `llama-server`: el ejemplo del autor usa `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on` con KV `q8_0`, configuracion valida para un unico usuario en una GPU de 24 GB.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio incluye un benchmark reproducible sobre 80 prompts de MT-Bench con orden simetrico A/B/B/A, util como referencia para comparar drafters.
- Reduccion de coste por token en entornos con VRAM limitada: el overhead del drafter es de 1.174 MiB sobre los 3.248 MiB del objetivo, por lo que cabe en GPUs de 8-12 GB con cuantizaciones mas agresivas del objetivo.

## Benchmarks y rendimiento

Resultados del autor en RTX 4090 con `llama.cpp` upstream, 80 prompts de MT-Bench (`question.jsonl`), decodificacion greedy, un usuario, `-c 4096`, KV `q8_0`, `--spec-draft-n-max 11`:

| Arm | tok/s ponderado | vs Plain | vs DFlash v1 | Long. acept. | VRAM pico (MiB) |
|---|---:|---:|---:|---:|---:|
| Plain target (dos ejecuciones en frio) | 242,99 | baseline | — | — | 3248 |
| `ngram-mod` | 244,13 | 1,005x | — | — | — |
| Anbeeld DFlash v1 Q4_K_M | 322,33 | 1,327x | baseline | 2,58 | — |
| v2 ALL-SWA Q8_0 (152K full) | 443,72 | 1,826x | 1,377x | 3,76 | 4350 |
| v2 ALL-SWA Q4_K_M (152K full) | 451,51 | 1,858x | 1,401x | 3,70 | 4062 |
| v2 ALL-SWA Q4_0-mix (152K full) | 453,77 | 1,867x | 1,408x | 3,76 | 4094 |
| v2 ALL-SWA Q4_0_D2 (152K full) | 451,91 | 1,860x | 1,402x | 3,76 | 4178 |
| v2 ALL-SWA Q4_0-mix + d2t-65K Q4_0 | 455,06 | 1,873x | 1,412x | 3,66 | 4312 |
| v2 ALL-SWA Q4_0-mix + d2t-98K Q4_0 | 464,16 | 1,910x | 1,440x | 3,75 | 4422 |
| v2 ALL-SWA Q4_0_D2 + d2t-65K Q8_0 | 446,98 | 1,839x | 1,387x | 3,65 | 4478 |
| v2 ALL-SWA Q4_0_D2 + d2t-65K Q4_0 | 454,68 | 1,871x | 1,411x | 3,66 | 4398 |

Desglose por categoria del brazo ganador (Q4_0-mix + d2t-98K Q4_0):

| Categoria | tok/s ponderado | vs Plain | Long. acept. |
|---|---:|---:|---:|
| coding | 489,51 | 2,013x | 3,96 |
| extraction | 604,03 | 2,493x | 5,02 |
| humanities | 379,04 | 1,559x | 3,02 |
| math | 700,83 | 2,882x | 5,83 |
| reasoning | 504,65 | 2,077x | 4,09 |
| roleplay | 369,39 | 1,519x | 2,96 |
| stem | 421,95 | 1,735x | 3,39 |
| writing | 414,41 | 1,707x | 3,33 |

El autor reporta cero divergencias por encima de un margen de logit de 0,50 en el brazo ganador.

## Requisitos de hardware

- VRAM pico medida: 4.422 MiB con objetivo `Qwen3-4B-Q4_K_M`, drafter ganador y KV `q8_0` a `-c 4096` (objetivo solo: 3.248 MiB; overhead del drafter: 1.174 MiB).
- GPU de referencia: NVIDIA RTX 4090. No se han publicado mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo con al menos 6 GB de VRAM efectiva usando el objetivo en Q4_K_M y contexto de 4096; con contexto mayor o cuantizaciones mas altas del objetivo se requiere mas memoria.
- Despliegue: `llama.cpp` b12377 o superior (binario `llama-server` o `llama-cli`) con `-md` para el drafter, `--spec-type draft-dflash2`, `-ngl 99 -ngld 99`, `-fa on` y KV `q8_0`.
- Throughput medido: 464,16 tok/s (ganador) frente a 242,99 tok/s sin especulacion, en un unico usuario y decodificacion greedy. No se proporcionan datos de latencia por token ni de throughput con batching (`-np` mayor que 1).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (tok/s en RTX 4090) | Licencia |
|---|---|---:|---|---:|---|
| oneiron-dev Qwen3-4B-DFlash2-GGUF (v2, d2t-98K) | Drafter especulativo ALL-SWA | 632 M | SWA 2048 | 464,16 | apache-2.0 |
| Anbeeld DFlash v1 Q4_K_M | Drafter especulativo | no disponible | no disponible | 322,33 | no disponible |
| `ngram-mod` (integrado en llama.cpp) | Especulacion por n-gramas | 0 (sin pesos) | no aplica | 244,13 | MIT (llama.cpp) |
| RedHatAI/Qwen3-4B-speculator.dflash2 | Drafter base (punto de partida) | no disponible | SWA 2048 | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autonomo: sin `Qwen/Qwen3-4B` como objetivo no genera texto util. La calidad de la salida depende integramente del modelo objetivo.
- Requiere `llama.cpp` b12377 o superior; versiones anteriores no reconocen `--spec-type draft-dflash2`.
- El drafter declara unicamente ingles; en otros idiomas la tasa de aceptacion puede degradarse, aunque no se han publicado mediciones al respecto.
- Las mediciones provienen de un unico usuario, decodificacion greedy y una RTX 4090; no hay datos de batching, contextos superiores a 4096 ni de otras GPU.
- La ventana deslizante de 2048 en el drafter limita su capacidad de aprovechar contexto muy largo, aunque el KV cache del borrador permanezca constante.
- Riesgo de alucinacion: heredado del modelo objetivo Qwen3-4B; la verificacion del objetivo en decodificacion especulativa mitiga errores del borrador, pero no los del objetivo.
- Licencia Apache 2.0 en el drafter; el uso comercial del conjunto depende tambien de la licencia de `Qwen/Qwen3-4B` (Apache 2.0) y de `RedHatAI/Qwen3-4B-speculator.dflash2`, cuya licencia no se detalla en la informacion disponible.
- El repositorio ocupa 5,4 GB por incluir multiples variantes GGUF; para produccion conviene descargar solo el fichero necesario.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-4B-DFlash2-GGUF
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base del drafter: https://huggingface.co/RedHatAI/Qwen3-4B-speculator.dflash2
- GGUF del objetivo: https://huggingface.co/Qwen/Qwen3-4B-GGUF
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
