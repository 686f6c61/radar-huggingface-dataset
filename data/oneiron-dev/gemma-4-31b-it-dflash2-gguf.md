# oneiron-dev/gemma-4-31B-it-DFlash2-GGUF

## Resumen

`oneiron-dev/gemma-4-31B-it-DFlash2-GGUF` es una conversión a GGUF `Q4_K_M` del modelo borrador (draft model) `Ashlyn4202025/gemma-4-31B-it-speculator.dflash2-b16`, diseñado para acelerar la inferencia de `google/gemma-4-31B-it` mediante decodificación especulativa en `llama.cpp`. No es un modelo generativo autónomo: es un drafter que propone bloques de hasta 15 tokens en paralelo que el modelo objetivo (31B) verifica en una sola pasada.

El interés práctico es claro: en una única GPU de 24 GB (RTX 4090), la decodificación de un modelo de 31B cuantizado está limitada por el ancho de banda de memoria. Este drafter eleva el rendimiento medio de 46,04 tok/s (objetivo en solitario) a 111,57 tok/s ponderados, un factor de 3,169x, con un pico de 20.414 MiB de VRAM usando el objetivo `Q4_0`, caché KV `q8_0` y contexto de 4096 tokens. Se publica bajo licencia Apache-2.0 y requiere `llama.cpp` b12377 o superior.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Modelo borrador de decodificación especulativa DFlash2 (bloques paralelos, `block_size=16`) sobre transformer; no disponible el detalle interno del drafter |
| Parámetros totales | 2.747.321.856 (~2,75B) según metadatos del Hub |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en el drafter; la ventana efectiva la fija el modelo objetivo (probado con `-c 4096`, hasta `-c 8192`) |
| Tipos de cuantización | `Q4_K_M` (única publicada en este repo) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (`gemma-4-31B-it-dflash2-Q4_K_M.gguf`, 1.633.089.088 bytes) |

## Arquitectura y entrenamiento

El artefacto es un drafter DFlash2 con `block_size=16` que genera propuestas de hasta 15 tokens en paralelo por pasada, verificadas por `google/gemma-4-31B-it` con `--spec-type draft-dflash2`. El drafter reutiliza los embeddings del modelo objetivo y su `lm_head` (según indica la model card: "borrows target embeddings and `lm_head`"), lo que explica que su tamaño (~2,75B parámetros) sea muy inferior al del objetivo de 31B. Se ejecuta en `llama.cpp` upstream con `-ngl 99 -ngld 99` y no requiere parches ni cambios en el cliente.

No se han publicado en la información disponible datos sobre el dataset de entrenamiento, el número de tokens, la composición del corpus ni si hubo RLHF o DPO para el drafter. La model card solo documenta la conversión a GGUF `Q4_K_M`, la verificación y las mediciones de rendimiento realizadas por Oneiron.

## Capacidades

- Generación de texto asistida: no genera de forma autónoma; acelera la decodificación del modelo objetivo `gemma-4-31B-it`.
- Decodificación especulativa con bloques paralelos de hasta 15 tokens (`--spec-draft-n-max 15`) y verificación multi-fila en una pasada del objetivo.
- Integración directa con `llama-server` y `llama.cpp` upstream (b12377 o superior) mediante `--spec-type draft-dflash2`.
- Compatibilidad con caché KV cuantizada (`q8_0` en K y V) y `-fa on` (flash attention).
- Soporte de modo conversacional y de tareas estructuradas (JSON, extracción) heredado del objetivo; el drafter no añade capacidades propias.
- Solo inglés como idioma declarado.
- No dispone de tool calling, capacidades de agente, visión, audio ni modo de razonamiento propios: esas capacidades dependen exclusivamente del modelo objetivo.

## Casos de uso

- Despliegue local en una RTX 4090 de 24 GB: cargar `gemma-4-31B-it-Q4_0.gguf` como objetivo y este drafter `Q4_K_M` con `-ngl 99 -ngld 99`, `-c 4096` y caché KV `q8_0` cabe en 20.414 MiB de VRAM y multiplica por 3,169x el throughput medio frente a la decodificación plana. Es el escenario para el que se construyó el modelo.
- Extracción estructurada de datos (JSON): es la categoría con mayor aceleración medida (4,854x frente a plano, longitud aceptada de 7,58 tokens), lo que lo hace adecuado para pipelines que convierten texto libre en registros JSON con esquema fijo.
- Generación de código asistida: la categoría `coding` alcanza 3,816x con 5,53 tokens aceptados de media; útil en entornos de autocompletado o revisión de código en local sin salir de la máquina.
- Razonamiento matemático paso a paso: `math` logra 5,727x y 8,06 tokens aceptados, el mejor resultado del desglose; encaja en cuadernos o herramientas de resolución simbólica que necesitan baja latencia por token.
- Servidor de chat local con `llama-server`: el ejemplo de la model card expone el endpoint en el puerto 18080 con `--jinja` y `-np 1`, apto para prototipos de asistentes conversacionales en una sola GPU.
- Evaluación comparativa de técnicas de decodificación especulativa: el repositorio incluye un benchmark reproducible en MT-Bench (80 prompts, 8 categorías, `A/B/B/A` intercalado) que sirve como referencia para comparar DFlash2 frente a MTP de Unsloth (1,092x) y DFlash v1 de Anbeeld (1,065x).
- Reducción de coste en inferencia de un 31B en hardware consumer: al pasar de 46,04 a 111,57 tok/s ponderados, se reduce el tiempo por petición en tareas de extracción, matemáticas y código sin necesidad de GPU de centro de datos.

## Benchmarks y rendimiento

Mediciones del autor en `llama.cpp` upstream sobre RTX 4090, run `NE-153-gemma4-31b-mtbench80-v7`, MT-Bench (80 prompts, 8 categorías balanceadas, decodificación greedy, `-c 4096`, caché KV `q8_0`, cuatro cuartos intercalados `A/B/B/A`, dispersión A/A del 0,00%):

| Arm | Weighted tok/s | vs Plain (IC bootstrap) | vs Unsloth MTP | vs Anbeeld v1 | Longitud aceptada | Divergencias con margen > 0,50 |
|---|---:|---:|---:|---:|---:|---:|
| Objetivo plano (dos ejecuciones en frío) | 46,04 | baseline | — | — | — | — |
| `ngram-mod` | 45,96 | 0,998x | — | — | — | — |
| Unsloth MTP (`n_max=4`) | 118,55 | 2,575x | baseline | — | 3,26 | — |
| Anbeeld DFlash v1 (`n_max=7`) | 110,81 | 2,407x | — | baseline | 3,17 | — |
| Ashlyn DFlash2 `Q4_K_M` | 111,57 | 3,169x [2,796; 3,570] | 1,092x | 1,065x | 3,72 | 0 |

Desglose por categoría (frente a plano):

| Categoría | vs Plain | Longitud aceptada |
|---|---:|---:|
| coding | 3,816x | 5,53 |
| extraction | 4,854x | 7,58 |
| humanities | 1,952x | 2,94 |
| math | 5,727x | 8,06 |
| reasoning | 2,814x | 3,72 |
| roleplay | 1,744x | 2,65 |
| stem | 2,437x | 3,59 |
| writing | 2,006x | 2,90 |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible; las cifras anteriores miden exclusivamente velocidad de decodificación.

## Requisitos de hardware

- VRAM pico medida: 20.414 MiB con objetivo `gemma-4-31B-it-Q4_0`, drafter `Q4_K_M` y caché KV `q8_0` a `-c 4096`, en una sola GPU de 24 GB.
- GPU recomendada: RTX 4090 (24 GB), escenario de referencia del autor. Para contextos mayores, el propio autor indica que se puede subir hasta `-c 8192` manteniendo `-np 1` y caché KV `q8_0`.
- No cabe en GPUs consumer de 16 GB o menos con el objetivo `Q4_0` a 31B; no se han publicado mediciones para esos tamaños.
- Opciones de despliegue: `llama.cpp` upstream b12377 o superior, con `llama-server` o el binario equivalente; parámetros clave `-ngl 99 -ngld 99 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --spec-type draft-dflash2 --spec-draft-n-max 15 --spec-draft-p-min 0`. No se menciona compatibilidad con vLLM, TGI ni Ollama.
- Throughput medido: 111,57 tok/s ponderados con el drafter frente a 46,04 tok/s del objetivo plano en MT-Bench; latencia por token no publicada de forma desagregada.
- El archivo GGUF del drafter ocupa 1.633.089.088 bytes (~1,6 GB), que debe sumarse al peso del objetivo `Q4_0` en el presupuesto de VRAM.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Cuantización | Aceleración vs plano | Longitud aceptada | Licencia |
|---|---|---|---:|---:|---:|---|
| Ashlyn DFlash2 `Q4_K_M` (este repo) | Drafter DFlash2, `block_size=16` | ~2,75B | `Q4_K_M` | 3,169x | 3,72 | Apache-2.0 |
| Unsloth MTP `Q8_0` (`n_max=4`) | Cabeza MTP | No disponible | `Q8_0` | 2,575x | 3,26 | No disponible |
| Anbeeld DFlash v1 `Q4_K_M` (`n_max=7`) | Drafter DFlash v1 | No disponible | `Q4_K_M` | 2,407x | 3,17 | No disponible |
| `ngram-mod` | Decodificación especulativa por n-gramas | No aplica | No aplica | 0,998x | No disponible | No disponible |

Frente a Unsloth MTP la mejora es de 1,092x y frente a Anbeeld DFlash v1 de 1,065x, con cero divergencias con margen de logit superior a 0,50 en los 80 prompts del conjunto de evaluación.

## Limitaciones y advertencias

- Ajuste muy justo de VRAM: en una tarjeta de 24 GB hay que mantener caché KV `q8_0` en K y V, `-c 4096` (máximo recomendado `-c 8192`) y `-np 1`; ampliar contexto o paralelismo puede provocar OOM.
- Compromiso entre anchura de borrador y tipo de tarea: las anchuras profundas (hasta 15 tokens) ayudan más en matemáticas, código y JSON, pero desperdician cómputo de verificación en chat abierto de alta entropía. La categoría `roleplay` solo alcanza 1,744x y `humanities` 1,952x.
- Empates cercanos en decodificación greedy: la verificación multi-fila puede invertir argmax casi empatados en multiplicaciones cuantizadas. El autor comprobó que las diferencias detectadas no superaban el margen de 0,50 de logit, pero conviene auditar casos sensibles en producción.
- Dependencia estricta de versión: requiere `llama.cpp` b12377 o superior con soporte de `--spec-type draft-dflash2` y de Gemma-4; versiones anteriores no funcionan.
- Idioma: solo inglés declarado; el rendimiento en castellano no está documentado.
- Licencia: Apache-2.0 para este artefacto, pero el uso comercial debe verificar también los términos del modelo base `google/gemma-4-31B-it` y del speculator original.
- Es un drafter, no un modelo completo: no debe desplegarse sin el objetivo `gemma-4-31B-it`; su calidad de propuesta depende del objetivo y de la cuantización de este.
- No se han publicado datos de sesgos, alucinación ni evaluaciones de seguridad; las advertencias de alucinación del objetivo aplican igualmente al sistema combinado.
- El repositorio tiene 302 descargas y 0 likes en el momento de la consulta; es un artefacto reciente (actualizado el 14 de diciembre de 2026) con poca validación externa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/gemma-4-31B-it-DFlash2-GGUF
- Modelo base objetivo: https://huggingface.co/google/gemma-4-31B-it
- Speculator original: https://huggingface.co/Ashlyn4202025/gemma-4-31B-it-speculator.dflash2-b16
- GGUF del objetivo citado en el ejemplo: https://huggingface.co/unsloth/gemma-4-31B-it-GGUF
- Conjunto de evaluación MT-Bench: https://huggingface.co/datasets/HuggingFaceH4/mt_bench_prompts
- Sitio del autor: https://oneiron.dev
- Contacto para licenciar datos de sesiones de investigación: contact@oneiron.dev
