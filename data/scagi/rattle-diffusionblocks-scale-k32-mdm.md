# ScAGI/rattle-diffusionblocks-scale-k32-mdm

## Resumen

Rattle PTX v3 es un paquete de investigación publicado por ScAGI que contiene nueve checkpoints en formato safetensors para un estudio de escalado de DiffusionBlocks, una arquitectura de modelo de difusión para lenguaje. El trabajo compara modelos de difusión continua (EDM con codebook gaussiano) y de difusión discreta enmascarada (MDM, Masked Diffusion Models) frente a transformers autorregresivos y a modelos con bucles recurrentes (looped BPTT), todo ejecutado sobre una GPU NVIDIA GeForce GTX 1650 (`sm_75`) con kernels PTX propios formalmente verificados.

El estudio se divide en dos partes. La parte A escala los DiffusionBlocks continuos a `W=192, H=384, heads=6, T=64, B=8, K=32`, con un total de hasta 9,56M de parámetros en la variante transformer de 32 capas. La parte B introduce DiffusionBlocks de difusión discreta enmascarada con `W=256, H=512, heads=8, T=64, B=16, L=16` y entre 8,6M y 10,0M de parámetros, logrando mejoras de calidad y eficiencia sobre un MDM end-to-end de 16 capas en los tres seeds evaluados.

El modelo es relevante ahora porque demuestra empíricamente que particionar el tiempo en bloques de difusión enmascarada reduce a la vez el coste computacional y la memoria de activaciones manteniendo la calidad, y porque documenta con honestidad tanto los avances (ley de escalado de la norma de cabeza invariante a la anchura, cap `C_head(W) = 4,0825`) como los límites (cuello de botella del codebook gaussiano aleatorio a mayor dimensión). Todo el estudio se realizó sobre WikiText-2 en bytes, en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiffusionBlocks (diffusion language model): variante continua EDM con codebook gaussiano y variante discreta Masked Diffusion (MDM) con particionado temporal; incluye baselines transformer autorregresivo y looped BPTT |
| Parametros totales | Rango de 394K a ~10,0M según variante: 394K (loop_k32_w192 y dblock), 9,19M (mdm_part_4x4l_w256), 9,56M (std_32l_w192), 9,98M (mdm_part_8x2l_w256) |
| Parametros activos | No disponible (no es un MoE; las variantes MDM activan 2 o 4 capas por bloque de tiempo) |
| Longitud de contexto | No disponible (datos en bytes de WikiText-2; T=64 pasos de difusión, B=8 o B=16 de batch) |
| Tipos de cuantizacion | No disponible (pesos en safetensors, operaciones reportadas en FP32) |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,2 GB con 9 checkpoints verificados) |

## Arquitectura y entrenamiento

El paquete implementa dos familias. En la parte A, los DiffusionBlocks continuos usan un objetivo EDM (Elucidating the Design Space of Diffusion Models) con un codebook gaussiano aleatorio y una norma de cabeza escalada de forma invariante a la anchura, `C_head(W) = 10 * sqrt(32/W) = 4,0825` para `W=192`. Se comparan frente a un transformer estándar de 32 capas (9,56M parámetros) y a un modelo con bucle de 32 iteraciones entrenado con BPTT (394K parámetros), ambos con 30,0 s de entrenamiento por ejecución en GTX 1650. La cuantización a bytes discretos se evalúa mediante un objetivo de entropía cruzada autorregresiva y una mezcla calibrada `M=16`.

La parte B sustituye el codebook gaussiano continuo por difusión enmascarada discreta con particionado temporal (bloques `8x2L` y `4x4L`, 8 o 4 bloques con 2 o 4 capas activas respectivamente) y RoPE, integrándose con los kernels PTX v2 de estabilidad numérica de Rattle (`db_gpu_finite_norm_sq`, `db_gpu_scale_clamp`, `db_gpu_scaled_log_softmax`), scheduler de learning rate coseno y rollback monótono. El entrenamiento se realizó sobre los splits congelados de WikiText-2 en bytes (`train.bin`, `validation.bin`, `test.bin`) y se repitió con tres seeds (7201-7203). La ablación sin los guardas de Rattle y sin coseno LR empeoró 0,0731 bpb pese a ejecutar 10,8% más de pasos (493 vs 445) y degradó el cuartil de bajo ruido en 0,1656 bpb.

## Capacidades

- Modelado de lenguaje adversario sobre secuencias de bytes (predicción de distribuciones de byte), evaluado con bits por byte (bpb).
- Generación de texto mediante muestreo iterativo de difusión (denoising) en lugar de decodificación autorregresiva.
- Inferencia con coste computacional y memoria de activaciones `O(1)` en el número de bloques de tiempo `K` mediante ejecución en una o dos pasadas (detached 2-pass).
- Inferencia con cuantización de memoria en activaciones: hasta 7,24× menos VRAM de activaciones y gradientes en paso aislado que un MDM end-to-end.
- No hay soporte documentado de tool calling, function calling, razonamiento multi-paso agente, visión, audio ni modo de pensamiento ("thinking").
- Soporte multilingüe limitado a inglés (datos de entrenamiento: WikiText-2).

## Casos de uso

- Investigación en modelos de difusión para lenguaje: permite reproducir y extender el estudio de escalado con kernels PTX propios sobre una GPU de consumo, comparando diffusion frente a autorregresivo en igualdad de condiciones.
- Prototipado de generación de texto no autorregresiva sobre GPU asequibles: las variantes `dblock_1pass_w192` y `dblock_2pass_w192` son adecuadas para probar difusión continua en hardware con menos de 10 GB de VRAM.
- Evaluación de masks temporales en MDM: los checkpoints `mdm_part_8x2l_w256` y `mdm_part_4x4l_w256` sirven de base para investigar particionado de bloques (8x2L frente a 4x4L) en modelos discretos.
- Benchmarking de estabilidad numérica: los kernels Rattle PTX v2 vienen incluidos y permiten reproducir la ablación de guardas de clipeado y coseno LR.
- Estudio de coste/calidad en tiempo real: con 30,91 ms por paso de entrenamiento (8x2L) y 1197,7 ms por evaluación de 16 pasos, es viable realizar barrencidos experimentales iterativos con presupuesto de tiempo fijo por ejecución.
- Formación técnica sobre difusión enmascarada: el repositorio y la model card documentan con detalle cada métrica por seed, útil para explicar los compromisos de calidad, memoria y velocidad en un curso o tutorial.
- Base para cuantización de bytes: dado que el modelo opera sobre bytes con baseline uniforme de 8,0 bpb, puede usarse como referencia en proyectos de compresión de datos sin tokenizador.

## Benchmarks y rendimiento

Los datos se miden en bits por byte (bpb) sobre WikiText-2 `test.bin`, con 3 seeds. Menor es mejor.

Parte A — Difusión continua `W=192, K=32` (30 s por ejecución):

| Arm | Params | ms/paso | VRAM activaciones (MB) | Test M=4 bpb | Rollback M=4 bpb | Mezcla calibrada M=16 bpb | Índice |
|---|---:|---:|---:|---:|---:|---:|---:|
| `std_32l_w192` | 9.560.448 | 239,70 | 134,27 | 3,7566 ± 0,0295 | 3,7566 | 3,7566 | 100,0 |
| `loop_k32_w192` | 394K | 193,41 | 98,28 | 4,0165 ± 0,1366 | no disponible | no disponible | no disponible |
| `dblock_1pass_w192` | 394K | 15,46 | 10,81 | 5,0036 | 4,7221 | 4,6546 | no disponible |
| `dblock_2pass_w192` | 394K | 31,68 | 13,25 | 4,7733 | 4,7080 | 4,6149 | no disponible |

Parte B — MDM discreto `W=256, L=16`:

| Arm | Params | ms/paso entreno | Eval 16 pasos (ms) | VRAM activaciones (MB) | VRAM pico total (MB) | NELBO bpb | Índice |
|---|---:|---:|---:|---:|---:|---:|---:|
| `mdm_part_8x2l_w256` | 9.980.130 | 30,91 | 1197,7 | 32,20 | 163,06 | 4,4159 ± 0,0296 | 100,0 |
| `mdm_part_4x4l_w256` | 9.190.xxx | 56,10 | 2208,0 | 61,23 | no disponible | 4,4535 ± 0,0353 | 98,9 |
| `mdm_e2e_16l_w256` | 8,6M-10,0M | 211,28 | 8307,8 | 233,05 | 332,46 | 4,5527 ± 0,0692 | no disponible |

Observaciones clave: en la parte A, la norma de cabeza invariante redujo el M=4 de 6,2851 a 5,0036 (que corresponde a -1,2815 bpb) y el rollback de 5,4677 a 4,7221; la variante 1-pass de diffusionblocks corrió 12,5× más rápido y usó 9,1× menos VRAM de activaciones que `loop_k32_w192`, pero el codebook gaussiano saturó en ~4,61 bpb. En la parte B, el particionado 8x2L superó al MDM end-to-end en los 3 seeds.

## Requisitos de hardware

- Entrenamiento e inferencia de los checkpoints `W=192` y `W=256` en el estudio se ejecutaron en una NVIDIA GeForce GTX 1650 (`sm=75`, 4 GB de VRAM) con kernels PTX nativos.
- VRAM pico total medida: 282,7 MB (`std_32l_w192`), 163,1 MB (`mdm_part_8x2l_w256`) y 332,5 MB (`mdm_e2e_16l_w256`), muy por debajo de 1 GB.
- Cabe con holgura en cualquier GPU de consumo reciente (RTX 3060/4090, GTX 1650, incluso iGPU con CUDA/Metal). Los kernels PTX requieren arquitectura `sm_75` o superior compatibles.
- Opciones de despliegue: el estudio usa kernels PTX personalizados; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI. El formato safetensors es compatible con Transformers/PyTorch, pero la arquitectura DiffusionBlocks requiere código propio del repositorio.
- Latencia y throughput medidos (paso de entrenamiento): 15,46 ms (dblock 1-pass), 31,68 ms (dblock 2-pass), 30,91 ms (MDM 8x2L), 56,10 ms (MDM 4x4L), 211,28 ms (MDM E2E 16L). Evaluación de 16 pasos: 1197,7 ms (8x2L).

## Comparativa con modelos similares

| Modelo | Params | Arquitectura | Contexto | Rendimiento (WikiText-2 bpb) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `mdm_part_8x2l_w256` | ~10,0M | MDM con particionado temporal 8x2L | no disponible | 4,4159 (NELBO) | Apache 2.0 | Hugging Face (este repo) |
| `std_32l_w192` (baseline del estudio) | 9,56M | Transformer autorregresivo 32L | no disponible | 3,7566 (test M=4) | Apache 2.0 | mismo repo |
| `loop_k32_w192` (baseline del estudio) | 394K | Looped BPTT K=32 | no disponible | 4,0165 | Apache 2.0 | mismo repo |
| `mdm_e2e_16l_w256` (baseline del estudio) | ~8,6M-10,0M | MDM end-to-end 16L | no disponible | 4,5527 (NELBO) | Apache 2.0 | mismo repo |

No se dispone de comparación con modelos externos (no ha sido publicada en la información disponible). Los cuatro modelos de la tabla son parte del mismo estudio y permiten comparar directo entre difusión discreta, continua y autorregresiva.

## Limitaciones y advertencias

- Sesgos conocidos: entrenado exclusivamente sobre WikiText-2 en bytes (contenido enciclopédico en inglés); los sesgos del corpus se heredan y no se documenta mitigación alguna.
- Riesgo de alucinación: el modelo genera texto por difusión iterativa; no hay alineación con instrucciones ni RLHF documentada, por lo que no es apto para uso conversacional sin control adicional.
- Contexto e idioma: solo inglés y longitud de contexto no documentada; el estudio usa bloques de byte con T=64 pasos, no un contexto largo convencional.
- Restricción de licencia: Apache 2.0 permite uso comercial, redistribución y modificación con atribución, pero el modelo y kernels se publican como material de investigación y sin garantías (sin soporte ni promesa de funcionamiento).
- Caveat importante para producción: los kernels PTX son específicos de NVIDIA `sm_75` y los modelos son muy pequeños (~10M de parámetros); la calidad bpb (~4,4) está muy por encima de modelos comerciales y no se recomienda para generación de texto en producción.
- El cuello de botella del codebook gaussiano en la parte A (plateau en ~4,61 bpb) indica que la variante continua no escala bien con anchura sin cambios arquitectónicos adicionales.
- Los datos comparados son de un único estudio con 3 seeds y 30 s de entrenamiento, por lo que las cifras son sensibles al presupuesto computacional; las diferencias menores entre seeds (±0,03-0,07 bpb) deben interpretarse con cautela.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ScAGI/rattle-diffusionblocks-scale-k32-mdm
- No se han encontrado otros enlaces (paper, blog, repos externos, demos) en la información disponible.
