# oneiron-dev/gemma-4-E4B-it-DSpark-GGUF

## Resumen

`oneiron-dev/gemma-4-E4B-it-DSpark-GGUF` es un modelo borrador (draft model) cuantizado en formato GGUF para decodificacion especulativa sobre `google/gemma-4-E4B-it`. Lo publica el usuario `oneiron-dev` y deriva directamente de `rasyosef/gemma-4-E4B-it-dspark` (variante F16), aplicando cuantizacion selectiva para reducir el consumo de VRAM sin penalizar la tasa de aceptacion. No es un modelo generativo autonomo: es un drafter que propone tokens que el modelo objetivo Gemma-4-E4B-it verifica en una sola pasada.

Tecnicamente implementa el esquema DSpark con `block_size=8`, 4 capas transformer, un vocabulario borrador `d2t` nativo de 32.000 tokens, una cabeza Markov de rango 256 y una cabeza de confianza. Los pesos ocupan 546.566.145 parametros (unos 4,0 GB de repositorio) y se ofrecen en varias combinaciones de cuantizacion (`Q4_0`, `Q4_K`, `Q3_K`, `Q6_K`, `Q8_0`). Su relevancia actual radica en que, segun las mediciones del autor en una RTX 4090 con `llama.cpp` upstream, eleva el rendimiento de decodificacion de 180,00 tok/s a 310,04 tok/s (1,722x) con una longitud de aceptacion media de 2,55 tokens y 5.056 MiB de VRAM pico.

La licencia es Apache 2.0 y el idioma declarado es ingles. El modelo esta pensado para integrarse en `llama-server` mediante los flags `-md` y `--spec-type draft-dspark`, sin necesidad de parches en el motor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (draft model DSpark para decodificacion especulativa), 4 capas, `block_size=8`, cabeza Markov de rango 256 y cabeza de confianza |
| Parametros totales | 546.566.145 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el vocabulario borrador `d2t` cubre 32.000 tokens y el modelo objetivo Gemma-4-E4B-it maneja 262.144 tokens |
| Tipos de cuantizacion | Cuerpo: `Q4_0`, `Q4_K`, `Q3_K`; cabeza `d2t` de 32K: `Q4_0`, `Q4_K`, `Q6_K`; `markov_w1.weight`: `F16` o `Q8_0`; `output.weight` (32.000 filas): `Q4_0`, `Q4_K`, `Q6_K`, `Q8_0` |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un draft model especializado para decodificacion especulativa DSpark sobre `google/gemma-4-E4B-it`. Consta de 4 capas transformer con `block_size=8`, un vocabulario borrador nativo `d2t` de 32.000 tokens, un `output.weight` embebido de 32.000 filas, una cabeza Markov de rango 256 (`markov_w1.weight`, `markov_w2.weight`) y una proyeccion de confianza (`conf_proj.weight`). Durante la decodificacion, el drafter propone hasta 5 tokens por paso desde el vocabulario `d2t` de 32.000 tokens y el modelo objetivo verifica esas propuestas contra su vocabulario completo de 262.144 tokens en una sola pasada.

La cuantizacion se aplica de forma selectiva: las 4 capas transformer, `fc.weight`, `markov_w2.weight` y el `output.weight` de 32.000 filas se cuantizan, mientras que `markov_w1.weight` (lookup de entrada) y `conf_proj.weight` se mantienen en `F16`, con una variante compacta `Q8_0` para el primero. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO; el modelo deriva de `rasyosef/gemma-4-E4B-it-dspark` en F16, que a su vez parte de `google/gemma-4-E4B-it`.

## Capacidades

- Generacion de texto como draft model: propone tokens candidatos que el modelo objetivo Gemma-4-E4B-it verifica, acelerando la decodificacion.
- Decodificacion especulativa con `block_size=8` y hasta 5 tokens propuestos por paso (`--spec-draft-n-max 5`).
- Cabeza de confianza (`conf_proj.weight`) para filtrar propuestas de baja probabilidad (`--spec-draft-p-min`).
- Cabeza Markov de rango 256 para modelar dependencias entre tokens propuestos.
- Integracion nativa con `llama.cpp` upstream mediante `--spec-type draft-dspark` y `-md`.
- Soporte de KV cache cuantizada (`q8_0`) en el motor, no en el modelo.
- No es un modelo conversacional autonomo: no genera respuestas finales por si mismo, solo borradores para el modelo objetivo.
- Capacidades multilingues: solo ingles declarado.
- No dispone de tool calling, vision, audio ni modo de razonamiento propios; esas capacidades dependen del modelo objetivo Gemma-4-E4B-it.

## Casos de uso

- Aceleracion de inferencia local de Gemma-4-E4B-it en una RTX 4090: cargar el drafter junto al objetivo con `-md` y `--spec-type draft-dspark` para pasar de 180,00 a 310,04 tok/s en decodificacion greedy, segun las mediciones del autor.
- Servidores de chat de baja latencia con `llama-server`: usar el drafter en produccion para reducir el tiempo por token en conversaciones multi-turno, con un coste adicional de 1.482 MiB de VRAM pico sobre el objetivo solo.
- Pipelines de generacion de codigo: el autor reporta 390,86 tok/s (2,176x) en la categoria `coding` de MT-Bench con el drafter `Q4_K_S_MW1Q8-hq4`, lo que resulta adecuado para autocompletado y generacion de codigo en IDE.
- Extraccion estructurada de datos: 414,00 tok/s (2,305x) en la categoria `extraction`, util para pipelines de parseo y normalizacion de documentos con salidas repetitivas.
- Razonamiento matematico y problemas STEM: 510,05 tok/s (2,834x) en `math` y 291,00 tok/s (1,616x) en `stem`, escenarios donde la decodificacion especulativa gana mas por la predictibilidad de los tokens.
- Despliegue en entornos con VRAM limitada: las variantes `Q3_K_M` y `Q4_K_S` reducen el pico a 5.082-5.056 MiB frente a 5.784 MiB de la variante F16 oficial, manteniendo tasas de aceptacion de 2,49-2,55 tokens.
- Evaluacion comparativa de tecnicas de aceleracion: usar las distintas combinaciones de cuantizacion del cuerpo y de la cabeza `d2t` para medir el impacto de la cuantizacion en la tasa de aceptacion y en el throughput.
- Integracion en entornos de investigacion con `llama.cpp`: el modelo no requiere parches en el motor ni cambios en el cliente, lo que facilita su uso en scripts de evaluacion existentes.

## Benchmarks y rendimiento

Mediciones del autor en `llama.cpp` upstream sobre RTX 4090, `question.jsonl` (80 prompts MT-Bench, decoding greedy, KV cache `q8_0`), run `NE-481-gemma4-e4b-dspark-eval-r2`:

| Arm | Weighted tok/s | vs Plain | Live acc. len | Peak VRAM (MiB) | Large-margin div |
|---|---:|---:|---:|---:|---:|
| Plain target (dos runs en frio) | 180,00 | baseline | — | — | — |
| `ngram-mod` | 180,96 | 1,005x | — | — | — |
| Unsloth MTP `Q8_0` | 325,23 | 1,807x | 2,68 | 3.694 | — |
| DSpark `F16` oficial (`rasyosef`) | 288,22 | 1,601x | 2,56 | 5.784 | — |
| DSpark `Q8_0` oficial (`rasyosef`) | 303,06 | 1,684x | 2,56 | 5.282 | — |
| DSpark `Q4_0_DS2` + cabeza `Q4_0` 32K | 309,13 | 1,717x | 2,53 | 5.114 | 0 |
| DSpark `Q4_K_S_DS2` + cabeza `Q4_0` 32K | 309,94 | 1,722x | 2,55 | 5.116 | 0 |
| DSpark `Q4_K_M_DS2` + cabeza `Q4_0` 32K | 309,61 | 1,720x | 2,55 | 5.124 | 0 |
| DSpark `Q3_K_M_DS2` + cabeza `Q4_0` 32K | 302,94 | 1,683x | 2,49 | 5.082 | 0 |
| **DSpark `Q4_K_S` + `Q8_0` `markov_w1` + cabeza `Q4_0` 32K** | **310,04** | **1,722x** | **2,55** | **5.056** | **0** |
| DSpark `Q4_K_S_DS2` + cabeza `Q4_K` 32K | 309,24 | 1,718x | 2,55 | 5.116 | 0 |
| DSpark `Q4_K_S_DS2` + cabeza `Q6_K` 32K | 309,05 | 1,717x | 2,55 | 5.136 | 0 |
| DSpark `Q4_K_M_DS2` + cabeza `Q6_K` 32K | 308,57 | 1,714x | 2,55 | 5.144 | 0 |
| DSpark `Q8_0_DS2` + cabeza `Q8_0` 32K + `markov_w1` F16 | 302,99 | 1,683x | 2,56 | 5.342 | 0 |

Desglose por categoria para el ganador `DSpark Q4_K_S + Q8_0 markov_w1 + Q4_0 32K head`:

| Categoria | Weighted tok/s | vs Plain | Live acc. len |
|---|---:|---:|---:|
| coding | 390,86 | 2,176x | 3,27 |
| extraction | 414,00 | 2,305x | 3,46 |
| humanities | 255,08 | 1,417x | 2,08 |
| math | 510,05 | 2,834x | 4,34 |
| reasoning | 348,96 | 1,938x | 2,89 |
| roleplay | 235,83 | 1,309x | 1,91 |
| stem | 291,00 | 1,616x | 2,39 |
| writing | 251,92 | 1,398x | 2,04 |

Muestreo no greedy (`T=1.0`, `top_p=0.95`, `top_k=64`, 16 prompts): objetivo solo 179,48 tok/s; drafter ganador 287,80 tok/s (1,603x, 2,37 de aceptacion media). VRAM pico con objetivo `gemma-4-E4B-it-Q4_K_M`, drafter ganador y KV cache `q8_0`: 5.056 MiB (objetivo solo: 3.574 MiB; sobrecoste del drafter: 1.482 MiB).

## Requisitos de hardware

- VRAM pico con objetivo `gemma-4-E4B-it-Q4_K_M`, drafter `Q4_K_S_MW1Q8-hq4` y KV cache `q8_0`: 5.056 MiB (unos 4,94 GiB).
- VRAM del objetivo solo: 3.574 MiB; sobrecoste del drafter: 1.482 MiB.
- GPU de referencia en las mediciones: una RTX 4090 (24 GB); cabe holgadamente en GPU consumer de 8 GB o superiores siempre que el objetivo y el drafter se carguen con cuantizacion `Q4_K` y KV cache `q8_0`.
- GPU recomendadas: RTX 4090 para las cifras publicadas; cualquier GPU con al menos 6 GB de VRAM libre para la combinacion objetivo `Q4_K_M` + drafter `Q4_K_S`.
- Opciones de despliegue: `llama.cpp` upstream con soporte `gemma4` y `--spec-type draft-dspark`, y `llama-server` con los flags `-md`, `-ngl 99`, `-ngld 99`, `-c 4096`, `-np 1`, `-fa on`, `--cache-type-k q8_0`, `--cache-type-v q8_0`, `--jinja`, `--spec-type draft-dspark`, `--spec-draft-n-max 5`, `--spec-draft-p-min 0`.
- Throughput medido: 310,04 tok/s en greedy y 287,80 tok/s con muestreo `T=1.0` sobre RTX 4090 con el objetivo `Q4_K_M`.
- No se dispone de datos de latencia por token ni de throughput en otras GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (tok/s en RTX 4090) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `oneiron-dev/gemma-4-E4B-it-DSpark-GGUF` (Q4_K_S_MW1Q8-hq4) | 546.566.145 | no disponible | 310,04 (1,722x vs plain) | apache-2.0 | Hugging Face, GGUF |
| `rasyosef/gemma-4-E4B-it-dspark` (Q8_0) | no disponible | no disponible | 303,06 (1,684x vs plain) | no disponible | Hugging Face, GGUF |
| `rasyosef/gemma-4-E4B-it-dspark` (F16) | no disponible | no disponible | 288,22 (1,601x vs plain) | no disponible | Hugging Face, GGUF |
| Unsloth MTP `Q8_0` | no disponible | no disponible | 325,23 (1,807x vs plain) | no disponible | Hugging Face, GGUF |
| `ngram-mod` (baseline en llama.cpp) | no aplica | no aplica | 180,96 (1,005x vs plain) | no disponible | incluido en llama.cpp |

## Limitaciones y advertencias

- No es un modelo generativo autonomo: solo produce borradores para `google/gemma-4-E4B-it`; sin el modelo objetivo no genera respuestas utiles.
- Requiere `llama.cpp` upstream con soporte `gemma4` y `--spec-type draft-dspark`; versiones antiguas o forks sin ese soporte no podran cargarlo.
- Los benchmarks publicados corresponden a una unica GPU (RTX 4090), un unico conjunto de 80 prompts MT-Bench y decoding greedy; el rendimiento en otras GPU, contextos mas largos o lotes mayores no esta medido.
- El sobrecoste de VRAM del drafter es de 1.482 MiB sobre el objetivo solo; en GPU con menos de 6 GB libres la combinacion puede no caber.
- El idioma declarado es solo ingles; no hay evaluacion multilingue publicada.
- La tasa de aceptacion cae en categorias como `roleplay` (1,309x) y `writing` (1,398x), por lo que la ganancia es menor en texto creativo y conversacional.
- La licencia Apache 2.0 se aplica a este repositorio, pero el modelo base `google/gemma-4-E4B-it` tiene su propia licencia (no detallada en la informacion disponible); conviene verificar los terminos del modelo base antes de uso comercial.
- No hay informacion sobre sesgos, riesgo de alucinacion ni evaluaciones de seguridad del drafter; al no generar texto final, esos riesgos dependen del modelo objetivo.
- El autor reporta 0 divergencias greedy de gran margen en las pruebas, pero no se han publicado evaluaciones independientes que lo confirmen.
- El repositorio tiene 0 likes y 1.969 descargas en el momento de la consulta; es un proyecto de un autor individual sin validacion de terceros.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E4B-it-DSpark-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo DSpark de origen: https://huggingface.co/rasyosef/gemma-4-E4B-it-dspark
- GGUF del objetivo citado en el ejemplo: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
