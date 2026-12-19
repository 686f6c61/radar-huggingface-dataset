# seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit es un modelo borrador (*draft model*) para decodificación especulativa DFlash-2, empaquetado en formato MLX de 4 bits por el autor seudonym a partir de los pesos de `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant`. No es un modelo autónomo: en tiempo de ejecución se enlaza mediante `DFlash2DraftModel.bind()` al modelo objetivo `seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit`, compartiendo con este `embed_tokens` y `lm_head`.

Su función es acelerar la generación del modelo objetivo en Apple Silicon (oMLX / mlx-vlm) proponiendo bloques de tokens candidatos que el modelo principal verifica en paralelo. Con ~2,8B parámetros y 5 capas, el borrador ocupa solo 1,87 GB (1,74 GiB) en `model.safetensors`, lo que lo hace viable junto al modelo de 30B en memoria unificada de Apple M5. Los benchmarks publicados por el autor reportan aceleraciones de 3,83× a 5,51× con paridad exacta en modo greedy.

La relevancia actual radica en que demuestra una cadena completa de cuantización QAT (INT4, `group_size=64`, escalas BF16) con preservación bit-exacta de los códigos `uint4` originales, más un selector de candidatos y convoluciones dinámicas que mantienen la tasa de aceptación por encima del 91% en tareas de código, JSON y matemáticas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel` (transformer de 5 capas, borrador especulativo) |
| Parametros totales | ~2,8B (aproximado, según model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | `sliding_window=2048` en las 5 capas (`use_cache: false`) |
| Tipos de cuantizacion | MLX 4-bit affine, `group_size=64`, escalas y sesgos en `bfloat16`; 45 tensores en BF16 sin cuantizar |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 153 tensores, 1,87 GB (1,74 GiB) |

Especificaciones adicionales del borrador:

| Parametro | Valor |
|---|---|
| Hidden / intermediate size | 6656 / 19968 (SwiGLU, `rms_norm_eps=1e-5`) |
| Atencion | 32 cabezas Q / 8 cabezas KV (`head_dim=128`) |
| Config DFlash-2 | `block_size=16`, `mask_token_id=201818`, `target_layer_ids=[1, 13, 25, 37, 49]` |
| Convoluciones dinamicas | `conv_kernel_size=2`, `conv_group_size=16` (`attention_conv` y `mlp_conv` por capa) |
| Selector de candidatos | `selector_rank=256`, `selector_top_k=16` (`predecessor_codebook`, `successor_codebook`, `hidden_projection`) |
| Proyecciones QAT 4-bit | 36 proyecciones `gs=64` (108 tensores: `.weight`, `.scales`, `.biases`) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo de 5 capas con atención de ventana deslizante de 2048 tokens y sin caché (`use_cache: false`), diseñado para operar sobre los estados ocultos de las capas `[1, 13, 25, 37, 49]` del modelo objetivo de 30B. Incluye una proyección `fc` de fusión de estados ocultos, convoluciones causales dinámicas por capa (`attention_conv` y `mlp_conv`, con kernel de 2 y grupo de 16) y un `candidate_selector` con dos codebooks de 202048 entradas y rango 256 que selecciona los 16 candidatos más probables por paso. La decodificación propone bloques de 16 tokens (`block_size=16`) que el modelo objetivo verifica en paralelo.

La cuantización se realizó por repack de los pesos QAT `fractional_q4 (gs=256)` de Meta: los códigos `uint4` se reinterpretan bit-exactamente como `uint32` empaquetado, y las escalas y sesgos (`offset * scale`, calculados en FP32) se replican 4× en subbloques de `gs=64` almacenados en `bfloat16`. El autor reporta ~0,5% de error relativo medio de redondeo de escala (1 ULP de BF16) y menos de 1% de error RMS relativo verificado. Los 45 tensores de `candidate_selector`, convoluciones dinámicas y normas se conservan en `bfloat16` sin cuantizar. No se dispone de datos sobre tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Generación especulativa de tokens candidatos para el modelo objetivo Muse-Glimmer-1.5-30B (no genera texto de forma autónoma).
- Aceleración de decodificación en tareas de código Python, extracción de JSON estructurado y razonamiento matemático multi-paso, según los benchmarks del autor.
- Selector de candidatos con codebooks de predecesor y sucesor (`selector_top_k=16`) para mejorar la tasa de aceptación.
- Modo de verificación adaptativa en oMLX (`dflash_verify_mode: "adaptive"`).
- Compatibilidad con `mlx-vlm >= 0.8.1` y `mlx >= 0.32.5`, con detección automática de `--draft-kind dflash` desde `config.json`.
- Soporte de cuantización QAT INT4 con escalas BF16 para Apple Silicon (M5, M5 Max).
- Capacidades multilingües, tool calling, agentes y visión: no disponible en la información proporcionada.

## Casos de uso

- Aceleración de generación de código en local: emparejado con el modelo objetivo de 30B en oMLX, el borrador eleva la decodificación de 26,6 a 146,4 tok/s en tareas de código Python con paridad greedy exacta, lo que permite iterar sobre código en un portátil Apple M5 Max sin GPU dedicada.
- Extracción estructurada de JSON: con una tasa de aceptación del 97,6% y 143,0 tok/s, es adecuado para pipelines que convierten texto libre en JSON validado en tiempo real (por ejemplo, ingestión de documentos o formularios).
- Razonamiento matemático multi-paso en local: el borrador mantiene 91,2% de aceptación y 107,4 tok/s en problemas de matemáticas, útil para asistentes de cálculo o tutoría que requieren cadenas de razonamiento largas.
- Servidores de inferencia en Apple Silicon: integrado en oMLX con `dflash_draft_quant_enabled: false` e `is_hidden: true`, permite servir el modelo de 30B con aceleración especulativa sin exponer el borrador en el selector de modelos.
- Evaluación y benchmarking de decodificación especulativa: al ser un checkpoint QAT repackeado con configuración documentada (block size, capas objetivo, selector), sirve como referencia reproducible para medir tasas de aceptación y speedups en distintos workloads.
- Desarrollo de aplicaciones de streaming de código: con 55,8 tok/s en modo muestreado (`temp=1.0`) y bloques de 16 tokens, es apto para autocompletado en editores o asistentes de chat con salida en streaming.
- Investigación sobre cuantización QAT y repack de pesos: el layout de 153 tensores y la metodología de replicación de escalas a `gs=64` documentada permiten estudiar el impacto de la cuantización en borradores especulativos.

## Benchmarks y rendimiento

Medidos en Apple M5 Max (GPU de 40 núcleos, 128 GB de memoria unificada) con oMLX 0.8.7 (`dflash_verify_mode: "adaptive"`, `dflash_draft_quant_enabled: false`), emparejado con `seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit`:

| Workload | Baseline (DFlash OFF) | DFlash-2 (DFlash ON) | Tok / ciclo | Tasa de aceptación | Speedup | Paridad greedy |
|---|---:|---:|---:|---:|---:|:---:|
| Código Python (`is_valid_bst`, `temp=0`) | 26,6 tok/s | 146,4 tok/s | 9,55 | 93,4% (169/181) | 5,51× | 100% exacta |
| Extracción JSON estructurada (`temp=0`) | 28,4 tok/s | 143,0 tok/s | 9,86 | 97,6% (122/125) | 5,03× | 100% exacta |
| Razonamiento matemático multi-paso (`temp=0`) | 28,1 tok/s | 107,4 tok/s | 6,68 | 91,2% (208/228) | 3,83× | 100% exacta |
| Streaming de código (600 tok, `temp=1.0`) | — | 55,8 tok/s | 4,96 | 84,6% (477/564) | — | Muestreado |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/memoria: el borrador ocupa 1,87 GB (1,74 GiB) en `model.safetensors`; debe sumarse al modelo objetivo de 30B en INT4, que no está cuantificado en esta ficha.
- GPU recomendadas: Apple Silicon con memoria unificada; los benchmarks se midieron en Apple M5 Max (40 núcleos GPU, 128 GB). El tag `apple-m5` sugiere soporte en la familia M5.
- GPU consumer: no está diseñado para GPU NVIDIA/AMD; el formato MLX y la dependencia de `mlx-vlm` lo restringen a Apple Silicon.
- Opciones de despliegue: oMLX 0.8.7 o superior (con `dflash_draft_quant_enabled: false` e `is_hidden: true` para el borrador) y `mlx-vlm >= 0.8.1` con `mlx >= 0.32.5` mediante `python -m mlx_vlm.generate --draft-model ...`.
- Latencia y throughput: 146,4 tok/s en código Python, 143,0 tok/s en JSON y 107,4 tok/s en matemáticas en modo greedy; 55,8 tok/s en streaming muestreado (`temp=1.0`).
- Configuración recomendada en oMLX: `temperature=1.0`, `top_p=0.95`, `top_k=64`, `dflash_enabled=true`, `dflash_verify_mode="adaptive"`, `turboquant_kv_enabled=false`.

## Comparativa con modelos similares

No se dispone de información sobre borradores especulativos comparables en la información proporcionada. La única referencia directa es el modelo objetivo con el que se empareja:

| Modelo | Rol | Parámetros | Contexto | Licencia | Formato |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit (este) | Borrador especulativo DFlash-2 | ~2,8B | 2048 (sliding window) | apache-2.0 | safetensors MLX 4-bit |
| Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit | Modelo objetivo | 30B (según nombre) | no disponible | no disponible | MLX 4-bit |
| Muse-Glimmer-1.5-30B-INT4-assistant (base de Meta) | Modelo base del que se repackea | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo objetivo `seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit` y comparte con él `embed_tokens` y `lm_head`; usarlo por separado no produce texto coherente.
- En oMLX 0.8.7, `dflash_draft_quant_enabled` por defecto es `true`; si no se establece en `false`, oMLX cuantizará de nuevo el borrador al cargarlo y degradará su calidad.
- Restringido a Apple Silicon y a las librerías MLX/mlx-vlm; no hay soporte documentado para vLLM, llama.cpp, Ollama o TGI.
- Los benchmarks proceden únicamente del autor del repositorio (0 descargas, 0 likes en el momento de la consulta) y no han sido verificados de forma independiente.
- La cuantización introduce un error relativo de escala de ~0,5% (1 ULP de BF16) y menos de 1% de error RMS relativo; la paridad exacta solo se garantiza en modo greedy (`temp=0`), no en muestreo.
- El tamaño de parámetros (~2,8B) es aproximado según la model card; el recuento de parámetros de Hugging Face no está verificado y no debe inferirse de él el tamaño de pesos ni la VRAM.
- Idiomas soportados, sesgos conocidos y riesgo de alucinación: no disponible en la información proporcionada; al ser un borrador, el riesgo de alucinación recae en el modelo objetivo.
- Licencia apache-2.0 para este repositorio; la licencia del modelo base de Meta no está disponible en la información proporcionada y debe verificarse antes de uso comercial.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Modelo objetivo: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Modelo base de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Paper referenciado (arXiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper referenciado (arXiv:2609.19969): https://arxiv.org/abs/2609.19969
