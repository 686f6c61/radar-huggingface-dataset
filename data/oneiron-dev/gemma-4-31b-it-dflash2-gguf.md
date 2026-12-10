# oneiron-dev/gemma-4-31B-it-DFlash2-GGUF

## Resumen

Gemma-4-31B-it DFlash2 es un modelo borrador (*draft model*) en formato GGUF diseñado para decodificación especulativa sobre `google/gemma-4-31B-it` en `llama.cpp`. No es un modelo conversacional autónomo: es un acelerador de inferencia que se carga junto al modelo objetivo para proponer tokens candidatos que el modelo grande verifica en paralelo, reduciendo el coste por token generado. Lo publica `oneiron-dev` (Oneiron) como conversión `Q4_K_M` del checkpoint `Ashlyn4202025/gemma-4-31B-it-speculator.dflash2-b16`, con `block_size=16`.

El problema que resuelve es concreto: la decodificación de un transformer denso de 31B en una única GPU de 24 GB está limitada por ancho de banda de memoria, no por cómputo. Un borrador pequeño y bien alineado con el objetivo permite verificar varios tokens por paso y multiplicar el throughput efectivo. Según las mediciones del autor en una RTX 4090, este borrador alcanza 111,57 tok/s ponderados frente a 46,04 tok/s del objetivo en solitario (3,169x), superando a los borradores públicos comparados (MTP de Unsloth y DFlash v1 de Anbeeld).

El modelo tiene 2.747.321.856 parámetros reales y un repositorio de 1,6 GB con un único fichero GGUF. La licencia es Apache-2.0 y el único idioma declarado es inglés. Es relevante ahora porque la decodificación especulativa ha dejado de ser experimental en `llama.cpp` (a partir del build `b12377` con `--spec-type draft-dflash2`) y permite acelerar modelos de 31B en hardware de consumo sin parches ni cambios en el cliente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (modelo borrador de decodificación especulativa DFlash2, `block_size=16`) |
| Parametros totales | 2.747.321.856 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible como propiedad del borrador; en la medición se usa `-c 4096` (hasta `-c 8192`) |
| Tipos de cuantizacion | `Q4_K_M` (única publicada) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (`gemma-4-31B-it-dflash2-Q4_K_M.gguf`, 1.633.089.088 bytes) |
| Modelo base | google/gemma-4-31B-it (objetivo); Ashlyn4202025/gemma-4-31B-it-speculator.dflash2-b16 (origen del borrador) |
| SHA-256 | aacebc62e12808a676162c2dd3a3e9937ccea7bca69c3576698eaa23cff18e25 |
| Runtime | llama.cpp build b12377 o superior |

## Arquitectura y entrenamiento

El artefacto es un borrador de decodificación especulativa con esquema DFlash2 y `block_size=16`: el borrador propone bloques de hasta 16 tokens que el modelo objetivo verifica en una sola pasada, aceptando el prefijo correcto y descartando el resto. La conversión reutiliza los embeddings y el `lm_head` del modelo objetivo, de modo que el vocabulario y el espacio de representación quedan alineados y no se requiere adaptación en el cliente. El checkpoint de origen es `Ashlyn4202025/gemma-4-31B-it-speculator.dflash2-b16`, un *speculator* entrenado específicamente para `gemma-4-31B-it`.

No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el borrador. La innovación técnica relevante es la profundidad del borrador: frente a los DFlash v1 y a las cabezas MTP más superficiales, DFlash2 mantiene una longitud de aceptación en vivo de 3,72 tokens (frente a 3,26 de MTP y 3,17 de DFlash v1), lo que se traduce en menos pasos de verificación por token emitido. La verificación multi-fila puede alterar argmax en empates cercanos bajo matmuls cuantizados; el autor reporta 0 divergencias en las peticiones discrepantes al replicarlas secuencialmente sobre el objetivo en solitario con margen de logit superior a 0,50.

## Capacidades

- Aceleración de decodificación: actúa como borrador para `gemma-4-31B-it`, multiplicando el throughput del objetivo (3,169x ponderado en la medición del autor).
- Generación de texto: hereda el comportamiento del objetivo, pero el borrador en sí no se usa de forma autónoma.
- Tareas estructuradas: mayor ganancia en matemáticas (5,727x), extracción (4,854x) y código (3,816x), donde la longitud de aceptación es más alta (8,06, 7,58 y 5,53 tokens respectivamente).
- Conversación abierta: ganancia menor en roleplay (1,744x) y humanidades (1,952x) por mayor entropía y menor aceptación.
- Integración con `llama.cpp`: compatible con `llama-server` mediante `--spec-type draft-dflash2`, sin parches ni cambios en el cliente.
- Tool calling y agentes: no disponible como capacidad propia del borrador; depende del modelo objetivo.
- Multilingüe: no disponible; el único idioma declarado es inglés.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Servicio local de chat sobre Gemma-4-31B en una RTX 4090: cargar el borrador junto al objetivo `Q4_0` con `-ngl 99 -ngld 99` permite servir conversaciones multi-turno a 111,57 tok/s ponderados en lugar de 46,04, con un pico de VRAM de 20.414 MiB que deja margen en 24 GB.
- Generación de código en estación de trabajo: con 3,816x de aceleración y una longitud de aceptación de 5,53 tokens, es adecuado para asistentes de autocompletado y refactorización en local sin depender de API externa.
- Extracción de datos estructurados y JSON: es la categoría con mayor ganancia (4,854x, aceptación de 7,58), idónea para pipelines que convierten documentos en registros estructurados con esquema fijo.
- Razonamiento matemático y resolución de problemas: 5,727x con aceptación de 8,06 tokens, útil en cuadernos de evaluación o herramientas de verificación simbólica asistida.
- Evaluación y benchmarking de modelos: al reducir el coste de decodificación, permite ejecutar suites grandes (por ejemplo MT-Bench de 80 prompts) en una sola GPU en menos tiempo.
- Despliegue de agentes con muchos pasos: en tareas de razonamiento multi-paso (2,814x) el ahorro por token se acumula a lo largo de cadenas largas de llamadas y verificaciones.
- Prototipado de aplicaciones sobre Gemma-4: permite iterar sobre prompts y flujos con latencia de un modelo de 31B en hardware de consumo, manteniendo la calidad del objetivo.

## Benchmarks y rendimiento

Medición del autor en una RTX 4090 con `llama.cpp` upstream, run `NE-153-gemma4-31b-mtbench80-v7`, sobre MT-Bench (HuggingFaceH4/mt_bench_prompts, 80 prompts, 8 categorías, decodificación greedy, `-c 4096`, caché KV `q8_0`, cuartos intercalados A/B/B/A):

| Arm | tok/s ponderados | vs Plain | vs Unsloth MTP | vs Anbeeld v1 | Longitud de aceptación en vivo |
|---|---:|---:|---:|---:|---:|
| Objetivo en solitario (dos runs en frío) | 46,04 | baseline | — | — | — |
| `ngram-mod` | 45,96 | 0,998x | — | — | — |
| Unsloth MTP | 118,55 | 2,575x | baseline | — | 3,26 |
| Anbeeld DFlash v1 | 110,81 | 2,407x | — | baseline | 3,17 |
| Ashlyn DFlash2 Q4_K_M | 111,57 | 3,169x [2,796; 3,570] | 1,092x | 1,065x | 3,72 |

Desglose por categoría (frente al objetivo en solitario):

| Categoría | Aceleración | Longitud de aceptación |
|---|---:|---:|
| coding | 3,816x | 5,53 |
| extraction | 4,854x | 7,58 |
| humanities | 1,952x | 2,94 |
| math | 5,727x | 8,06 |
| reasoning | 2,814x | 3,72 |
| roleplay | 1,744x | 2,65 |
| stem | 2,437x | 3,59 |
| writing | 2,006x | 2,90 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) para el borrador, ya que su función es acelerar al objetivo y no generar respuestas de forma independiente.

## Requisitos de hardware

- VRAM: pico de 20.414 MiB con objetivo `gemma-4-31B-it-Q4_0`, borrador `Q4_K_M` y caché KV `q8_0` a `-c 4096`.
- GPU recomendada: RTX 4090 (24 GB) para el escenario medido; cualquier GPU con al menos 24 GB de VRAM efectiva.
- Cabe en GPU de consumo: sí, en RTX 4090 y en tarjetas de 24 GB; no se documenta funcionamiento en GPUs de 16 GB o menos con este objetivo.
- Configuración recomendada: `-ngl 99 -ngld 99 -c 4096` (hasta `-c 8192`), `-np 1`, `-fa on`, caché KV `q8_0` en K y V, `--spec-type draft-dflash2 --spec-draft-n-max 15 --spec-draft-p-min 0`.
- Software: `llama.cpp` build `b12377` o superior; `llama-server`; descarga de pesos con `hf download`.
- Latencia y throughput: 111,57 tok/s ponderados en MT-Bench frente a 46,04 del objetivo en solitario; la aceleración depende de la entropía de la tarea (de 1,744x en roleplay a 5,727x en matemáticas).
- Ajuste de ancho de borrador: anchos mayores benefician a matemáticas, código y JSON; anchos menores reducen el coste de verificación en chat abierto.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Aceleración vs Plain | Longitud de aceptación | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Ashlyn DFlash2 Q4_K_M (este) | Borrador DFlash2, `block_size=16` | 2,75B | 3,169x | 3,72 | Apache-2.0 | GGUF en HF |
| Unsloth MTP Q8_0 | Cabeza MTP, `n_max=4` | no disponible | 2,575x | 3,26 | no disponible | GGUF en HF |
| Anbeeld DFlash v1 Q4_K_M | Borrador DFlash v1, `n_max=7` | no disponible | 2,407x | 3,17 | no disponible | GGUF en HF |
| `ngram-mod` | Borrador n-gram | n/a | 0,998x | — | n/a | Integrado en llama.cpp |

## Limitaciones y advertencias

- No es un modelo autónomo: sin el objetivo `gemma-4-31B-it` cargado no produce respuestas útiles.
- Ajuste de VRAM muy justo en 24 GB: exige caché KV `q8_0`, `-c 4096` (máximo práctico `-c 8192`) y `-np 1`; ampliar contexto o paralelismo provoca OOM.
- Mayor ganancia en tareas estructuradas que en chat abierto de alta entropía; en roleplay y humanidades la aceleración cae a 1,744x y 1,952x.
- Empates cercanos en greedy: la verificación multi-fila puede invertir argmax en matmuls cuantizados; el autor reporta 0 divergencias con margen de logit superior a 0,50, pero el riesgo existe en producción con decodificación greedy.
- Dependencia de versión: requiere `llama.cpp` `b12377` o superior con soporte de `--spec-type draft-dflash2`; builds anteriores no lo cargan.
- Idioma: solo inglés declarado; el rendimiento en otros idiomas no está documentado.
- Sesgos y alucinación: no evaluados para el borrador; hereda los del objetivo Gemma-4-31B-it, no caracterizados en esta ficha.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo objetivo y del checkpoint de origen por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente de las mediciones del autor.
- Los datos de sesiones de investigación de agentes detrás del release se ofrecen bajo licencia comercial por contacto; no forman parte del artefacto público.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-31B-it-DFlash2-GGUF
- Modelo base (objetivo): https://huggingface.co/google/gemma-4-31B-it
- Checkpoint de origen del borrador: https://huggingface.co/Ashlyn4202025/gemma-4-31B-it-speculator.dflash2-b16
- GGUF del objetivo usado en la medición: https://huggingface.co/unsloth/gemma-4-31B-it-GGUF
- Sitio del autor: https://oneiron.dev
- Contacto para licencia de datos de sesiones: contact@oneiron.dev
- Paper, blog o demo adicionales: no disponible
