# sai-org/Kirb-LH-Big

## Resumen

Kirb-LH-Big es un modelo de lenguaje causal de ~7B parámetros desarrollado por sai-org, construido sobre la arquitectura Qwen2 y derivado del modelo base `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`. Está orientado a tareas de razonamiento matemático, investigación y tareas de horizonte largo, con una longitud de contexto configurada de 131.072 tokens. Se distribuye bajo licencia MIT en formato safetensors fragmentado y en precisión float16.

El checkpoint actual (denominado WSP v6a) no es un entrenamiento convencional: los pesos fueron reemplazados el 19 de diciembre de 2026 mediante una edición en el espacio de pesos (weight-space edit) que mezcla selectivamente los tensores del modelo original con los del modelo base. Concretamente, las proyecciones de atención, embeddings, `lm_head`, normas y `down_proj` se conservan íntegramente del checkpoint original, mientras que los `gate_proj` y `up_proj` de las capas MLP se mezclan hacia el base con factores alpha entre 0,05 y 0,35 según la magnitud del delta relativo L2 por tensor.

Es relevante ahora porque documenta un experimento reproducible de edición de pesos con puertas de evaluación emparejadas (engineering gate y reasoning audit) que muestran mejoras en razonamiento (81/125 frente a 75/125 del base en el audit reducido) y una caída en truncamiento de respuestas. No obstante, el propio autor advierte de que estas cifras son evaluaciones de ingeniería reducidas y no puntuaciones oficiales de leaderboard.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Causal LM, arquitectura Qwen2 (transformer decoder-only) |
| Parametros totales | 7.615.616.512 (~7,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (configurada) |
| Tipos de cuantizacion | float16 en repositorio; evaluado con 4-bit NF4 double quantization (compute fp16) |
| Idiomas soportados | inglés (en) |
| Licencia | MIT |
| Formato de pesos | safetensors fragmentado (sharded) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Qwen2, un transformer decoder-only causal con atención estándar. Los pesos se almacenan en float16 y el repositorio ocupa 182,9 GB, lo que incluye múltiples ramas de edición (`wsp-v1`, `wsp-v2b`, `wsp-v3b`, `wsp-v4a`, `wsp-v5a`, `wsp-v6b`) además del checkpoint promovido v6a. El modelo base de referencia es `deepseek-ai/DeepSeek-R1-Distill-Qwen-7B`, que a su vez es un destilado de razonamiento de DeepSeek-R1 sobre Qwen2-7B.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo original. La innovación técnica destacable del checkpoint actual es el procedimiento WSP v6a: se midieron deltas relativos L2 por tensor entre el base (BF16) y los pesos fusionados originales (F16), y cada tensor editable se recalculó en float32 como `w = (1 - alpha) * base + alpha * merged`, almacenándose en F16 con redondeo al par más cercano. Se conservaron íntegros (alpha = 1,0) embeddings, `lm_head`, normas, todas las proyecciones de atención y todos los `down_proj` de MLP. Los `gate_proj` y `up_proj` se mezclaron con alpha = 0,05 si el delta relativo superaba 0,018; 0,15 si superaba 0,012; 0,25 si superaba 0,009; y 0,35 en el resto. El resultado fueron 283 tensores passthrough, 56 mezclados y 0 convertidos. El procesamiento se ejecutó en Kaggle con peticiones HTTP Range en streaming, sin carga local del modelo.

## Capacidades

- Generación de texto causal en inglés con modo conversacional (chat template propio).
- Razonamiento matemático: el audit reducido reporta 26/40 (65,0%) en MATH-500 y 26/30 (86,7%) en GSM8K.
- Razonamiento científico: 8/25 (32,0%) en GPQA-Diamond en el audit reducido.
- Razonamiento multi-paso y de horizonte largo, con contexto configurado de 131.072 tokens.
- Capacidad de seguir un system prompt fijo de Kirb y responder a sondas de identidad (15/20 en el probe de chat template).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo thinking explícito en la información disponible.
- Multilingüe: limitado a inglés según los metadatos del modelo.

## Casos de uso

- Evaluación de investigación en edición de pesos: el repositorio incluye las ramas WSP rechazadas y sus `edit_info.json`, lo que permite reproducir el protocolo de mezcla tensor a tensor y comparar candidatos con la misma puerta de evaluación emparejada.
- Prototipado de razonamiento matemático: para generar soluciones paso a paso en problemas de competición (estilo MATH/GSM8K) en entornos donde las salidas se revisan manualmente y se ejecutan evaluaciones específicas de la tarea.
- Experimentación controlada con formatos de prompt: el modelo es sensible al formato de prompt de identidad (el gate raw mejoró +2 mientras el probe de chat template regresó -2), por lo que sirve para estudiar cómo el formato afecta al comportamiento.
- Benchmarking interno de pipelines de evaluación: el autor proporciona scripts (`scripts/kirb_eval.py`) y resúmenes JSON (`evals/wsp_v6a/`) que pueden reutilizarse como plantilla para construir puertas de no-regresión en CI de modelos.
- Tareas de horizonte largo con contexto extenso: con 131.072 tokens configurados, es adecuado para resumir o razonar sobre documentos largos en inglés, siempre con revisión humana.
- Destilación y comparación con el base: al estar los pesos mezclados con `DeepSeek-R1-Distill-Qwen-7B`, permite estudiar el efecto de conservar atención y `down_proj` mientras se relajan `gate_proj`/`up_proj`, un caso de estudio útil para equipos que investigan transferencia de capacidades.
- No apto para uso no supervisado de alto riesgo: el propio autor lo excluye explícitamente para decisiones médicas, legales, financieras o de seguridad crítica.

## Benchmarks y rendimiento

Todas las cifras son evaluaciones de ingeniería reducidas con `official_protocol = false`, decodificación greedy, cuantización 4-bit NF4 double quantization (compute fp16), seed 42, system prompt fijo de Kirb y el mismo código de corrección. No son puntuaciones oficiales de leaderboard.

Puerta de ingeniería emparejada (raw prompts, max_new_tokens 192; identidad 64):

| Categoria | Base (4-bit) | WSP v6a | Delta |
|---|---:|---:|---:|
| GSM8K-style | 38/60 | 52/60 | +14 |
| ARC-Challenge-style | 33/60 | 35/60 | +2 |
| HotpotQA-style | 4/30 | 7/30 | +3 |
| Identity-engineering | 12/20 | 14/20 | +2 |
| Gate (>= base en todas) | — | PASS | — |

Audit de razonamiento emparejado (chat template, greedy, 4-bit NF4, max_new_tokens: MATH/GPQA 2048, GSM8K/ARC 512, Identity 64):

| Benchmark (items) | Base | WSP v6a | Delta | Truncados (base -> v6a) |
|---|---:|---:|---:|---:|
| MATH-500 (40) | 25/40 (62,5%) | 26/40 (65,0%) | +1 | 14 -> 8 |
| GPQA-Diamond (25) | 6/25 (24,0%) | 8/25 (32,0%) | +2 | 17 -> 4 |
| GSM8K (30) | 26/30 (86,7%) | 26/30 (86,7%) | 0 | 5 -> 1 |
| ARC-Challenge (30) | 18/30 (60,0%) | 21/30 (70,0%) | +3 | 11 -> 3 |
| Identity probe (20) | 17/20 (85,0%) | 15/20 (75,0%) | -2 | 20 -> 0 |
| Razonamiento (4 no-identidad, 125) | 75/125 (60,0%) | 81/125 (64,8%) | +6 | — |
| Total (145) | 92/145 (63,4%) | 96/145 (66,2%) | +4 | — |

Candidatos WSP rechazados durante la búsqueda (misma puerta raw de ingeniería):

| Candidato | Gate (GSM / ARC / Hotpot / ID) | Resultado |
|---|---|---|
| Base referencia | 38 / 33 / 4 / 12 | — |
| WSP v1 | no disponible en el extracto | rechazado |

## Requisitos de hardware

- VRAM estimada para inferencia: un modelo de ~7,6B parámetros en float16 requiere aproximadamente 15-16 GB de VRAM para los pesos, más overhead de KV cache (que crece con los 131.072 tokens de contexto). En 4-bit NF4, el peso baja a unos 4-5 GB, más overhead.
- GPU recomendadas: el autor ejecutó las evaluaciones en Kaggle T4 (16 GB) con cuantización 4-bit NF4 double quantization, lo que confirma que cabe en una T4 en ese régimen. Para float16 completo se recomiendan A100 40GB/80GB, H100 o RTX 4090 (24 GB) con contexto moderado.
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en float16 con contexto reducido, y en GPUs de 16 GB (T4, RTX 4060 Ti 16GB) usando cuantización 4-bit.
- Opciones de despliegue: transformers (librería declarada); el tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI y endpoints de Hugging Face. No se documenta soporte explícito de llama.cpp, Ollama o vLLM en la información disponible.
- Latencia y throughput: no disponible. El audit reporta truncamiento alto en el base (14/40 en MATH-500, 17/25 en GPQA) que baja en v6a (8/40 y 4/25), lo que indica respuestas más concisas en v6a, pero no se proporcionan medidas de latencia o tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento relevante | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kirb-LH-Big (WSP v6a) | ~7,6B | 131.072 | Audit reducido: 96/145 total (66,2%) | MIT | Hugging Face (sai-org) |
| DeepSeek-R1-Distill-Qwen-7B (base) | ~7,6B | no disponible en la información | Audit reducido: 92/145 total (63,4%) | no disponible en la información | Hugging Face (deepseek-ai) |
| Qwen2-7B | ~7,6B | no disponible en la información | no disponible | no disponible en la información | Hugging Face |

La comparativa directa más relevante es con su propio modelo base `DeepSeek-R1-Distill-Qwen-7B`, del que hereda arquitectura y tokenizador. La única diferencia medida y documentada es el efecto de la edición WSP v6a: +4 items en el total del audit reducido (145 items), con mejora en MATH-500, GPQA-Diamond y ARC-Challenge y regresión de -2 en el probe de identidad con chat template.

## Limitaciones y advertencias

- Las cifras de evaluación son reducidas, greedy y con `official_protocol = false`; no deben presentarse como puntuaciones oficiales de GSM8K, ARC, HotpotQA, MATH-500 o GPQA.
- Sensibilidad al formato de prompt: el probe de identidad con chat template regresó de 17/20 a 15/20 en v6a, aunque el gate raw de identidad mejoró de 12/20 a 14/20. El autor advierte que la conformidad con prompts de identidad no es evidencia de capacidad general ni de seguridad.
- Truncamiento: aunque v6a reduce el truncamiento (MATH-500 de 14 a 8; GPQA de 17 a 4), sigue habiendo respuestas truncadas con max_new_tokens 2048 en problemas de razonamiento.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado en la información disponible; el autor excluye el uso no supervisado en dominios de alto riesgo (médico, legal, financiero, seguridad crítica).
- Idioma: solo inglés; no se documenta soporte multilingüe.
- Licencia MIT: permite uso comercial, pero el repositorio incluye `THIRD_PARTY_NOTICES.txt` que debe revisarse por las dependencias del modelo base.
- El repositorio ocupa 182,9 GB por las múltiples ramas WSP; descargar solo la rama `main` o el commit original `c2a129c8ea63319a5f95a2f4069074558783b968` reduce el espacio necesario.
- Los pesos actuales son una edición en el espacio de pesos, no un reentrenamiento; el comportamiento fuera de las tareas evaluadas puede diferir del base de forma no caracterizada.

## Enlaces

- Hugging Face: https://huggingface.co/sai-org/Kirb-LH-Big
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
- Commit con los pesos originales fusionados: https://huggingface.co/sai-org/Kirb-LH-Big/tree/c2a129c8ea63319a5f95a2f4069074558783b968
- Metadatos de la edición: `edit_info.json` en el repositorio
- Evaluaciones: `evals/wsp_v6a/gate_summary.json`, `evals/wsp_v6a/gate_v6a.json`, `evals/wsp_v6a/eval_base_final.json`, `evals/wsp_v6a/eval_v6a_final.json`, `evals/wsp_v6a/summary_final.json`
- Script de evaluación: `scripts/kirb_eval.py` en el repositorio
