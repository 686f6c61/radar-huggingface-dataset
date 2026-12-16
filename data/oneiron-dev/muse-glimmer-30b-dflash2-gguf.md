# oneiron-dev/Muse-Glimmer-30B-DFlash2-GGUF

## Resumen

Muse-Glimmer-30B-DFlash2-GGUF (variante publicada por oneiron-dev) es un modelo borrador (*draft model*) en formato GGUF diseñado para decodificación especulativa sobre el modelo objetivo `meta-models/Muse-Glimmer-30B`. No es un modelo generativo completo, sino un componente auxiliar que propone hasta 15 tokens por paso que el modelo objetivo verifica en una sola pasada contra su vocabulario completo de 202.048 entradas. Se deriva de la build BF16 oficial `incoai/Muse-Glimmer-30B-DFlash2-GGUF` y se distribuye bajo licencia Apache 2.0.

La relevancia práctica es el rendimiento: según la model card, sobre MT-Bench (80 prompts, decodificación greedy, una RTX 4090) eleva el throughput de 51,55 tok/s en el objetivo sin borrador a 200,51 tok/s (3,889x) con una longitud de aceptación media de 5,71 tokens por paso y 18.290 MiB de VRAM pico. La arquitectura DFlash2 usa `block_size=16`, 5 capas SWA-2048 y 5 *target taps* `[2, 14, 26, 38, 50]` sobre las 52 capas del objetivo, con un estado oculto de 6.656 dimensiones.

El modelo está orientado exclusivamente a inglés y requiere `llama.cpp` upstream (`b13171` o superior) con soporte para `muse_glimmer` y `--spec-type draft-dflash2`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Draft model DFlash2 para decodificacion especulativa (block_size=16, 5 capas SWA-2048, 5 target taps en 52 capas) |
| Parametros totales | 3.099.364.608 (aprox. 3,1B, segun metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible de forma explicita; la configuracion de ejemplo usa `-c 32768` en el servidor |
| Tipos de cuantizacion | Q4_0, Q4_0_D2 (selector y proyecciones conv en F16), Q8_0 (en variantes VocaTrim d2t) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

DFlash2 es un borrador especulativo que lee 5 *target taps* (`[2, 14, 26, 38, 50]`) distribuidos sobre las 52 capas del modelo objetivo Muse-Glimmer-30B, con un bloque de propuesta de 16 tokens y 5 capas con atención de ventana deslizante de 2048. El objetivo tiene un estado oculto de 6.656 dimensiones y un vocabulario de 202.048 tokens (cabeza de salida de 1,34B parámetros); el borrador reduce opcionalmente su `lm_head` a 49K/65K/98K entradas mediante `d2t` (VocaTrim), mientras el objetivo verifica cada token contra el vocabulario completo. La variante `Q4_0_D2` mantiene el selector y las proyecciones de convolución causal en F16 para preservar sensibilidad.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO. La model card indica que el modelo deriva de la build BF16 oficial de `incoai`, sin detallar el proceso de entrenamiento del borrador.

## Capacidades

- Generación de texto especulativa como modelo borrador: propone hasta 15 tokens por paso (`--spec-draft-n-max 15`) que el objetivo verifica en una pasada.
- Decodificación greedy y muestreo no greedy (`--spec-draft-sampling probabilistic`, con `T=1.0`, `top_p=0.95`, `top_k=64`).
- Integración con `llama-server` y `llama.cpp` upstream mediante `--spec-type draft-dflash2`.
- Compatibilidad con caché KV cuantizada `q8_0` y *flash attention* (`-fa on`).
- Soporte de vocabulario reducido opcional (VocaTrim `d2t` 49K/65K/98K) para reducir ancho de banda de la cabeza en GPU consumer.
- Capacidades multilingües: solo inglés.
- No dispone de tool calling, visión, audio ni modo de razonamiento propio; esas capacidades residen en el modelo objetivo.

## Casos de uso

- Aceleración de inferencia en producción con `llama-server`: desplegar el borrador junto al objetivo `Muse-Glimmer-30B-KQuant-17GB-Q4_K_M` para multiplicar por ~3,9 el throughput en una única RTX 4090, manteniendo la verificación exacta del objetivo sobre el vocabulario completo.
- Servicio de chat interactivo de baja latencia: con 200,51 tok/s en MT-Bench y 5,71 tokens aceptados por paso, reduce el tiempo hasta el primer token percibido en aplicaciones conversacionales de un solo usuario.
- Evaluación comparativa de estrategias de decodificación especulativa: la model card documenta configuraciones (`ngram-mod`, DFlash v1, DFlash2 Q8_0/Q4_K_M, VocaTrim) con intervalos de confianza bootstrap, útil como referencia para ingeniería de rendimiento.
- Despliegue en GPU consumer con presupuesto de VRAM ajustado: el borrador añade solo 2.270 MiB sobre los 16.020 MiB del objetivo, permitiendo inferencia cuantizada en una RTX 4090.
- Pipelines de generación por lotes con `--np 1` y contexto de 32K: tareas de extracción y matemáticas, donde la model card reporta 322,01 tok/s y 267,64 tok/s respectivamente (6,25x y 5,19x sobre el objetivo sin borrador).
- Investigación en decodificación especulativa: el repositorio incluye mediciones reproducibles con orden A/B/B/A, dos líneas base en frío y una variante VocaTrim para estudiar el compromiso entre tamaño de cabeza y tasa de aceptación.

## Benchmarks y rendimiento

Resultados de la model card en `question.jsonl` (80 prompts MT-Bench, greedy, un usuario, KV `q8_0`, RTX 4090, `llama.cpp` upstream):

| Configuracion | Tok/s ponderado | vs Plain | Long. aceptacion | VRAM pico (MiB) | Divergencias greedy |
|---|---:|---:|---:|---:|---:|
| Plain target (`Muse-Glimmer-30B-KQuant-17GB-Q4_K_M`) | 51,55 | baseline | — | 16.020 | — |
| `ngram-mod` | 60,48 | 1,173x | — | — | — |
| DFlash v1 `Q4_K_M` oficial | 184,40 | 3,577x | 5,15 | — | — |
| DFlash2 `Q8_0` oficial (incoai) | 194,08 | 3,765x | 5,70 | — | — |
| DFlash2 `Q4_K_M` oficial (incoai) | 200,25 | 3,885x | 5,66 | — | — |
| **DFlash2 Q4_0-mix (vocab completo)** | **200,51** | **3,889x** | **5,71** | **18.290** | **0** |
| DFlash2 Q4_0_D2 (vocab completo, F16 selector+conv) | 199,80 | 3,875x | 5,71 | 18.486 | 0 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-49K Q4_0 | 165,95 | 3,219x | 4,59 | 18.782 | 0 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-65K Q4_0 | 175,39 | 3,402x | 4,87 | 18.848 | 0 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-98K Q4_0 | 186,33 | 3,614x | 5,21 | 19.028 | 0 |
| DFlash2 Q4_0_D2 + VocaTrim d2t-65K Q8_0 | 174,15 | 3,378x | 4,88 | 19.056 | 0 |

Desglose por categoría para `DFlash2 Q4_0-mix (full vocab)`:

| Categoria | Tok/s ponderado | vs Plain | Long. aceptacion |
|---|---:|---:|---:|
| coding | 173,00 | 3,355x | 4,92 |
| extraction | 322,01 | 6,253x | 9,28 |
| humanities | 164,84 | 3,196x | 4,68 |
| math | 267,64 | 5,189x | 7,64 |
| reasoning | 208,30 | 4,040x | 5,94 |
| roleplay | 220,66 | 4,279x | 6,29 |
| stem | 149,06 | 2,892x | 4,23 |
| writing | 193,45 | 3,752x | 5,49 |

Muestreo no greedy (`T=1.0`, `top_p=0.95`, `top_k=64`, 16 prompts): objetivo plano 51,57 tok/s; borrador greedy 163,94 tok/s (3,179x, 4,67 de aceptación); borrador probabilístico 176,45 tok/s (3,422x, 5,03 de aceptación).

## Requisitos de hardware

- VRAM estimada: 18.290 MiB en pico con objetivo Q4_K_M, borrador ganador y caché KV `q8_0` en RTX 4090 (objetivo solo: 16.020 MiB; sobrecoste del borrador: 2.270 MiB).
- GPU recomendadas: RTX 4090 (medido); en GPUs con más VRAM el margen es mayor, pero no hay mediciones publicadas para A100/H100.
- Cabe en GPU consumer de 24 GB (RTX 4090) con el objetivo cuantizado Q4_K_M y contexto de 32K; no cabe en GPUs de 16 GB o menos con esa configuración.
- Opciones de despliegue: `llama-server` / `llama.cpp` upstream `b13171`+ con `--spec-type draft-dflash2`, `-ngl 99 -ngld 99`, `-c 32768 -np 1 -fa on`, `--cache-type-k q8_0 --cache-type-v q8_0 --jinja`, `--spec-draft-n-max 15 --spec-draft-p-min 0`.
- Latencia y throughput: 200,51 tok/s ponderados en MT-Bench (3,889x sobre el objetivo sin borrador), con 5,71 tokens aceptados por paso; 176,45 tok/s en muestreo probabilístico.

## Comparativa con modelos similares

| Modelo | Rol | Parametros | Contexto | Rendimiento (tok/s) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| oneiron-dev DFlash2 Q4_0-mix (este) | Borrador | ~3,1B | No disponible | 200,51 (3,889x) | Apache 2.0 | GGUF en HF |
| incoai DFlash2 Q4_K_M oficial | Borrador | No disponible | No disponible | 200,25 (3,885x) | Apache 2.0 | GGUF en HF |
| incoai DFlash2 Q8_0 oficial | Borrador | No disponible | No disponible | 194,08 (3,765x) | Apache 2.0 | GGUF en HF |
| Meta DFlash v1 Q4_K_M oficial | Borrador | No disponible | No disponible | 184,40 (3,577x) | No disponible | GGUF en HF |
| `ngram-mod` (llama.cpp) | Borrador sin modelo | — | — | 60,48 (1,173x) | — | Integrado en llama.cpp |

## Limitaciones y advertencias

- Es un modelo borrador: no genera respuestas por sí solo y requiere el objetivo `meta-models/Muse-Glimmer-30B` y `llama.cpp` `b13171`+; sin esa combinación no es utilizable.
- Solo inglés; no hay evaluación multilingüe publicada.
- Los benchmarks provienen de un único entorno (RTX 4090, un usuario, 80 prompts MT-Bench, KV `q8_0`); el rendimiento en otros hardware, lotes concurrentes o contextos más largos no está medido.
- Las variantes VocaTrim `d2t` reducen la tasa de aceptación (4,59–5,21 frente a 5,71) y el throughput (165,95–186,33 tok/s frente a 200,51), por lo que el ahorro de ancho de banda no compensa en el caso medido.
- Riesgo de alucinación: no aplica directamente al borrador, pero la verificación del objetivo garantiza exactitud greedy (0 divergencias de margen amplio en las pruebas); en muestreo no greedy la aceptación baja a 4,67–5,03.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo `meta-models/Muse-Glimmer-30B`, no detallada en la información disponible.
- La fecha de creación del repositorio (diciembre de 2026) y la ausencia de likes sugieren un proyecto reciente con poca validación comunitaria; las cifras son autorreportadas.
- No se han publicado detalles de entrenamiento, sesgos ni evaluaciones de seguridad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Muse-Glimmer-30B-DFlash2-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-30B
- Build BF16 oficial de referencia: https://huggingface.co/incoai/Muse-Glimmer-30B-DFlash2-GGUF
- GGUF del objetivo: https://huggingface.co/meta-models/Muse-Glimmer-30B-GGUF
- Repositorio llama.cpp (requiere `b13171`+): https://github.com/ggml-org/llama.cpp
