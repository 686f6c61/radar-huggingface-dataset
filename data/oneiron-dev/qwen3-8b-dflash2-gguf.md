# oneiron-dev/Qwen3-8B-DFlash2-GGUF

## Resumen

Qwen3-8B-DFlash2-GGUF es un modelo borrador (draft model) para decodificacion especulativa, publicado por oneiron-dev como conversion GGUF del checkpoint arbora-anon/arbora-qwen3-8b-dflash2-drafter. No es un modelo de chat autonomo: se carga junto a Qwen/Qwen3-8B (cuantizado en Q4_K_M) dentro de llama.cpp para acelerar la decodificacion de un unico usuario mediante borrado paralelo por bloques (block drafting) con block_size=16.

El objetivo es reducir la latencia de inferencia local en GPU unica para cargas de codigo, matematicas, razonamiento y chat. Segun las mediciones del autor en una RTX 4090 con llama.cpp upstream, el borrador eleva el throughput de 129,51 tok/s (objetivo solo) a 271,47 tok/s (2,099x) con Q4_K_M, manteniendo un pico de VRAM de 6554 MiB. La version Q8_0 alcanza 254,51 tok/s (1,968x).

Se distribuye con licencia Apache 2.0, en formato GGUF (Q4_K_M y Q8_0), y requiere llama.cpp b12377 o superior con el flag `--spec-type draft-dflash2`. Es relevante porque los borradores GGUF publicos previos eran checkpoints DFlash v1 mas antiguos; este incorpora la generacion DFlash2 con mayor longitud de aceptacion (4,15 frente a 2,52 de DFlash v1).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador (draft) para decodificacion especulativa DFlash2 con block_size=16; comparte embeddings y `lm_head` del objetivo Qwen3-8B |
| Parametros totales | 1.169.573.120 (1,17 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma independiente; el benchmark se ejecuto con `-c 4096` sobre el objetivo |
| Tipos de cuantizacion | Q4_K_M y Q8_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa basado en la familia DFlash2, con block_size=16, lo que implica proponer bloques de tokens en paralelo que el modelo objetivo verifica en una sola pasada. Comparte los embeddings y la cabeza `lm_head` del modelo objetivo Qwen/Qwen3-8B, de modo que el borrador opera sobre el mismo espacio de vocabulario sin duplicar esos tensores. Los pesos se derivan del checkpoint arbora-anon/arbora-qwen3-8b-dflash2-drafter, publicado bajo Apache 2.0.

No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La innovacion principal es el borrado paralelo por bloques (parallel block drafting) con verificacion multi-fila: el objetivo comprueba varias filas candidatas a la vez y sustituye los tokens rechazados, con 0 divergencias por encima de 0,50 de margen de logit en las 80 prompts del benchmark held-out.

## Capacidades

- Aceleracion de decodificacion especulativa para Qwen3-8B en llama.cpp mediante `--spec-type draft-dflash2`.
- Borrado paralelo por bloques con block_size=16 y hasta `n_max=15` tokens propuestos por paso.
- Compatibilidad con muestreo greedy y no greedy (este ultimo con `--spec-draft-sampling probabilistic`).
- Verificacion multi-fila con correccion de tokens erroneos por parte del modelo objetivo.
- Soporte de KV cache cuantizada (`q8_0`) y Flash Attention (`-fa on`).
- Integracion directa como servidor compatible con la API de llama.cpp (`llama-server`), sin parches ni cambios en el cliente.
- Capacidades de generacion heredadas del objetivo Qwen3-8B (codigo, matematicas, razonamiento, chat, extraccion), limitadas por el idioma ingles declarado.
- No es un modelo autonomo: no genera respuestas por si mismo sin el modelo objetivo.

## Casos de uso

- Asistente de codigo en local: con un objetivo Qwen3-8B-Q4_K_M y este borrador en una RTX 4090, la categoria coding alcanza 2,342x frente a decodificacion plana, adecuado para autocompletado y generacion de funciones en el editor.
- Razonamiento matematico interactivo: la categoria math llega a 3,100x con longitud de aceptacion 6,30, lo que reduce la espera percibida en resolucion paso a paso de problemas.
- Extraccion de datos estructurados: 2,596x en la categoria extraction y aceptacion 4,95, util para pipelines que convierten texto no estructurado en JSON o tablas.
- Chat de un solo usuario con contexto medio: el benchmark se ejecuta con `-c 4096` y pico de 6554 MiB, por lo que encaja en estaciones de trabajo con 8 GB a 24 GB de VRAM.
- Despliegue en servidor de desarrollo con llama.cpp: `llama-server` expone una API compatible con endpoints, permitiendo sustituir el backend sin reescribir el cliente.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como brazo DFlash2 frente a `ngram-mod` y DFlash v1 en experimentos reproducibles con `question.jsonl` de 80 prompts.
- Prototipado de agentes de un solo hilo: para flujos multi-step con baja concurrencia donde la latencia por token es el cuello de botella.

## Benchmarks y rendimiento

Medicion del autor en run `NE-069-qwen3-8b-mtbench80-v2`, RTX 4090, llama.cpp upstream, 80 prompts, decoding greedy, un usuario, `-c 4096`, KV cache `q8_0`. Orden A/B/B/A balanceado por categoria, con dos baselines cold-start (dispersion A/A del 7,18%).

| Brazo | tok/s ponderado | vs Plain (IC bootstrap) | vs `ngram-mod` | vs DFlash v1 | Long. aceptacion viva | Divergencias gran margen |
|---|---:|---:|---:|---:|---:|---:|
| Objetivo solo (dos cold runs) | 129,51 | baseline | — | — | — | — |
| `ngram-mod` | 131,49 | 1,015x | baseline | — | — | — |
| Anbeeld DFlash v1 | 175,73 | 1,357x | — | baseline | 2,52 | — |
| Arbora DFlash2 Q4_K_M | 271,47 | 2,099x [1,991; 2,218] | 2,065x | 1,545x | 4,15 | 0 |
| Arbora DFlash2 Q8_0 | 254,51 | 1,968x [1,869; 2,076] | 1,936x | 1,448x | 4,20 | 0 |

Desglose por categoria para Q4_K_M (diez prompts por categoria):

| Categoria | vs Plain | Long. aceptacion viva |
|---|---:|---:|
| coding | 2,342x | 4,54 |
| extraction | 2,596x | 4,95 |
| humanities | 1,796x | 3,57 |
| math | 3,100x | 6,30 |
| reasoning | 2,177x | 4,32 |
| roleplay | 1,688x | 3,31 |
| stem | 1,867x | 3,81 |
| writing | 1,865x | 3,69 |

Pico de VRAM con objetivo Qwen3-8B-Q4_K_M, borrador ganador y KV cache `q8_0` (`-c 4096`): 6554 MiB.

## Requisitos de hardware

- VRAM estimada: 6554 MiB de pico con objetivo Q4_K_M, borrador Q4_K_M y KV cache `q8_0` a 4096 de contexto.
- GPU recomendadas: RTX 4090 (medicion oficial); cualquier GPU con 8 GB a 24 GB de VRAM para inferencia local de un solo usuario.
- Cabe en GPU de consumo: si, con 8 GB o mas de VRAM para el conjunto objetivo + borrador a contexto moderado.
- Despliegue: llama.cpp b12377 o superior con `llama-server`, flags `-md`, `--spec-type draft-dflash2`, `--spec-draft-n-max 15`, `-fa on`, `--cache-type-k q8_0 --cache-type-v q8_0`.
- Throughput medido: 271,47 tok/s (Q4_K_M) y 254,51 tok/s (Q8_0) frente a 129,51 tok/s en decodificacion plana.
- Latencia: no se publican cifras de latencia por token; el throughput agregado es el indicador disponible.
- Para dos a cuatro slots concurrentes: `-kvu --cache-ram 0 --no-cache-idle-slots --spec-draft-n-max 4`; en batching intenso la decodificacion plana por lotes es mas rapida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tok/s en el run) | Licencia | Formato |
|---|---:|---|---:|---|---|
| Arbora DFlash2 Q4_K_M (este) | 1,17 B | no disponible (objetivo a 4096) | 271,47 (2,099x) | apache-2.0 | GGUF |
| Arbora DFlash2 Q8_0 (este) | 1,17 B | no disponible (objetivo a 4096) | 254,51 (1,968x) | apache-2.0 | GGUF |
| Anbeeld DFlash v1 | no disponible | no disponible | 175,73 (1,357x) | no disponible | GGUF |
| `ngram-mod` (n-gramas) | no aplica | no disponible | 131,49 (1,015x) | no disponible | integrado en llama.cpp |
| Objetivo Qwen3-8B sin borrador | 8 B (aprox.) | 4096 en el run | 129,51 (baseline) | apache-2.0 | GGUF |

## Limitaciones y advertencias

- Prompts largos: el KV del borrador de atencion completa crece con la longitud del prompt y la aceptacion cae; el autor recomienda desactivar `-md` en prompts de varios miles de tokens.
- Alta concurrencia: con dos a cuatro slots concurrentes hay que ajustar flags (`--spec-draft-n-max 4`, `--cache-ram 0`, `--no-cache-idle-slots`); bajo batching intenso la decodificacion plana es mas rapida.
- Empates cercanos en greedy: la verificacion multi-fila puede alterar argmax en empates cercanos dentro de matmuls cuantizadas; el autor verifico 0 divergencias con margen de logit superior a 0,50, pero el riesgo existe en otros prompts.
- Dependencia de version: requiere llama.cpp b12377 o superior; versiones anteriores no reconocen `--spec-type draft-dflash2`.
- Idioma: solo declara ingles (`en`); el rendimiento en castellano no esta medido.
- No es un modelo autonomo: sin el objetivo Qwen3-8B no produce respuestas.
- Sesgos y alucinaciones: no se documentan sesgos especificos; al heredar el comportamiento del objetivo, conserva sus riesgos de alucinacion.
- Uso comercial: permitido bajo Apache 2.0, sin restricciones adicionales indicadas.
- Los datos de sesiones de investigacion de agentes detras del release se ofrecen bajo licencia comercial separada (contacto: contact@oneiron.dev).

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/Qwen3-8B-DFlash2-GGUF
- Modelo base objetivo: https://huggingface.co/Qwen/Qwen3-8B
- Checkpoint borrador de origen: https://huggingface.co/arbora-anon/arbora-qwen3-8b-dflash2-drafter
- Borrador rival DFlash v1: https://huggingface.co/Anbeeld/Qwen3-8B-DFlash-b16-GGUF
- Objetivo cuantizado GGUF: https://huggingface.co/Qwen/Qwen3-8B-GGUF
- Sitio del autor: https://oneiron.dev
- Contacto del autor: contact@oneiron.dev
