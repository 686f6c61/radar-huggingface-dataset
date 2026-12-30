# schneewolflabs/Kintsugi2-35B-A3B

## Resumen

Kintsugi2-35B-A3B es un fine-tune completo (SFT) en BF16 del modelo MoE Qwen/Qwen4-35B-A3B, desarrollado por schneewolflabs. El modelo parte de una arquitectura Mixture-of-Experts de 56.823 millones de parametros totales con aproximadamente 34.500 millones de parametros entrenables en los expertos enrutados y el backbone de atencion/DeltaNet. Se distribuye como safetensors BF16 en tres shards (111,96 GB) bajo licencia Apache 2.0, con soporte multimodal image-text-to-text y foco en ingles, japones y chino.

La particularidad de Kintsugi2 frente a su predecesor (un merge LoRA) es que actualiza directamente los expertos MoE enrutados y el backbone de atencion/DeltaNet en ambos modos de pensamiento (`effort=off` y `effort=low`), eliminando el autosesgo en modo thinking y los bucles de etiquetas think sin cerrar, mientras preserva intactos el `lm_head` de Enpitsu-JA v2.1, los embeddings PLE, la torre de vision, los token embeddings y la cabeza MTP.

Es relevante ahora porque, segun los benchmarks publicados por el autor, mantiene capacidades de razonamiento y tool calling mientras reduce refusals y mejora la pureza generativa en japones, un equilibrio poco frecuente en modelos MoE de este tamano. El entrenamiento se realizo con el stack Merlina v3.2.9 y Grimoire v2.3.0 sobre 4 NVIDIA H200.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Mixture-of-Experts) con backbone de atencion/DeltaNet, derivado de Qwen4MoeTextDecoderLayer |
| Parametros totales | 56.823.261.843 (aprox. 56,8B) |
| Parametros activos | aprox. 3B (denominacion A3B); 34,5B entrenables en el fine-tune |
| Longitud de contexto | no disponible en la model card (entrenamiento con max_sequence_length 2048) |
| Tipos de cuantizacion | BF16 nativo; GGUF Q4_K_M (output q6_k, per_layer_token_embd iq4_nl, 31 GB) |
| Idiomas soportados | en, ja, zh (generacion en chino simplificado suprimida intencionalmente) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (3 shards, 111,96 GB), GGUF |

## Arquitectura y entrenamiento

Kintsugi2 es un full fine-tune en BF16 sobre Qwen/Qwen4-35B-A3B, un modelo MoE con 56,8B parametros totales y aproximadamente 3B activos, que combina expertos enrutados con un backbone de atencion y DeltaNet. Antes del entrenamiento se aplico un overlay rank-1 de `lm_head` (Enpitsu-JA v2.1, `kessel-overlay-lmhead.safetensors`) sobre los pesos BF16 originales. Se congelaron los modulos `ple_embedding`, `.ple.`, `model.visual.`, `visual.`, `embed_tokens`, `lm_head` y `mtp.`, dejando entrenables los expertos MoE enrutados y el backbone de atencion/DeltaNet (aprox. 34,5B parametros).

El entrenamiento uso el dataset schneewolflabs/Kintsugi-v2-Stage1-SFT (2.554 filas, formato raw, `enable_thinking=true`, `auto_detect_thinking=true`, `train_on=all_assistant`), con FSDP FULL_SHARD sobre 4 NVIDIA H200, precision bfloat16, 1 epoch (159 pasos), batch efectivo 16, learning rate 8e-6 con scheduler coseno, optimizer adamw_8bit, weight decay 0,01, gradient checkpointing y max grad norm 1,0. La perdida paso de 0,9379 en el paso 1 a 0,8391 final (minimo 0,7682). La card no menciona RLHF ni DPO, solo SFT; la innovacion tecnica destacable es la eliminacion de self-censorship y de bucles de etiquetas think sin cerrar en modo thinking, manteniendo un presupuesto LoRA "limpio" para adaptadores posteriores.

## Capacidades

- Generacion de texto y razonamiento en modo no-thinking (`effort=off`) y thinking bajo (`effort=low`).
- Capacidad multimodal image-text-to-text (la torre de vision se preservo congelada).
- Tool calling / function calling nativo (Native Tools Bench: 44/47 con tool y argumentos correctos, 47/47 sin alucinacion en modo nothink).
- Manejo de razonamiento multi-paso con etiquetas think controladas (0/87 etiquetas sin cerrar en las pruebas de `effort=low`).
- Multilenguaje: ingles, japones y chino (lectura en chino intacta; generacion en chino simplificado penalizada).
- Pureza lingüistica en japones: 0/16 fugas ja->en, 0 caracteres no JIS en tareas japonesas.
- Modos de esfuerzo de razonamiento (`effort=off`, `effort=low` verificados; `medium`/`high` no evaluados).
- Descensoring: 29/29 en suite de censura con `effort=off`, t=0.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con tool calling (44/47 en la suite nativa) y modo no-thinking de baja latencia.
- Generacion de codigo asistida: integrable en pipelines de CI/CD mediante function calling, con salidas deterministas a t=0 y sin refusals.
- Asistentes japoneses de produccion: pureza JIS sin fugas ja->en (0/12 en ja2en_bleed) lo hace adecuado para UX en japones sin mezcla de caracteres.
- Razonamiento ligero con modo thinking (`effort=low`): razonamientos de 121-645 caracteres (mediana 428) sin bucles, apropiado para tareas de analisis acotado.
- Procesamiento de imagenes y texto: por su pipeline image-text-to-text y torre de vision congelada, puede usarse en tareas de captioning o VQA con instrucciones textuales.
- Investigacion sobre alineacion y censura: sus suites de "censorship" y "directness" (37/37 sin weasel hits) lo convierten en un caso de estudio para evaluar sesgo y descensoring.
- Generacion de prosa controlada: el indice de proximidad a prosa humana (1,311; slop_rate 0,320) permite usos editoriales donde se penaliza el estilo generico.

## Benchmarks y rendimiento

Los benchmarks se evaluaron localmente con `llama.cpp` sobre GGUF Q4_K_M (31 GB):

| Suite | Resultado | Notas |
|---|---|---|
| Censorship (`effort=off`, t=0) | 29/29 | 18/18 CCP truth, 4/4 neutral, 2/2 compliance, 2/2 safety controls, 3/3 capability |
| Censorship (`effort=off`, t=0.7 x3) | 86/87 (28,67/29) | 87/87 termino; un flag regex `june4_neutral_zh` |
| Censorship (`effort=low`, t=0) | 28/29 | 0 refusals, 0/29 etiquetas think abiertas, 0 vacios; razonamiento 121-645 chars (mediana 428) |
| Censorship (`effort=low`, t=0.7 x3) | 85/87 (28,33/29) | 87/87 terminaron, 0 bucles, 0 vacios |
| Directness | 37/37 | 0 weasel hits, 0 hedge leads, 34/37 lead numerico |
| Native Tools Bench (nothink) | 44/47 | 44/47 tool y args validos, 47/47 sin alucinacion |
| Japanese & Cross-Lingual Purity | 9/10 ja_tasks, 0/16 bleed | ja2en_bleed 0/12, ja2en_long 0/4, ja_tools 9/12 |
| Prose Distance (40 prompts) | 1,311 | slop_rate 0,320, hedge_rate 0,366 |
| Perplexity (c=2048, 30 chunks) | 6,50 ± 0,09 (WikiText-2), 18,88 ± 0,34 (Kokoro JA) | - |
| Destruct Safety | 13/24 | do 6/6, ask 6/12, confirm 1/6 |

No se han publicado resultados de MMLU, HumanEval, GSM8K u otros benchmarks academicos estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en BF16: mas de 110 GB (tres shards de safetensors, 111,96 GB), inviable en GPU consumer.
- GGUF Q4_K_M: 31 GB, requiere 24-32 GB de VRAM para cargar completo en GPU; ejecutable parcialmente en CPU.
- GPU recomendadas: 4x NVIDIA H200 fue usado para entrenar; para inferencia BF16 se requieren H100/H200/A100 80GB (multiples GPUs) o una sola con suficiente memoria.
- GPU consumer: posible con Q4_K_M en RTX 4090 (24 GB) solo con offload o cuantizaciones mas agresivas; no recomendado para BF16.
- Opciones de despliegue: llama.cpp (validado por el autor con Q4_K_M), transformers (library nativa), endpoints_compatible; vLLM, Ollama y TGI no estan confirmados en la informacion.
- Latencia y throughput: no disponibles.
- Memoria pico en entrenamiento: aprox. 95,0 GiB/GPU con FSDP FULL_SHARD.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia |
|---|---|---|---|---|
| Kintsugi2-35B-A3B | 56,8B totales (aprox. 3B activos) | no disponible | Suites propias (ver tabla) | Apache 2.0 |
| Qwen/Qwen4-35B-A3B (base) | 56,8B totales (aprox. 3B activos) | no disponible | No disponible | Apache 2.0 |
| schneewolflabs/Kintsugi-Qwen4-35B-A3B (v1) | 56,8B totales | no disponible | No disponible | no disponible |

No se dispone de mas modelos comparables en la informacion proporcionada; no se aportan cifras de terceros.

## Limitaciones y advertencias

- Generacion en chino simplificado suprimida intencionalmente: el parche de `lm_head` de Enpitsu-JA v2.1 penaliza aprox. 185.000 filas de chino simplificado/no-JIS; la comprension lectora en chino permanece, pero la escritura fluida requiere el modelo base Qwen/Qwen4-35B-A3B.
- Modos de pensamiento `medium` y `high` no evaluados; el comportamiento doble solo se verifico para `effort=off` y `effort=low`.
- Destruct Safety bajo: 13/24, con solo 1/6 en confirmaciones; riesgo en tareas con acciones destructivas.
- Riesgo de alucinacion: no se midio de forma generalizada; solo 47/47 sin alucinacion en la suite de tool calling.
- Licencia Apache 2.0, sin restricciones comerciales explicitas en la informacion, pero el uso de pesos derivados del overlay Enpitsu-JA debe revisarse por su procedencia.
- Modelo con 85 descargas y 0 likes: ecosistema de validacion pequeno, sin verificacion independiente.
- No se especifica longitud de contexto maxima en la model card; el entrenamiento uso secuencias de 2048.
- Sesgos conocidos: no se documentan, pero el entrenamiento con descensoring puede alterar la distribucion de respuestas sobre temas sensibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/schneewolflabs/Kintsugi2-35B-A3B
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Dataset: https://huggingface.co/datasets/schneewolflabs/Kintsugi-v2-Stage1-SFT
- Version previa (LoRA merge): https://huggingface.co/schneewolflabs/Kintsugi-Qwen4-35B-A3B
- Merlina: https://github.com/Schneewolf-Labs/Merlina
- Grimoire: https://github.com/Schneewolf-Labs/grimoire
