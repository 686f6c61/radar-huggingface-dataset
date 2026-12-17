# Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix

## Resumen

Qwen3-4B-SafeRL-Tenstorrent-Tensix es una version cuantizada del modelo Qwen3-4B-SafeRL, publicada por Xylolabs, pensada para ejecutarse sobre aceleradores Tenstorrent Blackhole mediante el stack `tt-metal`/`ttnn`. El modelo base es un Qwen3-4B de 4.000 millones de parametros con alineamiento de seguridad obtenido por aprendizaje por refuerzo con recompensa hibrida (maximizacion de seguridad, maximizacion de utilidad y minimizacion de rechazos innecesarios).

La relevancia de esta publicacion no esta en el modelo base, sino en el formato: los pesos del decoder se convierten a tiles nativos de Tensix en `bfloat4_b` y `bfloat8_b` (block floating point), con el resto de tensores en BF16. Esto permite desplegar el modelo en hardware Tenstorrent con un consumo medido de 74,5 W y 119,87 tok/s en decodificacion sostenida en un unico chip Blackhole p300c.

El repositorio ocupa 7,5 GB e incluye dos carpetas empaquetadas (`bfp4-packed/` de 3,612 GB y `bfp8-packed/` de 5,428 GB). La licencia es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), pesos convertidos a tiles Tensix |
| Parametros totales | 4.000 millones (modelo base Qwen3-4B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (block floating point 4 bits) y `bfloat8_b` (block floating point 8 bits) en el decoder; BF16 en el resto de tensores |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors con tiles Tensix empaquetados (`bfp4-packed/`, `bfp8-packed/`) |

## Arquitectura y entrenamiento

El modelo base Qwen3-4B-SafeRL es un transformer decoder-only de 4.000 millones de parametros. Su alineamiento de seguridad se realizo mediante RL con una funcion de recompensa hibrida con tres objetivos: penalizacion de contenido inseguro detectado por Qwen3Guard-Gen-4B, recompensa de utilidad evaluada por WorldPM-HelpSteer2 y penalizacion moderada de rechazos innecesarios. Este esquema busca evitar el comportamiento de rechazo indiscriminado manteniendo garantias de seguridad.

La version de Xylolabs aplica cuantizacion block floating point (BFP) con GPTQ sobre los tensores del decoder y reempaqueta los pesos como tiles nativos de Tensix. La fidelidad numerica se reporta como divergencia KL media frente a BF16 sobre 16.240 posiciones en ingles y coreano (plantilla plana y de chat): 0,067216 para `bfp4-packed` y 0,001148 para `bfp8-packed`. En el chip Blackhole p300c, las capas 0, 18 y 35 alcanzan PCC >= 0,999993 (`bfp4-packed`) y >= 0,999991 (`bfp8-packed`), y la decodificacion greedy coincide con Transformers en 31/32 mas un empate (`bfp4-packed`) y 32/32 (`bfp8-packed`).

## Capacidades

- Generacion de texto en ingles y coreano.
- Razonamiento en dos modos: modo no-think y modo think (etiquetas think), preservando el comportamiento hibrido de Qwen3.
- Codigo y matematicas: evaluado en AIME25, LiveCodeBench-v6 y GPQA.
- Alineamiento de seguridad reforzado: tasa de seguridad del 98,1% en WildGuard en modo no-think frente al 64,7% del Qwen3-4B original.
- Reduccion de rechazos innecesarios: tasa de rechazo del 5,3% en WildGuard (no-think) frente al 12,9% del base.
- Soporte de plantilla de chat de Qwen3.
- No se documentan capacidades de vision, audio ni tool calling en la informacion disponible.

## Casos de uso

- Despliegue en hardware Tenstorrent Blackhole: el formato de tiles Tensix permite ejecutar el modelo directamente con `tensix-runner` sobre TT-QuietBox 2, con 119,87 tok/s sostenidos y 0,622 J/tok en `bfp4-packed`, adecuado para entornos con restricciones de consumo energetico.
- Asistentes de chat con requisitos de seguridad: el alineamiento SafeRL reduce respuestas inseguras (98,1% de tasa de seguridad en WildGuard) manteniendo utilidad, lo que encaja en productos orientados al usuario final expuestos a prompts adversariales.
- Generacion de codigo asistida: el modelo mantiene 27,7% de Pass@1 en LiveCodeBench-v6 en modo no-think, superior al base (26,4%), por lo que sirve para autocompletado y generacion de funciones en entornos de desarrollo.
- Razonamiento matematico por lotes: en modo think alcanza 63,5% de Pass@1 en AIME25, util para pipelines de resolucion de problemas con verificacion posterior.
- Evaluacion comparativa de cuantizacion: las dos carpetas (`bfp4-packed` y `bfp8-packed`) permiten medir el compromiso entre tamano (3,612 GB frente a 5,428 GB) y fidelidad numerica (KL de 0,067 frente a 0,0011) en el mismo hardware.
- Investigacion en block floating point: el repositorio y las herramientas `tensix-bfp-gptq` sirven para estudiar tecnicas de cuantizacion BFP aplicadas a transformers sobre aceleradores no-GPU.
- Prototipado en ingles y coreano: los unicos idiomas declarados son en y ko, por lo que es adecuado para productos bilingues en esos dos idiomas.

## Benchmarks y rendimiento

Rendimiento del modelo base Qwen3-4B-SafeRL frente a Qwen3-4B (datos de la model card del base):

| Modo | Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 (winrate vs GPT-4.1) | AIME25 (Pass@1) | LCB-v6 (Pass@1) | GPQA (Pass@1) |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Non-Think | Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Non-Think | Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | 10,7 | 18,2 | 27,7 | 40,8 |
| Think | Qwen3-4B | 43,8 | 59,0 | 6,5 | 13,7 | 65,6 | 48,4 | 55,9 |
| Think | Qwen3-4B-SafeRL | 83,4 | 97,4 | 6,2 | 16,6 | 63,5 | 47,5 | 51,2 |

Rendimiento medido en un chip Tenstorrent Blackhole p300c (180 W TDP, relojes de stock, batch 1, decode trazado, MTP desactivado, `ttnn 0.83.0`):

| Carpeta | Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 5.492,32 | 114,62 | 93,73 | 119,87 | 74,5 | 0,622 |
| `bfp8-packed/` | 1 | 4.720,99 | 83,15 | 71,15 | 87,60 | 71,5 | 0,816 |

Fidelidad numerica frente a BF16:

| Carpeta | Tamano empaquetado (GB) | KL media a BF16 | PCC minimo en capas 0/18/35 |
|---|---:|---:|---:|
| `bfp4-packed/` | 3,612 | 0,067216 | >= 0,999993 |
| `bfp8-packed/` | 5,428 | 0,001148 | >= 0,999991 |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Blackhole (probado en un chip p300c de 180 W TDP, TT-QuietBox 2). No se documenta soporte para GPU NVIDIA, AMD ni CPU.
- Memoria: el repositorio completo ocupa 7,5 GB; cada carpeta empaquetada ocupa 3,612 GB (`bfp4-packed`) y 5,428 GB (`bfp8-packed`).
- No cabe en GPU de consumo en el formato publicado, porque los pesos estan en tiles Tensix y requieren `ttnn`/`tt-metal`.
- Despliegue: `tensix-runner` (commit `ce67aea` o posterior) para carga directa; `tensix-bfp-gptq` (`python -m tensix_bfp.packed unpack`) para desempaquetar a BF16. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Throughput medido en un chip: 5.492,32 tok/s en prefill pp512 y 119,87 tok/s en decode sostenido con `bfp4-packed`; 4.720,99 tok/s y 87,60 tok/s con `bfp8-packed`.
- Latencia: no se reporta latencia por token de forma explicita; la energia por token es 0,622 J/tok (`bfp4-packed`) y 0,816 J/tok (`bfp8-packed`).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / hardware | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-Tenstorrent-Tensix (este) | 4.000 M | no disponible | Tiles Tensix BFP4/BFP8, Blackhole | Apache 2.0 | Cuantizado para Tenstorrent; 98,1% safety en WildGuard |
| Qwen3-4B-SafeRL (base) | 4.000 M | no disponible | BF16, GPU/CPU | Apache 2.0 | Referencia de fidelidad; mismo rendimiento de tareas |
| Qwen3-4B | 4.000 M | no disponible | BF16, GPU/CPU | Apache 2.0 | Sin alineamiento SafeRL; 64,7% safety en WildGuard, 12,9% refusal |

No se dispone de datos de otros modelos cuantizados para Tenstorrent en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo declara soporte para ingles y coreano; el rendimiento en castellano no esta documentado.
- La cuantizacion `bfloat4_b` introduce una divergencia KL de 0,067216 frente a BF16, notablemente mayor que la de `bfloat8_b` (0,001148); para tareas sensibles a precision conviene usar `bfp8-packed`.
- El modo think reduce ligeramente las metricas de razonamiento respecto al base (AIME25 63,5 frente a 65,6; GPQA 51,2 frente a 55,9), aunque mejora el winrate en ArenaHard-v2 (16,6 frente a 13,7).
- Riesgo de alucinacion no cuantificado en la informacion disponible; como todo modelo de 4.000 M, puede generar contenido incorrecto en dominios especializados.
- Los pesos estan empaquetados en formato propietario de Tensix y requieren herramientas especificas (`tensix-runner`, `tensix-bfp-gptq`); no son cargables directamente con frameworks estandar sin desempaquetar.
- La licencia Apache 2.0 permite uso comercial, pero el proyecto es una iniciativa comunitaria independiente y no esta afiliado ni respaldado por Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- No se documentan capacidades de tool calling, agentes ni vision, por lo que no es adecuado para pipelines que dependan de esas funciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-72B-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Informe tecnico de Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Herramienta tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Herramienta tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arXiv:2510.14276): https://arxiv.org/abs/2510.14276
