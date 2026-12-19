# seudonym/gemma-4-31B-it-DFlash2-MLX

## Resumen

`seudonym/gemma-4-31B-it-DFlash2-MLX` es un modelo borrador (draft model) para decodificacion especulativa de tipo DFlash-2, empaquetado para MLX/oMLX y pensado para acelerar la inferencia de `google/gemma-4-31B-it` en Apple Silicon. No es un modelo autonomo: en tiempo de ejecucion, `DFlash2DraftModel` comparte `embed_tokens` y `lm_head` con el verificador objetivo, por lo que su funcion es proponer tokens candidatos que el modelo grande valida en bloque.

El checkpoint es un repack del `RedHatAI/gemma-4-31B-it-speculator.dflash2` original, con pesos identicos bit a bit (81 tensores `bfloat16`, 2,75 mil millones de parametros, 5,49 GB) y solo el `config.json` normalizado para ejecucion nativa en MLX/oMLX. La normalizacion corrige cuatro incompatibilidades concretas del config upstream de `speculators` v0.8: aplanado de campos de backbone, conversion de indices de capas de 1-based a 0-based, compensacion del escalado de embeddings de Gemma 4 y eliminacion del logit softcap.

Su relevancia es practica: permite aplicar decodificacion especulativa DFlash-2 sobre Gemma 4 31B IT en equipos Apple Silicon, con ganancias medidas de hasta el 21 % en modo escritura y de 42 a 46 tok/s en modo razonamiento sobre un M5 Max de 128 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel` (backbone `qwen3` de 5 capas, no causal) |
| Parametros totales | 2.747.321.856 (2,75B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana deslizante de 2048 tokens (`sliding_window=2048`, no causal) |
| Tipos de cuantizacion | `bfloat16` nativo; cuantizacion al vuelo 4-bit (`group_size=64`) compatible con oMLX |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`model.safetensors`, 81 tensores, 5,49 GB / 5,12 GiB) |
| Hidden / intermediate size | 5376 / 21504 (SiLU/SwiGLU, `rms_norm_eps=1e-6`) |
| Atencion | 32 cabezas Q / 16 cabezas KV, `head_dim=256`, `is_causal=false` |
| Capas objetivo del verificador | `num_target_layers=60`, `target_layer_ids=[0, 16, 28, 46, 58]` (0-based) |
| Config DFlash-2 | `block_size=8`, `mask_token_id=4`, `input_embedding_scale=0.013638618139749524` |
| Convoluciones dinamicas | `conv_kernel_size=2`, `conv_group_size=16` (`attention_conv` y `mlp_conv` por capa) |
| Selector de candidatos | `selector_rank=256`, `selector_top_k=16` (`predecessor_codebook`, `successor_codebook`, `hidden_projection`) |
| Modelo base | `RedHatAI/gemma-4-31B-it-speculator.dflash2` |
| Libreria | mlx |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificacion especulativa con backbone transformer `qwen3` de 5 capas, 5376 de dimension oculta y 21504 de dimension intermedia, con activaciones SiLU/SwiGLU y normalizacion RMS (`rms_norm_eps=1e-6`). La atencion usa 32 cabezas de consulta y 16 de clave/valor con `head_dim=256` y ventana deslizante no causal de 2048 tokens (`is_causal=false`). Cada capa incorpora convoluciones dinamicas (`attention_conv` y `mlp_conv`) con kernel de 2 y grupo de 16, y un selector de candidatos con `selector_rank=256` y `selector_top_k=16` basado en codebooks de predecesor y sucesor mas una proyeccion oculta.

El mecanismo DFlash-2 consume estados ocultos de cinco capas del verificador (`target_layer_ids=[0, 16, 28, 46, 58]` sobre 60 capas) y propone bloques de hasta 8 tokens (`block_size=8`, `mask_token_id=4`) que el modelo objetivo valida de forma adaptativa. La normalizacion aplicada al config incluye una escala de embeddings de entrada de `1/sqrt(5376) ≈ 0,0136386` para compensar el escalado interno de Gemma 4, la omision del `final_logit_softcapping` de 30,0 del verificador (el borrador usa logits sin softcap, `model_type: "qwen3"`), y la conversion de indices de capas de 1-based a 0-based. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens vistos ni si hubo RLHF o DPO.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre `google/gemma-4-31B-it` en MLX/oMLX.
- Verificacion adaptativa en bloque (`dflash_verify_mode="adaptive"`) con `block_size=8`.
- Comparticion de `embed_tokens` y `lm_head` con el verificador, sin duplicar esos pesos.
- Cuantizacion al vuelo 4-bit del borrador (`dflash_draft_quant_enabled=true`, `group_size=64`).
- Aceleracion en modos de escritura, razonamiento, tool calling, RAG, codigo y matematicas, segun las evaluaciones upstream de RedHatAI.
- No es un modelo conversacional ni genera respuestas por si solo: requiere un verificador Gemma 4 31B IT cargado en oMLX.
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Aceleracion de inferencia local en Apple Silicon: cargar el borrador junto a `gemma-4-31B-it-oQ6e-mtp` en oMLX 0.8.7 o superior para reducir latencia por token en Mac con M5 Max o similares, aprovechando la comparticion de embeddings y head.
- Asistentes de escritura en tiempo real: el modo no-thinking con este borrador rinde un 21 % mas rapido (32,1 tok/s medidos), adecuado para autocompletado y redaccion interactiva en aplicaciones de escritorio.
- Razonamiento extenso con thinking mode: en modo razonamiento adaptativo con cuantizacion Q4 del borrador se alcanzan 42-46 tok/s, util para tareas de analisis largo donde la latencia percibida importa.
- Pipelines de generacion de codigo asistida: las evaluaciones upstream reportan una longitud media aceptada de 6,21 tokens por paso en HumanEval, lo que reduce el coste por token en herramientas de autocompletado de codigo.
- Sistemas RAG locales: con 5,10 tokens aceptados por paso en tareas de RAG, el borrador acelera respuestas sobre documentos largos en despliegues privados sin GPU dedicada.
- Agentes con tool calling: la aceptacion media de 4,56 tokens por paso en tool_call permite sostener bucles de agente multi-paso en entornos de desarrollo con memoria unificada.
- Evaluacion y benchmarking de decodificacion especulativa: util como referencia reproducible para comparar politicas de verificacion adaptativa frente a verificacion fija en MLX.

## Benchmarks y rendimiento

| Carga de trabajo | Verificador objetivo | Resultado |
|---|---|---|
| Escritura / no-thinking | `gemma-4-31B-it-oQ6e-mtp` | +21 % mas rapido, 32,1 tok/s |
| Razonamiento (adaptativo + borrador Q4) | `gemma-4-31B-it-oQ6e-mtp` | 42-46 tok/s |

Mediciones locales en Apple M5 Max (128 GB de memoria unificada) con oMLX 0.8.7, `dflash_block_size=8`, `dflash_verify_mode="adaptive"` y cuantizacion al vuelo Q4 del borrador (`group_size=64`).

Longitudes medias aceptadas por paso reportadas por RedHatAI en vLLM contra `google/gemma-4-31B-it` (`block_size=8`, 7 tokens especulativos), sobre 9 benchmarks:

| Benchmark | Tokens aceptados por paso |
|---|---|
| writing | 4,35 |
| tool_call | 4,56 |
| rag | 5,10 |
| HumanEval | 6,21 |
| math_reasoning | 6,88 |
| Rango global (9 benchmarks) | 4,02-6,88 |

## Requisitos de hardware

- VRAM/memoria unificada para el borrador: 5,49 GB en `bfloat16`; aproximadamente 1,4-1,5 GB con cuantizacion al vuelo 4-bit (`group_size=64`).
- Memoria total del sistema: debe sumarse al verificador `gemma-4-31B-it` (por ejemplo, `oQ6e-mtp` u `oQ4e-mtp`); en el benchmark se uso un M5 Max con 128 GB.
- GPU recomendadas: Apple Silicon con memoria unificada amplia; el entorno verificado es Apple M5 Max de 128 GB. No hay datos de rendimiento en GPU NVIDIA para esta variante MLX.
- Compatibilidad con GPU de consumo: si, en equipos Apple Silicon con suficiente memoria unificada para el verificador mas el borrador; no aplica a RTX 4090/A100/H100 en esta distribucion MLX.
- Despliegue: MLX y oMLX 0.8.7 o superior (`DFlash2DraftModel`). El checkpoint upstream equivalente esta pensado para vLLM con `speculators` v0.8.
- Latencia y throughput: 32,1 tok/s en escritura y 42-46 tok/s en razonamiento sobre M5 Max 128 GB con oMLX 0.8.7.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / runtime | Licencia | Notas |
|---|---|---|---|---|---|
| `seudonym/gemma-4-31B-it-DFlash2-MLX` | 2,75B | ventana deslizante 2048 (no causal) | safetensors, MLX/oMLX | apache-2.0 | Repack con config normalizado para Apple Silicon |
| `RedHatAI/gemma-4-31B-it-speculator.dflash2` | 2,75B | no disponible | safetensors, vLLM + `speculators` v0.8 | no disponible | Pesos identicos bit a bit; config sin normalizar para MLX |
| `google/gemma-4-31B-it` | 31B | no disponible | safetensors | no disponible | Verificador objetivo, no un borrador |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un verificador Gemma 4 31B IT cargado en oMLX no produce respuestas utiles.
- Dependencia estricta de indices de capas 0-based y de la escala de embeddings `1/sqrt(5376)`; un config mal ajustado degrada la aceptacion de tokens.
- No aplica logit softcap; si se combina con verificadores que esperan softcap, los logits del borrador pueden no coincidir con el entrenamiento.
- La ventana de atencion del borrador es de 2048 tokens y no causal; contextos mas largos dependen del verificador.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingue del borrador.
- Licencia apache-2.0 en este repack; la licencia del modelo base y del verificador debe verificarse por separado antes de uso comercial.
- Riesgo de alucinacion: el borrador no genera contenido final, pero una aceptacion baja incrementa el coste computacional sin mejorar la calidad.
- Solo verificado en Apple Silicon con oMLX 0.8.7; no hay datos de rendimiento en otras plataformas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta; madurez y soporte comunitario limitados.

## Enlaces

- Hugging Face: https://huggingface.co/seudonym/gemma-4-31B-it-DFlash2-MLX
- Modelo base (upstream): https://huggingface.co/RedHatAI/gemma-4-31B-it-speculator.dflash2
- Verificador objetivo: https://huggingface.co/google/gemma-4-31B-it
