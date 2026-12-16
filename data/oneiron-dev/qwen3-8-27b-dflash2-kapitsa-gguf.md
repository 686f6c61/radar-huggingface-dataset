# oneiron-dev/Qwen3.8-27B-DFlash2-Kapitsa-GGUF

## Resumen

Qwen3.8-27B-DFlash2-Kapitsa-GGUF es una coleccion de pesos GGUF del modelo borrador (draft model) para decodificacion especulativa `nace-ai/Qwen3.8-27B-DFlash2-Kapitsa`, disenado para acelerar la inferencia del modelo objetivo `Qwen/Qwen3.8-27B`. Lo publica el usuario `oneiron-dev` bajo licencia Apache 2.0 y esta pensado para usarse con `llama.cpp` (upstream) mediante el tipo de especulacion `draft-dflash2`, sin necesidad de parches en el motor ni cambios en el cliente.

El modelo no es un modelo generativo autonomo: es un borrador pequeno (1.924.404.480 parametros segun los metadatos del Hub) que propone tokens que el modelo objetivo de 27B verifica en un solo paso. La version v2 introduce un cuerpo `Q4_0-mix` (selector y proyecciones de convolucion causal en `Q8_0`) junto con una cabeza `d2t` recortada a 98.304 tokens en `Q4_0`, reduciendo el tamano del archivo de 2.056.412.992 a 1.475.239.840 bytes y la VRAM pico de 20.674 a 20.316 MiB.

La relevancia actual es de rendimiento: en una RTX 4090 con `llama.cpp`, esta v2 alcanza 142,64 tok/s en MT-Bench (80 prompts retenidos) frente a 49,55 tok/s del objetivo sin especulacion, lo que supone una aceleracion de 2,879x, y hasta 4,480x en la categoria de matematicas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo borrador para decodificacion especulativa `dflash2`; cuerpo con selector y proyecciones de convolucion causal) |
| Parametros totales | 1.924.404.480 (metadatos del Hub) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (la cabeza `d2t` maneja 98.304 tokens de vocabulario recortado; el contexto lo fija el modelo objetivo, en el ejemplo `-c 4096`) |
| Tipos de cuantizacion | `Q4_0-mix` (cuerpo) + cabeza `d2t` `Q4_0`; `Q8_0` (vocabulario completo) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del borrador ni su proceso de entrenamiento (numero de tokens, composicion del dataset, RLHF/DPO). Lo que si se especifica es su papel funcional: es un modelo borrador de decodificacion especulativa de tipo `dflash2` que se carga junto al objetivo `Qwen3.8-27B` mediante `-md` y `--spec-type draft-dflash2` en `llama.cpp`.

La innovacion tecnica destacable de la v2 es la combinacion de un cuerpo cuantizado de forma mixta (`Q4_0-mix`, con selector y proyecciones de convolucion causal en `Q8_0`) y una cabeza `d2t` recortada a 98.304 tokens cuantizada en `Q4_0`. El recorte de vocabulario reduce el tamano del archivo un 28,2% y la VRAM pico en 358 MiB respecto a la v1 `Q8_0`, manteniendo una aceleracion ligeramente superior (1,030x frente a la v1). El borrador solo propone tokens dentro de su tabla recortada; el objetivo verifica cada paso, de modo que la distribucion de salida permanece exacta y los tokens raros fuera de la tabla recaen en la verificacion del objetivo.

## Capacidades

- Generacion de texto acelerada por decodificacion especulativa: no genera por si solo, propone tokens que el modelo objetivo de 27B verifica.
- Compatibilidad con `llama.cpp` upstream mediante `--spec-type draft-dflash2`, con soporte de `--spec-draft-n-max` (hasta 15 en los benchmarks) y `--spec-draft-p-min`.
- Muestreo greedy y no greedy: soporta `--spec-draft-sampling greedy` y `--spec-draft-sampling probabilistic` (T=1.0, top_p=0.95, top_k=20).
- Integracion con cache KV cuantizada (`q8_0` en K y V) y atencion flash (`-fa on`).
- Compatible con endpoints (`endpoints_compatible`) y etiqueta `conversational`.
- No dispone de capacidades de vision, audio, tool calling ni razonamiento agente propias: hereda las del modelo objetivo con el que se empareja.

## Casos de uso

- Servidor de chat interactivo de un solo usuario: cargando el borrador con `-md` junto a `Qwen3.8-27B-UD-Q4_K_M.gguf` en `llama-server`, la latencia por token baja de 20,18 ms a 32,47 ms por paso con longitud de aceptacion en vivo de 4,63 tokens, lo que triplica el throughput percibido en una RTX 4090.
- Generacion de codigo asistida: la categoria `coding` alcanza 3,386x sobre el objetivo sin especulacion con una longitud de aceptacion de 5,51 tokens, adecuado para autocompletado y generacion de fragmentos en IDE locales.
- Extraccion estructurada de datos: la categoria `extraction` logra 4,476x con 7,34 tokens de aceptacion en vivo, el mejor rendimiento por categoria junto con matematicas, util para pipelines de parsing de documentos.
- Razonamiento matematico local: la categoria `math` alcanza 4,480x, lo que hace viable ejecutar problemas de varios pasos en una GPU de consumo de 24 GiB.
- Despliegue en estaciones de trabajo con una sola GPU: el pico de 20.316 MiB cabe en una RTX 4090 de 24 GiB con contexto de 4096 y cache KV en `q8_0`.
- Evaluacion comparativa de tecnicas de especulacion: el repositorio incluye dos variantes (cabeza `d2t` recortada en `Q4_0` y `Q8_0` de vocabulario completo) para medir el compromiso entre tamano, VRAM y velocidad.
- Servicio con muestreo no greedy: con `--spec-draft-sampling probabilistic` mantiene 123,89 tok/s (2,488x) a T=1.0, apto para aplicaciones creativas o de roleplay donde el greedy no es aceptable.

## Benchmarks y rendimiento

Los datos provienen de la ejecucion `NE-326-qwen38-27b-kapitsa-vocatrim-d2t-r5` sobre `question.jsonl` (80 prompts de MT-Bench retenidos, 8 categorias equilibradas, decodificacion greedy, un solo usuario, `--spec-draft-n-max 15`, cache KV `q8_0`) en una RTX 4090 con `llama.cpp` upstream:

| Brazo | tok/s ponderado | vs Plain (IC bootstrap) | vs v1 `Q8_0` | Long. acept. en vivo | ms/paso | VRAM pico (MiB) | Div. margen grande |
|---|---:|---:|---:|---:|---:|---:|---:|
| Objetivo sin especulacion (dos ejecuciones en frio) | 49,55 | baseline | — | — | 20,18 | — | — |
| `Q8_0` vocabulario completo (v1) | 138,50 | 2,795x [2,603; 3,017] | baseline | 4,71 | 33,97 | 20.674 | 0 |
| `Q8_0` + cabeza `d2t-98K` `Q8_0` | 139,92 | 2,824x [2,630; 3,049] | 1,010x | 4,68 | 33,42 | 21.376 | 0 |
| `Q4_0-mix` + cabeza `d2t-98K` `Q4_0` (v2) | 142,64 | 2,879x [2,688; 3,099] | 1,030x | 4,63 | 32,47 | 20.316 | 0 |

Desglose por categoria de la v2:

| Categoria | vs Plain | Long. acept. en vivo | ms/paso |
|---|---:|---:|---:|
| coding | 3,386x | 5,51 | 32,82 |
| extraction | 4,476x | 7,34 | 33,09 |
| humanities | 2,143x | 3,43 | 32,27 |
| math | 4,480x | 7,34 | 33,03 |
| reasoning | 3,250x | 5,24 | 32,52 |
| roleplay | 2,172x | 3,46 | 32,15 |
| stem | 2,734x | 4,38 | 32,36 |
| writing | 2,289x | 3,66 | 32,26 |

Muestreo no greedy (T=1.0, top_p=0.95, top_k=20, 16 prompts): objetivo sin especulacion 49,79 tok/s; borrador greedy 124,88 tok/s (2,508x, 3,94 de aceptacion en vivo); borrador probabilistico 123,89 tok/s (2,488x, 3,97 de aceptacion en vivo).

## Requisitos de hardware

- VRAM del borrador: los archivos pesan 1,47 GB (`Q4_0-mix` + `d2t-98K`) y 2,06 GB (`Q8_0`); la VRAM pico medida con el objetivo `Qwen3.8-27B-UD-Q4_K_M` cargado es de 20.316 MiB en la variante v2 y 20.674 MiB en la v1.
- GPU recomendada: RTX 4090 (24 GiB) es el hardware de referencia de los benchmarks; cabe tambien en GPUs de 24 GiB equivalentes.
- No cabe en GPUs de consumo de 8-16 GiB cuando se carga junto al objetivo de 27B; para contextos mas largos en tarjetas de 24 GiB el autor recomienda omitir `-md` o usar un borrador de ventana deslizante de RedHatAI.
- Opciones de despliegue: `llama.cpp` upstream con `llama-server` y los flags `-md`, `-ngl 99`, `-ngld 99`, `-fa on`, `--cache-type-k q8_0`, `--cache-type-v q8_0`, `--jinja`, `--spec-type draft-dflash2`, `--spec-draft-n-max 15`, `--spec-draft-p-min 0`. Requiere una version de `llama.cpp` que soporte `--spec-type draft-dflash2`.
- Rendimiento estimado: 142,64 tok/s ponderados en MT-Bench-80 con greedy y un usuario, 32,47 ms por paso, con una longitud de aceptacion en vivo de 4,63 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-DFlash2-Kapitsa-GGUF v2 (`Q4_0-mix` + `d2t-98K`) | 1.924.404.480 | no disponible | 142,64 tok/s (2,879x vs objetivo sin especulacion) en RTX 4090 | apache-2.0 | GGUF en Hugging Face |
| Qwen3.8-27B-DFlash2-Kapitsa-GGUF v1 (`Q8_0`) | no disponible | no disponible | 138,50 tok/s (2,795x) | apache-2.0 | GGUF en Hugging Face |
| Borrador de ventana deslizante de RedHatAI | no disponible | no disponible | no disponible | no disponible | no disponible |
| Objetivo `Qwen3.8-27B-UD-Q4_K_M` sin especulacion | no disponible | no disponible | 49,55 tok/s | no disponible | GGUF en `unsloth/Qwen3.8-27B-GGUF` |

## Limitaciones y advertencias

- Cabeza `d2t` de vocabulario reducido: la cabeza de 98.304 tokens solo propone tokens de su tabla; el objetivo verifica cada paso, la distribucion de salida es exacta, pero los tokens raros fuera de la tabla recaen en la verificacion del objetivo. Se mantiene la variante `Q8_0` de vocabulario completo en el mismo repositorio.
- Memoria y contexto largo: cargar el borrador consume VRAM adicional junto al objetivo de 27B (pico de 20.316 MiB); en tarjetas de 24 GiB con contexto largo conviene omitir `-md` o usar el borrador de ventana deslizante de RedHatAI.
- Concurrencia alta: con batching paralelo intenso, la decodificacion batched sin especulacion es mas rapida que la especulacion.
- Empates cercanos en greedy: la verificacion multi-fila puede presentar divergencias en empates de logits muy proximos, segun la seccion de limites del autor (texto truncado en la informacion disponible).
- Solo ingles declarado en los metadatos del modelo; el rendimiento en otros idiomas no esta documentado.
- Dependencia estricta de `llama.cpp` con `--spec-type draft-dflash2`: no funciona en otros motores (vLLM, TGI, Ollama) segun la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un borrador y no un generador autonomo: su utilidad depende del modelo objetivo con el que se empareja.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.8-27B-DFlash2-Kapitsa-GGUF
- Modelo base objetivo: https://huggingface.co/Qwen/Qwen3.8-27B
- Modelo base del borrador: https://huggingface.co/nace-ai/Qwen3.8-27B-DFlash2-Kapitsa
- GGUF del objetivo usado en los benchmarks: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
