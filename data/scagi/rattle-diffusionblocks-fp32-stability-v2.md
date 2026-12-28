# ScAGI/rattle-diffusionblocks-fp32-stability-v2

## Resumen

Rattle DiffusionBlocks FP32 Stability v2 es una release experimental del autor ScAGI (fork `Marxist-Leninist/rattle`, rama `experiments/rattle-diffusionblocks-fp32-stability-v2-20261225`) que combina una arquitectura de transformer recurrente con bloques de difusión (DiffusionBlocks) y un conjunto de pruebas formales de estabilidad numérica en IEEE-754 Binary32. El objetivo es demostrar que un modelo de 25.792 parámetros con recurrencia compartida puede entrenarse de forma estable en una GPU consumer de gama baja (NVIDIA GeForce GTX 1650, `sm_75`) sin el colapso observado en versiones previas con peso EDM sin acotar.

La relevancia técnica está en tres frentes: la verificación formal (9 contratos `#[total]` y 11 teoremas AnTT con 6/6 mutantes negativos rechazados), la emisión de 12 kernels PTX para `sm_75` con `ptxas -arch=sm_75` (14.427 B) y la corrección del colapso a 30 s mediante reponderación SNR inversa de EDM en GPU, acotado de la norma L2 de la cabeza (`≤10,0`) y rollback monotónico de validación.

Los resultados reportados son de escala de juguete (byte-level sobre `wikitext`, `T=32, B=2, K=32, W=32, H=64`, 4 draws de evaluación) y no constituyen un modelo de producción listo para uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer con DiffusionBlocks (bloques compartidos recurrentes); variantes 1-pass y detached 2-pass |
| Parametros totales | 25.792 (variantes DiffusionBlocks 1-pass y detached 2-pass); 283.712 en la línea base de 32 capas estándar |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | `W=32` tokens (bytes) en los experimentos reportados |
| Tipos de cuantizacion | No disponible (todos los experimentos en FP32) |
| Idiomas soportados | No disponible (tokenización a nivel de byte sobre `wikitext`) |
| Licencia | Apache-2.0 |
| Formato de pesos | No disponible (repo de 0.0 GB; se publican artefactos de prueba y PTX, no pesos del modelo) |

## Arquitectura y entrenamiento

La arquitectura es un transformer recurrente del tipo *looped* en el que un único bloque se aplica repetidamente `K` veces (`K=16` y `K=32`), combinado con DiffusionBlocks y una formulación de dos pasos con gradientes desacoplados (*detached 2-pass*). El modelo opera a nivel de byte sobre `wikitext-byte-document.v1` con `T=32, B=2, K=32, W=32, H=64` y `EVAL_DRAWS=4`, temperatura `τ=1.0`. No se reporta número de tokens de entrenamiento ni composición del dataset más allá de `wikitext`.

La innovación central es la estabilidad numérica. El peso EDM crudo `4 + 1/σ²` alcanza hasta `250.004×` con `σ=0,002`, lo que llevó `||head.weight||_2` a 26,51 y provocó el colapso de la línea base (test bpb de 6,4846 y 9,5521 con `M=1`). La versión v2 sustituye ese peso por una reponderación inversa de SNR en GPU, `w_snr = σ²/(σ²+0,25) ∈ (0,1]` (kernel `db_gpu_stable_edm_weight`), añade un acotado de la norma L2 de la cabeza (`≤10,0`), un gate de finitud y recorte de gradiente en GPU, cosine LR y rollback monotónico de validación. Todo ello está respaldado por `proof/Fp32GpuStabilityBounds.antt` y `proof/gpu_fp32_stability.rt`.

## Capacidades

- Modelado de lenguaje a nivel de byte sobre `wikitext` en modo de investigación.
- Entrenamiento estable en FP32 durante presupuestos de pared de 30 s con `||head.weight||_2` acotada.
- Recurrencia con memoria `O(1)` respecto a `K`: el pico de asignación CUDA permanece en 18,09 MB (1-pass) y 18,25 MB (detached 2-pass) tanto a `K=16` como a `K=32`.
- Calibración de temperatura exclusivamente en validación (`τ*` ajustada en `validation.bin` con `M=8` y evaluada sin tocar en `test.bin`).
- Mezcla multi-muestra de probabilidades mediante los kernels `db_gpu_scaled_log_softmax` y `db_gpu_mix_logprobs` (`M=1, 4, 16`).
- Emisión de kernels PTX para `sm_75` verificados con `ptxas -arch=sm_75`.
- Verificación formal: 9 contratos `#[total]`, 11 teoremas AnTT con RC=0 en `rattle theorem` y `rattle typing`, y 6/6 mutantes adversariales negativos rechazados con RC=1.
- No se reporta soporte de tool calling, agentes, visión, audio ni capacidades multilingües.

## Casos de uso

- Investigación en transformers recurrentes: reproducción de los experimentos `K=16` y `K=32` para estudiar el equilibrio entre recurrencia compartida y calidad a igual presupuesto de tiempo, usando el índice de eficiencia de aprendizaje normalizado a 100,0.
- Validación de estabilidad numérica FP32 en GPUs antiguas: el conjunto de pruebas (`ptxas -arch=sm_75`, 4/4 inyecciones de fallos NaN/Inf/overflow detectadas, error máximo de matmul de 5,55 % sobre la cota de Higham) sirve como banco de pruebas para kernels propios.
- Verificación formal de contratos numéricos: los archivos AnTT permiten aplicar contratos `#[total]` y teoremas a rutinas de reponderación EDM y softmax escalado antes de integrarlas en un pipeline.
- Estudio de colapso y estabilización: comparar `baseline_raw` (test bpb 9,5521 con `M=1`, `τ*=1,83`, `||head||=26,51`) frente a `v2_1pass_final` (4,8640) para documentar el efecto de acotar la norma de la cabeza.
- Calibración de modelos pequeños en entornos con restricciones de memoria: el pico de 18,09 MB a `K=32` permite iterrar experimentos en una GTX 1650 con 4 GB.
- Reproducción de benchmarks de eficiencia por paso: 16,81 ms/paso en 1-pass (`K=32`, 1.786 pasos en 30 s) frente a 198,83 ms/paso en Looped BPTT, útil para comparar costes de diseño de bloques recurrentes.

## Benchmarks y rendimiento

Benchmark a `K=32`, 3 semillas (6201–6203), presupuesto de 30,0 s, misma área de trabajo CUDA, `wikitext-byte-document.v1`, `T=32, B=2, W=32, H=64`:

| Brazo | Parametros | Pasos/30s | ms/paso | Pico CUDA | Primer ≤5,25 BPB | Test BPB 30s (↓) | Rollback BPB (↓) | Indice (↑) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Detached 2-Pass DiffusionBlocks v2 | 25.792 | 920 | 32,64 | 18,25 MB | 13,33 s (paso 400) | 4,7630 ± 0,0071 | 4,7619 ± 0,0089 | 100,0 |
| 1-Pass DiffusionBlocks v2 | 25.792 | 1.786 | 16,81 | 18,09 MB | 5,58 s (paso 320) | 4,8156 ± 0,0160 | 4,7469 ± 0,0136 | 98,4 |
| Looped K=32 BPTT | 25.792 | 151 | 198,83 | 27,42 MB | 30,06 s (2/3) | 5,3295 ± 0,0160 | 5,3295 ± 0,0160 | 82,3 |
| Transformer estándar 32 capas | 283.712 | 116 | 259,37 | 24,62 MB | no alcanzado (0/3) | 5,7597 ± 0,0469 | 5,7597 ± 0,0469 | 68,9 |

Benchmark a `K=16`, 3 semillas, 30 s sostenidos:

| Brazo | Pasos medios | Pico CUDA | Primer ≤5,25 BPB | Test BPB 30s (↓) | Indice (↑) |
|---|---:|---:|---:|---:|---:|
| Transformer 16L estándar | 283 | 71,13 MB | 16,84 s (paso 160) | 4,6413 ± 0,0602 | 100,0 |
| Looped K=16 BPTT | 280 | 72,67 MB | 17,40 s (paso 160) | 4,7905 ± 0,0159 | 95,6 |
| Estándar con parámetros emparejados | 274 | 68,87 MB | no alcanzado | 5,8499 ± 0,1400 | 64,1 |
| DiffusionBlocks 1-pass EDM crudo (colapsa) | 1.964 | 68,16 MB | 6,37 s (paso 400) | 6,4846 ± 0,0055 | 45,2 |
| 1-pass Rattle-Stabilized v2 | 1.949 | 18,09 MB | 5,61 s (paso 320) | 4,7937 ± 0,0162 | 95,6 |
| Detached 2-pass Rattle-Stabilized v2 | 897 | 18,25 MB | 13,52 s (paso 400) | 4,7888 ± 0,0330 | 95,7 |

Calibración de mezcla a `K=32` (`τ*` ajustada en validación, `M=8`):

| Grupo | `||head||` medio | `τ*` medio | Raw M=1 | Raw M=16 | Cal M=1 | Cal M=16 | Ganancia Jensen M=16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `k32_1pass_final` | 10,00 | 1,17 | 4,8893 | 4,7999 | 4,8455 | 4,7783 | +0,1359 |
| `k32_1pass_rollback` | 9,88 | 1,00 | 4,7657 | 4,7450 | 4,7657 | 4,7450 | +0,0375 |
| `k32_2pass_final` | 9,26 | 0,83 | 4,7767 | 4,7615 | 4,8029 | 4,7805 | +0,0269 |

Calibración a `K=16`:

| Grupo | `||head||` medio | `τ*` medio | Raw M=1 | Raw M=16 | Cal M=1 | Cal M=16 | Ganancia Jensen M=16 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `baseline_raw` | 26,51 | 1,83 | 9,5521 | 5,3880 | 6,6228 | 5,0444 | +4,2845 |
| `v2_1pass_final` | 10,00 | 1,00 | 4,8640 | 4,7775 | 4,8640 | 4,7775 | +0,1322 |
| `v2_1pass_rollback` | 9,97 | 1,00 | 4,7622 | 4,7436 | 4,7622 | 4,7436 | +0,0342 |

## Requisitos de hardware

- VRAM estimada para inferencia: el pico de asignación CUDA reportado durante el entrenamiento es de 18,09 MB (1-pass) y 18,25 MB (detached 2-pass), ambos constantes entre `K=16` y `K=32`; para Looped BPTT sube a 27,42 MB.
- GPU objetivo: NVIDIA GeForce GTX 1650 (`sm_75`, 4 GB de VRAM); los kernels PTX se verifican específicamente con `ptxas -arch=sm_75`.
- Cabe en GPU consumer de gama baja; el modelo es de escala de juguete (25.792 parámetros) y los requisitos reales vienen del área de trabajo de la GPU y del runtime de CUDA, no del tamaño de los pesos.
- Opciones de despliegue: no se reportan integraciones con vLLM, llama.cpp, Ollama ni TGI; el flujo documentado es emisión de PTX con `rattle` y ejecución en CUDA.
- Latencia y throughput reportados: 16,81 ms/paso en 1-pass `K=32` (1.786 pasos en 30 s) y 32,64 ms/paso en detached 2-pass `K=32` (920 pasos en 30 s). No hay datos de latencia de inferencia.

## Comparativa con modelos similares

| Modelo / brazo | Parametros | Contexto | Test BPB `K=32` (↓) | ms/paso | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| DiffusionBlocks 1-pass Rattle-Stabilized v2 | 25.792 | 32 bytes | 4,8156 ± 0,0160 | 16,81 | Apache-2.0 | Repo experimental |
| DiffusionBlocks detached 2-pass v2 | 25.792 | 32 bytes | 4,7630 ± 0,0071 | 32,64 | Apache-2.0 | Repo experimental |
| Looped K=32 BPTT | 25.792 | 32 bytes | 5,3295 ± 0,0160 | 198,83 | No disponible | Referencia del mismo experimento |
| Transformer estándar 32 capas | 283.712 | 32 bytes | 5,7597 ± 0,0469 | 259,37 | No disponible | Referencia del mismo experimento |

No se dispone de comparación con modelos de lenguaje publicados de escala comparable fuera del conjunto de experimentos del propio autor.

## Limitaciones y advertencias

- Escala de juguete: 25.792 parámetros y contexto de 32 bytes; no es un modelo utilizable para generación de texto abierta ni para tareas de lenguaje natural.
- Los resultados proceden de una única semilla por configuración repetida 3 veces y de `wikitext` a nivel de byte; no hay validación en otros corpus.
- El repositorio pesa 0,0 GB y no publica pesos del modelo: solo artefactos de prueba y kernels PTX. Las descargas y *likes* son 0 y el modelo no tiene pipeline declarado.
- La medición de los kernels se realizó sobre una GTX 1650 (`sm_75`); su comportamiento en arquitecturas más nuevas (`sm_80` en adelante) no está verificado. El error máximo de matmul de 5,55 % sobre la cota de Higham indica que las cotas son ajustadas, no holgadas.
- Los datos etiquetados como "no disponibles" (idiomas, cuantización, formato de pesos) impiden evaluar su portabilidad.
- Licencia Apache-2.0: permite uso comercial y modificación con atribución, pero el modelo no aporta garantías de calidad ni de seguridad para producción.
- Riesgo de alucinación no evaluado: no se han publicado métricas de fidelidad factual ni de evaluación de salida libre.
- Sesgos: no se han publicado análisis de sesgos; el corpus `wikitext` tiene dominio y distribución limitados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ScAGI/rattle-diffusionblocks-fp32-stability-v2
- Fork y rama citados en la model card: `Marxist-Leninist/rattle`, rama `experiments/rattle-diffusionblocks-fp32-stability-v2-20261225` (sin URL directa en la información disponible)
- No se han publicado enlaces adicionales a paper, blog, demo o repositorio en la información proporcionada.
