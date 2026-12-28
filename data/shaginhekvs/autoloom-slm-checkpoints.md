# shaginhekvs/autoloom-slm-checkpoints

## Resumen
AutoLoom es una colección de checkpoints de pequenos modelos de lenguaje (SLM) entrenados completamente desde inicializacion aleatoria por el autor shaginhekvs, publicados en un repositorio de Hugging Face con formato MLX. El proyecto cubre dos lineas: modelos preentrenados con arquitectura de transformer recurrente en profundidad (looped transformer) evaluados en BabyLM y BLiMP, y modelos postentrenados con tecnicas de SFT, GRPO/RLVR y SimPO sobre TinyStories y UltraFeedback.

La relevancia principal del repositorio no es el rendimiento absoluto (los modelos tienen entre 6,83M y 23,22M de parametros), sino la eficiencia: todo el entrenamiento se realizo en un unico Apple M1 Pro con 16 GB de RAM, sin pesos preentrenados externos, y algunos modelos igualan o superan a GPT-2 de Hugging Face en tareas especificas con un quinto o un decimo de los parametros. El repo ocupa 0,3 GB y contiene pesos safetensors compatibles con MLX.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion causal o MLM; el checkpoint `teacher_looped` usa transformer recurrente en profundidad (looped recurrent-depth, esquema `1+1x4+1`, `d=384`) con `value_residual`, `x0_residual`, `qk_norm` y `conv` de kernel 4 |
| Parametros totales | Rango 6,83M - 23,22M; por checkpoint: 6,83M (TinyStories), 9,02M y 16,91M (BabyLM MLM), 17,90M (looped y SimPO), 23,22M (hybrid causal) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en bfloat16; MLX) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento
Los modelos de la linea BabyLM usan arquitecturas compactas de 6 capas con dimensiones `d=256` o `d=384`, con atencion de 4 cabezas (`n_head=4`, `n_kv_head=4`), MLP con ratio 4,0 y activacion `relu2`, `rope_theta=10000`, y un vocabulario de 4096 tokens en los ejemplos documentados. El checkpoint `teacher_looped` implementa recurrent-depth looping, en el que un bloque se aplica repetidamente (`1+1x4+1`), lo que permite una profundidad efectiva mayor con el mismo numero de parametros. El repo incluye tambien un modelo "hybrid causal" de 23,22M y dos modelos MLM con 30% de masking.

El entrenamiento se divide en dos pistas. La pista BabyLM incluye preentrenamiento MLM y causal (con 21 y 35,6 epocas en distintos checkpoints) y combina cuatro modelos en un ensemble. La pista TinyStories realiza un pipeline en tres etapas: preentrenamiento base (6L/256d), SFT assistant-only y GRPO con recompensa verificable (RLVR). La pista UltraFeedback aplica SimPO sin modelo de referencia con media exponencial (EMA) sobre el modelo looped de 17,9M. Todos los modelos parten de inicializacion aleatoria, con "causal perturbation guards" para verificar el entrenamiento y aislamiento de holdout.

## Capacidades
- Generacion de texto causal en modelos de la pista TinyStories y en los causal/looped de BabyLM.
- Masked language modeling (prediccion de tokens enmascarados al 30%) en los checkpoints MLM.
- Razonamiento limitado y generacion de cuentos cortos, optimizados para respuestas exactas de palabras en el dominio TinyStories.
- Capacidad de chat/asistente tras SFT assistant-only, y alineacion por preferencias via SimPO en el checkpoint UltraFeedback.
- Ejecucion in-loop con MLX en hardware Apple Silicon mediante la libreria `mlx`.
- No se documentan capacidades de tool calling, agentes, vision, audio ni multilingue.

## Casos de uso
- Investigacion en arquitecturas recurrent-depth: reproducir experimentos de transformer looped con `1+1x4+1` para estudiar la relacion entre profundidad efectiva, parametros y calidad en tareas linguisticas.
- Evaluacion de eficiencia en BabyLM: usar los checkpoints de 9,02M y 16,91M como baselines de un ensemble de 4 modelos que alcanza 67,61% de exactitud macro en BLiMP para medir tecnicas de entrenamiento sin pesos preentrenados.
- Generacion de cuentos para ninos de forma local: los modelos de TinyStories (6,83M) caben en cualquier dispositivo, por lo que sirven para prototipos de narracion breve on-device en un M1 Pro.
- Investigacion en RLVR/GRPO: el checkpoint `stage3_grpo_best` permite estudiar tecnicas de recompensa verificable con 62,0% de exactitud exacta all-words frente al 33,0% del baseline de HF.
- Alineacion con SimPO: el checkpoint UltraFeedback sirve como caso de estudio de SimPO sin modelo de referencia aplicado a modelos pequenos (63,20% frente al 53,20% de SmolLM2-135M-Instruct).
- Docencia y experimentos de MLX: el repo demuestra un flujo completo (definicion de configuracion, carga de safetensors, cuantizacion bfloat16) en Apple Silicon con solo 0,3 GB de peso.

## Benchmarks y rendimiento

| Checkpoint | Parametros | Benchmark | Resultado |
|---|---:|---|---:|
| `babylm/v8_mlm_6L256_V8k_21ep_12600s` | 9,02M | BLiMP macro acc | 65,41% |
| `babylm/v9_mlm_6L384_V8k_6000s` | 16,91M | BLiMP (ensemble de 4) | 67,61% |
| `babylm/teacher_looped` | 17,90M | BLiMP macro acc | 64,66% |
| `babylm/teacher_std` | 23,22M | BLiMP (ensemble de 4) | 67,61% |
| `tinystories_instruct/stage1_base` | 6,83M | Response BPB / exact all-words | 0,7820 / 0,0% |
| `tinystories_instruct/stage2_sft` | 6,83M | Response BPB / exact all-words | 0,4895 / 24,0% (pico 30%) |
| `tinystories_instruct/stage3_grpo_best` | 6,83M | Exact all-words / recall / BPB | 62,0% / 83,7% / 0,4951 |
| `ultrafeedback/v4_looped_18M_L384_ema_1200s_best` | 17,90M | UltraFeedback sellado | 63,20% |

Referencias citadas en la model card: GPT-2 de HF 63,14% BLiMP, SmolLM2-135M-Instruct 53,20% UltraFeedback.

## Requisitos de hardware
- VRAM estimada: los modelos de 6,83M a 23,22M de parametros en bfloat16 ocupan entre 14 y 47 MB de pesos, mas overhead de activaciones y KV cache no documentado.
- GPU recomendadas: entrenamiento en Apple M1 Pro (16 GB unificados); inferencia en cualquier Apple Silicon con MLX. No se documenta soporte CUDA ni GPU NVIDIA.
- Cabe en GPU de consumo: si, con margen amplio, incluido en GPU integrada o portatil; el repo completo pesa 0,3 GB.
- Opciones de despliegue: libreria MLX de Apple con el modulo `code.mlx_architectures` (`ByteLM`, `ModelConfig`, `get_mx_dtype`). No se documenta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLiMP macro | Licencia | Formato |
|---|---:|---|---:|---|---|
| AutoLoom teacher_looped | 17,90M | no disponible | 64,66% | MIT | safetensors (MLX) |
| AutoLoom ensemble (4 models) | 9,02M - 23,22M | no disponible | 67,61% | MIT | safetensors (MLX) |
| HF GPT-2 (referencia en la model card) | 124M | 1024 | 63,14% | MIT | no disponible en la ficha |
| SmolLM2-135M-Instruct (referencia en la model card) | 135M | no disponible | no disponible | Apache 2.0 | no disponible en la ficha |
| AutoLoom UltraFeedback v4 | 17,90M | no disponible | no disponible | MIT | safetensors (MLX) |

## Limitaciones y advertencias
- Modelos muy pequenos (6,83M - 23,22M): capacidad generativa y de razonamiento muy limitada; no son aptos para aplicaciones generales.
- Riesgo alto de alucinacion y de repeticiones, especialmente en los checkpoints base sin postentrenamiento.
- Entrenados con datasets concretos (BabyLM, TinyStories, UltraFeedback); generalizacion fuera de esos dominios no demostrada.
- Idiomas soportados no documentados; probablemente orientados a ingles.
- Licencia MIT, sin restricciones comerciales documentadas, pero el autor no declara uso comercial ni soporte.
- Requiere MLX y arquitectura personalizada (`code.mlx_architectures`): no hay integracion con focos standard tipo transformers.
- Desviacion minima entre baseline de HF y resultados: las cifras de comparacion provienen de la model card, no verificadas en este texto.
- Repositorio con 0 descargas y 0 likes: ecosistema de soporte muy reducido.

## Enlaces
- Hugging Face: https://huggingface.co/shaginhekvs/autoloom-slm-checkpoints
- Codigo y reproducibilidad: https://github.com/shaginhekvs/autoloom
- Web del proyecto: https://shaginhekvs.github.io/autoloom/
- Paper (PDF): https://github.com/shaginhekvs/autoloom/blob/main/paper/AutoLoom_Pretraining_SLM_Paper.pdf
