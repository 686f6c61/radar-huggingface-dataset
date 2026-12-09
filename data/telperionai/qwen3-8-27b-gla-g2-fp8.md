# TelperionAI/Qwen3.8-27B-GLA-g2-FP8

## Resumen

Qwen3.8-27B-GLA-g2-FP8 es la versión cuantizada a FP8 del retrofit Grouped Latent Attention (GLA-g2) sobre Qwen3.8-27B, desarrollado por TelperionAI. Se trata de un checkpoint de 27.829.465.840 parámetros (unos 27,8 mil millones) que sustituye la atención completa de las 16 capas de atención del modelo base por una variante de atención latente agrupada en dos grupos, reduciendo el KV cache por token a la mitad (de 32 KiB a 16 KiB por GPU en TP=2) sin reentrenamiento. La cuantización FP8 reduce el peso de los pesos de 55,7 GB a 31,5 GB.

El modelo conserva el torreón de visión y la cabeza MTP (multi-token prediction) del modelo base, por lo que mantiene capacidades multimodales. Su relevancia actual reside en que demuestra que es posible comprimir el KV cache de un transformer de atención completa mediante una modificación arquitectónica aplicada a posteriori, manteniendo el rendimiento en tareas de ingeniería de software: 0,403 en SWE-bench Verified frente a 0,395 del base en bf16.

La limitación práctica más importante es que utiliza una arquitectura de atención personalizada que no carga en `transformers` ni en vLLM estándar: requiere el plugin experimental `qwen-mla-vllm` y GPUs Hopper o Blackwell para el kernel block-FP8. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con Grouped Latent Attention (GLA-g2) en 16 capas de atención completa; incluye torre de visión y cabeza MTP |
| Parametros totales | 27.829.465.840 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP8 e4m3 con escalas de bloque 128×128 (compressed-tensors); activaciones FP8 dinámicas por token en grupos de 128; capas latentes, embeddings, lm_head, visión y MTP en bf16; KV cache FP8 por defecto (conmutable a bf16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.8-27B y aplica un retrofit de Grouped Latent Attention con dos grupos (GLA-g2) sobre las 16 capas de atención completa, sin reentrenamiento. El resto de la arquitectura (MLPs, capas de atención lineal, `o_proj`, embeddings y normas) se hereda del build FP8 block-AWQ del modelo base, con suavizado AWQ aplicado únicamente a los MLPs. Las proyecciones latentes (`kv_a_proj`, `k_up_proj`, `v_up_proj`, `k_rope_proj`) y las normas de atención se mantienen en bf16, igual que las proyecciones lineales `in_proj_a`/`in_proj_b`, los embeddings y el `lm_head`. La `q_proj` se recuantiza desde los pesos bf16 del retrofit con el paso FP8 sin calibración del recetario (bloque 128×128, amax/448).

La cuantización FP8 utiliza el formato compressed-tensors con pesos FP8 e4m3 y escalas de bloque 128×128, mientras que las activaciones se cuantizan dinámicamente por token en grupos de 128. El KV cache es FP8 por defecto con escalas por capa calibradas sobre este modelo (config `mla_kv_cache_scales`), y puede conmutarse a bf16. No se dispone de información sobre el número de tokens de entrenamiento ni sobre la composición del dataset, ya que la cuantización no implica entrenamiento adicional. La innovación técnica principal es la reducción del KV cache por token a la mitad (16 KiB frente a 32 KiB en TP=2) manteniendo el rendimiento en tareas agénticas de código.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento con modo thinking activable (parser `qwen3` en vLLM).
- Resolución de tareas de ingeniería de software y edición de código en repositorios reales (SWE-bench Verified).
- Capacidades de visión: conserva la torre de visión del modelo base e imágenes funcionan igual que en el base.
- Decodificación especulativa mediante la cabeza MTP del modelo base (configurable con `--speculative-config`).
- Soporte de tool calling y function calling: no confirmado explícitamente en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades de audio: no disponibles.

## Casos de uso

- Reparación automática de bugs en repositorios: el modelo resuelve instancias de SWE-bench Verified con contexto recuperado por BM25, por lo que encaja en pipelines de resolución de issues con contexto de código largo y thinking activado.
- Agentes de código en producción: con la cabeza MTP y decodificación especulativa (k=3) se obtienen 54 tok/s a 1 petición concurrente y 294 tok/s a 8 en RTX PRO 6000, adecuado para asistentes de programación interactivos.
- Servicio de chat con contexto largo: la reducción del KV cache a 16 KiB por token y GPU en TP=2 permite atender conversaciones multi-turno con menor presión de memoria que el modelo base.
- Análisis de documentos con imágenes: al conservar la torre de visión, puede procesar capturas, diagramas o documentos escaneados junto con texto.
- Despliegue en clústeres con GPUs Blackwell: el soporte de block-FP8 con `CutlassFp8BlockScaledMMKernel` permite servir el modelo en RTX PRO 6000 (TP=1 y TP=2 verificado) con 31,5 GB de pesos.
- Evaluación comparativa de arquitecturas de atención: sirve como referencia para medir el impacto de GLA-g2 en latencia, throughput y calidad frente a Qwen/Qwen3.8-27B-FP8 en el mismo harness.
- Generación de parches en CI/CD: la reducción de tokens de salida a 0,82× respecto al base bf16 en SWE-bench abarata el coste por tarea en pipelines automatizados.

## Benchmarks y rendimiento

SWE-bench Verified con evalscope, contexto recuperado por BM25 (`princeton-nlp/SWE-bench_bm25_40K`), thinking activado, temperatura 1,0 y 500 instancias:

| Modelo | Runs | Resueltos | vs base bf16 (IC 95% emparejado) | Tokens de salida |
|---|---|---|---|---|
| Qwen3.8-27B (bf16) | 4 | 0,395 | — | 1,00× |
| Qwen/Qwen3.8-27B-FP8 | 3 | 0,399 | +0,5 [−1,5, +2,5] | 1,00× |
| Qwen3.8-27B-GLA-g2 (bf16) | 3 | 0,394 | −0,1 [−2,1, +2,0] | 0,86× |
| Qwen3.8-27B-GLA-g2-FP8 | 3 | 0,403 (204/199/202) | +0,9 [−1,2, +2,9] | 0,82× |

Rendimiento de servicio (MLA-FP8, TP=1, RTX PRO 6000, KV cache FP8 por defecto): 43 tok/s a 1 petición concurrente y 225 tok/s a 8 sin MTP; 54 tok/s y 294 tok/s con MTP k=3. Con KV cache FP8 en esa GPU, k=3 dio 1,6× en el build bf16 y 1,3× en el FP8 a 1 petición concurrente. No se ha ejecutado un benchmark completo.

## Requisitos de hardware

- Pesos: 31,5 GB en FP8, frente a 55,7 GB del retrofit en bf16 y 55,6 GB del base bf16.
- VRAM estimada para inferencia: no disponible de forma oficial; los pesos FP8 requieren al menos ~32 GB, más KV cache y activaciones.
- GPU verificadas: RTX PRO 6000 (Blackwell) en TP=1 y TP=2 con vLLM 0.27.1.
- GPUs requeridas: Hopper o Blackwell para block-FP8 en vLLM; solo Blackwell ha sido verificado. El primer arranque compila el kernel de decodificación con `nvcc` y `ninja`; sin ellos se usa un fallback Triton más lento.
- Consumer GPU: no confirmado; no se ha verificado en GeForce.
- Despliegue: exclusivamente vLLM con el plugin `qwen-mla-vllm` (experimental). No carga en `transformers` ni en vLLM estándar. En GPUs solo PCIe sin NVLink (RTX PRO o GeForce) añadir `--disable-custom-all-reduce` con TP=2.
- Para servicio solo texto: `--limit-mm-per-prompt '{"image": 0, "video": 0}'`.
- Latencia y throughput: 43/225 tok/s (1/8 concurrentes) sin MTP y 54/294 tok/s con MTP k=3 en RTX PRO 6000, TP=1.

## Comparativa con modelos similares

| Modelo | Parámetros | Pesos | KV cache/token/GPU (TP=2, bf16) | SWE-bench Verified | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3.8-27B (bf16) | ~27,8B | 55,6 GB | 32 KiB | 0,395 | no disponible | Hugging Face |
| Qwen/Qwen3.8-27B-FP8 | ~27,8B | 30,9 GB | 32 KiB | 0,399 | no disponible | Hugging Face |
| Qwen3.8-27B-GLA-g2 (bf16) | ~27,8B | 55,7 GB | 16 KiB | 0,394 | Apache 2.0 | Hugging Face |
| Qwen3.8-27B-GLA-g2-FP8 | 27,8B | 31,5 GB | 16 KiB | 0,403 | Apache 2.0 | Hugging Face |

## Limitaciones y advertencias

- No carga en `transformers` ni en vLLM estándar: requiere el plugin experimental `qwen-mla-vllm` y vLLM 0.27.1 exactamente.
- El plugin es experimental y ha visto poco uso real; solo está verificado en RTX PRO 6000 (Blackwell) con TP=1 y TP=2.
- Necesita GPU Hopper o Blackwell para block-FP8; en otras GPUs el comportamiento no está garantizado.
- El primer arranque requiere `nvcc` y `ninja` para compilar el kernel; sin ellos el rendimiento cae al fallback Triton.
- Los resultados de SWE-bench tienen intervalos de confianza amplios que cruzan cero: la mejora de +0,9 puntos frente al base bf16 no es estadísticamente concluyente.
- Las mediciones de MTP provienen de una única GPU de muy alto ancho de banda; el beneficio puede variar en otro hardware.
- No se han publicado datos sobre sesgos, riesgo de alucinación, cobertura idiomática ni longitud de contexto.
- No se ha ejecutado un benchmark de rendimiento completo.
- Licencia Apache 2.0: permite uso comercial, pero la dependencia del plugin experimental añade riesgo operativo en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TelperionAI/Qwen3.8-27B-GLA-g2-FP8
- Modelo base (retrofit GLA-g2): https://huggingface.co/TelperionAI/Qwen3.8-27B-GLA-g2
- Build FP8 block-AWQ del base: https://huggingface.co/TelperionAI/Qwen3.8-27B-FP8-block-AWQ
- Plugin de servicio vLLM: https://github.com/sootaugur/qwen-mla-vllm
