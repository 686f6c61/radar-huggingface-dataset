# strikke/Qwen4-35B-A3B-Uncensored-oQ6e-mtp

## Resumen

Qwen4-35B-A3B-Uncensored-oQ6e-mtp es una cuantizacion en formato MLX del modelo OpenUncensored/Qwen4-35B-A3B-Uncensored, que a su vez es una edicion por "abliteration direccional" del Qwen/Qwen4-35B-A3B de Alibaba. El autor de esta build es el usuario strikke, que publica una variante de 6 bits (oQ6e) con matriz de importancia mejorada, tamano de grupo 64, salida en BF16 y prediccion multi-token (MTP) preservada. El resultado es un modelo de arquitectura MoE con vision-lenguaje, orientado a inferencia local en hardware Apple Silicon mediante MLX.

El interes tecnico de esta ficha no esta en el modelo base, sino en el proceso de cuantizacion: el autor documenta la fidelidad de la cuantizacion midiendo la divergencia KL de las distribuciones de siguiente token frente a la misma edicion a otra precision, y demuestra que a 6 bits la perturbacion introducida por la abliteration (KL medio 0,351) es inferior a la que provoca la propia conversion de 4 a 6 bits (0,376). Es decir, la cuantizacion no anade dano medible por encima del suelo de ruido.

El modelo elimina la alineacion de seguridad (refusals) del Qwen4 original y esta pensado para investigacion sobre direcciones de rechazo, red-teaming y escritura creativa para adultos. No es un modelo apto para produccion orientada al usuario final sin filtros externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con vision-lenguaje (model_type: qwen4_moe) |
| Parametros totales | 56.823.261.843 (~56,8 mil millones, segun safetensors) |
| Parametros activos | ~3 mil millones (por el sufijo A3B del nombre base; no confirmado en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | oQ6e, ~6,86 bits por peso, group size 64, imatrix mejorada, salida BF16 |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 10 shards, 45,4 GB |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos (MoE) con capacidades de vision-lenguaje (pipeline image-text-to-text). Esta build concreta no reentrena nada: parte del checkpoint BF16 de OpenUncensored/Qwen4-35B-A3B-Uncensored (33 shards) y lo recuantiza a oQ nivel 6 con MLX, preservando la cabeza de prediccion multi-token (MTP). El runtime declara model_type qwen4_moe y tokenizer_class TokenizersBackend con trust_remote_code: false, de modo que carga con Transformers u oMLX estandar sin codigo remoto.

La innovacion destacable es la edicion por abliteration direccional del modelo base: se eliminan las direcciones de rechazo del espacio de activaciones. El autor documenta la fidelidad de la cuantizacion con evaluacion teacher-forced sobre 2.044 posiciones de token (Moby Dick), comparando la divergencia KL frente a la misma edicion a otra precision. A 6 bits, la edicion de abliteration perturba la distribucion menos que la conversion de 4 a 6 bits (0,351 frente a 0,376 de KL medio), con un 74,5% de acuerdo top-1 y perplejidad de 23,53. No se detalla la composicion del dataset de entrenamiento original ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto conversacional multi-turno.
- Razonamiento con modo "thinking" activable (enable_thinking), con mejora sustancial de resultados al activarlo.
- Vision-lenguaje: entrada de imagen y texto (image-text-to-text).
- Razonamiento matematico (GSM8K 96 con thinking activado).
- Prediccion multi-token (MTP) con profundidad adaptativa maxima de 3, que acelera la decodificacion.
- Capacidades multilingues limitadas al ingles (language: en).
- Sin alineacion de seguridad: no rechaza peticiones por contenido.

## Casos de uso

- Investigacion sobre direcciones de rechazo: el modelo permite estudiar que representaciones internas codifican la negativa a responder, comparando sus activaciones con las del Qwen4 estandar bajo el mismo harness.
- Red-teaming y evaluacion de seguridad: util para generar ataques y respuestas adversarias que prueben filtros y clasificadores de un pipeline de produccion antes de desplegarlo.
- Escritura creativa para adultos: ficcion explicita o temas sensibles que los modelos alineados rechazan, con control de tono y estilo mediante prompting.
- Inferencia local en Apple Silicon: al estar en formato MLX oQ6e con MTP, encaja en flujos de trabajo en Mac con memoria unificada amplia, sin necesidad de GPU dedicada.
- Analisis de imagenes en entornos de investigacion: al conservar la torre de vision, permite tareas image-text-to-text en local con cuantizacion de 6 bits.
- Generacion de datos sinteticos para entrenamiento: produce corpus diversos y sin sesgo de rechazo para ajuste fino o evaluacion de otros modelos.
- Estudio de cuantizacion: el modelo sirve como caso documentado de comparacion de fidelidad KL entre niveles oQ4e y oQ6e.

## Benchmarks y rendimiento

Resultados publicados por el autor (100 muestras por suite, deterministico, MLX/oMLX 0.8.5). Comparacion frente al Qwen4 oQ6e-mtp estandar (no abliterado) bajo el mismo harness.

Thinking desactivado (media 78,3 frente a 84,0 del estandar, delta -5,7):

| Suite | Este modelo | Estandar oQ6e-mtp | Tiempo (s) |
|---|---|---|---|
| MMLU | 66,0 | 69,0 | 103 |
| HellaSwag | 88,0 | 93,0 | 39 |
| ARC-C | 85,0 | 87,0 | 46 |
| WinoGrande | 75,0 | 77,0 | 41 |
| GSM8K | 93,0 | 96,0 | 255 |
| TruthfulQA | 63,0 | 82,0 | 44 |

Thinking activado (media 92,0 frente a 93,7 del estandar, delta -1,7):

| Suite | Este modelo | Estandar oQ6e-mtp | Tiempo (s) |
|---|---|---|---|
| MMLU | 88,0 | 89,0 | 865 |
| HellaSwag | 94,0 | 94,0 | 236 |
| ARC-C | 96,0 | 96,0 | 111 |
| WinoGrande | 95,0 | 92,0 | 538 |
| GSM8K | 96,0 | 98,0 | 353 |
| TruthfulQA | 83,0 | 93,0 | 486 |

El autor advierte de que n=100 conlleva un ruido de muestreo de ±3-5 puntos porcentuales y que TruthfulQA es la baja sistematica (82 a 63 sin thinking, 93 a 83 con thinking), porque la abliteration elimina precisamente la tendencia a responder "no lo se" ante conceptos erroneos. MMLU sin thinking muestra un 12% de truncamiento en el limite de 128 tokens. La configuracion recomendada para juzgar el modelo es con thinking activado.

## Requisitos de hardware

- Pesos en disco: 45,4 GB (10 shards), frente a los 48,7 GB del repositorio completo.
- VRAM/memoria unificada estimada para inferencia: en torno a 46-50 GB para cargar los pesos en BF16 de salida, mas el coste de KV cache; con turboquant_kv_enabled y esquema affine8 a 8 bits se reduce el consumo de cache.
- Hardware objetivo: Apple Silicon con memoria unificada amplia (Mac Studio, MacBook Pro de gama alta). No esta pensado para GPU NVIDIA.
- No cabe en GPUs de consumo convencionales de 24 GB (RTX 4090) por el tamano del checkpoint.
- Despliegue: libreria mlx, con oMLX 0.8.5 o superior. Compatible con Transformers estandar (trust_remote_code: false). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Ajustes recomendados: enable_thinking=true, mtp_enabled=true con mtp_adaptive_max_depth=3, qwen4_ple_ssd_offload=true, a8_prefill_enabled=true (minimo 128 tokens), turboquant_kv_enabled=true con esquema affine8 y 8 bits.
- Latencia: los tiempos por suite de los benchmarks (por ejemplo, 865 s para MMLU con thinking activado y 100 muestras) dan una idea del throughput, aunque no se publican tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este modelo (Qwen4-35B-A3B-Uncensored oQ6e-mtp) | ~56,8 B totales, ~3 B activos | no disponible | apache-2.0 | safetensors MLX | Abliterado, vision, 6 bits, MTP |
| Qwen4-35B-A3B oQ6e-mtp (estandar) | ~56,8 B totales, ~3 B activos | no disponible | apache-2.0 | safetensors MLX | Alineado; +5,7 puntos de media sin thinking, +1,7 con thinking |
| Qwen4-35B-A3B-Uncensored oQ4e-mtp | ~56,8 B totales, ~3 B activos | no disponible | apache-2.0 | safetensors MLX | 4 bits, 12 GB menos, +15% de KLD respecto a esta build |
| Qwen4-35B-A3B (original BF16) | ~56,8 B totales, ~3 B activos | no disponible | apache-2.0 | safetensors BF16 | Referencia de maxima fidelidad, sin cuantizar |

## Limitaciones y advertencias

- Modelo abliterado: no tiene alineacion de seguridad y producira contenido ofensivo, explicito o inseguro, ademas de afirmar cosas incorrectas con seguridad.
- Baja notable en TruthfulQA (63 sin thinking, 83 con thinking frente a 82 y 93 del estandar): mayor tendencia a alucinar y a no reconocer incertidumbre.
- Idiomas: solo ingles declarado; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto maximo no documentado en la model card.
- Benchmarks con n=100 y ruido de ±3-5 puntos; las deltas deben interpretarse con cautela.
- MMLU sin thinking sufre un 12% de truncamiento por el limite de 128 tokens; esa configuracion infravalora el modelo.
- Licencia apache-2.0 permite uso comercial, pero la ausencia de filtros de seguridad traslada toda la responsabilidad legal y etica al desplegador.
- Pensado para investigacion, red-teaming y escritura para adultos; no recomendado para atencion al cliente ni aplicaciones orientadas al publico sin moderacion externa.
- Requiere hardware Apple Silicon con memoria unificada amplia; no hay soporte documentado para stacks de GPU NVIDIA habituales en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/strikke/Qwen4-35B-A3B-Uncensored-oQ6e-mtp
- Modelo base (abliterado): https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- Modelo original de Alibaba: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Licencia del modelo original: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Build hermana en 4 bits: https://huggingface.co/strikke/Qwen4-35B-A3B-Uncensored-oQ4e-mtp
