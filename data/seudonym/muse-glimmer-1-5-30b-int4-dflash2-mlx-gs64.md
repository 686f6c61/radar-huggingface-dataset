# seudonym/Muse-Glimmer-1.5-30B-INT4-DFlash2-MLX-gs64

## Resumen

Muse-Glimmer-1.5-30B-INT4-DFlash2-MLX-gs64 es un modelo borrador (draft model) para decodificacion especulativa DFlash-2, republicado por el usuario seudonym a partir del checkpoint QAT de Meta `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant`. No es un modelo autonomo: funciona como asistente de decodificacion especulativa emparejado con un modelo objetivo de la misma familia (por ejemplo, `seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit`), compartiendo en tiempo de ejecucion `embed_tokens` y `lm_head` mediante `DFlash2DraftModel.bind()`.

El repositorio contiene una arquitectura `DFlash2DraftModel` de aproximadamente 2,8B parametros y 5 capas, con pesos cuantizados en 4 bits afines de MLX (`group_size=64`, escalas y sesgos en bfloat16) y un peso total de 1,87 GB (153 tensores). Su proposito es acelerar la generacion en Apple Silicon (oMLX y mlx-vlm) mediante verificacion especulativa por bloques, con tasas de aceptacion superiores al 90% y aceleraciones declaradas de hasta 5,5x sobre decodificacion sin DFlash en un Apple M5 Max.

Es relevante ahora porque la decodificacion especulativa se ha consolidado como la tecnica principal para reducir la latencia de inferencia en modelos de 30B cuantizados a 4 bits sobre memoria unificada, y este borrador esta especificamente adaptado a la rejilla de cuantizacion QAT del modelo objetivo, evitando la degradacion tipica de re-cuantizar un borrador BF16 en tiempo de carga.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel` (transformer con atencion por ventana deslizante y convoluciones dinamicas causales) |
| Parametros totales | ~2,8B (declarado en la model card) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | `sliding_window=2048` en las 5 capas; `use_cache: false` |
| Tipos de cuantizacion | MLX 4-bit affine, `group_size=64`, escalas y sesgos en bfloat16 (36 proyecciones QAT 4-bit) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX), 153 tensores, 1,87 GB (1,74 GiB) |
| Hidden / intermediate size | 6656 / 19968 (SwiGLU, `rms_norm_eps=1e-5`) |
| Atencion | 32 cabeceras Q / 8 cabeceras KV, `head_dim=128` |
| Config DFlash-2 | `block_size=16`, `mask_token_id=201818`, `target_layer_ids=[1, 13, 25, 37, 49]` |
| Convoluciones dinamicas | `conv_kernel_size=2`, `conv_group_size=16` (`attention_conv` y `mlp_conv` por capa) |
| Selector de candidatos | `selector_rank=256`, `selector_top_k=16` (`predecessor_codebook`, `successor_codebook`, `hidden_projection`) |
| Libreria | mlx (compatible con mlx-vlm >= 0.8.1 y oMLX >= 0.8.7) |

## Arquitectura y entrenamiento

El modelo es un borrador especulativo de 5 capas que opera sobre representaciones ocultas extraidas de cinco capas del modelo objetivo (`target_layer_ids=[1, 13, 25, 37, 49]`). Incorpora una proyeccion de fusion (`fc`) que combina los estados ocultos del objetivo, atencion con ventana deslizante de 2048 tokens sin cache KV (`use_cache: false`), y convoluciones dinamicas causales tanto en la atencion como en el MLP (`conv_kernel_size=2`, `conv_group_size=16`). El mecanismo DFlash-2 predice bloques de 16 tokens candidatos que se verifican contra el modelo objetivo, con un selector de candidatos basado en codebooks de predecesores y sucesores (`selector_rank=256`, `selector_top_k=16`) y un token de mascara dedicado (`mask_token_id=201818`).

La cuantizacion se repackea directamente desde los pesos QAT `fractional_q4 (gs=256)` de Meta: los codigos `uint4` se reinterpretan como `uint32` empaquetados de forma bit-exacta, y las escalas y sesgos (`offset * scale`, calculados en FP32) se replican 4 veces en sub-bloques de `group_size=64` almacenados en bfloat16. Segun la model card, el redondeo medio relativo de escalas es de aproximadamente el 0,5% (1 ULP de BF16), con un error RMS relativo verificado inferior al 1%. Los 45 tensores restantes (codebooks del selector, convoluciones dinamicas y normalizaciones de capa y QK) se conservan en bfloat16 sin cuantizar. No se detallan en la informacion disponible el numero de tokens de entrenamiento ni si hubo RLHF o DPO; el entrenamiento QAT procede del checkpoint original de Meta.

## Capacidades

- Generacion de texto especulativa: produce bloques candidatos de 16 tokens que el modelo objetivo verifica, acelerando la decodificacion autoregresiva.
- Decodificacion especulativa DFlash-2 con verificacion adaptativa (`dflash_verify_mode: "adaptive"`).
- Selector de candidatos con codebooks de predecesores y sucesores para filtrar hipotesis antes de la verificacion.
- Integracion con `mlx-vlm` y `oMLX` en Apple Silicon; `mlx_vlm.generate` detecta automaticamente `--draft-kind dflash` desde `config.json`.
- Comparticion de `embed_tokens` y `lm_head` con el modelo objetivo en tiempo de ejecucion.
- No es un modelo autonomo: no genera respuestas finales por si mismo, no soporta tool calling, agentes, vision ni audio de forma independiente.
- Capacidades multilingues: no disponibles (el borrador hereda el vocabulario del objetivo, pero no se documentan idiomas).

## Casos de uso

- Aceleracion de generacion de codigo en local: emparejado con `Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit`, reduce la latencia de decodificacion en tareas de programacion (la model card reporta 146,4 tok/s frente a 26,6 tok/s sin DFlash en un M5 Max, con paridad greedy del 100%).
- Extraccion estructurada de JSON: con temperatura 0, la tasa de aceptacion alcanza el 97,6% y el rendimiento sube a 143,0 tok/s frente a 28,4 tok/s, lo que lo hace adecuado para pipelines de extraccion de datos en produccion sobre equipos Apple.
- Asistentes de chat locales en Apple Silicon: al ocultar el borrador (`"is_hidden": true`) y configurarlo como motor especulativo del objetivo, el usuario final solo ve el modelo de 30B mientras la latencia percibida baja hasta 5,5x.
- Servidores de inferencia personales con oMLX: despliegue en un Mac Studio o MacBook con memoria unificada amplia (el ejemplo de la model card usa 128 GB) para servir un modelo de 30B cuantizado a 4 bits con throughput interactivo.
- Evaluacion de tecnicas de decodificacion especulativa: el repositorio sirve como referencia reproducible para medir tasas de aceptacion, tokens por ciclo y paridad greedy en distintos workloads.
- Integracion en pipelines de CI/CD para tareas de generacion de codigo y tests: la paridad exacta en modo greedy permite usar el borrador sin cambiar las salidas del modelo objetivo.
- Investigacion sobre cuantizacion QAT y repackeo de rejillas: los detalles de repackeo bit-exacto de `uint4` a `group_size=64` son utiles para estudiar el impacto de la rejilla de cuantizacion en borradores especulativos.

## Benchmarks y rendimiento

Datos publicados en la model card, medidos en Apple M5 Max (GPU de 40 nucleos, 128 GB de memoria unificada) con oMLX 0.8.7 y emparejado con `seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit`:

| Workload | Decode base (DFlash OFF) | Decode DFlash-2 (ON) | Tok / ciclo | Tasa de aceptacion | Aceleracion | Paridad greedy |
|---|---:|---:|---:|---:|---:|:---:|
| Programacion Python (`is_valid_bst`, `temp=0`) | 26,6 tok/s | 146,4 tok/s | 9,55 | 93,4% (169/181) | 5,51x | 100% exacta |
| Extraccion JSON estructurada (`temp=0`) | 28,4 tok/s | 143,0 tok/s | 9,86 | 97,6% (122... | no disponible (dato truncado en la informacion) | no disponible |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ya que se trata de un borrador especulativo y no de un modelo evaluado de forma autonoma.

## Requisitos de hardware

- VRAM/memoria estimada para el borrador: 1,87 GB (1,74 GiB) en disco y en memoria al cargar `model.safetensors`; el consumo total depende del modelo objetivo de 30B en 4 bits.
- GPU recomendadas: Apple Silicon con memoria unificada; la model card cita explicitamente Apple M5 Max (40 nucleos GPU, 128 GB). No se documentan requisitos para GPU NVIDIA o AMD.
- Compatibilidad con GPU de consumo: disenado para Apple Silicon (etiquetas `apple-silicon`, `apple-m5`); no hay datos sobre RTX 4090 u otras GPU de consumo.
- Opciones de despliegue: oMLX 0.8.7 o superior y `mlx-vlm` 0.8.1 o superior con `mlx >= 0.32.5`. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Configuracion critica: en oMLX 0.8.7 o superior debe fijarse `"dflash_draft_quant_enabled": false` en el modelo objetivo para evitar una doble cuantizacion del borrador.
- Latencia y throughput: segun la model card, entre 143 y 146 tok/s en decodificacion con DFlash activado en M5 Max, frente a 26,6-28,4 tok/s sin DFlash.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rol | Licencia | Formato |
|---|---:|---|---|---|---|
| Muse-Glimmer-1.5-30B-INT4-DFlash2-MLX-gs64 (este) | ~2,8B | ventana 2048 (sin cache) | Borrador especulativo DFlash-2 | apache-2.0 | safetensors MLX 4-bit |
| `seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit` | 30B (objetivo) | no disponible | Modelo objetivo QAD 4-bit | no disponible en la informacion | safetensors MLX 4-bit |
| `seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit` | 30B (objetivo) | no disponible | Modelo objetivo 6-bit | no disponible en la informacion | safetensors MLX 6-bit |
| `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant` | no disponible | no disponible | Checkpoint base QAT de Meta | no disponible en la informacion | safetensors |

La comparativa se limita a los modelos de la misma coleccion; no se dispone de datos de borradores especulativos alternativos (por ejemplo, EAGLE o Medusa) en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: sin un modelo objetivo compatible no produce respuestas; requiere `DFlash2DraftModel.bind()` para compartir `embed_tokens` y `lm_head`.
- Riesgo de doble cuantizacion: si no se configura `"dflash_draft_quant_enabled": false` en oMLX 0.8.7 o superior, el borrador se cuantiza de nuevo al cargar y se degrada.
- Restriccion de plataforma: disenado para Apple Silicon y la libreria MLX; no hay soporte documentado para CUDA, vLLM ni llama.cpp.
- Contexto limitado: `sliding_window=2048` y `use_cache: false` en las 5 capas; no esta pensado para mantener contexto largo propio.
- Idiomas soportados no disponibles: el comportamiento multilingue depende del modelo objetivo y no esta documentado para el borrador.
- La tasa de aceptacion y la aceleracion dependen del workload; los datos publicados solo cubren dos tareas en modo greedy (`temp=0`).
- El recuento de parametros (~2,8B) esta declarado en la model card y no verificado; no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- Licencia Apache 2.0 en el repositorio del borrador; no se especifica en la informacion disponible la licencia del checkpoint base de Meta ni del modelo objetivo.
- No se documentan sesgos conocidos ni tasas de alucinacion especificas del borrador; al ser un asistente especulativo, la calidad final la determina el modelo objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-INT4-DFlash2-MLX-gs64
- Modelo base QAT: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo objetivo QAD 4-bit: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Modelo objetivo 6-bit: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit
- Coleccion: https://huggingface.co/collections/seudonym/muse-glimmer-15-30b-mlx-dflash-2-6b25cda7faec90e5a1c9dd13
- Paper referenciado (arxiv:2504.13181): https://arxiv.org/abs/2504.13181
- Paper referenciado (arxiv:2609.19969): https://arxiv.org/abs/2609.19969
