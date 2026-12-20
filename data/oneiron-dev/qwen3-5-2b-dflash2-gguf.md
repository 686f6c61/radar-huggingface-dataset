# oneiron-dev/Qwen3.5-2B-DFlash2-GGUF

## Resumen

Qwen3.5-2B-DFlash2-GGUF es un modelo borrador (*draft model*) para decodificación especulativa sobre el modelo objetivo Qwen/Qwen3.5-2B, publicado por el usuario oneiron-dev en formato GGUF para su uso directo en llama.cpp. No es un modelo generativo autonomo: su funcion es proponer tokens candidatos que el modelo objetivo verifica en paralelo, acelerando la generacion sin alterar la distribucion de salida del modelo base. Implementa la arquitectura DFlash2 con `block_size=8`, 4 capas y 6 *target taps*, y se distribuye con cabezales `d2t` recortados mediante VocaTrim.

El modelo fue entrenado a partir de rasyosef/Qwen3.5-2B-DFlash2 con rollouts on-policy en BF16 completo, alineacion causal estricta de contexto y destilacion KL dispersa top-64 combinada con destilacion de selector de candidatos por pares. Se ofrece en varias cuantizaciones (`Q8_0`, `Q4_K_M`, `Q4_0-mix` y variantes VocaTrim) que comparten embeddings y/o `lm_head` con el modelo objetivo. Su relevancia practica es que permite cargar el borrador junto a `Qwen3.5-2B-Q4_K_M.gguf` con los flags `-md` y `--spec-type draft-dflash2` de llama.cpp, sin parches ni cambios en el cliente.

La ficha debe tenerse en cuenta con una advertencia importante: la propia model card marca esta release como **superseded** y recomienda usar oneiron-dev/Qwen3.5-2B-DSpark-GGUF (1.57x frente a decodificacion plana, 8.1 % mas rapido que el mejor borrador publico segun el autor). Esta version se mantiene sin cambios por compatibilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 (draft model para decodificacion especulativa sobre Qwen3.5-2B; 4 capas, block_size=8, 6 target taps) |
| Parametros totales | 488.526.848 (metadatos del Hub; el borrador comparte embeddings y/o lm_head con el objetivo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible de forma explicita; la configuracion de ejemplo usa `-c 4096` y KV cache `q8_0` |
| Tipos de cuantizacion | Q8_0, Q4_K_M, Q4_0-mix (con selector y convoluciones causales en Q8_0), y variantes VocaTrim d2t-64K y d2t-98K con cabeza Q4_0 |
| Idiomas soportados | en, ja (segun metadatos del Hub y model card) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un borrador DFlash2 disenado para decodificacion especulativa con `block_size=8`, 4 capas y 6 *target taps* sobre el modelo objetivo Qwen3.5-2B. Se inicializo (*warm-start*) desde rasyosef/Qwen3.5-2B-DFlash2 y se entreno con rollouts on-policy en BF16 completo, manteniendo alineacion causal estricta de contexto. La funcion de perdida combina destilacion KL dispersa top-64 con destilacion de un selector de candidatos por pares. El cuerpo se cuantiza con `Q4_0-mix`, manteniendo el selector y las proyecciones de convolucion causal en `Q8_0`, y los cabezales del borrador usan `d2t` recortado en `Q4_0` mediante VocaTrim.

La integracion con llama.cpp es directa: el borrador se carga junto al modelo objetivo con `-md` y `--spec-type draft-dflash2`, sin necesidad de parches en el motor ni cambios en el cliente. El modelo comparte embeddings y/o `lm_head` con el objetivo segun la variante, lo que reduce el coste de memoria adicional. El repositorio ocupa 3,2 GB e incluye cinco ficheros GGUF con cuantizaciones y recortes de vocabulario distintos.

## Capacidades

- Generacion de texto acelerada por decodificacion especulativa sobre Qwen3.5-2B (no genera de forma autonoma).
- Reduccion de latencia en inferencia greedy y, con `--spec-draft-sampling probabilistic`, tambien en muestreo no greedy.
- Compatibilidad con llama.cpp upstream mediante `--spec-type draft-dflash2`, `--spec-draft-n-max` y `--spec-draft-p-min`.
- Soporte de cuantizacion mixta (`Q4_0-mix` con selector y convoluciones en `Q8_0`) para reducir huella de VRAM.
- Variantes VocaTrim con cabeza `d2t` recortada a 64K y 98K tokens para disminuir el coste del borrador.
- Idiomas heredados del modelo objetivo: en y ja.
- No dispone de tool calling, agentes, vision, audio ni modo de razonamiento propios: esas capacidades pertenecen al modelo objetivo Qwen3.5-2B.

## Casos de uso

- Servicio de chat de baja latencia en produccion: cargando el borrador junto a `Qwen3.5-2B-Q4_K_M.gguf` con `-md` y `--spec-type draft-dflash2`, se obtiene un 1,50x de speed-up sobre decodificacion plana en RTX 4090 con peticiones MT-Bench, util para reducir el tiempo por token en atencion conversacional.
- Generacion de codigo asistida: en la categoria `coding` el borrador alcanza 606,28 tok/s ponderados (1,575x frente a plano) con longitud de aceptacion 3,22, adecuado para autocompletado y generacion de fragmentos en editores o pipelines.
- Extraccion estructurada de datos: la categoria `extraction` logra 674,68 tok/s (1,758x) y aceptacion 3,66, lo que lo hace apropiado para tareas de parseo y extraccion de campos con salida corta y repetitiva.
- Razonamiento matematico y resolucion de problemas: la categoria `math` llega a 871,34 tok/s (2,384x) con aceptacion 4,87, el mejor resultado por categoria del borrador, util en pipelines de generacion de soluciones paso a paso.
- Despliegue en GPU de consumo: el borrador cabe junto al objetivo en una RTX 4090 con un pico de 3086 MiB (objetivo solo: 1798 MiB, overhead del borrador: 1288 MiB), por lo que es viable en estaciones de trabajo con 8-12 GB de VRAM.
- Evaluacion comparativa de tecnicas de especulacion: al ofrecer cinco variantes de cuantizacion y recorte de vocabulario con resultados medidos en el mismo run (`NE-358-qwen35-2b-v2-colab-eval-r1`), sirve como referencia para medir el impacto de VocaTrim y de la cuantizacion del borrador.
- Integracion en servidores llama.cpp existentes: los flags `-md`, `--spec-type draft-dflash2`, `--spec-draft-n-max 7` y `--spec-draft-p-min 0` permiten activar la aceleracion sin cambios en el cliente ni en el codigo del servidor.

## Benchmarks y rendimiento

Resultados medidos en RTX 4090 con llama.cpp upstream, run `NE-358-qwen35-2b-v2-colab-eval-r1`, sobre `question.jsonl` (80 prompts MT-Bench sin tocar, 8 categorias balanceadas, decoding greedy, un solo usuario, KV cache `q8_0`). Draft depth `--spec-draft-n-max 7` seleccionado en un dev set sintetico disjunto de 8 prompts. Orden de brazos A/B/B/A balanceado por categoria, con dos baseline planos en frio (dispersion A/A: 2,69 %).

| Brazo | tok/s ponderados | vs plano (IC bootstrap) | vs ngram-mod | vs v1 Q8_0 | Long. aceptacion | VRAM pico (MiB) |
|---|---:|---:|---:|---:|---:|---:|
| Objetivo plano (dos runs en frio) | 379,29 | baseline | — | — | — | — |
| `ngram-mod` | 370,37 | 0,977x | baseline | — | — | — |
| Full-vocab Q8_0 (v1 rasyosef) | 496,25 | 1,308x | — | baseline | 2,98 | — |
| v2 DFlash2 Q8_0 (full vocab) | 498,79 | 1,315x [1,251; 1,386] | 1,347x | 1,005x | 3,02 | 2890 |
| v2 DFlash2 Q4_K_M (full vocab) | 508,06 | 1,340x [1,268; 1,420] | 1,372x | 1,024x | 3,02 | 2728 |
| v2 DFlash2 Q4_0-mix (full vocab) | 537,29 | 1,417x [1,337; 1,505] | 1,451x | 1,083x | 3,02 | 2786 |
| v2 DFlash2 Q4_0-mix VocaTrim d2t-64K | 559,74 | 1,476x [1,396; 1,565] | 1,511x | 1,128x | 2,94 | 2986 |
| **v2 DFlash2 Q4_0-mix VocaTrim d2t-98K** | **569,85** | **1,503x [1,418; 1,595]** | **1,539x** | **1,148x** | **3,00** | **3086** |
| v2 DFlash2 Q8_0 VocaTrim d2t-64K | 553,36 | 1,459x [1,380; 1,548] | 1,494x | 1,115x | 2,95 | 3090 |
| v2 DFlash2 Q8_0 VocaTrim d2t-98K | 559,69 | 1,476x [1,393; 1,567] | 1,511x | 1,128x | 3,01 | 3190 |

Desglose por categoria para `v2 DFlash2 Q4_0-mix VocaTrim d2t-98K`:

| Categoria | tok/s ponderados | vs plano | Long. aceptacion |
|---|---:|---:|---:|
| coding | 606,28 | 1,575x | 3,22 |
| extraction | 674,68 | 1,758x | 3,66 |
| humanities | 427,83 | 1,115x | 2,19 |
| math | 871,34 | 2,384x | 4,87 |
| reasoning | 614,42 | 1,594x | 3,27 |
| roleplay | 484,97 | 1,262x | 2,52 |
| stem | 515,44 | 1,345x | 2,67 |
| writing | 588,81 | 1,612x | 3,08 |

VRAM pico con objetivo `Qwen3.5-2B-Q4_K_M`, borrador ganador y KV cache `q8_0`: 3086 MiB (objetivo solo: 1798 MiB; overhead del borrador: 1288 MiB). La model card tambien indica que la version DSpark posterior alcanza 1,57x frente a decodificacion plana y un 8,1 % mas que el mejor borrador publico, aunque medido sobre conjuntos o metricas distintos y no comparable de forma directa.

## Requisitos de hardware

- VRAM estimada: el borrador anade entre 1288 MiB (Q4_0-mix VocaTrim d2t-98K) y ~1400 MiB sobre el objetivo; pico total con objetivo `Qwen3.5-2B-Q4_K_M` y KV cache `q8_0`: 3086 MiB. El objetivo solo consume 1798 MiB.
- GPU recomendadas: RTX 4090 (entorno de medida del autor) con `-ngl 99 -ngld 99`; cualquier GPU consumer con 8 GB o mas de VRAM es suficiente para el conjunto objetivo + borrador en cuantizaciones Q4.
- Cabe en GPU consumer: si, en tarjetas de 8-12 GB (RTX 3060 12 GB, RTX 4070, RTX 4090). Con cuantizaciones Q8 del borrador el pico sube a ~3190 MiB, aun dentro de 8 GB.
- Opciones de despliegue: llama.cpp upstream (requiere `--spec-type draft-dflash2`), `llama-server` con `-md` y `--spec-draft-n-max 7`; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: 569,85 tok/s ponderados con la variante ganadora en RTX 4090 (1,503x frente a plano); 871,34 tok/s en math y 606,28 tok/s en coding. En humanities el speed-up baja a 1,115x.
- KV cache: `q8_0` recomendado en la configuracion de ejemplo (`--cache-type-k q8_0 --cache-type-v q8_0`), con `-c 4096` y `-np 1`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-DFlash2-GGUF (este) | 488,5 M (borrador) | no disponible | 1,503x vs plano en RTX 4090 (Q4_0-mix VocaTrim d2t-98K) | apache-2.0 | GGUF en HF |
| Qwen3.5-2B-DSpark-GGUF | no disponible | no disponible | 1,57x vs plano; 8,1 % mas que el mejor borrador publico segun el autor | apache-2.0 (heredada del autor) | GGUF en HF |
| rasyosef/Qwen3.5-2B-DFlash2 (v1) | no disponible | no disponible | 1,308x vs plano (Q8_0 full-vocab) | no disponible | HF |
| `ngram-mod` (baseline llama.cpp) | no aplica | no aplica | 0,977x vs plano | no aplica | incluido en llama.cpp |

La comparativa directa con DSpark no es like-for-like: la propia model card advierte que se midieron sobre conjuntos o metricas distintas. Frente a v1 (rasyosef) el borrador v2 Q4_0-mix VocaTrim d2t-98K mejora un 14,8 % en tok/s ponderados y reduce la VRAM pico de 3086 MiB frente a valores no reportados para v1.

## Limitaciones y advertencias

- Release marcada como **superseded** por el autor: la model card recomienda migrar a oneiron-dev/Qwen3.5-2B-DSpark-GGUF (1,57x frente a plano, 8,1 % mas rapido que el mejor borrador publico). Esta version se mantiene sin cambios solo por compatibilidad.
- No es un modelo autonomo: requiere cargarse junto a Qwen3.5-2B y no puede generar texto por si solo.
- Requiere una version de llama.cpp con soporte para `--spec-type draft-dflash2`; versiones anteriores no reconocen el flag.
- El speed-up depende de la categoria: en humanities el beneficio cae a 1,115x y en roleplay a 1,262x, por lo que el rendimiento no es uniforme.
- Los benchmarks se midieron en un unico entorno (RTX 4090, decoding greedy, un usuario, KV cache `q8_0`, `--spec-draft-n-max 7`); el rendimiento con muestreo no greedy o mayor concurrencia no esta cuantificado en la informacion disponible.
- La comparacion con DSpark no es like-for-like segun la propia model card.
- El borrador hereda los sesgos y riesgos de alucinacion del modelo objetivo Qwen3.5-2B; la decodificacion especulativa no los corrige, solo acelera la generacion.
- Idiomas soportados limitados a en y ja segun metadatos; no hay datos de rendimiento en otros idiomas.
- La licencia apache-2.0 permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Los datos de benchmarks provienen del propio autor (oneiron-dev) y no de una evaluacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-2B-DFlash2-GGUF
- Version recomendada (DSpark): https://huggingface.co/oneiron-dev/Qwen3.5-2B-DSpark-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Borrador v1 de referencia: https://huggingface.co/rasyosef/Qwen3.5-2B-DFlash2
- GGUF del objetivo usado en los benchmarks: https://huggingface.co/unsloth/Qwen3.5-2B-GGUF
