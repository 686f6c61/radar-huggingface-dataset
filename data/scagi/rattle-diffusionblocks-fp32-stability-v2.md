# ScAGI/rattle-diffusionblocks-fp32-stability-v2

## Resumen

Rattle DiffusionBlocks FP32 Stability v2 es un release experimental del fork de Rattle de ScAGI, un framework de entrenamiento e inferencia con verificacion formal orientado a arquitecturas de transformer recurrente (looped transformer) y DiffusionBlocks. El artefacto no es un modelo conversacional al uso: es un paquete de pruebas formales, kernels PTX y resultados de benchmarks que documentan la correccion numerica en FP32 sobre GPU y la estabilidad del entrenamiento con recurrencia profunda (K=16 y K=32).

El problema que aborda es el colapso observado en la variante DiffusionBlocks con K=16, causado por la ponderacion EDM cruda `4 + 1/sigma^2` (hasta 250.004x con sigma=0.002), que disparaba la norma L2 de la cabeza a 26,51 y degradaba el test bpb a 6,4846 en M=1. La correccion combina ponderacion SNR inversa calculada en GPU, acotado de la norma L2 de la cabeza (<=10,0), control de finitos y grad-clip en GPU, LR coseno y rollback monotono de validacion.

La relevancia inmediata es metodologica: el release incluye 11 teoremas AnTT verificados, 6/6 mutantes adversariales rechazados y 12 kernels PTX `sm_75` emitidos por Rattle, con evidencia fisica en una GTX 1650. El modelo evaluado tiene 25.792 parametros y ventana W=32 con T=32, por lo que su interes es de investigacion en eficiencia de entrenamiento y verificacion, no de despliegue productivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformer / DiffusionBlocks (bloque compartido con recurrencia K) |
| Parametros totales | 25.792 (1-pass y detached 2-pass K=32); 283.712 en la baseline de transformer estandar de 32 capas |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (configuracion de evaluacion: T=32, W=32 por ventana de trabajo) |
| Tipos de cuantizacion | no disponible (todo el trabajo es en FP32) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | no disponible (el repositorio pesa 0,0 GB; el release publica codigo, PTX y resultados, no pesos entrenados) |

## Arquitectura y entrenamiento

La arquitectura es un transformer recurrente con un unico bloque compartido aplicado K veces (K=16 y K=32), en dos variantes: una pasada (1-pass) y dos pasadas con gradiente desacoplado (Detached 2-Pass). El bloque opera sobre un espacio de trabajo CUDA identico entre brazos, con hiperparametros T=32, B=2, W=32, H=64, EVAL_DRAWS=4 y temperatura tau=1,0, sobre el dataset congelado `wikitext-byte-document.v1`. El objetivo de entrenamiento es de difusion con ponderacion EDM, reemplazada en esta version por `w_snr = sigma^2/(sigma^2+0.25)`, acotada en (0,1].

El entrenamiento se ejecuta con presupuesto de pared de 30,0 s por semilla (semillas 6201-6203), LR coseno, compuerta de finitos y grad-clip en GPU, y rollback monotono de validacion. La innovacion tecnica principal es la verificacion formal: 9 contratos `#[total]`, 11 teoremas AnTT anclados en `RattleIeee` con codigo de retorno 0 en `rattle theorem` y `rattle typing`, mas 6/6 mutantes negativos adversariales rechazados con RC=1. Los 12 kernels PTX para `sm_75` (14.427 B) se emiten desde Rattle y se validan con `ptxas -arch=sm_75`; en hardware real la matriz de error maximo es del 5,55% respecto a la cota FP32 de Higham demostrada por Rattle, y se detectan 4/4 fallos inyectados de NaN/Inf/overflow de cuadrado. El escalado de memoria es O(1): 18,09 MB en 1-pass y 18,25 MB en 2-pass, con +0,00 MB al pasar de K=16 a K=32, frente a los 27,42 MB del Looped BPTT K=32.

## Capacidades

- Generacion de texto a nivel de byte sobre wikitext (modelado de lenguaje de documentos en bytes), no instruccional.
- Recurrencia profunda eficiente en memoria: O(1) en VRAM al duplicar K de 16 a 32 en 1-pass y 2-pass.
- Entrenamiento con DiffusionBlocks y ponderacion SNR inversa calculada en GPU mediante `db_gpu_stable_edm_weight`.
- Calibracion de temperatura solo con validacion y mezcla multi-muestra de probabilidades via `db_gpu_scaled_log_softmax` y `db_gpu_mix_logprobs`.
- Verificacion formal de cotas IEEE-754 Binary32 (RattleIeee) con teoremas AnTT y pruebas de mutantes adversariales.
- Emision de kernels PTX para arquitectura Turing `sm_75`.
- Diagnostico de colapso numerico (norma L2 de cabeza, gates de finitos, grad-clip, rollback de validacion).
- No dispone de: tool calling, function calling, razonamiento multi-paso conversacional, capacidades multimodales, audio ni edicion de codigo.

## Casos de uso

- Investigacion en nuevas arquitecturas recurrentes: el release sirve como base reproducible para experimentar con transformers con bloque compartido y DiffusionBlocks, usando el mismo espacio de trabajo CUDA y comparaciones por semilla.
- Verificacion formal de estabilidad numerica en FP32: los contratos `#[total]` y los 11 teoremas de `Fp32GpuStabilityBounds.antt` permiten auditar kernels que operan en Binary32 con cotas analiticas frente a errores de matriz en GPU.
- Desarrollo de kernels PTX para GPU pre-Ampere: los 12 kernels `sm_75` emitidos pueden servir como referencia de codigo generado por Rattle y de protocolo de validacion con `ptxas`.
- Diagnostico de colapso de entrenamiento por ponderacion de difusion: la receta `w_snr = sigma^2/(sigma^2+0.25)`, la norma L2 acotada <=10,0 y el rollback monotono son directamente reutilizables para estabilizar objetivos EDM con sigmas pequenas.
- Calibracion de temperatura con particion limpia train/validation/test: el protocolo fit-only-on-validation con `M=8` y evaluacion en test evita fugas de datos, util en pipelines de evaluacion de modelos de lenguaje en bytes.
- Mezcla multi-muestra de probabilidades para reduccion de varianza: aplicar log-softmax escalado y mezcla (`M=1,4,16`) reduce la perplejidad efectiva; el Jensen gain medido alcanza +0,1359 bpb en K=32 1-pass final.
- Benchmark de eficiencia de aprendizaje con presupuesto de pared fijo: el indice `(8,0 - final_test_bpb)/training_wall_s` normalizado a 100 permite comparar arquitecturas de forma apples-to-apples en 30 segundos.

## Benchmarks y rendimiento

Benchmark de 4 brazos con K=32, 3 semillas, presupuesto de 30,0 s, GTX 1650 (`sm_75`), T=32, B=2, W=32, H=64:

| Brazo | Parametros | Pasos/30s | ms/paso | Alloc CUDA pico | Test bpb final (↓) | bpb rollback (↓) | Indice eficiencia (↑) |
|---|---:|---:|---:|---:|---:|---:|---:|
| Detached 2-Pass DiffusionBlocks v2 | 25.792 | 920 | 32,64 | 18,25 MB | 4,7630 ± 0,0071 | 4,7619 ± 0,0089 | 100,0 |
| 1-Pass DiffusionBlocks v2 | 25.792 | 1.786 | 16,81 | 18,09 MB | 4,8156 ± 0,0160 | 4,7469 ± 0,0136 | 98,4 |
| Looped K=32 BPTT | 25.792 | 151 | 198,83 | 27,42 MB | 5,3295 ± 0,0160 | 5,3295 ± 0,0160 | 82,3 |
| Transformer 32 capas estandar | 283.712 | 116 | 259,37 | 24,62 MB | 5,7597 ± 0,0469 | 5,7597 ± 0,0469 | 68,9 |

Estabilidad sostenida a K=16 (3 semillas, 30 s):

| Brazo | Pasos medios | Alloc CUDA pico | Test bpb 30s (↓) | bpb rollback (↓) | Indice (↑) |
|---|---:|---:|---:|---:|---:|
| Transformer 16L estandar | 283 | 71,13 MB | 4,6413 ± 0,0602 | — | 100,0 |
| Looped K=16 BPTT | 280 | 72,67 MB | 4,7905 ± 0,0159 | — | 95,6 |
| Estandar igualado en parametros | 274 | 68,87 MB | 5,8499 ± 0,1400 | — | 64,1 |
| DiffusionBlocks 1-pass EDM crudo (colapsa) | 1.964 | 68,16 MB | 6,4846 ± 0,0055 | — | 45,2 |
| DiffusionBlocks 1-pass v2 | 1.949 | 18,09 MB | 4,7937 ± 0,0162 | 4,7452 ± 0,0106 | 95,6 |
| DiffusionBlocks 2-pass v2 | 897 | 18,25 MB | 4,7888 ± 0,0330 | 4,7888 ± 0,0330 | 95,7 |

Calibracion de mezcla (K=16, M=1 vs M=16, tau* ajustado en validacion):

| Grupo | Media \|\|head\|\| | Media tau* | Raw M=1 | Raw M=16 | Cal M=16 | Ganancia Jensen |
|---|---:|---:|---:|---:|---:|---:|
| baseline_raw | 26,51 | 1,83 | 9,5521 | 5,3880 | 5,0444 | +4,2845 |
| v2_1pass_final | 10,00 | 1,00 | 4,8640 | 4,7775 | 4,7775 | +0,1322 |
| v2_1pass_rollback | 9,97 | 1,00 | 4,7622 | 4,7436 | 4,7436 | +0,0342 |

No se han publicado resultados de benchmarks de referencia tipo MMLU, HumanEval o GSM8K; todas las metricas son de modelado de lenguaje en bytes (bpb) sobre wikitext y de verificacion formal/kernels.

## Requisitos de hardware

- VRAM: 18,09 MB (1-pass) y 18,25 MB (2-pass) de asignacion CUDA pico con el espacio de trabajo por defecto; las baselines con espacio cuBLAS determinista consumian 68,16-72,67 MB.
- GPU recomendada: cualquier NVIDIA con soporte `sm_75` o superior; el benchmark se ejecuto en una NVIDIA GeForce GTX 1650.
- Cabe en cualquier GPU consumer NVIDIA desde Turing; tambien en GPUs integradas CUDA compatibles si la asignacion es 18 MB.
- Despliegue: no aplicable como servidor de inferencia; el release se ejecuta como proceso de entrenamiento/benchmark Rattle sobre CUDA y `ptxas`. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16,81 ms/paso (1-pass, 1.786 pasos/30 s), 32,64 ms/paso (2-pass, 920 pasos/30 s) y 260 ms/paso en el transformer estandar de 32 capas. El Looped BPTT K=32 alcanza 198,83 ms/paso (151 pasos/30 s).
- Requiere la cadena de compilacion Rattle con el backend de pruebas AnTT y `ptxas` de CUDA para `sm_75`.

## Comparativa con modelos similares

| Modelo / brazo | Parametros | Contexto | Test bpb (K=32) | Memoria pico | Licencia | Disponibilidad |
|---|---:|---|---:|---:|---|---|
| DiffusionBlocks 2-pass v2 (este) | 25.792 | W=32 | 4,7630 | 18,25 MB | Apache 2.0 | Release de codigo y resultados |
| DiffusionBlocks 1-pass v2 | 25.792 | W=32 | 4,8156 | 18,09 MB | Apache 2.0 | Incluido en el release |
| Looped K=32 BPTT | 25.792 | W=32 | 5,3295 | 27,42 MB | Apache 2.0 | Incluido en el release |
| Transformer 32 capas estandar | 283.712 | W=32 | 5,7597 | 24,62 MB | Apache 2.0 | Incluido en el release |

No hay modelos comparables de la misma categoria publicados fuera de este release en la informacion disponible; las alternativas son los brazos de control del propio benchmark.

## Limitaciones y advertencias

- El repositorio pesa 0,0 GB: no se publican pesos entrenados, solo codigo fuente, kernels PTX y resultados. No es un modelo descargable para inferencia directa.
- Escala de juguete: 25.792 parametros y ventana W=32 sobre wikitext en bytes; los resultados no son extrapolables a modelos de lenguaje de produccion.
- No hay evaluacion multilingue ni soporte de idiomas declarado; los tags no incluyen idiomas.
- Otros brazos del propio release (looped BPTT, transformer estandar) superan a DiffusionBlocks en algunos escenarios concretos: el transformer 16L estandar obtiene el mejor test bpb a K=16 (4,6413 frente a 4,7888), lo que indica que la ventaja de DiffusionBlocks es de eficiencia computacional, no de calidad absoluta.
- El rollback monotono puede enmascarar sobreajuste: en 1-pass K=32, la metrica de rollback (4,7469) es mejor que la final (4,8156), senal de inestabilidad residual.
- La calibracion de temperatura se ajusta con solo M=8 muestras en validacion y puede no transferir a distribuciones fuera de wikitext.
- Requiere toolchain Rattle y CUDA `sm_75`; no se documenta compatibilidad con otras APIs de inferencia ni con cuantizacion.
- Los benchmarks miden 30 segundos de pared y 3 semillas: las diferencias entre los primeros brazos (100,0 frente a 98,4 de indice) son del orden de la variabilidad observada.
- La licencia Apache 2.0 permite uso comercial del codigo, pero no hay declaracion sobre datos de entrenamiento (wikitext) ni sobre responsabilidad de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/rattle-diffusionblocks-fp32-stability-v2
- Fork autor: `Marxist-Leninist/rattle`, rama `experiments/rattle-diffusionblocks-fp32-stability-v2-20261225` (no se proporciona URL en la informacion disponible)
- Pruebas formales en el repo: `proof/Fp32GpuStabilityBounds.antt`, `proof/gpu_fp32_stability.rt`
- Kernels y emision en el repo: `code/emit_v2.rt`, `code/db_kernels_v2.ptx`
- Dataset referenciado: `wikitext-byte-document.v1` (no se proporciona URL en la informacion disponible)
