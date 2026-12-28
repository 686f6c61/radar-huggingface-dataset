# Orellius/Qwen3-8B-Ternary-Notch-40M

## Resumen

Qwen3-8B-Ternary-Notch-40M es una conversión a 1,58 bits ternarios (`{-1, 0, +1}` con escalas de grupo `g128`) del modelo Qwen/Qwen3-8B, publicada por el usuario Orellius en Hugging Face. El resultado es un checkpoint puro de despliegue de 4,139 GiB —3,69 veces menor que el original en BF16— que conserva el pipeline de `text-generation` y la licencia Apache 2.0 del modelo base.

El problema que aborda es la brecha de calidad entre la cuantización post-entrenamiento (PTQ) y el entrenamiento continuo de modelos ternarios: la PTQ pura de este checkpoint parte de una perplejidad de 25,097 en WikiText-2 (65.536 tokens) y, tras 40 millones de tokens de destilación con el método Zero-STE Notch, baja a 12,746 en la métrica desplegable, además de subir de 56,0% a 67,5% en ARC-Easy zero-shot. La relevancia está en que todo el entrenamiento se hizo en una única RTX 4090 de 24 GB durante 7,01 horas, sin pesos maestros 2D en FP32/BF16 y sin filtraciones de WikiText-2 en los datos.

El modelo conserva la arquitectura y el tamaño del Qwen3-8B original (8B parámetros, transformer), pero la información disponible no detalla la longitud de contexto, los idiomas ni los formatos de pesos más allá del `.pt` de PyTorch empaquetado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-8B) con capas `GroupNotchLinear`, pesos ternarios `{-1, 0, +1}` empaquetados en 2 bits y escalas de grupo `g128` |
| Parametros totales | 8B (heredados de Qwen3-8B; el conteo exacto del checkpoint cuantizado no está desglosado en la ficha) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (el entrenamiento continuo usó `seq_len=1024`, pero no se especifica la ventana máxima del modelo) |
| Tipos de cuantizacion | Ternaria 1,58-bit con escalas de grupo `g128`; empaquetado 2-bit (`w_b1`, `w_b2`); embeds y normas en BF16; WHT4 (QuaRot `R₁`/`R₂` y `H_128`/`R₄`) en `down_proj` |
| Idiomas soportados | No disponible de forma explícita; los datos de entrenamiento continuo fueron fineweb-edu (`sample-10BT`) y allenai/c4 (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` de PyTorch (`notch_packed_weights.pt`, 939 claves, 4,139 GiB); no se mencionan safetensors ni GGUF |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3-8B, un transformer denso de 8B parámetros, y sustituye sus capas lineales por módulos `GroupNotchLinear` con pesos ternarios empaquetados en bitplanes de 2 bits más escalas de grupo de tamaño 128. Embeds y normas permanecen en BF16. La conversión se hace en dos fases: primero una PTQ sin backpropagation (7,0 minutos) que combina SmoothQuant de 4 vías, plegado de RMSNorm, rotaciones offline QuaRot `R₁`/`R₂`, una WHT online `H_128` (`R₄`) sobre `down_proj`, Ternary GPTQ multi-cuenca con 3 pasadas en Triton y 6 pasadas de CD, alcanzando una perplejidad de 25,097; después una destilación continua de 8 tramos de 5M tokens con el método Zero-STE Notch.

La innovación técnica es la ausencia total de pesos maestros 2D en float durante el entrenamiento: los pesos viven empaquetados en ternarios y las actualizaciones discretas se ejecutan con un FSM de Morris sin saltos de 8 bits (`z=32`) y momentum cuantizado de 8 bits (`β=0,90`). Entre los ajustes descritos están una guarda de RMSNorm 1D en FP32 (~0,6 MB que desbloquea 145/145 normas), `delta_log_scale` multiplicativo con `lr=1e-3`, `v_col` tipo Adafactor en columna-RMS (+5 MB), momentum `int8` bruto y umbralización suave con `noise_th=0,06`, lo que produjo 41,38 millones de volteos coherentes y solo 60 de doble volteo. Los datos fueron 40M tokens de secuencias disjuntas 50/50 de `HuggingFaceFW/fineweb-edu` (`sample-10BT`) y `allenai/c4` (`en`) en `seq_len=1024`, con KL forward `top-32 + FP32 full_lse` a `T=1,0` y cero tokens del test de WikiText-2.

## Capacidades

- Generación de texto en inglés derivada de Qwen3-8B; la calidad medida a 40M tokens es de 12,746 de perplejidad en WikiText-2 y 67,5% en ARC-Easy zero-shot.
- Razonamiento de sentido común evaluado con HellaSwag (49,5% a 200 ítems); el autor señala que a 5M tokens era 51,0%, ligeramente superior al punto final.
- Formato de salida ternario puro de 4,139 GiB estáticos, con 4,255 GiB de VRAM pico durante la evaluación.
- Decodificación con kernel Triton para M=1 a 21,3 tok/s en RTX 4090 (20,6 tok/s en la PTQ inicial y 21,9 tok/s en la referencia Ternary-Bonsai-8B).
- No se documentan en la ficha capacidades de tool calling, agentes, visión, audio, modo thinking ni multilingüismo explícito; al heredar de Qwen3-8B podrían existir, pero no están verificadas en este checkpoint.
- La ficha no menciona soporte de cuantizaciones adicionales (GGUF, AWQ, GPTQ runtime) ni decodificación especulativa.

## Casos de uso

- Despliegue en una sola GPU de consumo: el checkpoint ocupa 4,139 GiB y su VRAM pico evaluada es de 4,255 GiB, por lo que cabe en tarjetas de 24 GB como la RTX 4090 y deja margen para contexto largo y batching; es el caso de uso más directo y el que el autor valida con su propia medición.
- Servidores de inferencia con memoria de GPU muy limitada: frente a los 15,26 GiB del Qwen3-8B en BF16, la reducción de 3,69× permite alojar instancias de 8B en GPUs de 8 GB o compartir una GPU entre varias réplicas, a costa de una perplejidad de 12,746 frente a 9,46.
- Investigación en cuantización ternaria: el par de artefactos `stage_a_meta.json` y `eval_results.json` junto con las curvas de escalado de 0M a 40M tokens sirve como referencia reproducible para validar métodos Zero-STE o de destilación continua sobre Qwen3-8B.
- Comparación sistemática de métodos de entrenamiento ternario: los resultados a 0M, 5M, 9,99M, 19,99M y 39,98M tokens permiten a un equipo fijar una línea base de PTQ pura (25,097) y medir la ganancia de cada tramo de destilación.
- Evaluación de precisión numérica en pipelines de IA: el rendimiento de 21,3 tok/s a M=1 con kernel Triton es un dato de referencia para calibrar el compromiso entre memoria y latencia en decodificación auto-regresiva.
- Generación de texto en entornos de demostración o prototipado con un único modelo: al requerir un solo archivo `.pt` y dependencias de `transformers`, `torch` y `huggingface_hub`, se puede cargar el checkpoint sin infraestructura adicional para pruebas de prompt y validación cualitativa.
- Ideación de tareas de razonamiento ligero en inglés: los scores de ARC-Easy (67,5%) y HellaSwag (49,5%) lo sitúan como un 8B ternario competitivo frente a Bonsai-8B en benchmarks zero-shot de razonamiento cotidiano, útil para tareas que no exijan el estado del arte de Qwen3-8B en BF16.

## Benchmarks y rendimiento

Los datos proceden de la model card del autor y se midieron, según indica, bajo el mismo protocolo en una RTX 4090: WikiText-2 completo de 65.536 tokens (`max_len=1024`, `stride=512`), ARC-Easy de `allenai/ai2_arc` con 200 ítems y HellaSwag de `Rowan/hellaswag` con 200 ítems de validación.

| Modelo / checkpoint | Formato | Tokens entrenados | WT2 PPL (↓) | ARC-Easy (↑) | HellaSwag (↑) | Tamano estático (GiB) | VRAM pico de entrenamiento | Decode M=1 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| `Qwen/Qwen3-8B` (ref.) | BF16 | — | 9,46 | 75,0% | 55,5% | 15,26 | — | 31,5 tok/s |
| `prism-ml/Ternary-Bonsai-8B` (ref.) | 1,58-bit `g128` | multi-B | 10,990 | 71,0% | 51,0% | 4,13 | cluster FP32 STE | 21,9 tok/s |
| `prism-ml/Bonsai-8B` (ref.) | 1-bit `g128` | multi-B | 13,346 | 65,5% | 49,0% | 3,33 | cluster FP32 STE | 21,9 tok/s |
| Stage A PTQ (0M, 7,0 min, 0 backprop) | 1,58-bit `g128` + WHT4 | 0 | 25,097 | 56,0% | 43,5% | 4,139 | — | 20,6 tok/s |
| Qwen3-8B-Ternary-Notch-40M (`exp131`) | 1,58-bit `g128` + WHT4 | 39,98M (7,01 h) | 12,746 (12,755 en vivo) | 67,5% | 49,5% | 4,139 (4,255 en evaluación) | 20,43 GiB | 21,3 tok/s |

Trayectoria de escalado verificada (`exp131`):

| Tokens | Val PPL fijado FW+C4 (↓) | WT2 PPL 65k (↓) | ARC-Easy (↑) | HellaSwag (↑) | Volteos acumulados (%) | Pesos volteados | `zero_frac` | Train tok/s |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 0M | 28,2920 | 25,097 | 56,0% | 43,5% | 0,00000% | 0 | 0,4492 | — |
| 5,00M | 17,8358 | 13,200 | 62,5% | 51,0% | 0,00162% | 112k | 0,4492 | 1.653 |
| 9,99M | 17,6331 | 13,219 | 63,5% | 50,5% | 0,01256% | 872k | 0,4492 | 1.653 |
| 14,99M | 17,2121 | — | — | — | 0,04944% | 3,43M | 0,4491 | 1.653 |
| 19,99M | 17,1158 | 12,812 | 63,0% | 50,0% | 0,13249% | 9,20M | 0,4490 | 1.652 |
| 24,99M | 17,0000 | — | — | — | 0,26262% | 18,24M | 0,4487 | 1.653 |
| 29,98M | 17,2064 | — | — | — | 0,43465% | 30,19M | 0,4484 | 1.652 |
| 34,98M | 16,8751 | — | — | — | 0,56960% | 39,56M | 0,4481 | 1.652 |
| 39,98M | 16,7034 | 12,755 (12,746 desplegable) | 67,5% | 49,5% | 0,59572% | 41,38M | 0,4481 | 1.652 |

Según la ficha, el modelo cierra el 87,6% de la brecha entre la PTQ y `Ternary-Bonsai-8B` (10,990) en perplejidad y el 76,7% de la brecha en ARC-Easy hasta 71,0%. El autor indica que no se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) para este checkpoint.

## Requisitos de hardware

- VRAM de inferencia: 4,139 GiB de huella estática y 4,255 GiB de pico durante la evaluación; con contexto largo y estados de KV la cifra crecerá por encima de ese valor, aunque el autor no publica la medición.
- GPUs recomendadas: RTX 4090 (validada por el autor, tanto en entrenamiento de 40M tokens con pico de 20,43 GiB como en inferencia con 21,3 tok/s a M=1); no se han publicado datos para A100, H100 ni otras GPUs.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) y, por la huella estática de 4,139 GiB, también en tarjetas de 8 GB con margen para KV cache, aunque esto último es inferencia del tamaño y no una medición del autor.
- Opciones de despliegue: la ficha no menciona vLLM, llama.cpp, Ollama, TGI ni ningún runtime externo; el único artefacto descrito es `notch_packed_weights.pt` y un snippet de carga con `transformers`, `torch` y `huggingface_hub`. El kernel Triton de decodificación M=1 fue usado para medir los 21,3 tok/s.
- Latencia y throughput: decodificación M=1 de 21,3 tok/s en RTX 4090 (frente a 31,5 tok/s del Qwen3-8B BF16 y 21,9 tok/s de Ternary-Bonsai-8B); entrenamiento a 1.652–1.653 tok/s; throughput con batching mayor que 1 no disponible.

## Comparativa con modelos similares

| Modelo | Formato | Parametros | Contexto | WT2 PPL | ARC-Easy | Licencia | Tamaño | Notas |
|---|---|---|---|---:|---:|---|---|---|
| Qwen3-8B-Ternary-Notch-40M | 1,58-bit `g128` + WHT4 | 8B | No disponible | 12,746 | 67,5% | Apache 2.0 | 4,139 GiB | Entrenado 40M tokens en 1× RTX 4090 |
| Qwen/Qwen3-8B | BF16 | 8B | No disponible | 9,46 | 75,0% | Apache 2.0 | 15,26 GiB | Referencia base, misma familia |
| prism-ml/Ternary-Bonsai-8B | 1,58-bit `g128` | 8B | No disponible | 10,990 | 71,0% | No disponible | 4,13 GiB | Requiere clúster con FP32 STE |
| prism-ml/Bonsai-8B | 1-bit `g128` | 8B | No disponible | 13,346 | 65,5% | No disponible | 3,33 GiB | 1 bit, multi-billón de tokens |

El modelo se sitúa entre la PTQ ternaria sin entrenamiento (25,097) y `Ternary-Bonsai-8B` (10,990): mejora a Bonsai-8B de 1 bit en perplejidad y ARC-Easy, pero queda por detrás de la referencia BF16 (9,46 y 75,0%) y de la variante ternaria multi-B de Bonsai. La principal diferencia práctica es el coste de entrenamiento: una sola RTX 4090 frente al clúster con FP32 STE de las referencias.

## Limitaciones y advertencias

- Riesgo de alucinación incrementado respecto al Qwen3-8B original: la perplejidad sube de 9,46 a 12,746 y ARC-Easy cae de 75,0% a 67,5%, lo que indica pérdida de precisión en tareas de razonamiento.
- Rendimiento no monótono: HellaSwag es 49,5% a 40M tokens frente a 51,0% a 5M y 50,5% a 9,99M, por lo que más entrenamiento no garantiza mejora en todas las tareas.
- Idiomas no documentados: los datos de entrenamiento continuo son exclusivamente en inglés (fineweb-edu `sample-10BT` y c4 `en`), por lo que el soporte multilingüe del base no está verificado y puede degradarse.
- Longitud de contexto no especificada y entrenamiento continuo con `seq_len=1024`: el uso con ventanas largas puede alejarse de las condiciones de entrenamiento.
- Restricciones de licencia: se hereda Apache 2.0 del modelo base, pero la ficha no detalla condiciones adicionales ni verifica la compatibilidad de los datasets utilizados; conviene revisar la licencia de fineweb-edu y c4 para usos comerciales concretos.
- Estado del proyecto: el repositorio tiene 0 descargas y 0 me gusta en el momento de la ficha, y no menciona el soporte de runtimes estándar de cuantización (vLLM, llama.cpp, Ollama); integrarlo en producción exige escribir el cargador y los kernels.
- Métricas limitadas a 200 ítems en ARC-Easy y HellaSwag y a WikiText-2 en perplejidad; no hay evaluación de MMLU, HumanEval, GSM8K ni de seguridad o sesgos.
- Integridad: la ficha publica SHA-256 de `notch_packed_weights.pt` (`f7339828e726e764d7a6be8e38d83e968ac3478671371907c9113a20d42d4a25`); conviene verificarlo antes de desplegar, y revisar `notch_config.json` y `stage_a_meta.json` para confirmar `group_size=128` y `use_wht_down=true`.
- El snippet de carga que aparece en la ficha referencia `lerobot.policies.m...` y está truncado, por lo que el autor debe seguir completando la guía de carga antes de usar el checkpoint en un pipeline propio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Orellius/Qwen3-8B-Ternary-Notch-40M
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Referencia `prism-ml/Ternary-Bonsai-8B`: https://huggingface.co/prism-ml/Ternary-Bonsai-8B
- Referencia `prism-ml/Bonsai-8B`: https://huggingface.co/prism-ml/Bonsai-8B
- Dataset HuggingFaceFW/fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset allenai/c4: https://huggingface.co/datasets/allenai/c4
- Dataset allenai/ai2_arc (ARC-Easy): https://huggingface.co/datasets/allenai/ai2_arc
- Dataset Rowan/hellaswag: https://huggingface.co/datasets/Rowan/hellaswag
