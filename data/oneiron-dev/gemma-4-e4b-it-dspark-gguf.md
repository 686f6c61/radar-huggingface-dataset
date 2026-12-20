# oneiron-dev/gemma-4-E4B-it-DSpark-GGUF

## Resumen

`oneiron-dev/gemma-4-E4B-it-DSpark-GGUF` es un modelo borrador (draft model) cuantizado en formato GGUF para decodificación especulativa sobre `google/gemma-4-E4B-it`, publicado por el usuario `oneiron-dev`. No es un modelo generativo autonomo: se usa junto al modelo objetivo para proponer tokens candidatos que luego se verifican en paralelo, acelerando la inferencia en `llama.cpp` sin modificar el motor ni el cliente.

Tecnicamente es un DSpark de 4 capas transformer con `block_size=8`, vocabulario borrador nativo de 32.000 tokens (`d2t`), cabeza Markov de rango 256 con `output.weight` embebido de 32.000 filas y cabeza de confianza. Deriva directamente de `rasyosef/gemma-4-E4B-it-dspark` en F16 y se distribuye con cuantizaciones mixtas del cuerpo y de la cabeza, manteniendo `markov_w1.weight` y `conf_proj.weight` en F16 (o una variante compacta Q8_0).

Su relevancia es doble: por un lado documenta una mejora medible de throughput (hasta 310,04 tok/s en RTX 4090 con `Q4_K_S_MW1Q8-hq4`, 1,722x sobre decodificación plana); por otro, la propia model card lo marca como **superseded** a favor de `oneiron-dev/gemma-4-E4B-it-MTP-v1-GGUF`, que segun el autor alcanza 316 tok/s y 1,78x. Se mantiene publicado sin cambios por trazabilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de 4 capas como draft model DSpark (decodificacion especulativa), con cabeza Markov de rango 256 y cabeza de confianza |
| Parametros totales | 546.566.145 (metadatos del Hub para los pesos del borrador) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; el ejemplo de ejecucion usa `-c 4096`; la cabeza `d2t` cubre 32.000 tokens de vocabulario borrador |
| Tipos de cuantizacion | Cuerpo: Q4_0, Q4_K (S/M), Q3_K_M, Q8_0. Cabeza `d2t` de 32K: Q4_0, Q4_K, Q6_K, Q8_0. `markov_w1.weight`: F16 o Q8_0. `conf_proj.weight`: F16 |
| Idiomas soportados | Ingles (`en` en metadatos y model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria `gguf`, ejecutable en `llama.cpp`) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo DSpark con `block_size=8` y 4 capas transformer, disenado para predecir bloques de hasta 8 tokens candidatos que el modelo objetivo (`google/gemma-4-E4B-it`) valida en una sola pasada. Incluye un vocabulario borrador nativo de 32.000 tokens (`d2t`), una cabeza Markov de rango 256 con `output.weight` embebido de 32.000 filas y una cabeza de confianza que decide cuando dejar de proponer tokens.

La cuantizacion es selectiva: las 4 capas transformer, `fc.weight`, `markov_w2.weight` y el `output.weight` de 32.000 filas se cuantizan (Q4_0, Q4_K, Q6_K, Q8_0), mientras que la lookup de entrada `markov_w1.weight` y la proyeccion de confianza `conf_proj.weight` se mantienen en F16, con una variante compacta Q8_0 de `markov_w1`. El autor no documenta en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO; el modelo se deriva directamente de `rasyosef/gemma-4-E4B-it-dspark` en F16.

La innovacion practica es la integracion con `llama.cpp` upstream: se carga con `-md <draft.gguf>` y `--spec-type draft-dspark`, sin parches al motor ni cambios en el cliente. Los ajustes recomendados en el benchmark son `--spec-draft-n-max 5 --spec-draft-p-min 0`, seleccionados sobre un conjunto de desarrollo sintetico de 8 prompts disjunto del conjunto de evaluacion.

## Capacidades

- Aceleracion de decodificacion especulativa sobre `google/gemma-4-E4B-it` en `llama.cpp` upstream con soporte de `gemma4` y `--spec-type draft-dspark`.
- Generacion de tokens candidatos en bloques de hasta 8 por paso (`block_size=8`), con aceptacion media en vivo de 2,55 tokens por paso en el mejor brazo medido.
- Cabeza de confianza para controlar la longitud efectiva de la propuesta.
- Vocabulario borrador nativo de 32.000 tokens (`d2t`) alineado con el modelo objetivo.
- Capacidades multilingues: no disponible; los metadatos declaran unicamente ingles.
- Tool calling, function calling, agentes, vision, audio o modo de razonamiento: no disponibles, al tratarse de un modelo borrador y no de un modelo conversacional autonomo.
- No se mencionan etiquetas think en la model card.

## Casos de uso

- Servir `gemma-4-E4B-it` en produccion con mayor throughput: cargando el borrador con `-md` y `--spec-type draft-dspark` en `llama-server`, se obtiene 1,722x sobre decodificacion plana en RTX 4090 con el objetivo en `Q4_K_M`, sin tocar el codigo del servidor ni del cliente.
- Despliegue en una unica RTX 4090 con presupuesto de VRAM ajustado: el pico medido con objetivo `Q4_K_M`, borrador ganador y cache KV `q8_0` es de 5.056 MiB, frente a 5.784 MiB del DSpark F16 oficial, lo que permite mantener el modelo completo en 24 GB con margen.
- Generacion de codigo asistida de baja latencia: en la categoria `coding` del benchmark el borrador alcanza 390,86 tok/s (2,176x sobre plano) con 3,27 tokens aceptados por paso, adecuado para autocompletado o generacion en IDE.
- Extraccion estructurada de datos: la categoria `extraction` registra 414,00 tok/s (2,305x) y 3,46 tokens aceptados por paso, util en pipelines de parsing de documentos o formularios.
- Razonamiento matematico interactivo: la categoria `math` alcanza 510,05 tok/s (2,834x) con 4,34 tokens aceptados por paso, el mejor resultado por categoria del benchmark.
- Evaluacion comparativa de borradores: el repositorio publica el protocolo completo (conjunto `question.jsonl` de 80 prompts MT-Bench, orden A/B/B/A balanceado por categoria, dos lineas base en frio con dispersion del 0,01 %), reutilizable para validar borradores propios frente a `ngram-mod` y frente al DSpark oficial.
- Integracion en entornos con `llama.cpp` ya desplegado: al no requerir parches de motor, basta actualizar a una version upstream con soporte `gemma4` y anadir el fichero GGUF del borrador junto al modelo objetivo.

## Benchmarks y rendimiento

Los datos proceden de la ejecucion `NE-481-gemma4-e4b-dspark-eval-r2` sobre `question.jsonl` (80 prompts MT-Bench no vistos, 8 categorias balanceadas, decodificacion greedy, un solo usuario, cache KV `q8_0`, RTX 4090, `llama.cpp` upstream).

| Brazo | tok/s ponderado | vs plano (IC bootstrap) | vs mejor oficial | vs `ngram-mod` | Long. aceptada en vivo | VRAM pico (MiB) | Divergencias greedy de margen amplio |
|---|---:|---:|---:|---:|---:|---:|---:|
| Objetivo plano (dos ejecuciones en frio) | 180,00 | linea base | — | — | — | — | — |
| `ngram-mod` | 180,96 | 1,005x | — | linea base | — | — | — |
| Unsloth MTP `Q8_0` | 325,23 | 1,807x | — | — | 2,68 | 3.694 | — |
| DSpark oficial `F16` (`rasyosef`) | 288,22 | 1,601x | — | — | 2,56 | 5.784 | — |
| DSpark oficial `Q8_0` (`rasyosef`) | 303,06 | 1,684x | — | — | 2,56 | 5.282 | — |
| DSpark Q4_0_DS2 + cabeza 32K Q4_0 | 309,13 | 1,717x [1,612; 1,839] | 1,020x | 1,708x | 2,53 | 5.114 | 0 |
| DSpark Q4_K_S_DS2 + cabeza 32K Q4_0 | 309,94 | 1,722x [1,617; 1,842] | 1,023x | 1,713x | 2,55 | 5.116 | 0 |
| DSpark Q4_K_M_DS2 + cabeza 32K Q4_0 | 309,61 | 1,720x [1,615; 1,840] | 1,022x | 1,711x | 2,55 | 5.124 | 0 |
| DSpark Q3_K_M_DS2 + cabeza 32K Q4_0 | 302,94 | 1,683x [1,579; 1,801] | 1,000x | 1,674x | 2,49 | 5.082 | 0 |
| **DSpark Q4_K_S + markov_w1 Q8_0 + cabeza 32K Q4_0** | **310,04** | **1,722x [1,617; 1,842]** | **1,023x** | **1,713x** | **2,55** | **5.056** | **0** |
| DSpark Q4_K_S_DS2 + cabeza 32K Q4_K | 309,24 | 1,718x [1,613; 1,838] | 1,020x | 1,709x | 2,55 | 5.116 | 0 |
| DSpark Q4_K_S_DS2 (cabeza 32K Q6_K) | 309,05 | 1,717x [1,611; 1,837] | 1,020x | 1,708x | 2,55 | 5.136 | 0 |
| DSpark Q4_K_M_DS2 (cabeza 32K Q6_K) | 308,57 | 1,714x [1,609; 1,834] | 1,018x | 1,705x | 2,55 | 5.144 | 0 |
| DSpark Q8_0_DS2 (cabeza 32K Q8_0, markov_w1 F16) | 302,99 | 1,683x [1,579; 1,801] | 1,000x | 1,674x | 2,56 | 5.342 | 0 |

Desglose por categoria del brazo ganador (`DSpark Q4_K_S + Q8_0 markov_w1 + Q4_0 32K head`):

| Categoria | tok/s ponderado | vs plano | Long. aceptada en vivo |
|---|---:|---:|---:|
| coding | 390,86 | 2,176x | 3,27 |
| extraction | 414,00 | 2,305x | 3,46 |
| humanities | 255,08 | 1,417x | 2,08 |
| math | 510,05 | 2,834x | 4,34 |
| reasoning | 348,96 | 1,938x | 2,89 |
| roleplay | 235,83 | 1,309x | 1,91 |
| stem | 291,00 | 1,616x | 2,39 |
| writing | 251,92 | 1,398x | 2,04 |

Muestreo no greedy (`T=1.0`, `top_p=0.95`, `top_k=64`, 16 prompts): objetivo plano 179,48 tok/s; borrador ganador 287,80 tok/s (1,603x, 2,37 tokens aceptados en vivo).

## Requisitos de hardware

- VRAM pico medida en RTX 4090 con objetivo `gemma-4-E4B-it-Q4_K_M`, borrador ganador y cache KV `q8_0`: 5.056 MiB en total (objetivo solo: 3.574 MiB; sobrecoste del borrador: 1.482 MiB).
- El borrador oficial `rasyosef` en F16 consume 5.784 MiB en el mismo escenario, 728 MiB mas que la variante cuantizada ganadora.
- GPU recomendada para los datos publicados: NVIDIA RTX 4090 (24 GB). No se han publicado mediciones en A100, H100 ni otras GPU.
- Cabe en GPU de consumo: si, con 5.056 MiB de pico cabe en tarjetas de 8 GB o superiores junto al objetivo en `Q4_K_M`.
- Opciones de despliegue: `llama.cpp` upstream con soporte `gemma4` y `--spec-type draft-dspark` (`llama-server` y `llama-cli`). No hay soporte documentado para vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput medidos: 310,04 tok/s ponderados sobre MT-Bench 80 en RTX 4090 con decodificacion greedy; 287,80 tok/s con muestreo `T=1.0` sobre 16 prompts.
- Comando de referencia: `llama-server -m gemma-4-E4B-it-Q4_K_M.gguf -md gemma-4-e4b-it-dspark-Q4_K_S_MW1Q8-hq4.gguf -ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-type draft-dspark` (el fragmento de la model card se corta tras `--spec`).

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Cabeza / estructura | tok/s en RTX 4090 | VRAM pico (MiB) | Licencia | Estado |
|---|---|---|---:|---:|---:|---|---|
| `oneiron-dev/gemma-4-E4B-it-DSpark-GGUF` (ganador Q4_K_S + Q8_0 markov_w1) | DSpark GGUF, 4 capas | 546.566.145 | `d2t` 32K, Markov r256, cabeza de confianza | 310,04 | 5.056 | Apache 2.0 | Superseded |
| `rasyosef/gemma-4-E4B-it-dspark` F16 | DSpark GGUF, 4 capas | no disponible | DSpark oficial | 288,22 | 5.784 | no disponible | Referencia oficial |
| `rasyosef/gemma-4-E4B-it-dspark` Q8_0 | DSpark GGUF, 4 capas | no disponible | DSpark oficial | 303,06 | 5.282 | no disponible | Referencia oficial |
| Unsloth MTP `Q8_0` | MTP | no disponible | Cabeza MTP | 325,23 | 3.694 | no disponible | Alternativa mas rapida |
| `oneiron-dev/gemma-4-E4B-it-MTP-v1-GGUF` | MTP GGUF | no disponible | MTP v1 | 316 (segun autor) | no disponible | no disponible | Sucesor recomendado |
| `ngram-mod` (linea base de `llama.cpp`) | Borrador n-grama | no aplica | Sin red neuronal | 180,96 | no disponible | — | Linea base |

Nota del autor: la comparativa entre este lanzamiento y `MTP-v1` se midio sobre conjuntos de prueba o metricas distintas, por lo que no es una comparacion homogenea.

## Limitaciones y advertencias

- Lanzamiento marcado como **superseded** por el propio autor: recomienda `oneiron-dev/gemma-4-E4B-it-MTP-v1-GGUF` (316 tok/s en RTX 4090, 1,78x sobre plano, 10,6 % mas rapido que el mejor borrador publico segun el autor). Este repositorio se mantiene sin cambios solo por trazabilidad.
- No es un modelo autonomo: no genera respuestas por si mismo, requiere `google/gemma-4-E4B-it` como objetivo y una version de `llama.cpp` upstream con soporte `gemma4` y `--spec-type draft-dspark`. En versiones sin ese soporte no carga.
- El rendimiento depende fuertemente de la categoria: `math` (2,834x) y `extraction` (2,305x) aceleran mucho, mientras `roleplay` (1,309x) y `writing` (1,398x) apenas superan el 1,3x, por lo que el beneficio en produccion es desigual segun el dominio.
- Con muestreo no greedy el factor cae de 1,722x a 1,603x (`T=1.0`, `top_p=0.95`, `top_k=64`), y la longitud aceptada baja de 2,55 a 2,37.
- Los parametros de especulacion (`--spec-draft-n-max 5 --spec-draft-p-min 0`) se ajustaron sobre un conjunto sintetico de 8 prompts; no hay garantia de que sean optimos para otros dominios o longitudes de contexto.
- Los benchmarks se midieron en una unica configuracion (RTX 4090, cache KV `q8_0`, `-c 4096`, un solo usuario); no se han publicado resultados en A100, H100, lotes concurrentes ni contextos mas largos.
- Idioma: los metadatos declaran unicamente ingles; el comportamiento en castellano u otros idiomas no esta documentado.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad del borrador; al ser un borrador, sus errores se manifiestan como propuestas rechazadas, pero no se ha medido el impacto en la calidad final del objetivo.
- Licencia Apache 2.0 declarada en el repositorio; el modelo base `google/gemma-4-E4B-it` tiene su propia licencia, que debe verificarse antes de uso comercial. La licencia del DSpark oficial de `rasyosef` no consta en la informacion disponible.
- El fragmento de la model card se corta en `--spec`, por lo que el comando de ejecucion completo no esta disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E4B-it-DSpark-GGUF
- Sucesor recomendado: https://huggingface.co/oneiron-dev/gemma-4-E4B-it-MTP-v1-GGUF
- DSpark oficial de origen: https://huggingface.co/rasyosef/gemma-4-E4B-it-dspark
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- GGUF de referencia del objetivo: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Imagenes de la model card: `pictures/header.webp` y `pictures/superseded-chart.webp` dentro del repositorio
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada
