# precisit/Hy4.1-flash-MLX-Mixed-2.88bpw

## Resumen

Hy4.1-flash-MLX-Mixed-2.88bpw es una cuantización mixta de precisión sub-3 bits, desarrollada por precisit, del modelo tencent/Hy4.1-flash (219.405.515.525 parámetros). Su objetivo es ejecutar un modelo MoE-MLA de gran escala en un Mac Apple Silicon de 64 GB de memoria unificada, respetando el límite predeterminado de memoria cableada de 56 GiB de macOS. Para lograrlo combina dos técnicas: cuantización afín mixta y MXFP4 asignada por sensibilidad con SegKGB v2.5, y descarga automática de las tablas Engram a la SSD NVMe (22,13 GiB en disco, 0 GiB en memoria GPU).

El resultado ocupa 51,41 GiB de RAM activa en Metal y 73,59 GiB en disco, frente a los 83,5 GiB de un 4-bit uniforme, manteniendo un tamaño efectivo de 2,881 bits por parámetro sobre los 219,4B del checkpoint. Según el autor, supera al 4-bit uniforme en MATH-500 L4-5 (78,3% frente a 77,5%) y en divergencia KL de cola P99/P99,9 (6,82/15,59 frente a 7,30/17,71), con 36,8-37,6 tok/s de decodificación. Es relevante porque demuestra que un modelo de 219B puede caber y rendir en hardware de consumo de 64 GB, aunque depende de una versión no fusionada de mlx-vlm y de una licencia propia de Tencent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE-MLA (atención multi-head latente + mezcla de expertos) con tablas Engram y torre de visión vit.*; familia hy_v4_flash |
| Parametros totales | 219.405.515.525 (219,4B) en el checkpoint base |
| Parametros activos | no disponible (el modelo base es MoE; el número de expertos activos no se indica) |
| Longitud de contexto | Hasta 128K en el modelo base (el autor estima ~1,80 GiB de KV cache Q8 MLA a 128K); probado en 64K con recuperación needle PASS |
| Tipos de cuantizacion | Mixta sub-3 bits: afín (`6@64`, `5@64`, `8@64`, `2@128`, `3@128`, `4@128`, `8@32`, `4@64`, `3@64`, `2@64`, `4@32`, `3@32`, `2@32`) y MXFP4 (`mxfp4@32`); media efectiva 2,881 bpw |
| Idiomas soportados | no disponible (la evaluación KL incluye dominios en inglés, sueco, código y "Recent-2026") |
| Licencia | tencent-hy-license (licencia propia de Tencent, etiquetada como "other") |
| Formato de pesos | safetensors en 18 shards (79.019.986.036 bytes / 73,59 GiB); librería de ejecución MLX (mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base tencent/Hy4.1-flash es una arquitectura MoE con atención MLA (multi-head latent attention) y 36 capas con proyecciones `compressed_indexer` de atención dispersa, 41 routers MoE, 84 matrices de hiperconexión de 4 flujos (`hc_pre`/`hc_post`) y tablas Engram de 63,36B parámetros repartidas en 4 capas (1, 11, 21 y 31). Según el autor, solo 3,22 GiB de pesos (2,8% del total: `mla_attn` 69,3%, `moe_latent_proj` 12,9%, `shared_experts` 5,3%, `engram_proj` y `dense_mlp_L0` 0,7%) concentran el 88,2% del error de cuantización a 4 bits uniformes, lo que motiva el reparto por sensibilidad.

La cuantización se hizo con calibración de segundo orden KL-Fisher en BF16 completo (`SegKGB v2.5`), con asignación minimax en tres ejes (inglés, código y matemáticas) y sin mínimos manuales. El resultado mantiene la espina crítica (`mla_attn`, `moe_latent_proj`, `shared_experts`) a 5-8 bits y comprime los expertos enrutados en frío a 2-3 bits. Las tablas Engram se cuantizan a `2@32` uniforme y se descargan a la SSD NVMe con gather bit-exacto (`max_abs_diff = 0.0`). Quedan sin cuantizar en BF16 `embed_tokens` (708 MiB), `lm_head` (708 MiB), los 36 `compressed_indexer`, los 41 routers, las 84 matrices de hiperconexión, las normas, los buffers conv1d/lookup de Engram y la torre de visión `vit.*`. No se detallan en la información disponible los datos de entrenamiento del modelo base ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento paso a paso; el chat template del modelo base soporta `reasoning_effort` con valores `"no_think"` y `"high"` (cadena de pensamiento extendida, recomendada con presupuesto de 8192-16384 tokens).
- Generación de código: HumanEval+ reportado de 88,4% en esta cubeta sub-3 bits.
- Matemáticas: MATH-500 L4-5 reportado de 78,3%.
- Soporte de tool calling: 12/12 en esquema de Tool-Call.
- Recuperación en contexto largo: needle retrieval PASS a 64K tokens.
- Capacidades multilingües: no confirmadas de forma explícita; la evaluación incluye dominios en inglés y sueco.
- No hay capacidad de visión activa en esta release: los pesos `vit.*` están en disco en BF16 pero `mlx-vlm` los ignora (la inferencia es solo texto).
- Etiquetas think compatibles con el template upstream para modo rápido y extendido.

## Casos de uso

- Asistencia de programación local sin nube: el modelo puede generar implementaciones de algoritmos (por ejemplo, Dijkstra) y funcionar como copiloto en un Mac de 64 GB con 36,8-37,6 tok/s de decodificación, sin depender de API externa.
- Agentes y tool calling en máquina personal: los 12/12 en validación de esquema de tool-call permiten integrarlo en agentes que invocan funciones de sistema (ejecución de scripts, lectura de archivos) en un entorno local.
- Razonamiento matemático avanzado offline: el 78,3% en MATH-500 L4-5 con `reasoning_effort="high"` lo hace apto para problemas de competición o derivaciones técnicas sin conexión.
- Procesamiento de documentos largos en local: la recuperación needle PASS a 64K permite resumir o consultar contratos, informes o bases de conocimiento extensas cerrando aplicaciones pesadas y activando `--kv-bits 8` para el KV cache.
- Prototipado e investigación de cuantización: el modelo sirve como referencia reproducible para estudiar el impacto de precisión mixta sub-3 bits frente a 4-bit uniforme con divergencia KL de cola (6,82/15,59 frente a 7,30/17,71).
- Generación de código en pipelines de CI/CD locales: el formato safetensors con 18 shards y mlx-vlm permite scripting de inferencia batch con `python -m mlx_vlm.generate` para tareas de generación de tests o refactorizaciones.
- Evaluación comparativa de modelos MoE-MLA en Apple Silicon: útil para medir throughput y memoria activa en M5 Max frente a otras cubetas del mismo modelo base.

## Benchmarks y rendimiento

Resultados medidos por el autor con `precisit_eval_v3` en Apple M5 Max (128 GB unificada, macOS 27), `mlx 0.33.0`, PR `Neywa-Labs/mlx-vlm#3052`, decodificación greedy (`temp=0.0`, `max_tokens=2048`) y `reasoning_effort="no_think"`. La divergencia KL a 16K tokens se calculó contra logits del BF16 completo de `tencent/Hy4.1-flash` en 16.352 tokens de 4 dominios.

| Metrica | 2.88bpw (este modelo) | 4-bit uniforme | 4.71bpw (precisit) |
|---|---|---|---|
| MATH-500 L4-5 | 78,3% | 77,5% | 82,5% |
| HumanEval+ | 88,4% | no disponible | 92,7% |
| GPQA-Diamond | no disponible | no disponible | 75,8% |
| KL P99 | 6,82 | 7,30 | no disponible |
| KL P99,9 | 15,59 | 17,71 | no disponible |
| Tool-Call Schema | 12/12 | no disponible | no disponible |
| Needle 64K | PASS | no disponible | no disponible |
| Decode throughput | 36,8-37,6 tok/s | no disponible | no disponible |
| RAM activa | 51,41 GiB | 83,5 GiB | 83,47 GiB |
| Disco | 73,59 GiB | no disponible | 120,41 GiB |

## Requisitos de hardware

- VRAM/RAM para inferencia: 51,41 GiB de RAM activa al cargar; 52,77 GiB pico a 1K de contexto; 54,54 GiB pico a 16K; 52,32 GiB activa y 62,78 GiB pico a 64K. A 128K se estiman ~1,80 GiB adicionales de KV cache Q8 MLA.
- GPU objetivo: Apple Silicon con 64 GB de memoria unificada (límite de wired memory de 56 GiB). Probado en Apple M5 Max de 128 GB; en 64 GB se recomienda cerrar aplicaciones pesadas para 64K+.
- No se distribuye versión CUDA: los pesos están en MLX y requieren hardware Apple Silicon. No cabe en GPUs consumer NVIDIA de 24 GB.
- Despliegue: `mlx-vlm` desde la rama `feat/hy-v4-flash` (PR Neywa-Labs/mlx-vlm#3052); requiere `mlx 0.33.0` y `transformers 5.27.1` (commit c40ea304). La descarga a SSD de Engram es automática, sin flags. No se indica soporte para vLLM, llama.cpp u Ollama.
- Almacenamiento: 73,59 GiB en disco en 18 shards. Se recomienda SSD NVMe para el streaming de las tablas Engram (22,13 GiB).
- Opciones de memoria: `--kv-bits 8` para cuantizar el KV cache en contextos de 64K+.
- Latencia y throughput: 36,8-37,6 tok/s de decodificación en M5 Max de 128 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| precisit/Hy4.1-flash-MLX-Mixed-2.88bpw | 219,4B (2,881 bpw) | hasta 128K | MATH-500 L4-5 78,3%; HumanEval+ 88,4%; 36,8-37,6 tok/s | tencent-hy-license | Hugging Face, MLX |
| precisit/Hy4.1-flash-MLX-Mixed-4.71bpw | 219,4B (4,71 bpw) | hasta 128K | MATH-500 L4-5 82,5%; HumanEval+ 92,7%; GPQA-Diamond 75,8%; 3,04x menor KL | tencent-hy-license | Hugging Face, MLX; requiere ~120 GiB disco / 83,47 GiB RAM |
| tencent/Hy4.1-flash (BF16) | 219,4B | no disponible | no disponible | tencent-hy-license | Hugging Face; 440,5 GB |
| Cuantización 4-bit uniforme del mismo base | 219,4B | no disponible | MATH-500 L4-5 77,5%; KL P99 7,30 | derivada del base | no publicada como repo propio en la información disponible |

## Limitaciones y advertencias

- Licencia tencent-hy-license: es una licencia propia de Tencent etiquetada como "other"; hay que revisar el archivo LICENSE antes de uso comercial.
- Depende de un PR no fusionado de mlx-vlm (Neywa-Labs/mlx-vlm#3052); sin esa rama el modelo no carga. Riesgo de cambios de API.
- Solo Apple Silicon: no hay pesos GGUF ni CUDA; la utilidad queda restringida a Macs. El repo declara 0 descargas y 1 like, por lo que no hay validación comunitaria externa.
- Fase inicial: creado y actualizado el 25 de diciembre de 2026 en un intervalo de minutos; los benchmarks son autoinformados por el autor con su propio harness (`precisit_eval_v3`).
- La inferencia es solo texto aunque los pesos `vit.*` estén en disco; la torre de visión se ignora.
- Riesgo de alucinación no cuantificado: no hay datos de seguridad, sesgos ni tasas de error factual; la evaluación se limita a MATH-500, HumanEval+, GPQA (no disponible aquí), tool-call y needle.
- Idiomas: no se publica lista oficial; la KL solo cubre inglés, sueco y código.
- A 64K de contexto la RAM pico llega a 62,78 GiB, cerca del límite de 64 GB; sin `--kv-bits 8` puede provocar swap o errores de memoria.
- La etiqueta "6-bit" del repositorio es engañosa: la cuantización efectiva es 2,881 bpw con módulos individuales de 2 a 8 bits.
- Cuantización sub-3 bits con módulos de 2 bits puede degradar tareas fuera de las evaluadas (multilingüe complejo, razonamiento largo con `reasoning_effort="high"`).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-2.88bpw
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Cubeta 4.71bpw del mismo autor: https://huggingface.co/precisit/Hy4.1-flash-MLX-Mixed-4.71bpw
- PR de mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm/pull/3052
- Rama de mlx-vlm usada: https://github.com/precisit/mlx-vlm/tree/feat/hy-v4-flash

No se han publicado resultados de benchmarks externos ni papers en la información disponible.
