# tanman24/Qwen3.8-27B-GPTQ-Q6_K-GGUF

## Resumen

`tanman24/Qwen3.8-27B-GPTQ-Q6_K-GGUF` es una cuantización GGUF de Qwen3.8-27B realizada por el usuario tanman24, orientada específicamente a GPU AMD Radeon Instinct MI50 de 32 GB con arquitectura `gfx906`. El archivo principal, `Qwen3.8-27B-gptq-q6_k.gguf`, ocupa 22,80 GB (21,23 GiB) y usa una mezcla pura de `Q6_K` y `Q8_0` con 6,67 bits por peso, sin degradaciones a `Q5_K`, `Q4_K` ni `IQ4`.

La novedad técnica es que las 320 matrices densas lineales de las capas 0 a 63 se han cuantizado con GPTQ de segundo orden en FP32 (Cholesky, calibración mixta de 128 muestras por 2048 tokens de Wiki, C4 y código, `act-order`, amortiguación del 1 % y búsqueda de escala MSE sobre la retícula de subbloques de 16 pesos de `GGML_TYPE_Q6_K`). El resultado son métricas de perplejidad y KLD prácticamente idénticas a la referencia `Q8_0`, con una reducción del 34 % en KLD medio y del 44 % en KLD del percentil 99,9 respecto a un `Q6_K` plano cuantizado por redondeo simple.

Se conserva la capa de predicción multi-token (`blk.64` MTP) del modelo base, lo que permite decodificación especulativa nativa en `llama-server`. Con 21,23 GiB de pesos cabe en una sola MI50 de 32 GB con caché KV `q8_0` de hasta 196 608 tokens (192k) y un máximo medido de 235k mediante `--fit`. El modelo se publica bajo licencia Apache 2.0 heredada de Qwen/Qwen3.8-27B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con capas de atención lineal GDN (gateada) y capa MTP `blk.64`; 64 capas densas más la capa MTP |
| Parametros totales | 27B (según el nombre del modelo base; no se detalla desglose) |
| Parametros activos | no disponible (el modelo no es MoE) |
| Longitud de contexto | Hasta 196 608 tokens (192k) en MI50 de 32 GB con KV `q8_0`; máximo experimental 235k con `--fit` |
| Tipos de cuantizacion | `Q6_K` para las 320 proyecciones densas lineales; `Q8_0` para `output.weight`, `attn_k`, `attn_v`, `ssm_beta_alpha` y `blk.64.nextn.eh_proj`. Ratio medio: 6,67 bits por peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con `llama.cpp` estándar en CUDA, ROCm, Vulkan, Metal y CPU; kernels optimizados en `t24-llama` para `gfx906`) |

## Arquitectura y entrenamiento

El modelo base Qwen3.8-27B emplea una arquitectura de transformer con capas de atención lineal tipo GDN (proyecciones `attn_q`, `attn_output`, `attn_qkv_gate`, `ssm_out`, `ssm_beta_alpha`) combinadas con capas de atención clásica. Esta cuantización preserva la estructura completa: 64 capas densas más una capa adicional `blk.64` de predicción multi-token (MTP) con sus tensores `nextn.eh_proj`. Los pesos se convierten desde BF16 y se cuantizan con GPTQ de segundo orden en FP32 mediante descomposición de Cholesky por capa, usando un conjunto de calibración de 128 ventanas de 2048 tokens con mezcla de Wiki, C4 y código, orden de activaciones (`act-order`), amortiguación del 1 % y búsqueda de escala MSE sobre la retícula exacta de subbloques de 16 pesos de `GGML_TYPE_Q6_K`. Las columnas de `linear_attn.out_proj` se pre-permutan para alinearse con el orden de cabezas V del GGUF antes de formar los superbloques de 256 pesos.

La innovación principal es la combinación de calidad casi sin pérdida (KLD medio de 0,001723 en Wiki frente a un `Q6_K` plano de 0,002627, un 34 % menor) con la retención de la capa MTP, que permite decodificación especulativa a través de `--spec-type draft-mtp` en `llama-server`. No se especifican datos sobre el preentrenamiento del modelo base, el número de tokens de entrenamiento, la composición del dataset original ni si hubo RLHF o DPO; esa información correspondería a la model card de Qwen/Qwen3.8-27B y no está incluida en esta ficha.

## Capacidades

- Generación de texto en el pipeline `text-generation`; el modelo base Qwen3.8-27B es de propósito general y la cuantización conserva todas las capacidades del base, aunque esta model card no las enumera explícitamente.
- Decodificación especulativa nativa mediante la capa MTP `blk.64`, con precisión medida del 94,9 % y hasta 3 tokens borrador (`--spec-draft-n-max 3`).
- Contexto largo de hasta 192k tokens con caché KV `q8_0` en 32 GB.
- Compatible con `llama.cpp` estándar (CUDA, ROCm, Vulkan, Metal, CPU) y con el motor `t24-llama`, que acelera los kernels `Q6_K` y `Q8_0` mediante `q8_repack` en `gfx906`.
- Etiquetas think: la model card no las menciona; la plantilla de chat se carga con `--jinja` en el ejemplo de uso.
- Capacidades de tool calling, agentes, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia de contexto largo en una sola MI50: con 192k tokens de contexto en 32 GB y KV `q8_0`, el modelo se puede usar para resumir o analizar documentos, repositorios o transcripciones extensas sin recurrir a técnicas de truncado ni a recuperación externa.
- Servidor de chat local para varias sesiones: `llama-server` con la capa MTP y `--spec-type draft-mtp` alcanza 50,5–51,5 t/s en una MI50, suficiente para asistencia interactiva con varios usuarios concurrentes usando 8 a 32k tokens de contexto.
- Despliegue en hardware AMD antiguo (gfx906): el GGUF funciona sin modificar en `llama.cpp` estándar y, con el motor `t24-llama`, aprovecha kernels `q8_repack` específicos para MI50, lo que permite reutilizar GPUs de segunda mano en producción con presupuesto ajustado.
- Evaluación de calidad de cuantización: el propio repositorio aporta KLD, perplejidad y tasa de coincidencia Top-1 frente a `Q8_0`, lo que sirve de referencia para comparar estrategias de cuantización (GPTQ frente a RTN, `Q6_K` frente a `W3P2`) en modelos densos.
- Generación de código en batch: la cuantización se calibró con datos de código y se pueden lanzar trabajos de completado o refactorización por lotes mediante `llama-server` o la biblioteca `llama.cpp` con procesado por lotes de prompts de 512 tokens (247–270 t/s de prompt processing según profundidad de contexto).
- MTP como banco de pruebas: la capa `blk.64` retenida permite medir el impacto de la decodificación especulativa con distintos valores de `--spec-draft-n-max` y de cuantización del borrador (`--spec-draft-type-k/v q8_0`) sobre latencia y precisión.
- Prototipado de proyectos de IA en investigación con GPU única: 21,23 GiB de pesos más caché KV dejan ~2,5 GiB libres en una tarjeta de 32 GB, lo que hace viable ejecutar una instancia completa sin tensor parallel ni offload a CPU.

## Benchmarks y rendimiento

Calidad de cuantización (Wiki y Non-Wiki, calibración mixta):

| Cuantizacion | Wiki PPL | Wiki KLD medio | Wiki KLD 99.9% | Wiki Top-1 | Non-Wiki PPL | Non-Wiki KLD medio | Non-Wiki Top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| `Q8_0` referencia | 6,551 | — | — | — | 3,398 | — | — |
| `W3P2-g64` (3,25 bpw, 14,95 GiB) | 7,056 | 0,0749 | no disponible | 88,78% | 3,639 | 0,1655 | 86,02% |
| `Q6_K` plano (RTN, 21,23 GiB) | 6,519 | 0,002627 | 0,1246 | 97,78% | 3,408 | 0,004931 | 97,17% |
| Este `Q6_K` GPTQ (21,23 GiB) | 6,554 | 0,001723 | 0,0698 | 98,09% | 3,407 | 0,002930 | 97,83% |

Rendimiento en una MI50 de 32 GB (`200 W / -50 mV`, ROCm 10.3, `t24-llama`, `-ngl 99 -fa 1`):

| Benchmark | KV `q8_0` | KV `q4_0` |
|---|---:|---:|
| `pp512 @ d0` | 270,97 ± 0,53 t/s | 269,53 ± 0,95 t/s |
| `pp512 @ d8192` | 247,31 ± 0,25 t/s | 246,76 ± 0,31 t/s |
| `pp512 @ d32768` | 197,92 ± 0,17 t/s | 197,34 ± 0,14 t/s |
| `tg128 @ d0` (raw) | 26,30 ± 0,01 t/s | 26,24 ± 0,02 t/s |
| `tg128 @ d8192` (raw) | 25,49 ± 0,02 t/s | 25,56 ± 0,01 t/s |
| `tg128 @ d32768` (raw) | 24,47 ± 0,04 t/s | 24,58 ± 0,03 t/s |
| `llama-server` con MTP d3 | ~50,5–51,5 t/s (94,9% precisión) | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K ni similares) en la información disponible; los datos anteriores son de cuantización y velocidad de inferencia.

## Requisitos de hardware

- VRAM estimada: 21,23 GiB solo para pesos. Con KV `q8_0` y 192k de contexto se ocupan 30,2 GiB de 32,8 GiB, dejando ~2,5 GiB libres; el máximo medido con `--fit` es 235k de contexto.
- GPU probada: una AMD Radeon Instinct MI50 de 32 GB (`gfx906`) con undervolt de 200 W y -50 mV. El GGUF también funciona sin modificar en `llama.cpp` con CUDA, ROCm, Vulkan, Metal y CPU, aunque las cifras de velocidad publicadas son exclusivas de MI50 con `t24-llama`.
- GPU consumer: no cabe en 24 GB (RTX 4090, 3090) sin offload parcial o compresión de contexto; encaja en tarjetas de 32 GB o más (MI50 32 GB, RTX 5090 32 GB no verificado, A100 40 GB, H100 80 GB).
- Opciones de despliegue: `llama-server` / `llama.cpp` estándar; `t24-llama` para kernels `gfx906`; recetas en `mi50-llm-recipes`. No hay soporte declarado para vLLM, TGI ni Ollama en esta ficha.
- Latencia y throughput: en MI50, `pp512 @ d0` de 270,97 t/s y `tg128 @ d0` de 26,30 t/s sin MTP; con MTP d3, ~50,5–51,5 t/s (94,9 % de precisión). Con 32k de contexto el prompt processing baja a 197,92 t/s y la generación a 24,47 t/s.
- El repo hermano `Qwen3.8-27B-W3P2-GGUF` (16,06 GB, 3,25 bpw) ofrece 41,2 t/s en bruto y 56,8 t/s con MTP como alternativa más rápida con menor calidad.

## Comparativa con modelos similares

| Modelo | Parametros | Bits/ peso | Tamano | Licencia | Notas |
|---|---|---:|---:|---|---|
| `tanman24/Qwen3.8-27B-GPTQ-Q6_K-GGUF` (este) | 27B | 6,67 | 21,23 GiB | Apache 2.0 | `Q6_K` GPTQ FP32 + `Q8_0` selectivo, MTP incluido; KLD Wiki 0,001723 |
| `Qwen3.8-27B` `Q6_K` plano (RTN) | 27B | ~6,6 | 21,23 GiB | Apache 2.0 | KLD Wiki 0,002627; sin MTP documentado |
| `tanman24/Qwen3.8-27B-W3P2-GGUF` | 27B | 3,25 | 14,95 GiB | Apache 2.0 | 41,2 t/s bruto, 56,8 t/s con MTP; KLD Wiki 0,0749 |
| `Qwen3.8-27B` `Q8_0` de referencia | 27B | 8 | no disponible | Apache 2.0 | Referencia de calidad; PPL Wiki 6,551 |

Alternativas de otros fabricantes del mismo orden de tamaño y contexto no están documentadas en la información proporcionada; se indica "no disponible". La principal diferencia con las versiones comunitarias `Q6_K` convencionales es que estas degradan decenas de capas a `Q5_K`, `Q4_K` o `IQ4` para caber en 24 GB, mientras que esta build mantiene `Q6_K` en todas las proyecciones densas y `Q8_0` en las sensibles.

## Limitaciones y advertencias

- Sesgos y calidad del modelo base: no hay información en la model card sobre sesgos, alineación, idiomas o riesgos de alucinación de Qwen3.8-27B; estos aspectos dependen íntegramente del modelo base.
- Idiomas soportados no disponibles: la etiqueta de idiomas no está publicada en este repo; conviene consultar la model card de Qwen/Qwen3.8-27B.
- Requisitos de VRAM: 21,23 GiB de pesos implican que no es viable en GPUs de 24 GB sin offload a CPU o compresión agresiva de KV; con KV `q8_0` a 192k se llega a 30,2 GiB.
- Las métricas de velocidad publicadas son solo de una MI50 con `t24-llama`; el rendimiento en CUDA, Vulkan o Metal no está documentado y no debe extrapolarse.
- El tag `gptq` en el nombre puede inducir a error: no es un checkpoint GPTQ en safetensors para vLLM/AutoGPTQ, sino un GGUF cuantizado con GPTQ y empaquetado en bloques `Q6_K`/`Q8_0` de `llama.cpp`.
- La capa MTP (`blk.64`) solo se aprovecha con motores que la soporten; en `llama.cpp` estándar puede ignorarse y perder el beneficio de velocidad.
- El repo tiene 0 descargas y 0 likes en el momento de la captura, lo que sugiere un artefacto reciente y sin validación externa.
- Licencia Apache 2.0 sin restricciones comerciales adicionales declaradas; cualquier obligación (aviso de cambios, atribución) se deriva del texto de la propia licencia, cuyo archivo LICENSE no se ha incluido en la información proporcionada.
- No se documenta la plantilla de chat ni el formato recomendado de prompts aparte del uso de `--jinja`; la compatibilidad de etiquetas think no está verificada en esta ficha.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tanman24/Qwen3.8-27B-GPTQ-Q6_K-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Repo hermano `W3P2` (3 bits, más rápido): https://huggingface.co/tanman24/Qwen3.8-27B-W3P2-GGUF
- Motor de inferencia `t24-llama` (MIT): https://github.com/tannerbruhn/t24-llama
- Recetas para MI50: https://github.com/tannerbruhn/mi50-llm-recipes
- Scripts específicos Qwen3.8-27B: https://github.com/tannerbruhn/mi50-llm-recipes/tree/main/qwen3.8-27b-q6
- Actualizaciones del autor: https://x.com/t24_lab
