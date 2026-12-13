# oneiron-dev/Muse-Glimmer-30B-DFlash2-GGUF

## Resumen

Muse-Glimmer-30B-DFlash2-GGUF es una coleccion de modelos borrador (draft models) en formato GGUF para decodificacion especulativa sobre el modelo objetivo `meta-models/Muse-Glimmer-30B`. Lo publica el usuario `oneiron-dev` como derivado cuantizado del build BF16 oficial de `incoai/Muse-Glimmer-30B-DFlash2-GGUF`, y esta pensado para usarse con `llama.cpp` upstream (build `b13171` o superior) mediante el tipo de especulacion `draft-dflash2`.

El modelo no es un generador autonomo: es un borrador DFlash2 que propone tokens que el modelo objetivo de 30B verifica despues en su vocabulario completo de 202.048 entradas. La innovacion principal es la tecnica `VocaTrim` con tabla `d2t`, que reduce la cabeza `lm_head` del borrador a 49K, 65K o 98K tokens para rebajar el ancho de banda por paso en una unica RTX 4090, sin parches en el motor de inferencia.

El interes practico esta en el rendimiento medido: sobre 80 prompts reservados de MT-Bench y con decodificacion greedy, la variante `Q4_0-mix` alcanza 200,51 tok/s, un 3,889x sobre el objetivo simple con `Q4_K_M` (51,55 tok/s), con 5,71 tokens aceptados por paso y cero divergencias greedy de margen amplio. El modelo base declara licencia Apache 2.0 y soporte solo de ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash2 speculative draft (transformer con 5 capas SWA-2048, `block_size=16`, 5 target taps en metadatos GGUF sobre 52 capas del objetivo) |
| Parametros totales | 3.099.364.608 (3,1B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el ejemplo de despliegue usa `-c 32768` en el servidor) |
| Tipos de cuantizacion | Q4_0, Q4_0_D2 (selector y convoluciones causales en F16), Q8_0 en cabeza; variantes VocaTrim d2t-49K/65K/98K |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El borrador es un transformer de 5 capas con atencion de ventana deslizante de 2048 tokens (SWA-2048) y `block_size=16`. En los metadatos GGUF se declaran 5 target taps con indices `[2, 14, 26, 38, 50]` distribuidos sobre las 52 capas del modelo objetivo, de modo que el borrador consume estados intermedios del objetivo para proponer tokens. El estado oculto del objetivo es de 6.656 dimensiones y su vocabulario de 202.048 tokens implica una cabeza de salida de 1,34B parametros.

La cuantizacion `Q4_0_D2` preserva en F16 el selector y las proyecciones de convolucion causal, mientras que el cuerpo va en Q4_0. La innovacion `VocaTrim d2t` reduce la `lm_head` del borrador a 49K, 65K o 98K tokens mediante una tabla de mapeo nativa, lo que disminuye el ancho de banda por paso en GPU consumer; el objetivo sigue verificando cada token sobre las 202.048 entradas. El build deriva del BF16 oficial de `incoai`. No se detalla en la informacion disponible el volumen de datos de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Generacion de tokens como borrador especulativo para acelerar la decodificacion del objetivo Muse-Glimmer-30B.
- Propuesta de bloques de hasta 16 tokens por paso, con profundidad de borrador configurable (`--spec-draft-n-max 15` en el benchmark).
- Compatibilidad con decodificacion greedy y con muestreo probabilistico (`--spec-draft-sampling probabilistic`).
- Verificacion completa en el objetivo sobre el vocabulario de 202.048 tokens, con cero divergencias greedy de margen amplio reportadas.
- Soporte de tool calling y agentes: no disponible como capacidad propia del borrador; depende del modelo objetivo.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Aceleracion de inferencia en produccion con llama.cpp: desplegar el objetivo `Q4_K_M` junto con `muse-glimmer-30b-dflash2-Q4_0-mix.gguf` y `--spec-type draft-dflash2` para pasar de 51,55 a 200,51 tok/s en una RTX 4090, adecuado para servicios de chat con un unico usuario concurrente.
- Generacion de codigo interactiva: la categoria `coding` alcanza 173,00 tok/s (3,355x) con 4,92 tokens aceptados por paso, util en asistentes de autocompletado o revision en IDE donde importa la latencia por token.
- Extraccion de datos estructurados: la categoria `extraction` logra 322,01 tok/s (6,253x) y 9,28 tokens aceptados, lo que la hace idonea para pipelines de parseo de documentos y conversion a JSON a gran escala.
- Razonamiento matematico por lotes: `math` rinde 267,64 tok/s (5,189x) con 7,64 tokens aceptados, apropiado para resolucion de problemas y generacion de explicaciones paso a paso en entornos de evaluacion.
- Roleplay y escritura creativa: `roleplay` (220,66 tok/s, 4,279x) y `writing` (193,45 tok/s, 3,752x) permiten conversaciones largas con muestreo no greedy usando `--spec-draft-sampling probabilistic` (176,45 tok/s, 3,422x a T=1.0, top_p=0.95, top_k=64).
- Despliegue con presupuesto de VRAM ajustado: las variantes VocaTrim d2t-49K (165,95 tok/s, 18.782 MiB pico) y d2t-65K (175,39 tok/s, 18.848 MiB) ofrecen alternativas cuando el margen de memoria es limitado, a costa de menor tasa de aceptacion.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: sirve como referencia reproducible frente a `ngram-mod` (60,48 tok/s) y a los builds oficiales DFlash v1 y DFlash2.

## Benchmarks y rendimiento

Resultados sobre 80 prompts reservados de MT-Bench (8 categorias equilibradas), decodificacion greedy, un usuario, cache KV `q8_0`, en RTX 4090 con llama.cpp upstream:

| Configuracion | tok/s ponderados | vs Plain | Long. aceptada | VRAM pico (MiB) | Div. margen amplio |
|---|---:|---:|---:|---:|---:|
| Plain target (`Q4_K_M`, dos ejecuciones en frio) | 51,55 | baseline | — | 16.020 | — |
| `ngram-mod` | 60,48 | 1,173x | — | — | — |
| DFlash v1 oficial `Q4_K_M` | 184,40 | 3,577x | 5,15 | — | — |
| DFlash2 oficial `Q8_0` | 194,08 | 3,765x | 5,70 | — | — |
| DFlash2 oficial `Q4_K_M` | 200,25 | 3,885x | 5,66 | — | — |
| DFlash2 Q4_0-mix (vocab completo) | 200,51 | 3,889x | 5,71 | 18.290 | 0 |
| DFlash2 Q4_0_D2 (vocab completo) | 199,80 | 3,875x | 5,71 | 18.486 | 0 |
| Q4_0_D2 + VocaTrim d2t-49K Q4_0 | 165,95 | 3,219x | 4,59 | 18.782 | 0 |
| Q4_0_D2 + VocaTrim d2t-65K Q4_0 | 175,39 | 3,402x | 4,87 | 18.848 | 0 |
| Q4_0_D2 + VocaTrim d2t-98K Q4_0 | 186,33 | 3,614x | 5,21 | 19.028 | 0 |
| Q4_0_D2 + VocaTrim d2t-65K Q8_0 | 174,15 | 3,378x | 4,88 | 19.056 | 0 |

Desglose por categoria para `DFlash2 Q4_0-mix (full vocab)`:

| Categoria | tok/s ponderados | vs Plain | Long. aceptada |
|---|---:|---:|---:|
| coding | 173,00 | 3,355x | 4,92 |
| extraction | 322,01 | 6,253x | 9,28 |
| humanities | 164,84 | 3,196x | 4,68 |
| math | 267,64 | 5,189x | 7,64 |
| reasoning | 208,30 | 4,040x | 5,94 |
| roleplay | 220,66 | 4,279x | 6,29 |
| stem | 149,06 | 2,892x | 4,23 |
| writing | 193,45 | 3,752x | 5,49 |

Muestreo no greedy (T=1.0, top_p=0.95, top_k=64, 16 prompts): objetivo simple 51,57 tok/s; borrador greedy 163,94 tok/s (3,179x, 4,67 aceptados); borrador probabilistico 176,45 tok/s (3,422x, 5,03 aceptados). El sobrecoste de VRAM del borrador es de 2.270 MiB sobre los 16.020 MiB del objetivo simple.

## Requisitos de hardware

- VRAM estimada: 2.270 MiB adicionales sobre el objetivo; pico total de 18.290 MiB con `Q4_K_M`, borrador ganador y cache KV `q8_0`. Las variantes VocaTrim elevan el pico hasta 19.028 MiB.
- GPU recomendadas: RTX 4090 (entorno de medida); por tamano y VRAM, tambien A100 o H100 para servir el objetivo con mayor concurrencia.
- Cabe en GPU consumer: si, en RTX 4090 con 24 GB; las variantes VocaTrim dejan menos margen (hasta 19.028 MiB de pico).
- Despliegue: `llama.cpp` upstream (`b13171`+) con `muse_glimmer` y `--spec-type draft-dflash2`, mediante `llama-server` con `-ngl 99 -ngld 99 -fa on`. No se mencionan vLLM, TGI ni Ollama.
- Latencia y throughput: 200,51 tok/s con `Q4_0-mix` frente a 51,55 tok/s del objetivo simple; 176,45 tok/s con muestreo probabilistico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | tok/s (MT-Bench 80) | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| oneiron-dev Muse-Glimmer-30B-DFlash2 Q4_0-mix | 3,1B | no disponible | 200,51 | apache-2.0 | GGUF en HF |
| incoai Muse-Glimmer-30B-DFlash2 `Q4_K_M` | no disponible | no disponible | 200,25 | apache-2.0 | GGUF en HF |
| incoai Muse-Glimmer-30B-DFlash2 `Q8_0` | no disponible | no disponible | 194,08 | apache-2.0 | GGUF en HF |
| Meta Muse-Glimmer-30B DFlash v1 `Q4_K_M` | no disponible | no disponible | 184,40 | no disponible | GGUF en HF |
| `ngram-mod` (sin borrador neuronal) | — | — | 60,48 | — | integrado en llama.cpp |

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el objetivo `meta-models/Muse-Glimmer-30B` y `llama.cpp` `b13171`+ con soporte `muse_glimmer`; sin ese entorno no genera texto util.
- Solo soporta ingles segun la model card; el rendimiento en otros idiomas no esta documentado.
- Las variantes VocaTrim reducen la tasa de aceptacion (4,59 a 5,21 tokens frente a 5,71 del vocabulario completo) y son mas lentas que la variante full vocab.
- El benchmark se limita a 80 prompts de MT-Bench, un unico usuario y una RTX 4090; el rendimiento con concurrencia alta o en otras GPU no esta medido.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia; no hay validacion independiente de la comunidad.
- Riesgo de alucinacion y sesgos: no evaluados en la informacion disponible; hereda los del modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo objetivo y del build BF16 de origen.
- El sobrecoste de VRAM (2.270 MiB) puede impedir el despliegue en GPU con menos de 20 GB libres junto al objetivo.

## Enlaces

- Hugging Face: https://huggingface.co/oneiron-dev/Muse-Glimmer-30B-DFlash2-GGUF
- Modelo base objetivo: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Build BF16 de origen: https://huggingface.co/incoai/Muse-Glimmer-30B-DFlash2-GGUF
- GGUF oficial del objetivo: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
