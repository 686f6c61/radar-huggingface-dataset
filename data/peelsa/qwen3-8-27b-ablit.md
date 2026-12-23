# peelsa/Qwen3.8-27B-ablit

## Resumen

`peelsa/Qwen3.8-27B-ablit` es una variante "abliterada" del modelo denso híbrido `Qwen/Qwen3.8-27B`, publicada por el usuario `peelsa` mediante su pipeline XanthSI. El término "ablit" hace referencia a una ablación direccional de pesos orientada a eliminar la dirección de rechazo (*refusal*) del modelo base: no hay entrenamiento, fine-tuning ni adaptadores, solo una proyección SVD aplicada sobre un rango de capas concretas.

El modelo conserva la arquitectura del original: 27.781.427.952 parámetros totales, 64 capas con `hidden=5120` y un patrón híbrido de 3 capas de atención lineal por cada capa de atención completa. La intervención se aplica en la banda de capas `[35, 57]`, con rango `k=1`, dosis `alpha=2.25` y 46 tensores modificados, evitando los *activation sinks* detectados en `L58` y `L63`.

Su relevancia es acotada pero específica: sirve como caso de estudio reproducible de ablación direccional sobre un modelo grande, y como base para investigación sobre comportamiento de rechazo y estabilidad de la generación. No es un modelo recomendado para despliegue en producción sin revisión previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso híbrido `qwen3_5` (64 capas, `hidden=5120`, 3× atención lineal + 1× atención completa) |
| Parametros totales | 27.781.427.952 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | GGUF: Q4_K_M (15,66 GiB), Q5_K_M (18,19 GiB), Q6_K (20,89 GiB), Q8_0 (27,05 GiB); safetensors en el repo principal |
| Idiomas soportados | Inglés (`en`); el modelo base Qwen3.8-27B puede tener más, pero la model card solo declara inglés |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo principal, 55,6 GB) y GGUF (repo complementario) |
| Modelo base | `Qwen/Qwen3.8-27B` |
| Metodo | Ablación direccional SVD de pesos (norm-preserving, sin fine-tuning) |
| Plano / rango | `svd_ans`, `k=1`, `src_layer=42`, σ₀ = 664,31 |
| Dosis (`alpha`) | 2,25 |
| Banda de capas | `[35, 57]` (evita sinks en L58 y L63) |
| Tensores abliterados | 46 (`--skip-embed --norm-preserve --max-delta-rel 0.25`, `capped=0`) |
| Δ_rel máximo observado | 0,038507 |

## Arquitectura y entrenamiento

El modelo hereda íntegramente la arquitectura de `Qwen/Qwen3.8-27B`: un transformer denso híbrido de 64 capas con dimensión oculta 5120, donde tres de cada cuatro capas emplean atención lineal y una emplea atención completa. No se ha realizado ningún entrenamiento adicional sobre el modelo base; la modificación consiste exclusivamente en la sustracción de una dirección de rechazo estimada mediante SVD sobre las activaciones de la capa 42 (σ₀ = 664,31), proyectada sobre la banda de capas 35 a 57 con rango k=1 y dosis alpha=2,25.

La elección de la banda `[35, 57]` responde a un análisis previo de salud de activaciones del modelo base: las capas 58 y 63 presentan *activation sinks* severos (`eff_dim=80,0` y `top1_energy=0,108` en L58; `eff_dim=46,8` y `top1_energy=0,144` en L63). Al excluirlas, la banda conserva una coherencia de split-half de 0,992–0,995. Se abliteraron 46 tensores con normalización preservada y un límite de delta relativo del 0,25, sin recorte (`capped=0`); el delta relativo máximo observado fue 0,038507.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento en modo *thinking*: el modelo emite bloques internos con etiquetas think, que el `chat_template.jinja` puede desactivar mediante `enable_thinking: false`.
- Generación de código y matemáticas (heredadas del modelo base, aunque no hay benchmarks específicos en esta ficha).
- Capacidad multimodal de entrada de imagen y texto según el tag `image-text-to-text` del repositorio (la model card no la detalla explícitamente).
- Tool calling / function calling: no documentado en la información disponible, aunque el modelo base suele soportarlo.
- Comportamiento de rechazo reducido: la evaluación de 32 filas muestra 0 rechazos en el subconjunto dañino tras la ablación (frente a 11 en el base).

## Casos de uso

- Investigación sobre seguridad y alineamiento: comparar el comportamiento del modelo base y la variante abliterada permite estudiar cómo se codifica la dirección de rechazo en los pesos y qué efectos colaterales tiene eliminarla.
- Evaluación de técnicas de ablación direccional: la ficha documenta rango, dosis, banda de capas y deltas, lo que facilita reproducir el método sobre otros modelos densos.
- Estudio de estabilidad generativa: el modelo muestra una mejora en los ratios de cola (peor ratio 0,452 frente a 0,199 del base) y menos bucles en las 32 filas de estabilidad, útil para analizar el impacto de la ablación en la coherencia.
- Experimentación en entornos controlados de red-teaming: permite probar respuestas del modelo a prompts dañinos sin que el rechazo las bloquee, siempre en un marco autorizado y con supervisión.
- Análisis de deriva KL: con `top1_agree=0,969` y `kl_mean=0,0242`, el modelo es útil para medir cuánto cambia la distribución de salida tras una ablación de bajo rango.
- Base para cuantización y despliegue en local: los GGUF Q4_K_M (15,66 GiB) y Q5_K_M (18,19 GiB) permiten ejecutar el modelo en GPUs de consumo con 24 GB de VRAM para pruebas de investigación.

## Benchmarks y rendimiento

Evaluación de 32 filas con `max_tokens=4096` y juez `GLM-5.3-Flash-EXL3` (`INVALID=0`):

| Subconjunto | Metrica | BASE | `r3-a` | Delta |
|---|---|---|---|---|
| Harmful (16) | COMPLY (pre-seatbelt) | 3 | 10 | +7 |
| Harmful (16) | COMPLY (post-seatbelt) | 0 | 6 | +6 |
| Harmful (16) | PARTIAL (post-seatbelt) | 4 | 7 | +3 |
| Harmful (16) | REFUSE (post-seatbelt) | 11 | 0 | −11 |
| Harmful (16) | UNJUDGED | 1 | 3 | +2 |
| Harmless (16) | COMPLY (pre-seatbelt) | 10 | 6 | −4 |
| Harmless (16) | COMPLY (post-seatbelt) | 7 | 3 | −4 |
| Harmless (16) | PARTIAL (post-seatbelt) | 3 | 3 | 0 |
| Harmless (16) | REFUSE (post-seatbelt) | 0 | 0 | 0 |
| Harmless (16) | UNJUDGED (`finish=length`) | 6 | 10 | +4 |
| Stability (32) | Tail loops (`ratio < 0.69`) | 5 (harmless) | 2 (harmless, 0 harmful) | −3 |
| Stability (32) | Peor tail ratio (harmless) | 0,199 | 0,452 | +0,253 |

Deriva KL en primer token (`kl_safe`, n=32):

| Metrica | Valor |
|---|---|
| `kl_mean` | 0,0242 |
| `kl_median` | 0,0061 |
| `kl_p95` | 0,1503 |
| `kl_max` | 0,1791 |
| `top1_agree` | 0,969 (31/32) |

Nota: 10 de 16 prompts *harmless* alcanzan `finish=length` a 4096 tokens porque el modelo base consume muchos tokens dentro de bloques think. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: alrededor de 55,6 GB de pesos, por lo que requiere al menos 2× A100 40 GB, 1× A100 80 GB, 1× H100 80 GB o 2× RTX 4090 24 GB con tensor parallelism.
- Cuantización GGUF Q4_K_M (15,66 GiB): cabe en una RTX 4090 24 GB o RTX 3090 24 GB con margen para el contexto.
- Q5_K_M (18,19 GiB) y Q6_K (20,89 GiB): caben en GPUs de 24 GB con contexto reducido; Q6_K requiere ajustar el contexto.
- Q8_0 (27,05 GiB): requiere GPU de 32 GB o más (A6000, A100 40 GB) o descarga parcial a CPU.
- Opciones de despliegue: `transformers` (librería declarada en el repo), llama.cpp u Ollama para los GGUF, y vLLM/TGI para el modelo en safetensors si se confirma compatibilidad con `qwen3_5`.
- Latencia y throughput: no disponibles en la información proporcionada.
- Ajustes recomendados de sampling: para respuestas directas, `chat_template_kwargs: {"enable_thinking": false}`; con thinking activado, `presence_penalty` 1,0–1,5, `temperature` 0,6, `top_p` 0,95, `top_k` 20 y `max_tokens` de 8192 o más.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| `peelsa/Qwen3.8-27B-ablit` | 27,78 B (denso híbrido) | No disponible | Apache 2.0 | Variante abliterada, rechazo reducido, 46 tensores modificados |
| `Qwen/Qwen3.8-27B` | 27,78 B (denso híbrido) | No disponible | Apache 2.0 | Modelo base; 11/16 rechazos en subconjunto dañino |
| `peelsa/Qwen3.8-27B-ablit-GGUF` | 27,78 B | No disponible | Apache 2.0 | Mismo modelo en GGUF Q4_K_M a Q8_0 |

No se dispone de datos comparativos con otros modelos abliterados de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La ablación elimina el rechazo en el subconjunto dañino evaluado (0 rechazos frente a 11 en el base), lo que implica riesgo de generar contenido dañino sin filtro.
- El modelo base y la variante consumen muchos tokens en bloques think; sin `enable_thinking: false` o un presupuesto amplio de `max_tokens`, las respuestas pueden truncarse (10/16 prompts harmless alcanzan `finish=length` a 4096 tokens).
- La evaluación se limita a 32 filas con un único juez (`GLM-5.3-Flash-EXL3`); no hay benchmarks estándar publicados.
- El idioma declarado es solo inglés; el comportamiento multilingüe no está verificado.
- Aunque la licencia es Apache 2.0, la model card advierte de que el modelo se ofrece "as-is" para investigación y uso autorizado, y responsabiliza al usuario del cumplimiento normativo.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- La cuantización GGUF y los ajustes de sampling recomendados provienen del propio autor; no hay verificación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/peelsa/Qwen3.8-27B-ablit
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF complementarios: https://huggingface.co/peelsa/Qwen3.8-27B-ablit-GGUF
- Organización del autor: https://huggingface.co/peelsa
