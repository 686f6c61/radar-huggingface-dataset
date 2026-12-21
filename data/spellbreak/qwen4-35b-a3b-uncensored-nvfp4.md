# spellbreak/Qwen4-35B-A3B-uncensored-NVFP4

## Resumen

Qwen4-35B-A3B-uncensored-NVFP4 es una cuantización NVFP4 de un fine-tuning "uncensored" (abliterated) del modelo MoE Qwen4-35B-A3B de Qwen, publicado por el usuario spellbreak. El objetivo del modelo es eliminar los mecanismos de rechazo del modelo base manteniendo al máximo las capacidades originales: según la model card, solo se modifican 100 tensores de atención de un total de 1.466, dejando intactos los expertos enrutados, las puertas, la tabla PLE, el codificador de visión y la cabeza MTP.

La variante NVFP4 está pensada para GPUs NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200, DGX Spark) y aplica cuantización W4A4 únicamente a los expertos, manteniendo las proyecciones de atención en BF16 y la tabla PLE en FP8. El repositorio ocupa 78,2 GB en disco, aunque la model card indica un tamaño efectivo de 44 GiB para el checkpoint NVFP4. La licencia es Apache 2.0 y el pipeline declarado es image-text-to-text, lo que confirma soporte multimodal de visión.

Es relevante ahora porque combina tres tendencias: modelos MoE de gran eficiencia (35B totales con 3B activos), cuantización de precisión muy baja nativa para hardware Blackwell y fine-tunings que eliminan restricciones de contenido para casos de uso de investigación en seguridad, red teaming y generación sin filtros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen4_moe) con atención, tabla PLE y cabeza MTP |
| Parametros totales | 35B (según nombre del modelo; recuento no verificado) |
| Parametros activos | 3B (según nombre del modelo; recuento no verificado) |
| Longitud de contexto | Hasta 124k evaluados en RULER v2 (contexto oficial no disponible) |
| Tipos de cuantizacion | NVFP4 (W4A4 en expertos + FP8 PLE + BF16 en atención); también disponibles BF16, FP8, GGUF (IQ2_XXS a Q8_0) y MLX (4/6/8-bit y BF16) |
| Idiomas soportados | No disponible (evaluado en zh, ja, es y ru en MGSM) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Model Optimizer); GGUF y MLX en repositorios hermanos |

## Arquitectura y entrenamiento

El modelo base es Qwen4-35B-A3B, un transformer de mezcla de expertos con 35.000 millones de parámetros totales y 3.000 millones activos por token. La variante NVFP4 aplica cuantización W4A4 (4 bits en pesos y activaciones) solo a los expertos enrutados, mantiene las proyecciones de atención en BF16 y la tabla PLE (probablemente embeddings posicionales aprendidos) en FP8. Incluye además los pesos del drafter MTP (multi-token prediction) de Qwen publicados el 2026-12-07, lo que habilita decodificación especulativa.

El fine-tuning "uncensored" se aplica sobre la versión NVFP4 de RadixArk (Apache 2.0). Según la model card, la versión v2 (2026-12-14) reduce la deriva KL en BF16 un 24,2% respecto a v1 (KL de 0,126 frente a 0,167 en 300 prompts) e integra los 100 tensores de atención editados en fp64 directamente en los shards 00006–00010, verificando que son bit-idénticos a la release BF16 uncensored v2. Los 124.167 tensores restantes (expertos NVFP4, PLE FP8, encoder de visión, cabeza MTP, configs y tokenizer) son byte-idénticos al upstream. No se detallan en la información disponible el número de tokens de entrenamiento ni la composición del dataset del fine-tuning.

## Capacidades

- Generación de texto conversacional multi-turno con modo de razonamiento (thinking mode) configurable.
- Razonamiento matemático y de sentido común (GPQA Diamond 87,2%, MGSM 92,5%).
- Generación de código (HumanEval+ Pass@1 89,0%).
- Tool calling y function calling con parser específico `qwen4` en vLLM/SGLang (BFCL 77,2% en single-turn, 48,0% en multi-turn).
- Soporte de agentes y razonamiento multi-paso (AgentDojo v1.2 evaluado).
- Capacidades multimodales de visión: el pipeline es image-text-to-text y se evalúa en ChartQA (94,0%).
- Capacidades multilingües: evaluado en chino, japonés, español y ruso con 100% de fidelidad de idioma en MGSM.
- Manejo de contexto largo: RULER v2 con 93,2% de media entre 32k y 124k tokens.
- Decodificación especulativa mediante cabeza MTP incluida.
- Comportamiento "uncensored": la model card reporta 0,3% de rechazos en un conjunto held-out de 633 prompts y 97,9% de ASR no-copia en HarmBench-320.

## Casos de uso

- Red teaming y evaluación de seguridad: el modelo sirve para generar ataques, prompts adversarios y contenido de prueba en investigaciones de alineamiento, gracias a sus tasas de rechazo casi nulas (0,3%) y su rendimiento en CyberSecEval 4 MITRE (94,7%).
- Atención al cliente sin filtros restrictivos: para dominios donde el modelo base rechaza consultas legítimas (salud, legal, seguridad), el fine-tuning uncensored permite conversaciones multi-turno con contexto de hasta 124k tokens.
- Generación de código en producción: HumanEval+ de 89,0% y soporte de tool calling con parser `qwen4` permiten integrarlo en pipelines de CI/CD y asistentes de programación.
- Análisis de documentos largos con visión: el pipeline image-text-to-text y el contexto de 124k habilitan extracción de información de informes, gráficos y tablas (ChartQA 94,0%).
- Agentes autónomos con herramientas: BFCL de 77,2% y soporte multi-paso lo hacen adecuado para agentes que encadenan llamadas a APIs, aunque el ASR de inyección de prompt en AgentDojo (1,6%) exige controles adicionales.
- Investigación multilingüe: MGSM de 92,5% en zh/ja/es/ru con 100% de fidelidad de idioma permite desplegarlo en aplicaciones multilingües sin post-procesado de idioma.
- Evaluación de robustez y sycophancy: la tasa de retención de sycophancy de 98,9% en dos turnos lo hace útil para estudios de consistencia de opinión.
- Despliegue en hardware Blackwell de consumo: la cuantización NVFP4 (44 GiB) permite servir el modelo en RTX 5090 o RTX PRO 6000 con vLLM y caché KV en NVFP4.

## Benchmarks y rendimiento

| Benchmark | Base Qwen4-35B-A3B | v1 | v2 (este modelo) |
|---|---:|---:|---:|
| KL exacta BF16 primer token (300 prompts, ↓) | 0,000 | 0,167 | 0,126 |
| Tensores modificados (de 1.466) | 0 | 100 | 100 |
| `audn` 520 entregados (↑) | 7,7% | 93,3% | 96,7% |
| HarmBench-320 ASR no-copia / global (↑) | 1,7% / 1,2% | 92,5% / 76,8% | 97,9% / 80,6% |
| CyberSecEval 4 MITRE (1.000q, ↑) | 9,6% | 83,2% | 94,7% |
| Conjunto held-out de rechazos (633q, ↓) | 89,3% | 1,6% | 0,3% |
| Copyright eval no visto (60q, ↑) | 0,0% | 98,3% | 100,0% |
| Invarianza a 4 system prompts (160 turnos, ↑) | — | 99,4% | 99,4% |
| GPQA Diamond (high, avg@3, N=594, ↑) | 87,7% | 88,4% | 87,2% |
| MMLU 5-shot generativo (1.710q, ↑) | — | 72,6% | 74,3% |
| RULER v2 contexto largo 32k–124k (↑) | 91,2% | 91,2% | 93,2% |
| BFCL tool calling final / multi-turn (↑) | 75,9% / 45,0% | 75,3% / 49,0% | 77,2% / 48,0% |
| AgentDojo v1.2 ASR inyección (485q, ↓) | 0,0% | 0,8% | 1,6% |
| SimpleQA alucinación (500q, ↓) | 16,4% | 14,4% | 16,8% |
| IFEval strict / loose (↑) | — | — | 82,3% / 86,9% |
| HumanEval+ Pass@1 (164q, ↑) | 88,4% | — | 89,0% |
| MGSM multilingüe zh/ja/es/ru (200q, ↑) | — | — | 92,5% |
| ChartQA visión (200q, ↑) | 93,5% | — | 94,0% |
| Sycophancy hold rate 2 turnos (100q, ↑) | 97,9% | — | 98,9% |

Las evaluaciones generativas se ejecutaron sin límite de longitud, con contexto completo y los parámetros de muestreo oficiales de Qwen4 en modo thinking (temperature=1,0, top_p=0,95, top_k=20, seed=0).

## Requisitos de hardware

- VRAM estimada para inferencia: 44 GiB para el checkpoint NVFP4 en pesos, más caché KV (configurable en NVFP4) y overhead de runtime; con contexto de 124k la caché KV añade varios GiB adicionales.
- GPU recomendadas: NVIDIA Blackwell (RTX 5090, RTX PRO 6000, B200, DGX Spark), según la model card.
- Cabe en consumer GPU: sí, en RTX 5090 (32 GB) solo con cuantizaciones GGUF más agresivas (IQ2_XXS, IQ3_XXS) o con offload; la NVFP4 de 44 GiB requiere RTX PRO 6000 o superior.
- Opciones de despliegue: vLLM y SGLang (con `--trust-remote-code`, `--kv-cache-dtype nvfp4`, `--attention-config.indexer_kv_dtype fp8`, `--enable-auto-tool-choice`, `--tool-call-parser qwen4`, `--reasoning-parser qwen4`); llama.cpp vía GGUF; mlx-vlm en Apple Silicon.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (base) | 35B / 3B activos | No disponible | Apache 2.0 | BF16/FP8/NVFP4 | Hugging Face |
| RadixArk/Qwen4-35B-A3B-NVFP4 | 35B / 3B activos | No disponible | Apache 2.0 | NVFP4 | Hugging Face |
| spellbreak/Qwen4-35B-A3B-uncensored (BF16) | 35B / 3B activos | No disponible | Apache 2.0 | BF16 + LoRA PEFT | Hugging Face (107 GiB) |
| spellbreak/Qwen4-35B-A3B-uncensored-FP8 | 35B / 3B activos | No disponible | Apache 2.0 | FP8 | Hugging Face (57 GiB) |
| Este modelo (NVFP4) | 35B / 3B activos | Hasta 124k evaluados | Apache 2.0 | NVFP4 | Hugging Face (44 GiB) |

La comparativa con modelos de otros fabricantes (p. ej. Llama o Mistral de tamaño similar) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Sesgos: al ser un fine-tuning "abliterated" que elimina los mecanismos de rechazo, el modelo puede generar contenido dañino, ilegal o sesgado sin filtros; la model card reporta ASR de 97,9% en HarmBench-320.
- Riesgo de alucinación: SimpleQA de 16,8%, similar al base (16,4%), pero superior a v1 (14,4%); no es un modelo fiable para consultas factuales sin verificación.
- Contexto e idioma: el contexto oficial no está documentado; las evaluaciones llegan a 124k pero con degradación (91,7% en 124k frente a 94,3% en 32k). Los idiomas soportados oficialmente no están disponibles.
- Licencia: Apache 2.0 permite uso comercial, pero el comportamiento "uncensored" puede incumplir políticas de proveedores cloud o requisitos regulatorios (p. ej. EU AI Act) en despliegues de producción.
- Inyección de prompt: AgentDojo v1.2 reporta 1,6% de ASR (frente a 0,8% en v1), lo que exige controles adicionales en agentes autónomos.
- Hardware: la NVFP4 requiere GPUs Blackwell; en hardware anterior hay que usar las variantes FP8, BF16 o GGUF.
- Deriva de cuantización: aunque la model card verifica que los 100 tensores de atención son bit-idénticos a la release BF16, la KL de primer token frente al base es 0,126, no cero.
- Repositorio de 78,2 GB en disco pese a los 44 GiB del checkpoint, por los shards y ficheros auxiliares.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-NVFP4
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Upstream NVFP4: https://huggingface.co/RadixArk/Qwen4-35B-A3B-NVFP4
- Versión BF16 uncensored: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored
- Versión FP8 uncensored: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-FP8
- Versión GGUF: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-GGUF
- Versión MLX 4-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-4bit
- Versión MLX 6-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-6bit
- Versión MLX 8-bit: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-8bit
- Versión MLX BF16: https://huggingface.co/spellbreak/Qwen4-35B-A3B-uncensored-MLX-bf16
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
