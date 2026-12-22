# TomatoFrank/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit

## Resumen

Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit es un modelo borrador (*draft model*) de decodificación especulativa DFlash-2, empaquetado en formato MLX de 4 bits para Apple Silicon. Lo publica el usuario TomatoFrank como redistribución de `seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit`, y deriva del modelo base de Meta `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant`. No es un modelo autónomo: funciona como asistente de un modelo objetivo Muse-Glimmer 1.5 de 30B, compartiendo en tiempo de ejecución `embed_tokens` y `lm_head`.

Su relevancia radica en que acelera la inferencia del modelo objetivo en hardware de Apple mediante decodificación especulativa con bloques de 16 tokens, manteniendo una huella de pesos de solo 1,87 GB. Incorpora además innovaciones poco habituales: convoluciones dinámicas por capa, un selector de candidatos basado en libros de códigos de predecesor y sucesor, y una cuantización QAT de 4 bits con `group_size=64` repackeada de forma bit-exacta desde la rejilla QAT original de Meta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `DFlash2DraftModel` (transformer de 5 capas con convoluciones dinámicas), clase `DFlash2DraftModel` en `mlx-vlm` |
| Parametros totales | ~2,8B (según la model card; el recuento de parámetros del repo no está verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | `sliding_window=2048` en las 5 capas, con `use_cache: false`; el contexto efectivo depende del modelo objetivo |
| Tipos de cuantizacion | MLX 4-bit affine, `group_size=64`, escalas y sesgos en `bfloat16`; 45 tensores permanecen sin cuantizar en `bfloat16` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `safetensors` (153 tensores, 1,87 GB / 1,74 GiB), librería `mlx` |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa DFlash-2 con 5 capas, tamaño oculto de 6656 e intermedio de 19968 con activación SwiGLU y `rms_norm_eps=1e-5`. La atención usa 32 cabezas de consulta y 8 de clave/valor con `head_dim=128`, y ventana deslizante de 2048 en todas las capas sin caché KV. Cada capa incorpora dos convoluciones dinámicas (`attention_conv` y `mlp_conv`) con `conv_kernel_size=2` y `conv_group_size=16`, que modulan la representación en función del contexto local.

La decodificación especulativa se configura con `block_size=16`, `mask_token_id=201818` y `target_layer_ids=[1, 13, 25, 37, 49]`, es decir, el borrador fusiona estados ocultos de cinco capas del modelo objetivo mediante una proyección `fc`. El selector de candidatos (`selector_rank=256`, `selector_top_k=16`) emplea dos libros de códigos de 202048 entradas (predecesor y sucesor) más una proyección oculta, todos en `bfloat16`. La cuantización se repackea bit-exactamente desde los pesos QAT `fractional_q4` de Meta con `gs=256` a `gs=64`, replicando escalas y sesgos cuatro veces; la model card reporta un error RMS relativo inferior al 1 %. No se documentan datos de entrenamiento, número de tokens ni etapas de RLHF o DPO.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa DFlash-2 en bloques de 16.
- Fusión de estados ocultos de cinco capas del modelo objetivo (`target_layer_ids=[1, 13, 25, 37, 49]`).
- Selección de candidatos mediante libros de códigos de predecesor y sucesor con `top_k=16`.
- Convoluciones dinámicas causales por capa para modelar dependencias locales.
- Ejecución en Apple Silicon mediante `mlx`, `mlx-vlm` y `oMLX`.
- No es un modelo de chat ni de razonamiento autónomo: no genera respuestas finales por sí solo.
- Capacidades multilingües, tool calling, agentes y visión: no disponibles en esta ficha (dependen del modelo objetivo).

## Casos de uso

- Aceleración de inferencia de Muse-Glimmer 1.5 30B en Mac con Apple Silicon: se carga como borrador junto al modelo objetivo y se obtiene un aumento de throughput medido en 77,38 tokens/s frente a 51,15 tokens/s con la cuantización del borrador desactivada, según el informe independiente del autor.
- Despliegue local en portátiles y equipos de escritorio con chip M5 Max: la huella de 1,87 GB permite mantener el borrador en memoria unificada junto al modelo objetivo de 30B cuantizado.
- Servicios de generación de texto en producción sobre macOS: integrado en `oMLX` o `mlx-vlm`, reduce la latencia por token sin cambiar la calidad del modelo objetivo, ya que la verificación recae en el objetivo.
- Experimentación con decodificación especulativa: sirve como referencia reproducible para comparar `block_size=16`, `dflash_draft_quant_enabled` en `true` y `false`, y paridad de calidad sobre un conjunto de 80 ítems.
- Investigación en cuantización QAT: el repackeo bit-exacto de `gs=256` a `gs=64` con escalas en `bfloat16` es un caso de estudio para preservar precisión en formatos MLX de 4 bits.
- Evaluación de selectores de candidatos basados en libros de códigos: los tensores `predecessor_codebook` y `successor_codebook` permiten analizar el impacto de `selector_top_k` en la tasa de aceptación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. El único dato de rendimiento proporcionado es el throughput de decodificación especulativa medido por el autor en Apple M5 Max con oMLX 0.8.8:

| Configuracion | Throughput |
|---|---|
| `dflash_draft_quant_enabled=true` | 77,38 tokens/s |
| `dflash_draft_quant_enabled=false` | 51,15 tokens/s |

El informe independiente indica que el borrador superó las comprobaciones de carga, generación corta, calidad sobre 80 ítems, DFlash desactivado y paridad con `block_size=16` frente al modelo objetivo complementario.

## Requisitos de hardware

- VRAM/memoria unificada para el borrador: 1,87 GB (1,74 GiB) en pesos `safetensors`; el modelo objetivo de 30B cuantizado a 4 bits requiere memoria adicional no especificada en la información disponible.
- GPU recomendadas: Apple Silicon con memoria unificada; el autor cita Apple M5 y Apple M5 Max. No hay datos para A100, H100 ni RTX 4090, ya que el formato MLX está orientado a Apple Silicon.
- Cabe en GPU de consumo: sí, en equipos Apple Silicon con memoria unificada suficiente para el borrador más el objetivo; no aplica a GPU NVIDIA en este formato.
- Opciones de despliegue: `oMLX` (versión 0.8.7 o superior, con la nota de configuración), `mlx-vlm` y la librería `mlx`.
- Latencia y throughput: 77,38 tokens/s con `dflash_draft_quant_enabled=true` y 51,15 tokens/s con `false` en Apple M5 Max bajo el protocolo documentado por el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit (este) | ~2,8B (borrador) | `sliding_window=2048` | MLX 4-bit, `safetensors` | Apache 2.0 | Borrador DFlash-2 para objetivo de 30B |
| `seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit` | 30B (objetivo) | no disponible | MLX 4-bit | no disponible | Modelo objetivo compatible |
| `seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit` | 30B (objetivo) | no disponible | MLX 6-bit | no disponible | Modelo objetivo compatible en 6 bits |
| `TomatoFrank/Muse-Glimmer-1.5-30B-abliterated-QAD-INT4-MLX-4bit` | 30B (objetivo) | no disponible | MLX 4-bit | no disponible | Objetivo complementario citado por el autor |

No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere un modelo objetivo Muse-Glimmer 1.5 30B compatible y comparte `embed_tokens` y `lm_head` en tiempo de ejecución.
- En oMLX 0.8.7 el valor por defecto `dflash_draft_quant_enabled=true` puede recuantizar el borrador al cargarlo; la model card original recomienda `false`, mientras que el informe local del autor midió mejor throughput con `true`. Es necesario hacer A/B en el entorno propio.
- La cuantización introduce un error RMS relativo inferior al 1 % y un redondeo medio de escalas de aproximadamente el 0,5 % (1 ULP de BF16); no es una conversión sin pérdida.
- El recuento de parámetros del repositorio no está verificado; el tamaño de ~2,8B proviene de la model card.
- No hay información sobre sesgos, riesgo de alucinación ni idiomas soportados; estas propiedades dependen del modelo objetivo.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribución y aviso correspondientes.
- El repositorio es una redistribución de un tercero, no un entrenamiento ni una conversión nueva; la procedencia y el manifiesto `SHA256SUMS` se verificaron antes de la subida según la model card.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente utilizable en vLLM, TGI, llama.cpp ni Ollama.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/TomatoFrank/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Repositorio upstream redistribuido: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAT-INT4-DFlash2-MLX-4bit
- Modelo base QAT: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Modelo objetivo complementario: https://huggingface.co/TomatoFrank/Muse-Glimmer-1.5-30B-abliterated-QAD-INT4-MLX-4bit
- Benchmark independiente en Apple M5 Max: https://huggingface.co/TomatoFrank/muse-glimmer-1.5-omlx-m5-max-benchmark
- Informe versionado oMLX 0.8.8: https://huggingface.co/TomatoFrank/muse-glimmer-1.5-omlx-m5-max-benchmark/blob/main/benchmarks/omlx-0.8.8/README.md
- Modelo objetivo QAD INT4: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-QAD-INT4-MLX-4bit
- Modelo objetivo oQ6e 6-bit: https://huggingface.co/seudonym/Muse-Glimmer-1.5-30B-oQ6e-MLX-6bit
- Colección MLX DFlash-2: https://huggingface.co/collections/seudonym/muse-glimmer-15-30b-mlx-dflash-2-6b25cda7faec90e5a1c9dd13
- Paper referenciado (arXiv 2504.13181): https://arxiv.org/abs/2504.13181
- Paper referenciado (arXiv 2609.19969): https://arxiv.org/abs/2609.19969
