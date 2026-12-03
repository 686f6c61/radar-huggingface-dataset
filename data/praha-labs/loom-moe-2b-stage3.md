# Praha-Labs/Loom-MOE-2B-Stage3

## Resumen

Loom-MOE-2B-Stage3 es el checkpoint final de la serie Loom-MOE-2B, un experimento de conversión denso-a-MoE del modelo Qwen3.5-2B-Base llevado a cabo por Praha-Labs. El modelo parte de la arquitectura híbrida Gated-DeltaNet / full-attention de Qwen3.5 (24 capas, hidden size 2048, vocabulario de 248.320 tokens con embeddings atados y contexto de 262.144 tokens) y sustituye las FFN densas de 20 de sus 24 capas por capas MoE con 32 expertos enrutados, top-4 y un experto compartido. El resultado es un modelo de unos 2,73 mil millones de parámetros totales con aproximadamente 780 millones de parámetros activos no-embedding por token.

Este Stage3 es el resultado de un mid-training de 23,5 mil millones de tokens sobre una mezcla orientada a agentes, tool use, instrucciones, código, matemáticas y ciencia, con annealing de learning rate. La serie completa pasa por Init, Stage2, Stage3-PreDecay y este Stage3 final. Es relevante como pieza de investigación sobre conversión denso-a-MoE eficiente (estilo CMoE) y como caso práctico de qué se gana y qué se pierde al esparcir un modelo pequeño: mejora en instruction-following y tool-call exact match, pero retroceso claro en conocimiento, matemáticas y código frente al denso original.

No es un modelo listo para producción ni para chat: el propio autor lo describe como checkpoint de investigación, sin alineamiento de seguridad, sin encoder de visión y con tool calling todavía poco fiable. Su interés es fundamentalmente metodológico y experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Gated-DeltaNet (linear attention) / full-attention, con capas MoE (Qwen3.5 text decoder convertido) |
| Parametros totales | 2.732.483.008 (~2,73B) |
| Parametros activos | ~0,78B activos no-embedding por token |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | en (entrenado con datos mayoritariamente en inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | PyTorch checkpoint (`loom-moe-2b-stage3.pt`, `torch.save`) y export HF-style (`model.safetensors` + `config.json` + tokenizer) |

## Arquitectura y entrenamiento

El modelo conserva el decoder de texto de Qwen3.5-2B-Base: 24 capas en proporción 3:1 de Gated-DeltaNet (atención lineal) a full-attention, hidden size 2048, dimensión de cabeza 256, 8 cabezas de atención y 2 cabezas KV, vocabulario de 248.320 tokens con embeddings atados y contexto de 262.144 tokens. Las capas 0-1 y 22-23 permanecen densas ("dl2") y las capas 2-21 (20 capas) son MoE con 32 expertos enrutados de dimensión 384, top-4, más un experto compartido de dimensión 768. El enrutamiento es dropless, con router en FP32, gating sigmoide con normalización top-k, balanceo por bias sin pérdida auxiliar y escala de salida enrutada de 4,0. La conversión se hizo con un método tipo CMoE: agrupación de neuronas por patrón de activación, crecimiento de expertos por copias, ajuste del router por regresión ridge y escalado de la salida por top_k.

El entrenamiento de Stage3 parte de Loom-MOE-2B-Stage2 y consume 23,5 mil millones de tokens (22.411 pasos, ~260K tok/s en 4 GPUs), con AdamW, LR pico de 6e-5, warmup de 40 pasos y decaimiento en el último 20%. No se usó destilación de conocimiento. La mezcla: replay de Stage2 26,5%; agentic/tool-use 28,0% (Nemotron-SFT-Agentic-v4, trazas de herramientas Nemotron-Math/AoPS, Nemotron-Agentic-v1); chat/instruction-following 14,4% (Nemotron-SFT-Instruction-Following-Chat-v2); código 11,7% (opc-fineweb-code-corpus, commitpack, commitpackft); QA de Ultra-FineWeb-L3 8,5%; matemáticas 8,5% (AoPS, FineMath); ciencia 2,5% (Nemotron-Science-v1). Cada documento se usa como máximo una vez, con deduplicación exacta y descontaminación por 13-gramas. La pérdida de validación interna bajó de 1,2793 al inicio del decaimiento a 1,2407 al final.

## Capacidades

- Generación de texto en inglés con contexto largo (hasta 262.144 tokens).
- Razonamiento e instrucciones: mejora medible en IFEval frente al denso base (52,5 frente a 45,3).
- Tool calling / function calling: soporte entrenado en la mezcla de datos, con tool-call exact match de 56,5 en held-out, pero todavía con sobre-rechazo (tasa de no-call del 9,6% en BFCL).
- Razonamiento matemático y código: presente en el entrenamiento, pero con rendimiento inferior al denso base.
- Capacidades multilingües: limitadas; los datos son mayoritariamente en inglés.
- No incluye visión: el encoder de Qwen3.5 no está incluido.
- No hay modo thinking documentado ni capacidades de audio.

## Casos de uso

- Investigación sobre conversión denso-a-MoE: sirve como referencia reproducible para estudiar cómo se comporta un modelo pequeño al esparcir sus FFN, comparando contra el denso original con el mismo harness.
- Experimentos de enrutamiento y balanceo de expertos: el checkpoint permite analizar patrones de activación, uso de expertos y efecto de la escala de salida enrutada.
- Evaluación de mid-training con mezclas orientadas a agentes: útil para medir el impacto de una mezcla concreta (agentic, código, matemáticas) sobre benchmarks de instrucciones y tool use.
- Prototipado de pipelines de tool calling en entorno controlado: con supervisión humana y validación de llamadas, para estudiar el equilibrio call-vs-no-call antes de un SFT/RL específico.
- Base para futuras etapas de alineamiento: el propio autor lo plantea como punto de partida para SFT/RL de agente, por lo que sirve como inicialización en experimentos de post-entrenamiento.
- Benchmarking de inferencia con atención lineal: el diseño híbrido Gated-DeltaNet permite estudiar latencia y memoria en contextos largos frente a atención completa.
- Docencia y divulgación: ejemplo didáctico de arquitectura MoE con experto compartido, enrutamiento dropless y conversión desde un modelo denso.

## Benchmarks y rendimiento

| Eval | Qwen3.5-2B denso | Stage-3 pre-decay (18,8B) | Stage-3 final (23,5B) |
|---|---|---|---|
| MMLU | 55,7 | 47,2 | 48,6 |
| HellaSwag | 59,2 | 54,6 | 54,2 |
| ARC-Easy | 70,8 | 64,6 | 67,4 |
| GSM8K | 63,4 | 35,8 | 38,2 |
| MATH-500 | 34,6 | 17,4 | 21,4 |
| IFEval | 45,3 | 51,9 | 52,5 |
| HumanEval | 32,3 | 20,7 | 19,5 |
| MBPP | 34,0 | 24,2 | 24,2 |
| BFCL (v3 non-live AST) | 76,9 | 47,5 | 72,1 |
| Tool-call exact match (held-out) | 46,3 | 55,3 | 56,5 |
| Held-out val loss | 1,412 | 1,288 | 1,2505 |

Evaluaciones ejecutadas en el harness propio del proyecto (subconjuntos de 500 ítems, bf16, una slice MIG). No están verificadas por leaderboards.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. En bf16, los ~2,73B parámetros ocupan aproximadamente 5,5 GB de pesos, más overhead de activaciones y caché KV; el contexto de 262.144 tokens puede disparar el consumo de memoria.
- GPU recomendadas: no documentadas por el autor. Por tamaño, una GPU con 16-24 GB (RTX 4090, A10, L4) sería suficiente para bf16 en contextos moderados; A100/H100 para contextos largos o lotes mayores.
- Cabe en GPU de consumo: probablemente sí en bf16 para contextos cortos (RTX 4090 de 24 GB); no confirmado por el autor.
- Opciones de despliegue: no hay soporte estándar en vLLM, llama.cpp, Ollama ni TGI. El checkpoint `.pt` requiere el código del repositorio (https://github.com/Pranavharshans/Loom-MOE) con `moe_model.py`/`train.py`; el export `model.safetensors` usa la arquitectura `LoomMoeForCausalLM`, que no está en transformers y requiere código personalizado.
- Latencia y throughput: no disponibles para inferencia. Solo se documenta throughput de entrenamiento (~260K tok/s en 4 GPUs, ~85K en 1).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU | IFEval | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Loom-MOE-2B-Stage3 | ~2,73B totales / ~0,78B activos | 262.144 | 48,6 | 52,5 | Apache-2.0 | HF + repo propio, carga no estándar |
| Qwen3.5-2B-Base (denso) | ~2B | 262.144 (según base) | 55,7 | 45,3 | Apache-2.0 | HF, transformers estándar |
| Alternativas MoE pequeñas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación más directa es con su propio modelo base denso, Qwen3.5-2B-Base: Loom-MOE-2B-Stage3 mejora en instruction-following y tool-call exact match, pero pierde en conocimiento, matemáticas y código, y no es cargable con herramientas estándar.

## Limitaciones y advertencias

- Checkpoint de investigación, no de producción: el autor lo indica explícitamente.
- Conocimiento y matemáticas claramente por debajo del Qwen3.5-2B denso (MMLU 48,6 frente a 55,7; GSM8K 38,2 frente a 63,4; MATH-500 21,4 frente a 34,6).
- Código también inferior (HumanEval 19,5 frente a 32,3; MBPP 24,2 frente a 34,0).
- Solo texto y solo inglés mayoritario; sin encoder de visión.
- Sin alineamiento ni safety tuning: puede generar contenido incorrecto, sesgado o inseguro.
- Tool calling no fiable: sobre-rechazo (no-call) en BFCL, aunque reducido del 31,5% al 9,6%.
- Evaluaciones del harness propio, no verificadas por leaderboards.
- Licencia Apache-2.0 heredada de Qwen3.5-2B, pero los datasets de entrenamiento tienen sus propias licencias (ODC-BY, CC-BY-4.0, MIT, Apache-2.0, OpenMDW-1.1) y varios contienen texto generado por otros modelos open; conviene revisar los términos upstream antes de uso comercial.
- Carga no estándar: el `.pt` requiere el código del proyecto y el `model.safetensors` usa una arquitectura no incluida en transformers.

## Enlaces

- Hugging Face: https://huggingface.co/Praha-Labs/Loom-MOE-2B-Stage3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base
- Repositorio de código, logs y project log: https://github.com/Pranavharshans/Loom-MOE
