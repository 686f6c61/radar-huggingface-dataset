# oneiron-dev/gemma-4-E4B-it-DSpark-GGUF

## Resumen

Gemma-4-E4B-it DSpark es un modelo borrador (draft model) para decodificacion especulativa, publicado por oneiron-dev en formato GGUF y derivado de `rasyosef/gemma-4-E4B-it-dspark`, que a su vez parte de `google/gemma-4-E4B-it`. No es un modelo generativo autonomo: se carga junto al modelo objetivo en `llama.cpp` mediante `-md` y `--spec-type draft-dspark` para acelerar la inferencia proponiendo tokens que el modelo grande verifica en paralelo. Su utilidad practica es reducir la latencia de generacion del Gemma-4-E4B-it sin cambiar el motor ni el cliente.

La arquitectura es un transformer compacto de 4 capas con `block_size=8`, un vocabulario borrador nativo de 32.000 tokens (`d2t`), una cabeza Markov de rango 256 y una cabeza de confianza. Los pesos completos suman 546.566.145 parametros en el repositorio del Hub, aunque el cuerpo efectivo es mucho menor; el repo ocupa 4,0 GB e incluye varias variantes de cuantizacion del cuerpo y de la cabeza de salida.

El interes actual esta en el rendimiento medido: sobre 80 prompts de MT-Bench en una RTX 4090 con `llama.cpp` upstream, la variante `Q4_K_S_MW1Q8-hq4` alcanza 310,04 tok/s frente a los 180,00 tok/s del objetivo sin borrador (1,722x), con 2,55 tokens aceptados por paso y cero divergencias greedy de margen amplio. La licencia es Apache-2.0 y el idioma declarado es unicamente ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador para decodificacion especulativa (4 capas, `block_size=8`, cabeza Markov rango 256, cabeza de confianza, vocabulario borrador `d2t` de 32.000 tokens) |
| Parametros totales | 546.566.145 (metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible para el borrador; el ejemplo de despliegue usa `-c 4096` en el servidor |
| Tipos de cuantizacion | Cuerpo: `Q4_0_DS2`, `Q4_K_S_DS2`, `Q4_K_M_DS2`, `Q3_K_M_DS2`, `Q4_K_S`, `Q8_0_DS2`; cabeza `output.weight`: `Q4_0`, `Q4_K`, `Q6_K`, `Q8_0`; `markov_w1` y `conf_proj` en `F16` (con variante `Q8_0` de `markov_w1`) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`llama.cpp`) |

## Arquitectura y entrenamiento

El modelo es un borrador DSpark pensado para decodificacion especulativa en `llama.cpp`. Consta de 4 capas transformer, un `block_size` de 8, un vocabulario borrador nativo `d2t` de 32.000 tokens y un `output.weight` embebido de 32.000 filas. Incorpora una cabeza Markov de rango 256 (`markov_w1.weight` como lookup de entrada y `markov_w2.weight`) y una cabeza de confianza (`conf_proj.weight`) que estima la probabilidad de aceptacion de cada token propuesto. El borrador se deriva directamente del GGUF `F16` de `rasyosef/gemma-4-E4B-it-dspark`.

La publicacion no detalla el dataset de entrenamiento, el numero de tokens ni si hubo RLHF o DPO; esa informacion no esta disponible. Lo que si se documenta es el proceso de cuantizacion: se mantienen `markov_w1.weight` y `conf_proj.weight` en `F16` (con una variante compacta `Q8_0` del lookup) mientras se cuantizan las 4 capas transformer, `fc.weight`, `markov_w2.weight` y el `output.weight` embebido. La innovacion destacable es la combinacion de decodificacion especulativa con una cabeza Markov y una cabeza de confianza, que permite seleccionar dinamicamente cuantos tokens borrador proponer (`--spec-draft-n-max 5`, `--spec-draft-p-min 0`).

## Capacidades

- Aceleracion de inferencia: actua como modelo borrador para `google/gemma-4-E4B-it` en `llama.cpp`, proponiendo tokens que el modelo objetivo verifica.
- Integracion sin parches: se carga con `-md` y `--spec-type draft-dspark` en `llama.cpp` upstream, sin cambios en el motor ni en el cliente.
- Compatibilidad con endpoints: etiquetado `endpoints_compatible`, pensado para servir via `llama-server`.
- Decodificacion greedy y muestreo: validado tanto en greedy como en muestreo no greedy (`T=1.0`, `top_p=0.95`, `top_k=64`).
- Rendimiento dependiente de la categoria: mayores aceleraciones en math (2,834x), extraction (2,305x) y coding (2,176x); menores en roleplay (1,309x) y writing (1,398x).
- No es un modelo conversacional autonomo: no genera respuestas por si mismo, solo propone tokens para el modelo objetivo.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Servicio de chat de baja latencia: desplegar `llama-server` con el objetivo `gemma-4-E4B-it-Q4_K_M.gguf` y este borrador para reducir el tiempo por token en atencion al cliente; la aceleracion de 1,722x sobre MT-Bench se traduce en respuestas perceptiblemente mas rapidas con el mismo hardware.
- Generacion de codigo en produccion: con 390,86 tok/s en la categoria coding (2,176x), resulta adecuado para asistentes de autocompletado o pipelines de CI/CD que necesiten throughput alto en un solo flujo.
- Procesamiento por lotes de extraccion de datos: la categoria extraction alcanza 414,00 tok/s (2,305x), util para tareas de parsing y estructuracion de documentos en serie.
- Razonamiento matematico interactivo: con 510,05 tok/s en math (2,834x) y 4,34 tokens aceptados por paso, es la categoria donde mas se aprovecha el borrador para tutoring o resolucion de problemas paso a paso.
- Despliegue en una sola GPU consumer: el pico de VRAM medido con objetivo `Q4_K_M`, borrador ganador y cache KV `q8_0` es de 5.056 MiB, por lo que cabe en una RTX 4090 y en GPUs de 8 GB o mas.
- Evaluacion comparativa de tecnicas de aceleracion: sirve como referencia reproducible (run `NE-481-gemma4-e4b-dspark-eval-r2`) para medir el impacto de la decodificacion especulativa frente a `ngram-mod` o al MTP de Unsloth.
- Prototipado con muestreo no greedy: con 287,80 tok/s a `T=1.0` (1,603x), es valido para aplicaciones creativas que requieran temperatura alta sin renunciar a la aceleracion.

## Benchmarks y rendimiento

Resultados medidos en `llama.cpp` upstream sobre RTX 4090, `question.jsonl` (80 prompts MT-Bench, 8 categorias, greedy, `q8_0` KV cache), run `NE-481-gemma4-e4b-dspark-eval-r2`:

| Arm | Weighted tok/s | vs Plain | Live acc. len | Peak VRAM (MiB) | Large-margin div |
|---|---:|---:|---:|---:|---:|
| Plain target (dos runs en frio) | 180,00 | baseline | — | — | — |
| `ngram-mod` | 180,96 | 1,005x | — | — | — |
| Unsloth MTP `Q8_0` | 325,23 | 1,807x | 2,68 | 3694 | — |
| Official DSpark `F16` (rasyosef) | 288,22 | 1,601x | 2,56 | 5784 | — |
| Official DSpark `Q8_0` (rasyosef) | 303,06 | 1,684x | 2,56 | 5282 | — |
| DSpark Q4_0_DS2 + Q4_0 32K head | 309,13 | 1,717x | 2,53 | 5114 | 0 |
| DSpark Q4_K_S_DS2 + Q4_0 32K head | 309,94 | 1,722x | 2,55 | 5116 | 0 |
| DSpark Q4_K_M_DS2 + Q4_0 32K head | 309,61 | 1,720x | 2,55 | 5124 | 0 |
| DSpark Q3_K_M_DS2 + Q4_0 32K head | 302,94 | 1,683x | 2,49 | 5082 | 0 |
| **DSpark Q4_K_S + Q8_0 markov_w1 + Q4_0 32K head** | **310,04** | **1,722x** | **2,55** | **5056** | **0** |
| DSpark Q4_K_S_DS2 + Q4_K 32K head | 309,24 | 1,718x | 2,55 | 5116 | 0 |
| DSpark Q4_K_S_DS2 (Q6_K 32K head) | 309,05 | 1,717x | 2,55 | 5136 | 0 |
| DSpark Q4_K_M_DS2 (Q6_K 32K head) | 308,57 | 1,714x | 2,55 | 5144 | 0 |
| DSpark Q8_0_DS2 (Q8_0 32K head, F16 markov_w1) | 302,99 | 1,683x | 2,56 | 5342 | 0 |

Desglose por categoria para la variante ganadora:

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

Muestreo no greedy (`T=1.0`, `top_p=0.95`, `top_k=64`, 16 prompts): objetivo sin borrador 179,48 tok/s; borrador ganador 287,80 tok/s (1,603x, 2,37 tokens aceptados).

## Requisitos de hardware

- VRAM estimada: 5.056 MiB de pico con objetivo `gemma-4-E4B-it-Q4_K_M`, borrador ganador y cache KV `q8_0`; el objetivo solo consume 3.574 MiB y el borrador anade 1.482 MiB.
- GPU recomendadas: RTX 4090 (medida en los benchmarks); cualquier GPU con al menos 6 GB de VRAM libre para el conjunto objetivo + borrador.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o mas (RTX 3060 Ti, 3070, 4060 Ti, 4070, 4080, 4090).
- Opciones de despliegue: `llama.cpp` upstream con soporte `gemma4` y `--spec-type draft-dspark`; ejemplo con `llama-server -m ... -md ... -ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja --spec-type draft-dspark --spec-draft-n-max 5 --spec-draft-p-min 0`.
- Throughput: 310,04 tok/s en greedy (MT-Bench 80) y 287,80 tok/s en muestreo no greedy con la variante `Q4_K_S_MW1Q8-hq4`.
- Latencia: no se publican cifras de latencia por token; se infiere de la aceleracion de 1,722x sobre el objetivo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Aceleracion medida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Gemma-4-E4B-it DSpark (este) | Borrador especulativo | 546.566.145 (repo) | 1,722x (Q4_K_S_MW1Q8-hq4) | Apache-2.0 | GGUF en Hugging Face |
| rasyosef/gemma-4-E4B-it-dspark | Borrador especulativo | No disponible | 1,684x (`Q8_0`) | No disponible en la informacion | GGUF en Hugging Face |
| Unsloth MTP `Q8_0` | Borrador especulativo (MTP) | No disponible | 1,807x | No disponible en la informacion | GGUF en Hugging Face |
| `ngram-mod` | Borrador basado en n-gramas | No aplica | 1,005x | Integrado en `llama.cpp` | `llama.cpp` |

## Limitaciones y advertencias

- No es un modelo autonomo: solo funciona como borrador junto a un GGUF de `google/gemma-4-E4B-it`; no genera respuestas por si mismo.
- Dependencia de version: requiere `llama.cpp` upstream con soporte `gemma4` y `--spec-type draft-dspark`; versiones antiguas no lo cargaran.
- Idioma: la model card declara unicamente ingles, por lo que la aceleracion en otros idiomas no esta validada.
- Aceleracion variable por dominio: el rango medido va de 1,309x en roleplay a 2,834x en math; en tareas creativas o de escritura el beneficio es mucho menor.
- Riesgo de alucinacion: el borrador no verifica sus propias propuestas; la calidad final depende del modelo objetivo, que si verifica, pero los benchmarks no cubren calidad de salida mas alla de las divergencias greedy (0 en margen amplio).
- Sin datos de sesgo: no se publica informacion sobre sesgos del borrador ni del objetivo; las limitaciones del objetivo `gemma-4-E4B-it` aplican al resultado final.
- Sin datos de entrenamiento: no se especifican dataset, numero de tokens ni proceso de alineacion, lo que impide evaluar riesgos de contaminacion.
- Uso comercial: la licencia Apache-2.0 del borrador es permisiva, pero el modelo objetivo `google/gemma-4-E4B-it` tiene su propia licencia que debe revisarse por separado.
- Adopcion nula: 0 descargas y 0 likes en el momento de la consulta, sin validacion externa por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-E4B-it-DSpark-GGUF
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Borrador de origen: https://huggingface.co/rasyosef/gemma-4-E4B-it-dspark
- GGUF del objetivo usados en el ejemplo: https://huggingface.co/unsloth/gemma-4-E4B-it-GGUF
- Repositorio de `llama.cpp`: https://github.com/ggml-org/llama.cpp
