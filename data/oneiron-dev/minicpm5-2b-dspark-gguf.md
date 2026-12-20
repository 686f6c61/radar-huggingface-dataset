# oneiron-dev/MiniCPM5-2B-DSpark-GGUF

## Resumen

MiniCPM5-2B-DSpark-GGUF es un modelo borrador (draft model) para decodificacion especulativa, publicado por el usuario oneiron-dev en Hugging Face y derivado de `openbmb/MiniCPM5-2B-DSpark`, a su vez construido sobre el modelo base `openbmb/MiniCPM5-2B` de OpenBMB. No es un modelo generativo autonomo: su funcion es proponer varios tokens en paralelo que el modelo objetivo (MiniCPM5-2B) verifica en una sola pasada, acelerando la inferencia en `llama.cpp`.

La relevancia de esta publicacion radica en que el modelo DSpark original se distribuia en safetensors BF16 sin builds GGUF oficiales, y esta version aporta cuantizaciones GGUF optimizadas (v2) con la proyeccion Markov `markov_w2` cuantizada y reduccion de vocabulario VocaTrim `d2t`. Segun la model card, en una RTX 4090 con `llama.cpp` upstream alcanza 721,57 tok/s sobre 80 prompts de MT-Bench, un 2,150x sobre el modelo objetivo sin borrador (335,64 tok/s), con 4,07 tokens aceptados por paso y 2886 MiB de VRAM pico.

El borrador tiene `block_size=7`, 5 capas y 323.776.001 parametros en los metadatos del Hub, y se distribuye bajo licencia Apache 2.0 para uso con modelos MiniCPM5-2B en ingles y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borrador de decodificacion especulativa DSpark (5 capas, `block_size=7`) con proyeccion Markov secuencial y cabeza de confianza; no disponible el detalle completo de la arquitectura interna |
| Parametros totales | 323.776.001 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (depende del modelo objetivo; el ejemplo de la model card usa `-c 4096`) |
| Tipos de cuantizacion | GGUF: Q4_0, Q4_K_M, Q8_0 (sobre `markov_w2`), con variantes DS2 y MW2Q8; `markov_w1.weight` en F16 y `conf_proj.*` en F32 |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (para `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa de tipo DSpark con `block_size=7` y 5 capas, disenado para proponer hasta 7 tokens por paso que el modelo objetivo MiniCPM5-2B verifica en una unica pasada. Incluye una proyeccion Markov secuencial con matriz `markov_w2.weight` de 130.560 filas y una cabeza de confianza (`conf_proj.*`) que permite descartar propuestas de baja probabilidad mediante `--spec-draft-p-min`. La version v2 mantiene `markov_w1.weight` en F16 y `conf_proj.*` en F32, mientras cuantiza `markov_w2.weight` en Q4_0, Q4_K o Q8_0 para reducir el ancho de banda de la GEMV Markov en cada paso de borrador.

Sobre esa base se aplica VocaTrim `d2t`, una reduccion de las cabezas de borrador a 49K, 65K o 98K entradas que recorta simultaneamente `output.weight` y `markov_w2.weight`. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo etapas de RLHF o DPO; la model card solo documenta la conversion, cuantizacion y evaluacion del modelo derivado de `openbmb/MiniCPM5-2B-DSpark`.

## Capacidades

- Generacion de texto como borrador especulativo: propone hasta 7 tokens por paso para verificacion por MiniCPM5-2B.
- Decodificacion especulativa integrada en `llama.cpp` upstream (b13171 o superior) mediante `--spec-type draft-dspark`.
- Control de aceptacion mediante cabeza de confianza y parametro `--spec-draft-p-min`.
- Reduccion de vocabulario VocaTrim `d2t` (49K, 65K, 98K) para acelerar la verificacion.
- Soporte de generacion codiciosa (greedy) y muestreo no codicioso (T=1.0, top_p=0.95, top_k=20 evaluado en la model card).
- Capacidades multilingues heredadas del modelo objetivo: ingles y chino.
- No es un modelo autonomo: no realiza tool calling, razonamiento multi-paso ni generacion de codigo por si mismo; esas capacidades dependen de MiniCPM5-2B.

## Casos de uso

- Aceleracion de servidores de inferencia con `llama-server`: cargar el borrador junto a `MiniCPM5-2B-Q4_K_M.gguf` con `-md` y `--spec-type draft-dspark` para multiplicar el throughput de decodificacion (2,150x medido en RTX 4090) sin cambios en el cliente.
- Despliegue de bajo presupuesto de VRAM: el borrador anade unos 912 MiB sobre los 1974 MiB del objetivo, permitiendo servir MiniCPM5-2B cuantizado con aceleracion especulativa en GPUs de 24 GB y potencialmente inferiores.
- Generacion de codigo interactiva: la categoria `coding` de MT-Bench alcanza 721,44 tok/s (2,149x), adecuada para asistentes de autocompletado en IDE con latencia perceptiblemente baja.
- Extraccion estructurada de informacion: la categoria `extraction` logra 795,67 tok/s (2,372x) y 4,54 tokens aceptados por paso, util en pipelines de procesamiento de documentos en lote.
- Razonamiento matematico y STEM: `math` alcanza 886,67 tok/s (2,638x) y `stem` 677,82 tok/s (2,021x), escenarios donde la verificacion del objetivo es rapida y el borrador acierta con frecuencia.
- Chat conversacional multi-turno: con muestreo no codicioso (T=1.0, top_p=0.95, top_k=20) mantiene 567,69 tok/s (1,688x) y 3,17 tokens aceptados, suficiente para atencion al cliente o asistentes en tiempo real.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio incluye brazos de benchmark (BF16, Q8_0, Q4_0, Q4_K_M, VocaTrim 49K/65K/98K) que sirven como referencia reproducible para investigacion en `llama.cpp`.

## Benchmarks y rendimiento

Resultados de la model card en `question.jsonl` (80 prompts de MT-Bench sin tocar, 8 categorias balanceadas, decodificacion greedy, KV cache `q8_0`, RTX 4090, `llama.cpp` upstream, ejecucion `NE-470-minicpm5-2b-dspark-v2-eval-r1`):

| Brazo | tok/s ponderados | vs Plain | vs Paretrix publico | vs `ngram-mod` | Tokens aceptados | VRAM pico (MiB) | Divergencias grandes |
|---|---:|---:|---:|---:|---:|---:|---:|
| Objetivo sin borrador (dos ejecuciones en frio) | 335,64 | baseline | — | — | — | — | — |
| `ngram-mod` | 357,94 | 1,066x | — | baseline | — | — | — |
| Paretrix-Balanced publico (`Soulfate24/MiniCPM5-2B-DSpark-Paretrix-GGUF`) | 683,07 | 2,035x | baseline | — | 4,20 | 2776 | — |
| DSpark BF16 (vocabulario completo, sin perdida) | 629,31 | 1,875x | 0,921x | 1,758x | 4,20 | 3192 | 0 |
| DSpark Q8_0_DS2 (vocabulario completo) | 689,36 | 2,054x | 1,009x | 1,926x | 4,20 | 2922 | 0 |
| DSpark Q4_0_DS2 (vocabulario completo) | 700,94 | 2,088x | 1,026x | 1,958x | 4,14 | 2782 | 0 |
| DSpark Q4_K_M_DS2 (vocabulario completo) | 700,84 | 2,088x | 1,026x | 1,958x | 4,19 | 2790 | 0 |
| DSpark Q4_0_MW2Q8 (vocabulario completo) | 700,88 | 2,088x | 1,026x | 1,958x | 4,13 | 2798 | 0 |
| DSpark Q4_0_DS2 + VocaTrim d2t-49K Q4_0 | 710,40 | 2,116x | 1,040x | 1,985x | 3,91 | 2826 | 0 |
| DSpark Q4_0_DS2 + VocaTrim d2t-65K Q4_0 | 714,56 | 2,129x | 1,046x | 1,996x | 3,97 | 2846 | 0 |
| DSpark Q4_0_DS2 + VocaTrim d2t-98K Q4_0 | 721,57 | 2,150x | 1,056x | 2,016x | 4,07 | 2886 | 0 |
| DSpark Q4_K_M_DS2 + VocaTrim d2t-65K Q4_0 | 718,31 | 2,140x | 1,052x | 2,007x | 4,01 | 2852 | 0 |
| DSpark Q4_0_MW2Q8 + VocaTrim d2t-65K Q4_0 | 714,69 | 2,129x | 1,046x | 1,997x | 3,97 | 2854 | 0 |

Desglose por categoria del brazo ganador (DSpark Q4_0_DS2 + VocaTrim d2t-98K Q4_0):

| Categoria | tok/s ponderados | vs Plain | Tokens aceptados |
|---|---:|---:|---:|
| coding | 721,44 | 2,149x | 4,07 |
| extraction | 795,67 | 2,372x | 4,54 |
| humanities | 613,16 | 1,829x | 3,41 |
| math | 886,67 | 2,638x | 5,11 |
| reasoning | 766,98 | 2,288x | 4,35 |
| roleplay | 657,09 | 1,956x | 3,68 |
| stem | 677,82 | 2,021x | 3,80 |
| writing | 719,55 | 2,141x | 4,05 |

Muestreo no codicioso (T=1.0, top_p=0.95, top_k=20, 16 prompts): objetivo sin borrador 336,24 tok/s; borrador ganador 567,69 tok/s (1,688x, 3,17 tokens aceptados). VRAM pico con objetivo `MiniCPM5-2B-Q4_K_M`, borrador ganador y KV cache `q8_0`: 2886 MiB (objetivo solo: 1974 MiB; borrador: 912 MiB). No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 2886 MiB pico con `MiniCPM5-2B-Q4_K_M` como objetivo, borrador Q4_0_DS2 d2t-98K y KV cache `q8_0`; el borrador anade 912 MiB sobre los 1974 MiB del objetivo. Las variantes BF16 y Q8_0 sin VocaTrim requieren hasta 3192 MiB pico.
- GPU recomendadas: RTX 4090 (medida oficial del benchmark); no se han publicado mediciones en A100, H100 ni otras GPUs.
- Cabe en GPU de consumo: si, con un pico inferior a 3 GB de VRAM, por lo que es viable en tarjetas de 8 GB o superiores junto al objetivo cuantizado.
- Opciones de despliegue: `llama.cpp` upstream b13171 o superior, con `llama-server -m MiniCPM5-2B-Q4_K_M.gguf -md <borrador> -ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-type draft-dspark --spec-draft-n-max 7 --spec-draft-p-min 0`. No se mencionan soportes en vLLM, Ollama ni TGI.
- Latencia y throughput estimados: 721,57 tok/s en greedy y 567,69 tok/s con muestreo no codicioso sobre RTX 4090, frente a 335,64 y 336,24 tok/s respectivamente sin borrador.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (tok/s en RTX 4090, MT-Bench 80) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniCPM5-2B-DSpark-GGUF (este) | Borrador DSpark GGUF v2 | 323.776.001 | No disponible (depende del objetivo) | 721,57 (Q4_0_DS2 d2t-98K) | Apache 2.0 | Hugging Face, GGUF |
| Soulfate24/MiniCPM5-2B-DSpark-Paretrix-GGUF | Borrador DSpark GGUF publico | No disponible | No disponible | 683,07 | No disponible | Hugging Face, GGUF |
| `ngram-mod` (integrado en `llama.cpp`) | Borrador n-grama | No aplica | No disponible | 357,94 | No disponible | Incluido en `llama.cpp` |
| DSpark BF16 (sin cuantizar) | Borrador DSpark safetensors | No disponible | No disponible | 629,31 | No disponible | `openbmb/MiniCPM5-2B-DSpark` |

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador de MiniCPM5-2B; no genera respuestas finales ni soporta tool calling, agentes o razonamiento por si mismo.
- Requiere `llama.cpp` upstream b13171 o superior con soporte `--spec-type draft-dspark`; versiones anteriores no cargaran el borrador.
- La aceleracion depende de la aceptacion de propuestas: en muestreo no codicioso baja de 2,150x a 1,688x y los tokens aceptados caen de 4,07 a 3,17.
- El rendimiento por categoria es desigual: `humanities` (1,829x) y `roleplay` (1,956x) son las areas con menor ganancia frente a `math` (2,638x).
- La cuantizacion Q4_0 de `markov_w2` y la reduccion VocaTrim `d2t` introducen perdida potencial de fidelidad en la propuesta de tokens; la model card reporta 0 divergencias de gran margen en greedy, pero no se documenta el impacto en calidad final de la generacion.
- El benchmark se limita a 80 prompts de MT-Bench y a una unica GPU (RTX 4090); no hay datos en otras GPUs ni en cargas de trabajo fuera de MT-Bench.
- No se han publicado datos de sesgos, tasas de alucinacion ni evaluaciones multilingues detalladas; los idiomas soportados (en, zh) se heredan del modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base y el DSpark original pueden tener condiciones adicionales no detalladas en esta ficha; conviene revisar las licencias de `openbmb/MiniCPM5-2B` y `openbmb/MiniCPM5-2B-DSpark`.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/MiniCPM5-2B-DSpark-GGUF
- Modelo DSpark original: https://huggingface.co/openbmb/MiniCPM5-2B-DSpark
- Modelo base MiniCPM5-2B: https://huggingface.co/openbmb/MiniCPM5-2B
- GGUF oficial del modelo objetivo: https://huggingface.co/openbmb/MiniCPM5-2B-GGUF
- Borrador Paretrix publico de comparacion: https://huggingface.co/Soulfate24/MiniCPM5-2B-DSpark-Paretrix-GGUF
- `llama.cpp` (requiere b13171 o superior): https://github.com/ggml-org/llama.cpp
