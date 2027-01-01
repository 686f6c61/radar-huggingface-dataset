# RWKV-OpenWorks/RWKV-Town

## Resumen

RWKV-Town es una familia de pesos y adaptadores basados en RWKV-7 (arquitectura recurrente de tipo RNN lineal, sin atencion cuadratica) publicada por RWKV-OpenWorks para un sandbox experimental de town virtual 3D con NPC multiples y capacidad de detective. El repositorio incluye dos escalas: 1.5B y 2.9B, con pesos base entrenados en tres etapas desacopladas (domain full fine-tuning, adaptadores NoRA de protocolo y alineacion dual-mind, y capsulas de estado recurrente `S_0` para personajes con prompt cero). El objetivo es estudiar fiabilidad de NPC en horizontes largos, memorias epistemicas deterministas y capacidad multi-NPC bajo presupuestos fijos de GPU/VRAM.

La relevancia tecnica esta en la memoria recurrente de coste `O(1)`: cada NPC ocupa un estado de 10.56 MiB en FP16 (2.9B) o ~6.2 MiB (1.5B), lo que permite mantener 512 NPCs de 2.9B residentes en 12.04 GiB de VRAM en una RTX 4090 D 48GB, o 256 NPCs de 1.5B en 16 GB de consumo con 34.46 turns/s. El modelo esta orientado a chino (`zh`) y a generacion de texto, con etiquetas `npc`, `roleplay`, `game-ai`, `state-tuning` y `nora`.

El repositorio, de 19.1 GB, se actualiza activamente (creado el 2026-12-29, actualizado el 2026-12-31) y publica bajo licencia Apache-2.0. La inferencia y el motor de entrenamiento nativo C++/CUDA (`rwkv_lightning_cuda`) se distribuyen en un repositorio externo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (recurrente lineal, sin atencion cuadratica), con adaptadores NoRA y capsulas de estado recurrente `S_0` |
| Parametros totales | Dos escalas: 1.5B y 2.9B (el checkpoint 2.9B Stage 1 indica `1.663B` tokens entrenados, no parametros; parametros exactos no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `ctx=4096` (2.9B Stage 1); `ctx=6144` (2.9B Stage 1+2 flagship) |
| Tipos de cuantizacion | W8A16 (`.rwkvq`), BF16 puro, FP16 (heads ROSA) |
| Idiomas soportados | Chino (`zh`) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rwkvq` (W8A16), `.pth` (BF16), `.rosacopy` (FP16), adaptadores `.pth` |

## Arquitectura y entrenamiento

RWKV-Town emplea una arquitectura de tres etapas desacopladas sobre RWKV-7. La etapa 1 (TownBase) es un fine-tuning completo de dominio que reasigna capacidad desde plantillas genericas de asistente hacia dialogo chino multi-personaje con subtexto y anclaje cotidiano; el modelo 2.9B se entreno con `1.663B` tokens, `ctx=4096` y alcanzo `val_ppl=4.508`. La etapa 2 aplica un adaptador NoRA de alto rango con supervisacion segmentada en mascaras sobre entradas estructuradas `[场景]/[时间]/[关系]/[已知记忆]`, produciendo tres salidas: etiquetas think (calculo interno oculto), `<say>` (habla superficial) y `<act/>` (intencion de accion 3D determinista). El flagship 2.9B Mega-V4 usa `Ortho-NoRA r=128` sobre `106.6k` trayectorias y `465.8M` tokens entrenados, con `ctx=6144` y merge BF16 sin perdida.

La etapa 3 son capsulas de estado recurrente `S_0` que congelan todos los pesos y ajustan solo el estado inicial recurrente para que cada NPC hable en personaje sin inyectar prompts largos de persona en cada turno: 5 capsulas de 6.1 MB (1.5B) y 8 capsulas de 11 MB (2.9B: Abigail, Gus, Pam, 凯尔希, 阿米娅, 明石, 李逍遥, 三月七). Adicionalmente, la etapa 2.5 incorpora cabezas ROSA de copia de salida con estado cross-turn (`r=128` para 1.5B, `r=256` para 2.9B) que reportan `100.0%` de recall verbatim OOD en Exact-4 a lo largo de `H=2..35` y `K=2..6` sin tokens extra de prompt. El tokenizador es el oficial RWKV World (`V=65536`, `rwkv_vocab_v20230424.txt`). No hay datos publicados sobre RLHF o DPO en la informacion disponible.

## Capacidades

- Generacion de texto en chino con dialogo multi-personaje, subtexto y anclaje cotidiano.
- Razonamiento dual-mind: salida interna con etiquetas think, habla superficial `<say>` y accion 3D `<act/>`.
- Acciones deterministas de mundo 3D mediante intenciones `<act/>` (game-ai).
- Memoria episodica cross-turn mediante estado recurrente `S_0` y cabezas ROSA de copia de salida con estado.
- Roleplay en personaje con prompt cero, usando capsulas de estado por NPC.
- Capacidad multi-NPC concurrente (hasta 512 instancias de 2.9B o 256 de 1.5B segun el modo de despliegue).
- Soporte de estado recurrente de coste `O(1)` con paginacion de tres niveles (VRAM/RAM/SQLite).
- No se documentan capacidades de tool calling, function calling, vision, audio ni agentes genericos fuera del sandbox de NPC.

## Casos de uso

- Simulacion de pueblos virtuales con NPC multiples: el modelo mantiene cientos de instancias concurrentes con estado recurrente de ~6-10 MiB por NPC, permitiendo un town 3D con 256-512 NPCs activos bajo un presupuesto de VRAM fijo en una sola GPU.
- Juegos de detectives y narrativa interactiva: las entradas estructuradas `[场景]/[时间]/[关系]/[已知记忆]` y la etapa dual-mind permiten al NPC detectar contradicciones y razonar sobre pistas sin prompts largos, con el adaptador Mega-V4 `r=128` para el tier 2.9B.
- NPCs persistentes entre sesiones: la paginacion en tres niveles (L1 VRAM, L2 RAM, L3 SQLite) permite guardar y reanudar estados de personaje con 0 I/O a disco declarado en modo residente, util para partidas largas.
- Roleplay de personaje con prompt cero: las capsulas `S_0` de 5, 6.1 o 11 MB permiten cambiar de personaje sin reescribir el prompt, util para sistemas de dialogo con muchos personajes distintos.
- Recuerdo verbatim en conversacion: las cabezas ROSA con estado logran `100.0%` de recall OOD Exact-4 en `H=2..35`, adecuado para puzzles de detective o pistas que deben repetirse literalmente.
- Generacion de acciones de mundo 3D: la salida `<act/>` se puede interpretar en un motor de juego para movimiento, interaccion con objetos y rutinas diarias.
- Benchmarking de fiabilidad a largo horizonte: el sandbox sirve para medir deriva de personaje y consistencia epistemica bajo presupuestos de VRAM fijos, con metricas P50/P95 ya reportadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de rendimiento declarados por el autor son los siguientes:

| Escenario | Configuracion | Resultado |
|---|---|---|
| 512 NPCs 2.9B residentes | 1 x RTX 4090 D 48GB, `base_L1=512_resident` | 12.04 GiB VRAM, 18.90-22.48 turns/s, P50 = 860 ms, P95 = 1,080 ms, 0 I/O, 10.56 MiB FP16 por NPC |
| 512 NPCs 2.9B paginados | L1=16 VRAM / L2=32 RAM / L3 SQLite | 7,123-7,287 MiB VRAM (plano), 10.00-12.07 turns/s |
| 256 NPCs 1.5B residentes | GPU de consumo 16 GB | 34.46 turns/s (2,324 tok/s), P50 = 458 ms, P95 = 514 ms, +1.56 GiB VRAM, ~6.2 MiB/NPC |
| Recall ROSA 1.5B | Cross-turn stateful, `H=2..35`, `K=2..6` | 100.0% verbatim OOD Exact-4, 0 tokens extra de prompt |
| Val ppl 2.9B Stage 1 | `ctx=4096`, 1.663B tokens | 4.508 |

## Requisitos de hardware

- 1.5B W8A16 (Stage 1+2 merged): 1.60 GiB de pesos; cabe en GPUs de consumo de 6-8 GB. Con 256 NPCs residentes ocupa +1.56 GiB de estado, por lo que una GPU de 16 GB es suficiente.
- 1.5B BF16: pesos no publicados en BF16 para el tier 1.5B en la informacion disponible (solo W8A16, adaptadores y estados).
- 2.9B BF16: 5.50 GiB de pesos; requiere GPU de 12 GB o mas (tier "2.9B pure-BF16 high-precision benchmark tier (12 GB+ VRAM)").
- 2.9B W8A16: 3.00 GiB de pesos; destinado a GPUs de 8-12 GB.
- 512 NPCs 2.9B residentes: verificado en una RTX 4090 D 48GB (12.04 GiB de VRAM).
- 512 NPCs 2.9B paginados: requiere 16 en VRAM mas 32 en RAM como aprox. (`L1=16 VRAM / L2=32 RAM`).
- Opciones de despliegue: motor nativo C++/CUDA `rwkv_lightning_cuda` con servidor HTTP; no se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: P50 = 458 ms y P95 = 514 ms en 1.5B con 256 NPCs; P50 = 860 ms y P95 = 1,080 ms en 2.9B con 512 NPCs residentes (2.9B paginado: 10.00-12.07 turns/s).
- Inferencia y entrenamiento: el motor C++/CUDA es necesario para el despliegue de referencia; el repo publica `rwkv_lightning_cuda` como dependencia externa.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV-Town 1.5B (W8A16) | ~1.5B | no disponible (ctx 2.9B = 4096-6144; 1.5B no indicado) | 34.46 turns/s, 256 NPCs en 16 GB | Apache-2.0 | Hugging Face, repo RWKV-OpenWorks |
| RWKV-Town 2.9B (BF16/W8A16) | ~2.9B | 4096-6144 | 18.90-22.48 turns/s, 512 NPCs en 12.04 GiB | Apache-2.0 | Hugging Face, repo RWKV-OpenWorks |
| Modelos NPC/roleplay en chino de tamanos similares | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de comparaciones con otros modelos de NPC o roleplay de RWKV o de arquitecturas equivalentes; los datos de referencia son unicamente las dos escalas (1.5B y 2.9B) del propio RWKV-Town.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion disponible; el entrenamiento esta orientado a chino y a dominio de dialogo/NPC, con capacidad generica de asistente reasignada por diseno.
- Riesgo de alucinacion: no evaluado con benchmarks publicos; la fiabilidad se mide solo con metricas de recall ROSA y consistencia de estado, no con evaluacion factual general.
- Limitaciones de idioma: el modelo esta declarado unicamente para chino (`zh`); el rendimiento en castellano u otros idiomas no esta documentado.
- Restricciones de licencia: Apache-2.0 permite uso comercial con atribucion; no se indican restricciones adicionales en la model card.
- Caveats de produccion: la inferencia de referencia depende de un motor C++/CUDA externo (`rwkv_lightning_cuda`), no de runtimes habituales como vLLM, llama.cpp o Hugging Face Transformers; el repositorio de 19.1 GB mezcla pesos, adaptadores, estados y tokenizador, por lo que conviene seleccionar solo el tier necesario.
- Los pesos 1.5B solo se publican en W8A16 (mas adaptadores y estados), no en BF16; el estado recurrente `S_0` esta ligado a cada personaje y no es portable entre modelos o tamanos.
- El benchmark de 512 NPCs se verifico en una GPU concreta (RTX 4090 D 48GB); el rendimiento en otras GPUs puede variar.
- El proyecto es un sandbox experimental de investigacion; los autores no publican evaluaciones independientes ni versionado estable.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RWKV-OpenWorks/RWKV-Town
- Motor de inferencia y entrenamiento C++/CUDA: https://github.com/w1c2j3/rwkv_lightning_cuda
- Repositorio de pesos: incluido en el repo de Hugging Face (carpetas `1.5b-v1/`, `2.9b-detective-bf16/`, `vocab/`)
- Paper, blog, demo y evaluaciones externas: no disponible en la informacion proporcionada.
