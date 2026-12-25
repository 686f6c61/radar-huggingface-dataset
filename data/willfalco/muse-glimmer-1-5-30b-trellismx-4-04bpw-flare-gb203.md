# willfalco/Muse-Glimmer-1.5-30B-TrellisMX-4.04bpw-FLARE-gb203

## Resumen

Muse-Glimmer-1.5-30B-TrellisMX-4.04bpw-FLARE-gb203 es una exportación cuantizada y empaquetada para el runtime Hyperflare (Flare) del modelo multimodal `meta-models/Muse-Glimmer-1.5-30B`, publicada por el usuario willfalco. El modelo base es un vision-language de 29,6B parámetros con un decodificador de 52 capas y un codificador de visión de 50 capas, orientado a tareas image-text-to-text en inglés.

La ficha resuelve un problema muy concreto de despliegue: servir un multimodal de ~30B en dos GPUs consumer de 16 GB con arquitectura NVIDIA Blackwell GB203 (RTX 5070 Ti o RTX 5080, `sm_120`). Para ello aplica cuantización TrellisMX P8 `k4` con CSF inline sin pérdidas sobre las MLPs densas (4,036 bits por peso efectivos en 20,73B parámetros de MLP), MXFP8 `[1, 32]` en proyecciones de atención, `lm_head` y codificador de visión, y mantiene `embed_tokens` en BF16, con un total de 5,69 bpw sobre el modelo completo.

Es relevante ahora porque demuestra que un modelo de ~30B con ventana de 1M tokens y visión completa puede caber en dos GPUs de 16 GB con un presupuesto de KV cache en FP8 de 3,1 GiB, usando decodificación especulativa DFlash-2 de 15 tokens y sin necesidad de un fork de Flare: funciona sobre Flare v0.7.11 stock. No obstante, es un paquete exclusivo de ese runtime: Transformers, vLLM, SGLang y llama.cpp no pueden cargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (decodificador de 52 capas + codificador de vision de 50 capas) |
| Parametros totales | 29,6B (modelo multimodal completo); 20,73B en MLPs densas |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 1.048.576 tokens (1M); chunk de prefill de 2.048 tokens; ventana de características de visión de 16.384 con 1 slot |
| Tipos de cuantizacion | TrellisMX P8 `k4` + CSF inline (4,036 bpw efectivos en MLPs); MXFP8 `[1, 32]` en atención, `lm_head` y visión; BF16 en `embed_tokens`; 5,69 bpw totales; KV cache FP8 |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en paquete de runtime Flare (116 archivos core, 24,16 GiB / 25,94 GB) |
| Modelo base | meta-models/Muse-Glimmer-1.5-30B (y drafter Muse-Glimmer-1.5-30B-NVFP4-assistant) |
| Biblioteca / runtime | Flare (`hyperflare`) v0.7.11+ |
| Perfil de despliegue | `gb203-tp2`: TP=2, `sm_120`, 2× 16 GB (RTX 5070 Ti / RTX 5080) |
| Decodificacion especulativa | DFlash-2, drafter de 15 tokens |
| Concurrencia | Hasta 4 peticiones simultáneas; 39 CUDA graphs por rank (78 en total) |

## Arquitectura y entrenamiento

El modelo base es un transformer multimodal con decodificador de 52 capas y codificador de visión de 50 capas que procesa imagen y texto conjuntamente (`image-text-to-text`). La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si se aplicaron RLHF o DPO; esos datos figuran como no disponibles. Sí se menciona que la variante NVFP4 del modelo base es un checkpoint QAD (quantization-aware distillation) de Meta, lo que indica que el original se entrenó o destiló con conciencia de cuantización.

La innovación de esta ficha es el empaquetado de cuantización, no el entrenamiento. Las MLPs densas del decodificador usan TrellisMX P8 con `k4` y CSF inline sin pérdidas, logrando 4,036 bpw efectivos sobre 20,73B parámetros de MLP; atención, `lm_head` y el codificador de visión usan MXFP8 `[1, 32]`; `embed_tokens` se mantiene en BF16. El runtime añade KV cache en FP8 y un drafter especulativo DFlash-2 de 15 tokens emparejado con el modelo, con corrección del escalado de logits del drafter (referencia `hyperflare-blackwell-recipes#588`). La exportación está pre-QAD, es decir, cuantizada antes de aplicar destilación con conciencia de cuantización.

## Capacidades

- Generación de texto en inglés y razonamiento de propósito general.
- Comprensión de imagen y texto combinados (`image-text-to-text`), con soporte completo de las 50 capas del codificador de visión.
- Generación y edición de código en varios lenguajes (C++, Go, Java, JavaScript, Python y Rust evaluados en Aider Polyglot).
- Contexto largo de hasta 1M tokens, con prefill por chunks de 2.048 tokens y 458.752 tokens de KV cache en FP8.
- Decodificación especulativa integrada mediante DFlash-2 (drafter de 15 tokens), con tasas de aceptación `d1` de hasta el 100% en tareas JSON.
- Atención multimodal con ventana de características de visión de 16.384 y un slot de características.
- Soporte de hasta 4 peticiones concurrentes.
- No se documentan en la información disponible capacidades de tool calling, function calling, uso de agentes, audio ni modo de razonamiento extendido (etiquetas think).

## Casos de uso

- Asistente de edición de código en local: con 82,9% de `pass_rate_2` en Aider Polyglot y ventana de 1M tokens, el modelo puede recibir repositorios completos y aplicar parches multiarchivo sobre dos GPUs de 16 GB, sin salida a la nube.
- Revisión de código en CI/CD: el throughput de 320,9 tok/s en C4-code (4 peticiones concurrentes de 512 tokens) permite procesar lotes de revisiones en pipelines de integración continua con hardware consumer.
- Análisis de documentos con imágenes: la ventana de 16.384 características de visión y el contexto de 1M tokens permiten procesar capturas de pantalla, diagramas o páginas escaneadas junto a texto extenso en una sola pasada.
- Extracción estructurada de datos: el rendimiento de 329,8 tok/s en tareas JSON con `d1=100%` lo hace adecuado para convertir documentos e imágenes en JSON estricto en pipelines de ingesta.
- Asistente de razonamiento matemático en local: 246,3 tok/s en C1-math con ventana larga para problemas de varios pasos, útil en entornos con requisitos de privacidad.
- Servicio de chat multimodal para un equipo pequeño: 4 peticiones concurrentes y 1M de contexto cubren sesiones de trabajo con historial largo sobre 2× RTX 5070 Ti o 2× RTX 5080.
- Evaluación de cuantizaciones por investigadores: el paquete sirve como referencia reproducible para medir KLD frente a BF16 (0,025899 en FP64) y comparar TrellisMX frente a NVFP4 y EXL3 en el mismo runtime.

## Benchmarks y rendimiento

Divergencia KL (FP64) frente a BF16 y velocidad en 2× RTX 5070 Ti 16 GB (límite de 250 W, PCIe Gen4 P2P, generaciones greedy de 512 tokens, `temp=0.0`):

| Metrica | NVFP4 FLARE | EXL3 6.0bpw TabbyAPI | TrellisMX-4.04bpw-FLARE |
|---|---:|---:|---:|
| KLD FP64 (vs BF16) | 0,069986 | 0,002183 | 0,025899 |
| C1-code | 93,5 tok/s (0,53/rnd, d1=34%) | 91,1 tok/s | 151,2 tok/s (2,19/rnd, d1=76%) |
| C1-math | 98,0 tok/s (0,61/rnd, d1=38%) | 153,3 tok/s | 246,3 tok/s (4,38/rnd, d1=88%) |
| C1-json | 131,7 tok/s (1,24/rnd, d1=55%) | 248,9 tok/s | 329,8 tok/s (6,30/rnd, d1=100%) |
| C4-code (4×512) | 249,3 tok/s (62–73/req, 0,73/rnd) | 199,4 tok/s (50–58/req) | 320,9 tok/s (80–106/req, 1,94/rnd, d1=72%) |

Con muestreo por defecto (`temperature=1.0`, `top_p=0.95`, `top_k=64`), TrellisMX-4.04bpw-FLARE alcanza 189,1 tok/s (3,09/rnd) en C1-code y 327,3 tok/s (81,8–101,4 por petición, 1,89/rnd) en C4-code.

Aider Polyglot (225 casos Exercism en 6 lenguajes, 5 ejecuciones por cuantización, datos comparativos de Local Inference Lab):

| Modelo / cuantizacion | Runs | Pass 1 (media ± SE) | Pass 2 (media ± SE) |
|---|---:|---:|---:|
| NVFP4 QAD · FLARE | 5 | 32,6 ± 0,7 | 81,4 ± 0,3 |
| TrellisMX-4.04bpw-FLARE (este repo) | 5 | 36,5 ± 0,5 | 82,9 ± 1,0 |
| Honkware EXL3 SC 6.0bpw (TabbyAPI) | 5 | 37,0 ± 0,9 | 83,7 ± 0,5 |

`pass_rate_2` por lenguaje:

| Lenguaje | Casos | NVFP4 QAD · FLARE | TrellisMX-4.04bpw-FLARE | EXL3 SC 6.0bpw (TabbyAPI) |
|---|---:|---:|---:|---:|
| C++ | 26 | 76,9 ± 2,7 (SD 6,08) | 76,9 ± 4,4 (SD 9,81) | 82,3 ± 2,6 (SD 5,83) |
| Go | 39 | 75,4 ± 1,0 (SD 2,29) | 82,1 ± 1,1 (SD 2,56) | 82,1 ± 0,8 (SD 1,81) |
| Java | 47 | 70,6 ± 1,0 (SD 2,33) | 75,3 ± 1,4 (SD 3,23) | 75,3 ± 2,2 (SD 4,90) |
| JavaScript | 49 | 90,2 ± 0,8 (SD 1,71) | 88,2 ± 0,8 (SD 1,71) | 87,3 ± 0,8 (SD 1,71) |
| Python | 34 | 91,2 ± 0,9 (SD 2,08) | 90,6 ± 2,2 (SD 4,83) | 91,8 ± 0,6 (SD 1,32) |
| Rust | 30 | 84,7 ± 0,8 (SD 1,83) | 84,0 ± 3,2 (SD 7,23) | 85,3 ± 1,3 (SD 2,98) |
| Overall | 225 | 81,4 ± 0,3 (SD 0,73) | 82,9 ± 1,0 (SD 2,15) | 83,7 ± 0,5 (SD 1,20) |

Ejecuciones individuales de TrellisMX-4.04bpw-FLARE: r1 = 37,3 / 84,9; r2 = 35,6 / 80,9; r3 = 37,8 / 80,4; r4 y r5 aparecen truncados en la model card, por lo que sus valores figuran como no disponibles.

## Requisitos de hardware

- VRAM: el paquete ocupa 24,16 GiB (25,94 GB, 116 archivos core) repartidos en TP=2. Las asignaciones fijas son 13,46 GiB en el rank 0 y 13,18 GiB en el rank 1, dejando 3,1 GiB de KV cache en FP8 (458.752 tokens KV, 48 snapshots compartidos) sobre 2× 16 GB.
- GPU recomendadas: exactamente 2× NVIDIA Blackwell GB203, es decir RTX 5070 Ti 16 GB o RTX 5080 16 GB, con `sm_120` y P2P por PCIe Gen4. No hay variante para un solo GPU ni para arquitecturas anteriores.
- No cabe en una única GPU consumer: el perfil está fijado a TP=2 y el reparto por rank ya supera los 13 GiB por tarjeta.
- Opciones de despliegue: únicamente Flare / Hyperflare v0.7.11 o superior stock. Transformers, vLLM, SGLang y llama.cpp no pueden cargar este formato.
- Rendimiento estimado: 151,2 tok/s en C1-code y 320,9 tok/s en C4-code con greedy sobre 2× RTX 5070 Ti a 250 W; con muestreo por defecto, 189,1 tok/s en C1-code y 327,3 tok/s en C4-code. No se publican datos de latencia de prefill ni de throughput en 2× RTX 5080.
- Concurrencia máxima soportada: 4 peticiones simultáneas, 39 CUDA graphs por rank.

## Comparativa con modelos similares

| Modelo / cuantizacion | Parametros | Contexto | Pass 2 Aider Polyglot | KLD FP64 vs BF16 | Licencia | Runtime |
|---|---:|---:|---:|---:|---|---|
| TrellisMX-4.04bpw-FLARE (este repo) | 29,6B (4,04 bpw en MLP) | 1M | 82,9 ± 1,0 | 0,025899 | Apache 2.0 | Flare v0.7.11+ |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 29,6B (NVFP4 QAD) | 1M | 81,4 ± 0,3 | 0,069986 | Apache 2.0 | Flare |
| Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw | 29,6B (6,0 bpw) | 1M | 83,7 ± 0,5 | 0,002183 | Apache 2.0 | TabbyAPI (EXL3) |
| meta-models/Muse-Glimmer-1.5-30B (BF16) | 29,6B | 1M | no disponible | referencia | Apache 2.0 | Flare / Transformers |

Frente a NVFP4 QAD, este paquete obtiene mejor KLD (0,026 frente a 0,070), +1,5 puntos de `pass_rate_2` (82,9 frente a 81,4) y entre un 30% y un 60% más de throughput en las pruebas C1 y C4. Frente a EXL3 6,0bpw, la calidad es ligeramente inferior (–0,8 puntos de Pass 2, KLD 12 veces mayor) pero el throughput es notablemente superior (320,9 frente a 199,4 tok/s en C4-code) y el peso efectivo es menor (4,04 frente a 6,0 bpw).

## Limitaciones y advertencias

- Licencia Apache 2.0, permisiva para uso comercial, pero el paquete solo es ejecutable en Flare v0.7.11+; la licencia no cubre la disponibilidad de un runtime alternativo.
- Modelo exclusivamente en inglés (`en`): no hay soporte documentado de otros idiomas, incluido el castellano.
- Solo funciona en 2× GPU Blackwell GB203 de 16 GB con `sm_120` y en perfil TP=2; cualquier otra configuración requiere re-exportación.
- KLD de 0,025899 frente a BF16, doce veces superior al de EXL3 6,0bpw; si la fidelidad al modelo original es crítica, EXL3 es mejor opción a costa de velocidad.
- Es una exportación pre-QAD (cuantizada antes de la destilación con conciencia de cuantización), por lo que no incorpora las ganancias de calidad de un entrenamiento QAD completo.
- La variación entre ejecuciones de Aider es notable: SD de 2,15 en Pass 2 y rangos de 80,4 a 84,9, con mayor dispersión en C++ (SD 9,81) y Rust (SD 7,23). C++ obtiene 76,9 frente a 82,3 de EXL3.
- No se documentan capacidades de tool calling, function calling ni razonamiento agéntico; las afirmaciones sobre agentes no están respaldadas por la información disponible.
- El formato de pesos safetensors está empaquetado para Flare, no es estándar: no sirve de forma directa para otros ecosistemas.
- La model card advierte de que el recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.
- El uso de KV cache FP8 implica una reducción adicional de precisión en el estado de atención, no cuantificada de forma independiente en los datos disponibles.
- No se mide ni documenta riesgo de alucinación ni sesgos del modelo base en la información disponible.

## Enlaces

- Repositorio principal: https://huggingface.co/willfalco/Muse-Glimmer-1.5-30B-TrellisMX-4.04bpw-FLARE-gb203
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter especulativo: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Checkpoint NVFP4 QAD: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Cuantización EXL3 comparativa: https://huggingface.co/Honkware/Muse-Glimmer-1.5-30B-exl3-SC-6.0bpw
- Runtime Flare / Hyperflare: https://github.com/NVIDIA/hyperflare-inference
- Release v0.7.11 de Flare: https://github.com/NVIDIA/hyperflare-inference/releases/tag/v0.7.11
- Evaluaciones Aider Polyglot de Local Inference Lab: https://evals.local-inference-lab.ai/aider?model=muse-glimmer-1.5-30b
- Incidencia de referencia del drafter DFlash-2: `hyperflare-blackwell-recipes#588` (referenciada en la model card; no aparece URL completa en la información disponible)
