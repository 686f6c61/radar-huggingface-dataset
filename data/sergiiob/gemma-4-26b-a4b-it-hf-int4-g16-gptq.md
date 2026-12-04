# SergiioB/gemma-4-26B-A4B-it-HF-INT4-G16-GPTQ

## Resumen

Este repositorio contiene una cuantización GPTQ de tipo W4A16 (y modo mixto W4A8/W4A16 en inferencia) del modelo `google/gemma-4-26B-A4B-it`, un transformer de tipo mezcla de expertos (MoE) con 26B parámetros totales y aproximadamente 4B activos por token. Lo publica el usuario SergiioB con el objetivo específico de habilitar la inferencia del modelo en hardware Intel Arc (XPU), en concreto sobre una GPU Intel Arc Pro B70 de 32 GB, mediante un fork propio de vLLM (`vllm-hf-int4-g16-xpu`). No es un modelo nuevo, sino un artefacto de cuantización reproducible y verificado byte a byte.

La relevancia de esta ficha reside en que documenta un formato de cuantización poco habitual (`hf_int4_g16`), que empaqueta 8 pesos INT4 en cada `int32` (`q_pack`), lo que provoca que el contador de parámetros del Hub muestre solo ~7B elementos físicos aunque el checkpoint contenga los 26B lógicos del modelo base. El autor incluye métricas de calidad frente a BF16, comparativas contra cuantización RTN, pruebas de paridad entre inferencia servida y offline, y cifras de rendimiento medidas en hardware concreto.

El checkpoint se calibró con GPTQ de Hessiana completa secuencial sobre un corpus envuelto en plantilla de chat, cuantizando las 205 capas densas y las 11.520 matrices de expertos enrutados, mientras que embeddings, routers, normas y `layer_scalar` se mantienen en BF16. La licencia es la Gemma License de Google, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), modelo base Gemma-4-26B-A4B-it |
| Parametros totales | 26B lógicos (4B activos); el repo safetensors reporta 4.782.254.926 elementos físicos por el empaquetado INT4 |
| Parametros activos | ~4B por token (modelo base A4B) |
| Longitud de contexto | 32.768 tokens (configurado en el comando de servicio; contexto nativo del base no disponible) |
| Tipos de cuantizacion | GPTQ W4A16 (expertos) y modo mixto `auto` con densas W4A8; formato `hf_int4_g16` (8x INT4 por int32) |
| Idiomas soportados | no disponible (heredados del modelo base Gemma-4) |
| Licencia | Gemma License (Google) |
| Formato de pesos | safetensors (empaquetado INT4 + BF16 para no cuantizados) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con enrutamiento por token: 26B parámetros totales de los que aproximadamente 4B se activan por paso. Esta cuantización cuantiza las 205 capas lineales densas y las 11.520 matrices de expertos enrutados (con Hadamard de 128 y 64 dimensiones aplicadas), dejando en BF16 los embeddings, routers, normas y `layer_scalar`. El proceso emplea GPTQ de Hessiana completa secuencial (`full_h_uncentered_gptq_v1`) con calibración sobre un corpus envuelto en plantilla de chat, con `eval_start_pos = 19` y `--min-expert-tokens auto = 2816`.

El autor publica una verificación de integridad del checkpoint: 35.923 de 35.923 payloads de tensores y 10 de 10 ficheros no-peso coinciden bit a bit con el manifiesto SHA256. No se dispone de información sobre el dataset de entrenamiento original del modelo base, número de tokens ni si hubo RLHF/DPO; esos datos corresponden a la model card de `google/gemma-4-26B-A4B-it`, no incluida aquí.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno (el modelo base es una variante `-it`, instruction-tuned).
- Generación de código: la batería de calidad incluye pruebas de código (2/2 superadas) y perplejidad específica sobre corpus de código.
- Tool calling / function calling: soportado mediante `--enable-auto-tool-choice --tool-call-parser gemma4` en vLLM; la batería reporta 7/12 en pruebas de herramientas.
- Razonamiento multi-paso y agentes: el modo `auto` y el soporte de tool calling permiten flujos agénticos, aunque con reservas (ver limitaciones).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de Gemma-4-26B-A4B en hardware Intel Arc: el caso principal. Permite servir el modelo en una única GPU Arc Pro B70 de 32 GB con vLLM XPU, algo inviable en BF16 por tamaño.
- Atención al cliente multi-turno: con 32.768 tokens de contexto configurados y plantilla de chat, el modelo puede mantener conversaciones largas con historial extenso; la batería reporta 3/3 en pruebas multiturno.
- Asistentes con tool calling: integración en pipelines que requieran llamadas a funciones (APIs, bases de datos) mediante el parser `gemma4` de vLLM, adecuado para agentes de automatización.
- Generación de código en producción: la perplejidad en código (12,15 offline, 12,25 servido) es prácticamente idéntica a BF16 (12,17), lo que permite usar la cuantización en tareas de código sin degradación medible en esa métrica.
- Evaluación comparativa de cuantizaciones: el checkpoint sirve como referencia reproducible para medir deriva KL y perplejidad frente a BF16 y RTN en arquitecturas MoE.
- Investigación en formatos de cuantización empaquetada: útil para estudiar el formato `hf_int4_g16` y su integración con vLLM XPU en entornos de investigación de hardware.
- Prototipado en estaciones de trabajo con GPU Intel: para equipos que ya dispongan de Arc Pro B70 y quieran validar cargas de trabajo LLM sin adquirir GPUs NVIDIA.

## Benchmarks y rendimiento

Calidad frente a BF16 (offline, causal, con plantilla de chat):

| Variante | WT2 KL | WT2 PPL | WT2 top-1 | Code KL | Code PPL | Code top-1 | OOD Chat KL | OOD Chat PPL |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| BF16 referencia | 0,0000 | 25,49 | 100,00% | 0,0000 | 12,17 | 100,00% | 0,0000 | 1222,45 |
| RTN W4A16 | 0,1438 | 26,01 | 88,49% | 0,1863 | 12,94 | 88,79% | 1,3569 | 965,51 |
| V2 GPTQ W4A16 | 0,0451 | 24,86 | 93,61% | 0,0555 | 12,15 | 94,07% | 0,4136 | 1109,70 |
| V2 GPTQ AUTO (servido) | 0,0460 | 24,90 | 93,61% | 0,0561 | 12,16 | 94,02% | 0,4512 | 1134,73 |

Frente a RTN, el modo `V2_GPTQ_AUTO` reduce la deriva KL un 68,0% (WT2), 69,9% (Code) y 66,7% (OOD Chat). Paridad servido vs offline: WT2 24,7174 vs 24,9014 (0,739%), Code 12,2540 vs 12,1614 (0,761%), gate PASS con tolerancia del 1,0%.

Batería determinista de 26 ítems (greedy, seed 4242): 20/26 (code 2/2, exact 4/5, logprob 4/4, multiturn 3/3, tool 7/12). La misma sesión con RTN obtuvo 17/26.

Rendimiento en una Intel Arc Pro B70 (32 GB, 230 W, `--kv-cache-dtype auto`, sampling temperature 1.0, top_p 0.95, top_k 64, 256 tokens de salida, medianas de n=3):

| Tokens de prompt | Decode tok/s | TTFT | Prefill tok/s |
|---:|---:|---:|---:|
| 71 | 86,04 | 0,069 s | 1030,6 |
| 7.271 | 58,24 | 11,91 s | 610,4 |
| 28.766 | 40,49 | 152,30 s | 188,9 |

## Requisitos de hardware

- VRAM estimada: el checkpoint ocupa 15,8 GB en disco; en inferencia se midió sobre una GPU de 32 GB con `--gpu-memory-utilization 0.90`, por lo que el consumo efectivo ronda los 28-29 GB incluyendo KV cache y overhead.
- GPU recomendadas: Intel Arc Pro B70 (32 GB), única configuración validada. Otras GPUs Intel Arc XPU no están documentadas; GPUs NVIDIA no están soportadas por este fork.
- Cabe en consumer GPU: no hay validación en GPUs de consumo; el requisito de 32 GB y el soporte exclusivo XPU lo limitan a hardware profesional Intel.
- Opciones de despliegue: exclusivamente `vllm-hf-int4-g16-xpu` v0.4.1 sobre vLLM XPU stock, con `--tensor-parallel-size 1` (el fork rechaza MoE con TP > 1). No es compatible con llama.cpp, Ollama ni TGI.
- Latencia y throughput: TTFT de 0,069 s a 71 tokens de prompt y 152,30 s a 28.766 tokens; decode de 86,04 a 40,49 tok/s según longitud de contexto. Importante: usar `--kv-cache-dtype auto`, no `fp8` (con fp8 el decode a 8K cae de 58,2 a 24,2 tok/s).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Gemma-4-26B-A4B INT4 GPTQ) | 26B (4B activos) | 32.768 configurado | Gemma | vLLM XPU únicamente | Cuantización W4A16/mixta, calibrada con GPTQ |
| google/gemma-4-26B-A4B-it (BF16) | 26B (4B activos) | no disponible | Gemma | vLLM, TGI, etc. | Referencia de calidad; requiere ~52 GB en BF16 |
| Gemma-4-26B-A4B RTN W4A16 | 26B (4B activos) | no disponible | Gemma | vLLM XPU | Peor calidad: 17/26 en batería vs 20/26 |
| Otras cuantizaciones INT4 del mismo base | 26B (4B activos) | no disponible | Gemma | según formato | No disponibles en la información proporcionada |

No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) para comparar con modelos de la misma categoría; las métricas publicadas son de deriva KL, perplejidad y una batería interna de 26 ítems.

## Limitaciones y advertencias

- El contador de parámetros del Hub muestra ~7B elementos físicos por el empaquetado INT4; no confundir con el tamaño lógico de 26B.
- Solo funciona con el fork `vllm-hf-int4-g16-xpu` v0.4.1 sobre vLLM XPU; no es portable a otros runtimes ni a GPUs NVIDIA.
- No soporta tensor parallelism para MoE (TP > 1 rechazado), lo que limita el escalado a una sola GPU.
- El rendimiento en tool calling es el punto más débil de la batería (7/12); revisar antes de usar en agentes críticos.
- La perplejidad OOD Chat servida (1134,73) difiere de BF16 (1222,45) y de RTN (965,51); la calibración no reproduce exactamente el comportamiento fuera de distribución.
- Riesgo de alucinación y sesgos: heredados del modelo base; no se documentan mitigaciones específicas en esta cuantización.
- Idiomas soportados no documentados en el repo; consultar la model card del base.
- Licencia Gemma: restricciones de uso comercial según los términos de Google; revisar antes de desplegar en producción.
- Solo 34 descargas y 0 likes en el momento de la consulta; el checkpoint es reciente (diciembre de 2026) y con poca validación comunitaria.
- El autor advierte explícitamente de no usar `--kv-cache-dtype fp8` por la caída de rendimiento observada.

## Enlaces

- Hugging Face: https://huggingface.co/SergiioB/gemma-4-26B-A4B-it-HF-INT4-G16-GPTQ
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Fork de vLLM: https://github.com/SergiioB/vllm-hf-int4-g16-xpu
- Receipts de benchmarks: https://github.com/SergiioB/intel-arc-pro-b70-inference-cookbook/tree/master/results/gemma4-26b-a4b/hf-int4-g16-v2-20261201
- Imagen Docker de vLLM XPU: vllm/vllm-openai-xpu:v0.31.0 (referenciada en la model card)
