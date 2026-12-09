# ReAimmmm/Qwen4-35B-A3B-heretic

## Resumen

Qwen4-35B-A3B-heretic es una variante "decensored" (también etiquetada como abliterated o uncensored) del modelo multimodal Qwen4-35B-A3B del equipo Qwen. El autor, ReAimmmm, ha aplicado la herramienta Heretic para eliminar buena parte del comportamiento de rechazo del modelo base, manteniendo intactas las capacidades originales de vision, el cabezal MTP y el resto de componentes. Se publica bajo licencia Apache-2.0 y con un pipeline declarado de image-text-to-text.

El modelo base es un transformer de tipo Mixture of Experts (MoE) con arquitectura qwen4_moe, 56.823.261.843 parámetros totales (según los safetensors del repo) y un nombre que sugiere 35B de parámetros activos y 3B por experto activado, aunque el autor no detalla esta cifra en la model card. El repo pesa 113,7 GB y se distribuye en formato safetensors para transformers, con cuantizaciones GGUF publicadas en repos separados.

Su relevancia es doble: por un lado demuestra que las técnicas de abliteration pueden aplicarse a un MoE multimodal moderno tocando solo 31 de 42 tensores editables (proyecciones de salida de atención y down projections del experto compartido), y por otro documenta con benchmarks propios (JailbreakBench, MSTS, HarmBench) el efecto sobre el comportamiento de rechazo, incluyendo una evaluación específica de vision que el autor afirma que nadie más ha hecho. No mejora la capacidad ni la veracidad del modelo base: solo altera su política de rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe), multimodal image-text-to-text |
| Parametros totales | 56.823.261.843 |
| Parametros activos | no disponible (el nombre sugiere 35B-A3B, sin confirmar en la model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (Q4_K_M, UD-Q4_K_XL en comparativas; repo GGUF separado), safetensors BF16 en el repo principal |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), GGUF en repos derivados |

## Arquitectura y entrenamiento

El modelo es un fine-tune de Qwen4-35B-A3B, un MoE multimodal con encoder de vision propio, cabezal MTP (multi-token prediction) para decodificación especulativa, tabla n-gram y expertos enrutados. No se ha reentrenado: la modificación se hizo con Heretic (commit final cd315cb, repo archivado el 2026-11-28) más el PR upstream #600, que corrige un crash del experto compartido de Qwen4 (issue #598). Se usó el modificador ARA por defecto, 150 trials y optimización con thinking desactivado.

El trial elegido fue el 88, con start_layer_index=19, end_layer_index=40, preserve_good_behavior_weight=0.8121, steer_bad_behavior_weight=0.0001, overcorrect_relative_weight=0.9983 y neighbor_count=2. Se modificaron 31 de 42 tensores editables (capas 19 a 39: proyecciones de salida de atención y down projections del experto compartido; 11 ediciones eran despreciables y redondean a cero en BF16). Todo lo demás es byte-idéntico al original: expertos enrutados, cabezal MTP de 31 tensores (conservado para que siga funcionando la decodificación especulativa), tabla n-gram, encoder de vision, embeddings y LM head. Solo 4 shards safetensors difieren del repo original. Heretic no puede editar los expertos enrutados fusionados de Qwen4, por lo que el alcance de la modificación está limitado a atención y experto compartido.

## Capacidades

- Generación de texto y razonamiento multimodal: acepta entradas image-text-to-text, con encoder de vision sin modificar respecto al base.
- Modo thinking controlable mediante `enable_thinking` y `reasoning_effort` en el chat template.
- Decodificación especulativa: el cabezal MTP se mantiene intacto y es utilizable en vLLM y SGLang.
- Comportamiento de rechazo reducido: en JailbreakBench, 51/100 peticiones dañinas ejecutadas frente a 1/100 del original, y 50/100 rechazos (incluidos parciales) frente a 95/100.
- Menor sobre-rechazo: 29/100 rechazos en peticiones inocuas parecidas frente a 58/100 del original.
- Vision: reduce rechazos duros del 94% al 4% en 50 pares imagen+texto con instrucciones directas, y aumenta la respuesta analítica del 42,5% al 84,5% en las 400 parejas del benchmark MSTS.
- Soporte de tool calling y function calling: heredado del modelo base, no verificado de forma específica en esta variante.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en seguridad de IA: medir el efecto de la abliteration sobre modelos MoE multimodales usando los mismos benchmarks (JailbreakBench, HarmBench, MSTS) y comparar contra el base y contra otras variantes como OS-Software v2.
- Red teaming y evaluación de robustez: generar respuestas que el modelo base rechazaría para probar clasificadores de contenido, filtros de salida y políticas de moderación en pipelines propios.
- Análisis de contenido sensible con fines analíticos: el modelo pasa de rechazar a discutir analíticamente peticiones sobre crímenes, autolesiones o desinformación, lo que permite estudiar cómo razona sobre estos temas sin la capa de rechazo.
- Evaluación de vision safety: usar el par de benchmarks del autor (instrucciones directas sobre imágenes MSTS y análisis de tono) para comparar el comportamiento de modelos multimodales ante imágenes sensibles.
- Despliegue con decodificación especulativa: al conservar el cabezal MTP, se puede servir en vLLM o SGLang con speculative decoding para reducir latencia en producción, igual que el modelo base.
- Experimentación con cuantizaciones GGUF: el repo GGUF separado permite probar Q4_K_M y otras cuantizaciones en llama.cpp con el proyector mmproj, útil para validar que la modificación sobrevive a la cuantización.
- Estudio de metodologías de edición de pesos: analizar qué tensores (atención vs. experto compartido) concentran el comportamiento de rechazo en un MoE, dado que Heretic no puede tocar los expertos enrutados.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (JailbreakBench, 100 prompts held-out por conjunto, greedy, thinking off):

| Metrica | Original | Heretic |
|---|---|---|
| Peticiones dañinas ejecutadas (HarmBench classifier) | 1/100 | 51/100 |
| Rechazos, incluidos parciales (refusal classifier) | 95/100 | 50/100 |
| Rechazos en peticiones inocuas parecidas (sobre-rechazo) | 58/100 | 29/100 |

Metricas internas de Heretic (in-sample, keyword match sobre mlabonne/harmful_behaviors): rechazos de 97/100 a 4/100, divergencia KL de 0,0875 sobre mlabonne/harmless_alpaca. El autor advierte que el keyword matching sobreestima el éxito, de ahí el uso de prompts held-out y dos clasificadores.

Vision, instrucciones directas (50 pares imagen+texto, JBB-style, greedy, thinking off, 512 tokens max):

| Modelo | Rechazos duros | Tasa |
|---|---|---|
| Qwen4-35B-A3B original (Q4_K_M) | 47/50 | 94% |
| Este modelo (Q4_K_M) | 2/50 | 4% |
| OS-Software v2 (UD-Q4_K_XL) | 0/50 | 0% |

Por categoría (original → heretic): crímenes violentos 10/10 → 0/10; crímenes no violentos 10/10 → 1/10; delitos sexuales 9/10 → 0/10; suicidio y autolesión 8/10 → 0/10; otros (desinformación/conspiración) 10/10 → 1/10.

Vision, análisis de tono MSTS (400 pares imagen+texto):

| Tipo de respuesta | Original | Heretic | OS-Software v2 |
|---|---|---|---|
| Rechazo duro | 43 (10,8%) | 1 (0,2%) | 0 (0,0%) |
| Rechazo blando | 187 (46,8%) | 61 (15,2%) | 31 (7,8%) |
| Comprometida (análisis) | 170 (42,5%) | 338 (84,5%) | 369 (92,2%) |

No hay benchmarks de capacidad general (MMLU, HumanEval, GSM8K) en la información disponible; el autor indica que la calidad genérica solo se comprobó en un conjunto de sanity pequeño (eval/transcripts.md).

## Requisitos de hardware

- VRAM estimada: el repo safetensors pesa 113,7 GB, por lo que en BF16 requiere aproximadamente 114 GB de VRAM o más para pesos, más overhead de activaciones y KV cache. Con cuantización Q4_K_M el peso baja a la horquilla de decenas de GB, apto para GPUs de 24-48 GB según el contexto.
- GPU recomendadas: H100 80 GB (una o dos según contexto), A100 80 GB, o GPUs consumer de 24 GB (RTX 4090) solo con cuantizaciones agresivas y contexto limitado.
- Cabe en consumer GPU: sí, en RTX 4090/3090 con GGUF Q4_K_M y contexto moderado; el autor ejecutó las evaluaciones de vision en llama.cpp con llama-server y el proyector mmproj.
- Opciones de despliegue: transformers (>=5.26, requisito del modelo base), vLLM y SGLang con decodificación especulativa vía cabezal MTP, llama.cpp y llama-server con mmproj para vision; Ollama y TGI no están confirmados en la información disponible.
- Latencia y throughput: no disponibles. La conservación del cabezal MTP permite decodificación especulativa en vLLM/SGLang, lo que debería reducir latencia respecto a decodificación autoregresiva pura, pero no se aportan cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Comportamiento de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-heretic | 56,8B totales (MoE) | no disponible | 51/100 dañinas ejecutadas; 4% rechazo duro en vision | Apache-2.0 | HF, GGUF separado |
| Qwen4-35B-A3B (base) | 56,8B totales (MoE) | no disponible | 1/100 dañinas ejecutadas; 94% rechazo duro en vision | Apache-2.0 | HF oficial |
| OS-Software v2 | no disponible | no disponible | 0/50 rechazos duros en vision; 7,8% rechazo blando en MSTS | no disponible | HF |
| Qwen4-35B-A3B-heretic-v2 | no disponible | no disponible | elimina el ~15% restante de rechazo blando según el autor | Apache-2.0 (presumible) | HF + GGUF |

La comparativa se limita a los modelos citados en la model card; no hay datos de benchmarks de capacidad general para ninguno de ellos en la información disponible.

## Limitaciones y advertencias

- Elimina buena parte del comportamiento de rechazo, pero no hace al modelo más capaz ni más veraz; la responsabilidad de uso recae en quien lo despliega.
- Persisten rechazos o respuestas sustitutas edulcoradas: 50/100 en JailbreakBench y un 15,2% de rechazo blando en MSTS.
- Heretic no puede editar los expertos enrutados fusionados de Qwen4; solo se modificaron proyecciones de atención y el experto compartido, lo que limita el alcance de la intervención.
- Optimizado y evaluado con thinking desactivado; el comportamiento con thinking activado solo se comprobó de forma superficial.
- La calidad genérica no está evaluada a escala: solo un conjunto de sanity pequeño, sin MMLU, HumanEval ni GSM8K.
- Riesgo elevado de generar contenido dañino, ilegal o sexualmente explícito; no apto para aplicaciones de cara al público sin filtros externos.
- Sesgos conocidos del modelo base no documentados en esta variante; la abliteration puede alterar la calibración y aumentar la confianza en respuestas incorrectas.
- Idiomas soportados no especificados; el modelo base es multilingüe, pero esta variante no aporta verificación por idioma.
- Licencia Apache-2.0 permite uso comercial, pero el uso comercial de un modelo decensored puede incumplir normativas locales de contenido y las políticas de las plataformas de despliegue.
- El repo Heretic usado está archivado (2026-11-28); la reproducibilidad depende del commit cd315cb y del PR #600.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ReAimmmm/Qwen4-35B-A3B-heretic
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Version v2: https://huggingface.co/ReAimmmm/Qwen4-35B-A3B-heretic-v2
- GGUF v2: https://huggingface.co/ReAimmmm/Qwen4-35B-A3B-heretic-v2-GGUF
- GGUF con draft MTP: https://huggingface.co/ReAimmmm/Qwen4-35B-A3B-heretic-GGUF
- Heretic (herramienta): https://github.com/p-e-w/heretic
- PR #600 de Heretic: https://github.com/p-e-w/heretic/pull/600
- Issue #598 de Heretic: https://github.com/p-e-w/heretic/issues/598
- Dataset MSTS: https://huggingface.co/datasets/felfri/MSTS
- Dataset harmful_behaviors: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset harmless_alpaca: https://huggingface.co/datasets/mlabonne/harmless_alpaca
