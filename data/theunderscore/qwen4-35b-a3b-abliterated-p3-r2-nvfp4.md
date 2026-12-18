# TheUnderscore/Qwen4-35B-A3B-abliterated-P3-r2-NVFP4

## Resumen

Qwen4-35B-A3B-abliterated-P3-r2-NVFP4 es una cuantización en NVFP4 (float4 de 4 bits con grupos de 16) de un merge entre el modelo base Qwen/Qwen4-35B-A3B y un LoRA de "abliteration" (eliminación de rechazos) denominado abliterated-P3 r2, procedente de SC117/Qwen4-35B-A3B-abliterated-UD-GGUF. Lo publica el usuario TheUnderscore en Hugging Face y el resultado reduce el checkpoint de 113,7 GB en BF16 a 47,0 GB manteniendo en BF16 las capas sensibles (atención, embeddings, normas, lm_head y MTP).

El modelo es un MoE multimodal de tipo image-text-to-text con arquitectura Qwen4 (etiqueta `qwen4_moe`) y dispone de mecanismo de decodificación especulativa MTP (multi-token prediction). Su relevancia práctica radica en que permite ejecutar un modelo de 35B totales con solo ~3B activos en dos GPU V100 de 16 GB mediante el runtime ReVolta, algo imposible con vLLM estándar en SM70.

La ficha describe el checkpoint cuantizado, no el modelo original: el autor remite a la model card de Qwen/Qwen4-35B-A3B para instrucciones de prompting y detalles de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`), con MTP y "hyper-connections" |
| Parametros totales | 35B (según el nombre del modelo; el recuento del Hub no está verificado) |
| Parametros activos | ~3B (según el nombre del modelo; no verificado) |
| Longitud de contexto | 131.072 tokens (valor usado en el comando de ejemplo con `--max-model-len 131072`) |
| Tipos de cuantizacion | NVFP4 (float4, grupo 16) en expertos MoE; FP8 E4M3 por tensor en tabla n-gram (PLE/Engram); BF16 en atención, embeddings, normas, lm_head, MTP y hyper-connections |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers), con `hf_quant_config.json` (producer: modelopt 0.48.0, `quant_algo: MIXED_PRECISION`) |

## Arquitectura y entrenamiento

El checkpoint es un merge de dos fuentes en BF16 GGUF: el modelo base Qwen/Qwen4-35B-A3B (912 tensores, 112,8 GB) y el LoRA abliterated-P3 r2 en F16 (156 tensores) de SC117. El merge se realizó con `llama-export-lora`, se revirtió a safetensors mediante un exportador inverso GGUF->HF escrito a mano (`step3b_export_hf.py`) y se validó bit a bit (912/912 tensores idénticos) antes de cuantizar. La cuantización se hizo con `nvidia-modelopt` 0.48.0, con cuantizadores basados en amax y sin datos (data-free), en streaming por CPU y experto a experto.

La innovación técnica principal es la cuantización fusionada de gate_proj y up_proj de cada experto como un único tensor con escala global compartida (`amax / (6 * 448)`), requisito del camino "skinny MoE" de ReVolta en SM70; si se cuantizan por separado, ReVolta cae al fallback TurboMind, que añade ~1,45 GiB por GPU y no cabe en 2x16 GB. La tabla n-gram (PLE/Engram) se cuantiza a FP8 E4M3 por tensor y pesa ~20 GB del total, quedando fijada en RAM durante la inferencia. No hay datos en la información proporcionada sobre el entrenamiento del modelo base (tokens, composición del dataset, RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento en modo multimodal image-text-to-text (pipeline `image-text-to-text`).
- Decodificación especulativa mediante MTP (multi-token prediction), configurable con `num_speculative_tokens` (3 en el ejemplo del autor).
- Contexto largo de hasta 131.072 tokens con KV cache en host (`long_context_kv` con `host_store_gib: 28`).
- Comportamiento "uncensored" derivado del LoRA de abliteration, que elimina los mecanismos de rechazo del modelo base.
- Compatibilidad con endpoints (`endpoints_compatible` en los tags del Hub).
- Capacidades de tool calling, agentes o multilingüismo: no disponibles en la información proporcionada.

## Casos de uso

- Inferencia local en hardware legacy: despliegue en 2x V100-16GB con ReVolta y tensor parallelism 2, aprovechando la cuantización NVFP4 para reducir el checkpoint de 113,7 GB a 47,0 GB y el offload de la tabla PLE a RAM.
- Procesamiento de documentos largos con imágenes: el contexto de 131.072 tokens y el pipeline image-text-to-text permiten analizar informes extensos con figuras en una sola pasada, con KV cache en host para no agotar la VRAM.
- Generación de código y asistencia técnica sin filtros de contenido: el merge abliterated permite respuestas sin rechazos en dominios sensibles (seguridad ofensiva, análisis de malware) donde el modelo base se negaría.
- Servicio de chat con throughput moderado: `--max-num-seqs 4` y decodificación especulativa MTP de 3 tokens reducen la latencia por token en un entorno de 2 GPU.
- Experimentación en investigación sobre abliteration y cuantización extrema: el repositorio incluye los scripts de merge y validación round-trip, útiles para reproducir el pipeline con otros LoRA.
- Evaluación de cuantización mixta NVFP4/FP8/BF16: sirve como caso de estudio de cómo mantener en BF16 las capas críticas (atención, lm_head, MTP) mientras se cuantizan los expertos MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM: el checkpoint ocupa 47,0 GB; el autor lo ejecuta en 2x V100-16GB con `tensor_parallel_size=2`, `gpu-memory-utilization 0.93`, `cpu-offload-gb 1` y `cpu-offload-params embed_tokens`.
- RAM del host: la tabla n-gram (PLE) de ~20 GB queda fijada en RAM; el KV cache de contexto largo usa `host_store_gib: 28`.
- GPU recomendadas: V100-16GB (SM70, probado con ReVolta 0.3.0). No hay datos de otras GPU.
- Runtime obligatorio: ReVolta (probado en 0.3.0). vLLM estándar no puede cargar `modelopt_mixed` en SM70 (capacidad mínima 89 según el autor).
- Configuración de ejemplo: `--kernel-config` con `long_context_kv` en host, `--kv-transfer-config` con `TieringOffloadingSpec` y `--speculative-config` con `method: mtp`, `num_speculative_tokens: 3`, `attention_backend: FLASH_ATTN_V100`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-P3-r2-NVFP4 (este) | 35B totales / ~3B activos | 131.072 | NVFP4 + FP8 + BF16 mixta | Apache 2.0 | Hugging Face, 87 descargas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | BF16 (113,7 GB) | Apache 2.0 | Hugging Face |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / ~3B activos | no disponible | GGUF (UD) | no disponible | Hugging Face |

El checkpoint cuantizado es el único de los tres diseñado para ejecutarse en SM70 con 2x16 GB; el base en BF16 requiere 113,7 GB y la variante GGUF de SC117 no declara cuantización NVFP4 ni el camino de ReVolta.

## Limitaciones y advertencias

- El merge abliterated elimina los rechazos del modelo base: puede generar contenido dañino o inapropiado sin filtros, lo que exige controles adicionales en producción.
- La cuantización NVFP4/FP8 puede degradar la calidad respecto al BF16 original; no hay benchmarks publicados que lo cuantifiquen.
- Dependencia exclusiva de ReVolta: no funciona con vLLM estándar en SM70 y no hay datos de compatibilidad con otras GPU o runtimes.
- La tabla PLE de ~20 GB debe residir en RAM del host, lo que impone un requisito de memoria del sistema elevado.
- El autor advierte de que el recuento de parámetros del Hub no está verificado; los 35B/3B proceden del nombre del modelo.
- Idiomas soportados no disponibles; no se puede garantizar cobertura multilingüe.
- Licencia Apache 2.0 heredada del base, pero el LoRA de abliteration no declara licencia propia en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/TheUnderscore/Qwen4-35B-A3B-abliterated-P3-r2-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Repositorio del LoRA: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- LoRA F16: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/resolve/main/Qwen4-35B-A3B-abliterated-P3-LoRA-r2-F16.gguf
- Documentación del merge: https://huggingface.co/TheUnderscore/Qwen4-35B-A3B-abliterated-P3-r2-NVFP4/blob/main/apply_lora_gguf.md
- Licencia: https://huggingface.co/Qwen/Qwen4-35B-A3B/blob/main/LICENSE
- Runtime ReVolta: https://github.com/Leonccaa/ReVolta
