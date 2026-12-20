# oneiron-dev/Qwen3.6-35B-A3B-DFlash2-GGUF

## Resumen

Qwen3.6-35B-A3B-DFlash2-GGUF es un modelo borrador (*draft model*) cuantizado en formato GGUF para decodificación especulativa sobre el modelo objetivo Qwen/Qwen3.6-35B-A3B. Lo publica el usuario oneiron-dev y deriva del drafter original incoai/Qwen3.6-35B-A3B-DFlash2, convertido con el script `convert_hf_to_gguf.py` de llama.cpp. No es un modelo generativo autonomo: su funcion es acelerar la inferencia del modelo objetivo prediciendo varios tokens por paso, que luego se verifican contra el modelo grande.

Tecnicamente emplea la arquitectura DFlash2 con `block_size=8`, 6 capas de ventana deslizante y 8 *taps* al modelo objetivo, e incluye variantes con recorte de vocabulario (*VocaTrim* `d2t`). El repositorio ocupa 3,1 GB y los metadatos del Hub declaran 660.534.784 parametros de pesos completos. La licencia es Apache 2.0 y el unico idioma declarado es ingles.

Es relevante porque demuestra aceleraciones de hasta 1,82x sobre decodificacion plana en una RTX 4090 con llama.cpp upstream, sin parches de motor. No obstante, esta version concreta esta marcada como **superseded**: el propio autor recomienda migrar a `Qwen3.6-35B-A3B-DFlash2-v1-GGUF`, que alcanza 296 tok/s y 1,54x sobre decodificacion plana segun la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (draft model para decodificacion especulativa), block_size=8, 6 capas sliding-window, 8 target taps |
| Parametros totales | 660.534.784 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (depende del modelo objetivo; el ejemplo usa `-c 4096`) |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_0, Q4_0_D2 (con selector y conv en F16); variantes VocaTrim d2t-65K y d2t-98K en Q8_0 y Q4_0 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo DFlash2 disenado para emparejarse con Qwen3.6-35B-A3B. Segun la model card, emplea `block_size=8`, seis capas de ventana deslizante y ocho *taps* a capas objetivo (con indices 1-based exactos), junto con secciones de dimension M-RoPE y metadatos del tokenizer objetivo copiados literalmente. Se convirtio desde `incoai/Qwen3.6-35B-A3B-DFlash2` mediante `convert_hf_to_gguf.py` de llama.cpp upstream, y se carga con `--spec-type draft-dflash2`.

La model card no detalla el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO. Si documenta el proceso de cuantizacion y las variantes VocaTrim (`d2t`), que recortan el vocabulario del cabezal a 65.536 o 98.304 tokens. El ejemplo de ejecucion usa `--spec-draft-n-max 7` (profundidad de borrador seleccionada en un conjunto de desarrollo sintetico de 8 prompts) y permite muestreo greedy o probabilistico en el borrador (`--spec-draft-sampling`).

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen3.6-35B-A3B.
- Compatible con llama.cpp upstream mediante `--spec-type draft-dflash2` y el flag `-md`.
- Soporta tanto decodificacion greedy como muestreo probabilistico en el borrador.
- No es un modelo conversacional autonomo: no genera respuestas por si mismo.
- No dispone de tool calling, agentes, vision ni audio propios.
- Capacidad multilingue limitada al ingles declarado en metadatos.
- Incluye variantes con vocabulario recortado (VocaTrim) para reducir huella de memoria.

## Casos de uso

- Aceleracion de inferencia local en RTX 4090: cargar el drafter junto al modelo objetivo con `-md` y `--spec-type draft-dflash2` para obtener hasta 1,82x sobre decodificacion plana en MT-Bench.
- Servidores de produccion con llama-server: reducir latencia por token en cargas de codigo, matematicas o extraccion, donde la model card reporta 2,0x-2,3x de aceleracion por categoria.
- Evaluacion comparativa de drafters: usar las variantes Q4_0_D2, Q8_0 y VocaTrim para medir aceptacion y divergencias frente a `ngram-mod` u otros borradores publicos.
- Despliegue con presupuesto de VRAM ajustado: emplear las variantes VocaTrim d2t-65K o d2t-98K para recortar el cabezal y mantener la aceleracion con menor overhead.
- Pipelines de generacion de codigo asistida: aprovechar la aceleracion en la categoria coding (386,54 tok/s, 2,015x) para autocompletado o generacion de tests.
- Investigacion sobre decodificacion especulativa: usar los datos de aceptacion (4,28 tokens aceptados por paso en greedy) como referencia para estudiar el impacto de la profundidad de borrador.

## Benchmarks y rendimiento

Resultados de la model card en RTX 4090 con llama.cpp upstream, MT-Bench `question.jsonl` (80 prompts, greedy, KV cache q8_0):

| Brazo | tok/s ponderado | vs Plain | Long. acept. viva | VRAM pico (MiB) |
|---|---:|---:|---:|---:|
| Plain target (dos ejecuciones) | 191,86 | baseline | — | — |
| `ngram-mod` | 190,29 | 0,992x | — | — |
| DFlash2 Q8_0 (vocab completo) | 345,72 | 1,802x | 4,31 | 18.780 |
| DFlash2 Q4_K_M | 348,09 | 1,814x | 4,27 | 18.538 |
| DFlash2 Q4_0-mix | 349,02 | 1,819x | 4,28 | 18.596 |
| DFlash2 Q4_0_D2 (F16 selector+conv) | 349,28 | 1,821x | 4,28 | 18.722 |
| Q4_0_D2 + VocaTrim d2t-98K Q4_0 | 352,06 | 1,835x | 4,06 | 18.958 |

Desglose por categoria para Q4_0_D2 (vocab completo):

| Categoria | tok/s | vs Plain | Long. acept. viva |
|---|---:|---:|---:|
| coding | 386,54 | 2,015x | 4,78 |
| extraction | 408,70 | 2,134x | 5,11 |
| humanities | 280,20 | 1,460x | 3,37 |
| math | 448,83 | 2,338x | 5,68 |
| reasoning | 368,93 | 1,921x | 4,53 |
| roleplay | 280,69 | 1,464x | 3,39 |
| stem | 338,99 | 1,768x | 4,12 |
| writing | 355,77 | 1,854x | 4,38 |

Muestreo no greedy (T=1,0, top_p=0,95, top_k=20, 16 prompts): greedy draft 339,41 tok/s (1,769x); probabilistico 333,18 tok/s (1,736x). Overhead del drafter: 1.588 MiB sobre los 17.134 MiB del objetivo solo.

## Requisitos de hardware

- VRAM pico medida con objetivo Qwen3.6-35B-A3B-UD-IQ4_XS y KV cache q8_0: 18.722 MiB (17.134 MiB del objetivo + 1.588 MiB del drafter).
- GPU de referencia: RTX 4090 (24 GB) es la plataforma donde se midieron los resultados.
- No cabe en GPUs consumer con menos de 24 GB junto al modelo objetivo de 35B en cuantizacion IQ4_XS.
- Despliegue mediante llama.cpp upstream (`llama-server` o `llama-cli`) con `--spec-type draft-dflash2`.
- Requiere `-ngl 99 -ngld 99` para offload completo de objetivo y drafter a GPU.
- Throughput medido: 349,28 tok/s en greedy con Q4_0_D2 sobre MT-Bench.
- No se han publicado datos para vLLM, TGI ni Ollama en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Rol | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| oneiron-dev/Qwen3.6-35B-A3B-DFlash2-GGUF | drafter DFlash2 (superseded) | no disponible | 349,28 tok/s, 1,821x | apache-2.0 |
| oneiron-dev/Qwen3.6-35B-A3B-DFlash2-v1-GGUF | drafter DFlash2 sucesor | no disponible | 296 tok/s en RTX 4090, 1,54x | apache-2.0 |
| incoai/Qwen3.6-35B-A3B-DFlash2 | drafter original HF | no disponible | no disponible | apache-2.0 |
| aminya/Qwen3.6-35B-A3B-DFlash2-GGUF (Q8_0) | drafter comunitario | no disponible | 347,73 tok/s, 1,812x | no disponible |
| `ngram-mod` (llama.cpp) | drafter basado en n-gramas | no disponible | 190,29 tok/s, 0,992x | MIT (llama.cpp) |

## Limitaciones y advertencias

- Esta version esta marcada como **superseded**: el autor recomienda usar `Qwen3.6-35B-A3B-DFlash2-v1-GGUF`, mas rapido y reciente.
- No es un modelo autonomo: sin un modelo objetivo Qwen3.6-35B-A3B emparejado no produce respuestas utiles.
- Solo idioma ingles declarado en metadatos.
- Requiere una version de llama.cpp con soporte `--spec-type draft-dflash2`; versiones anteriores no lo cargaran.
- La aceleracion depende de la categoria: en humanities y roleplay baja a ~1,46x frente a 2,3x en math.
- Las variantes VocaTrim con Q4_0 muestran alguna divergencia greedy grande especifica del borrador (1 en el experimento), lo que puede afectar la reproducibilidad exacta.
- La model card no documenta dataset de entrenamiento ni sesgos conocidos; riesgo de alucinacion heredado del modelo objetivo, no del drafter.
- Consumo de VRAM elevado: ~18,7 GB en RTX 4090 con KV cache q8_0, lo que impide ejecucion en GPUs consumer de 16 GB o menos.
- Sin garantias de soporte en motores distintos de llama.cpp (vLLM, TGI, Ollama) segun la informacion disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.6-35B-A3B-DFlash2-GGUF
- Sucesor recomendado: https://huggingface.co/oneiron-dev/Qwen3.6-35B-A3B-DFlash2-v1-GGUF
- Modelo objetivo: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- GGUF del modelo objetivo (ejemplo de ejecucion): https://huggingface.co/unsloth/Qwen3.6-35B-A3B-GGUF
- Drafter original: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- Drafter comunitario Q8_0: https://huggingface.co/aminya/Qwen3.6-35B-A3B-DFlash2-GGUF
