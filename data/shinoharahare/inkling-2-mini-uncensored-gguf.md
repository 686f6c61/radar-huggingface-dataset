# ShinoharaHare/Inkling-2-Mini-Uncensored-GGUF

## Resumen

Inkling-2-Mini-Uncensored-GGUF es una coleccion de cuantizaciones GGUF del modelo OpenUncensored/Inkling-2-Mini-Uncensored, publicada por ShinoharaHare. El modelo subyacente es una variante "abliterated" (sin censura) de thinkingmachines/Inkling-2-Mini, un transformer con arquitectura MoE y controladores de bucle ("looped transformer") de 26.070 millones de parametros totales y 3.400 millones activos, con 24 capas y 128 expertos con enrutamiento top-8.

El modelo base ha sido modificado mediante abliteration, un proceso que elimina las direcciones de rechazo en las proyecciones de salida de atencion (20 tensores en total), lo que reduce las negativas del modelo a responder ciertas peticiones. Esta version GGUF es solo texto: la torre de vision y la cabeza MTP/DSpark no se incluyen porque `convert_hf_to_gguf.py` las descarta para esta arquitectura.

La relevancia de esta ficha radica en que el autor ha realizado una asignacion de cuantizacion personalizada (no los presets estandar de `llama-quantize`) siguiendo el layout dinamico de Unsloth, con una sustitucion forzada: los expertos enrutados vienen en NVFP4 y se reescriben como IQ4_NL. Segun las mediciones del autor, esta asignacion reduce la divergencia KL entre un 7% y un 28% frente a alternativas del mismo tamano. El modelo requiere llama.cpp b12600 o superior.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con controladores de bucle ("inkling2_loop"), 24 capas, 128 expertos top-8 |
| Parametros totales | 26.070.385.152 (26,07B) |
| Parametros activos | 3,4B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_XXS (3,575 bits/peso) y Q3_K_M (4,179 bits/peso); asignacion por tensor con IQ4_NL, Q8_0 y F32 |
| Idiomas soportados | no disponible (la model card menciona corpus de evaluacion en en, zh y ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 24 capas, 128 expertos y enrutamiento top-8, con 26,07B de parametros totales y 3,4B activos por token. Incorpora controladores de bucle que se ejecutan tres veces por token y se aplican mediante compuerta `tanh` antes de multiplicar el flujo residual. La variante "Uncensored" se obtuvo por abliteration: se modificaron unicamente las 20 proyecciones de salida de atencion, dejando intactos los tensores de expertos, enrutador y bucle.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. La cuantizacion se genero con llama.cpp en el commit `244640b7f` y una importance matrix calculada sobre los pesos BF16 sin modificar de thinkingmachines/Inkling-2-Mini (4,76M tokens, 27.873 chunks, 392 tensores), publicada por AtomicChat. La asignacion por tensor sigue el layout dinamico de Unsloth con un cambio: los expertos enrutados, que vienen en NVFP4, se escriben como IQ4_NL (4,5 bits/peso) porque NVFP4 no se puede reproducir desde un intermedio F16. Los controladores de bucle se mantienen en F32 (0,11 GiB) porque `tensor_allows_quantization()` lo fuerza para esta arquitectura.

## Capacidades

- Generacion de texto conversacional en modo texto unicamente (sin vision ni audio).
- Razonamiento multi-paso gracias a los controladores de bucle que iteran tres veces por token.
- Capacidades multilingues parcialmente documentadas: la evaluacion de cuantizacion cubre corpus en ingles, chino y japones.
- Modo sin censura: la abliteration reduce las negativas a responder peticiones que el modelo base rechazaria.
- Compatible con plantillas Jinja mediante el flag `--jinja` en llama.cpp (obligatorio para esta arquitectura).
- No se documenta soporte explicito de tool calling ni function calling en la informacion disponible.
- No se documenta soporte de agentes ni de modo "thinking" explicito.

## Casos de uso

- Generacion de texto creativo sin restricciones: el modelo, al estar abliterated, es adecuado para ficcion, guiones o narrativa donde el modelo base aplicaria filtros de rechazo.
- Experimentacion en investigacion sobre alineacion y censura: permite estudiar el efecto de la abliteration sobre las respuestas en un MoE de 26B con solo 3,4B activos, con un coste de inferencia reducido.
- Despliegue en hardware de consumo: la cuantizacion IQ3_XXS ocupa 10,86 GiB y la Q3_K_M 12,70 GiB, lo que permite ejecucion en GPU consumer de 12-16 GB con `-ngl 99`.
- Evaluacion de tecnicas de cuantizacion: el repo incluye mediciones de KLD por idioma que sirven como referencia para comparar asignaciones por tensor en arquitecturas MoE con expertos en NVFP4.
- Prototipado de asistentes conversacionales locales: con llama.cpp y `--jinja`, se puede levantar un servidor local compatible con endpoints para pruebas de对话 multi-turno.
- Analisis de divergencia KL en modelos multilingues: los corpus de evaluacion en en/zh/ja permiten validar el impacto de la cuantizacion en distintos idiomas antes de desplegar en produccion.

## Benchmarks y rendimiento

El autor publica mediciones de divergencia KL (menor es mejor) frente a su propia conversion F16 del mismo checkpoint, sobre tres corpus retenidos (41 chunks x 512 tokens cada uno), con `llama-perplexity --kl-divergence`:

| Archivo | GiB | bits/peso | en | zh | ja | media |
|---|---:|---:|---:|---:|---:|---:|
| Este repo, Q3_K_M | 12,70 | 4,179 | 0,0221 | 0,0247 | 0,0293 | 0,0254 |
| unsloth UD-Q3_K_XL | 12,68 | no disponible | 0,0299 | 0,0348 | 0,0406 | 0,0351 |
| AtomicChat AD-IQ3_S | 12,41 | no disponible | 0,0353 | 0,0392 | 0,0450 | 0,0398 |
| IsValorum APEX-I MiniPlus | 12,09 | no disponible | 0,0429 | 0,0475 | 0,0560 | 0,0488 |
| Este repo, IQ3_XXS | 10,86 | 3,575 | 0,0389 | 0,0422 | 0,0511 | 0,0441 |
| unsloth UD-IQ3_XXS | 10,85 | no disponible | 0,0428 | 0,0456 | 0,0538 | 0,0474 |
| ISTA-DASLab GSQ-RCO IQ3_S | 10,63 | no disponible | 0,0538 | 0,0650 | 0,0885 | 0,0691 |

El autor advierte que cada corpus es de solo ~21k tokens, suficiente para separar diferencias del 10-28% pero no del 1-2%, y que la perplejidad y la KLD discrepan en estos archivos (el build Q3_K_M tiene mayor PPL que F16 pero menor KLD), por lo que recomienda usar KLD como metrica. No se publican resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 10,86 GiB para IQ3_XXS y 12,70 GiB para Q3_K_M (tamano de archivo; anadir overhead de contexto y KV cache).
- GPU recomendadas: RTX 4090 (24 GB), RTX 4080 (16 GB), RTX 4070 Ti Super (16 GB), A100/H100 para despliegues de mayor concurrencia.
- Cabe en GPU consumer de 12-16 GB con `-ngl 99` y contexto moderado; en 12 GB conviene IQ3_XXS.
- Opciones de despliegue: llama.cpp (b12600 o superior, obligatorio por el soporte de `inkling2_loop`); llama-cli, llama-server y cualquier frontend compatible con GGUF.
- El flag `--jinja` es obligatorio: la busqueda de plantilla integrada no reconoce la plantilla de esta arquitectura y falla sin el.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | KLD media (Q3) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este repo (Inkling-2-Mini-Uncensored) | 26,07B | 3,4B | no disponible | 0,0254 (Q3_K_M) / 0,0441 (IQ3_XXS) | Apache-2.0 | GGUF en HF |
| unsloth UD-Q3_K_XL / UD-IQ3_XXS | 26,07B (mismo base) | 3,4B | no disponible | 0,0351 / 0,0474 | Apache-2.0 | GGUF en HF |
| AtomicChat AD-IQ3_S | 26,07B (mismo base) | 3,4B | no disponible | 0,0398 | Apache-2.0 | GGUF en HF |
| IsValorum APEX-I MiniPlus | 26,07B (mismo base) | 3,4B | no disponible | 0,0488 | Apache-2.0 | GGUF en HF |
| ISTA-DASLab GSQ-RCO IQ3_S | 26,07B (mismo base) | 3,4B | no disponible | 0,0691 | Apache-2.0 | GGUF en HF |

Todas las alternativas comparadas son cuantizaciones del mismo checkpoint base, por lo que la comparacion se centra en la calidad de la cuantizacion (KLD) y no en capacidades del modelo. No se dispone de comparacion con modelos de otros desarrolladores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de direcciones de rechazo puede aumentar la probabilidad de generar contenido danino, ofensivo o inexacto; requiere filtros externos si se despliega en produccion orientada al publico.
- Solo texto: la torre de vision y la cabeza MTP/DSpark no estan incluidas en esta conversion GGUF.
- Sin datos publicos de benchmarks estandar (MMLU, HumanEval, GSM8K); el unico dato de calidad es la KLD de cuantizacion, que no mide capacidad del modelo.
- Las mediciones de KLD se basan en corpus de ~21k tokens por idioma, insuficientes para resolver diferencias inferiores al 1-2%.
- Perplejidad y KLD discrepan en estos archivos; no usar PPL como unico criterio de seleccion.
- Requiere llama.cpp b12600 o superior y el flag `--jinja`; versiones anteriores no cargaran la arquitectura `inkling2_loop`.
- Licencia Apache-2.0 heredada del modelo base: permite uso comercial, pero la abliteration puede contravenir las politicas de uso del modelo original de thinkingmachines; verificar terminos del modelo base antes de desplegar.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- Idiomas soportados no declarados oficialmente; la evaluacion cubre en, zh y ja, pero no se garantiza cobertura de otros idiomas.
- El repo tiene 0 likes y 754 descargas en el momento de la consulta; no hay validacion comunitaria independiente de los resultados del autor.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/ShinoharaHare/Inkling-2-Mini-Uncensored-GGUF
- Modelo base (Uncensored): https://huggingface.co/OpenUncensored/Inkling-2-Mini-Uncensored
- Modelo original (thinkingmachines): https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset de importance matrix (AtomicChat): https://huggingface.co/datasets/AtomicChat/Inkling-2-Mini-GGUF-metrics/
- llama.cpp: https://github.com/ggml-org/llama.cpp
