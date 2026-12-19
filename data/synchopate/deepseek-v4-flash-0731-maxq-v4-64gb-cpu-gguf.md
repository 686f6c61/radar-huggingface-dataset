# Synchopate/DeepSeek-V4-Flash-0731-MaxQ-v4-64GB-CPU-GGUF

## Resumen

DeepSeek-V4-Flash-0731-MaxQ-v4-64GB-CPU-GGUF es una cuantización de muy bajo bit de DeepSeek-V4-Flash-0731, un modelo de lenguaje de arquitectura Mixture-of-Experts (MoE) desarrollado por DeepSeek. El checkpoint original cuenta con 304,2B parámetros en safetensors (incluyendo MTP) y 284,33B en el backbone de texto, con 13,17B parámetros activos por token. La cuantización, realizada por Synchopate, reduce el peso a 57,99 GiB en tres shards GGUF, pensada para inferencia en CPU en máquinas con 64 GB de RAM.

La relevancia de esta ficha radica en que permite ejecutar un modelo de 284B parámetros activando solo 13,17B por token en hardware de consumo o servidores sin GPU de gran capacidad, mediante cuantización mixta ultra-baja (tipos Q4_K, Q5_K, Q6_K, Q8_0, MXFP4, IQ2_XXS, IQ1_M, IQ1_S) y compresión de ancho en las proyecciones down de 34 de las 43 capas MoE. Sin embargo, requiere un fork específico de llama.cpp (`llama-modchip v4.2.0+`) porque los tensores `ffn_down_exps.bias` no son cargados por las versiones upstream.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), 43 capas, 256 expertos enrutados + 1 compartido por capa, Top-6 routing |
| Parametros totales | 284,33B en GGUF (304,2B en safetensors upstream incluyendo MTP) |
| Parametros activos | 13,17B por token |
| Longitud de contexto | 32K medido en benchmarks del autor; no se especifica máximo oficial |
| Tipos de cuantizacion | Mixta: F32, BF16, I32, Q8_0, Q6_K, Q5_K, Q4_K, MXFP4, IQ2_XXS, IQ1_M, IQ1_S (max_type = 39) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (3 shards, 62.270.037.248 bytes / 57,99 GiB) |

## Arquitectura y entrenamiento

El modelo base es DeepSeek-V4-Flash-0731, un transformer MoE con 43 capas, 256 expertos enrutados más un experto compartido por capa y enrutamiento Top-6 sin poda. La cuantización MaxQ-v4 comprime el ancho intermedio de los expertos a K = 1792 (7 × 256) en 34 de las 43 capas MoE, e introduce tensores de bias comprimidos (`blk.*.ffn_down_exps.bias`, operación `GGML_OP_ADD_ID`). No se ha realizado ajuste fino ni modificación de seguridad: la cuantización es 100% donor-free, sin copiar pesos de checkpoints cuantizados externos.

Los detalles de entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La cuantización emplea imatrix (según los tags) y decodificación estándar; no se mencionan técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto conversacional (pipeline `text-generation`, tag `conversational`).
- Razonamiento y matemáticas implícitos en un modelo de 284B parámetros MoE, aunque no hay benchmarks específicos disponibles.
- Soporte de tool calling / function calling: no disponible explícitamente en la documentación.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente.
- Capacidades multilingües: no disponible (no se listan idiomas).
- Modo de pensamiento (thinking mode): no disponible.
- Capacidades de visión o audio: no disponibles.
- Ejecución en CPU con AVX-512, AVX2, ARM64 NEON, Apple Silicon Metal, CUDA y Vulkan mediante `llama-modchip`.
- Compatibilidad con `claude-code` (según tags).

## Casos de uso

- Inferencia local en servidores de 64 GB de RAM sin GPU: el modelo cabe en 57,99 GiB en disco y requiere ~60,3-60,7 GiB de working set a 32K de contexto, lo que permite ejecutar un MoE de 284B en hardware sin acelerador dedicado.
- Asistente de código en estaciones de trabajo con CPU potente: los tags incluyen `claude-code`, y el modelo puede integrarse en flujos de asistencia de programación local siempre que se use `llama-modchip`.
- Despliegue en entornos con requisitos de licencia permisiva: la licencia MIT permite uso comercial, a diferencia de modelos con licencias restrictivas.
- Experimentación en investigación sobre cuantización ultra-baja: el checkpoint sirve como referencia para estudiar el impacto de compresión de ancho en capas MoE (K = 1792) y tipos IQ1/IQ2.
- Clústeres multi-nodo: `llama-modchip` soporta clustering multi-nodo, lo que permite distribuir el modelo entre varias máquinas con RAM agregada.
- Evaluación comparativa de cuantizaciones: el autor publica métricas de PPL (6,8592 en 51 chunks) y KLD (0,6485 frente a referencia), útil para validar estrategias de cuantización.
- Aplicaciones de chat conversacional en local: el pipeline es `text-generation` y el tag `conversational` sugiere uso en diálogo, aunque sin datos de calidad multilingüe.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Mean PPL(Q) en wiki-alt, 51 chunks, ctx 5632 | 6,8592 |
| Mean KLD vs referencia | 0,6485 nats |
| Mean PPL(base) | 4,331017 ± 0,027402 |
| Throughput RouteCrack 2.0 (N=1) | 7,68 ± 0,01 tok/s |
| Throughput RouteCrack 2.0 (RC2) | 8,88 ± 0,25 tok/s |
| Working set a 32K contexto | ~60,3-60,7 GiB |
| Refaults bajo cgroup 60 GiB | 10,7-30,7 GiB por ejecución |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Los datos anteriores son mediciones del autor sobre perplejidad y throughput en CPU.

## Requisitos de hardware

- VRAM/RAM estimada: 57,99 GiB en disco; ~60,3-60,7 GiB de working set a 32K de contexto; se recomienda >= 61 GiB de RAM libre para residencia sin refaults.
- GPU recomendadas: no se especifican modelos concretos; el soporte incluye CUDA, Metal (M1-M5) y Vulkan, pero el checkpoint está orientado a CPU.
- Cabe en GPU de consumo: no disponible (el tamaño de 58 GiB excede la VRAM de GPUs consumer típicas como RTX 4090 de 24 GB; requeriría offloading o múltiples GPUs).
- Opciones de despliegue: `llama-modchip v4.2.0+` (v3.1.1+ mínimo); no es compatible con llama.cpp upstream, Ollama ni LM Studio.
- Latencia y throughput: 7,68 tok/s (N=1) y 8,88 tok/s (RC2) medidos por el autor en CPU; el resultado histórico de 27,0 tok/s en Apple M5 Max corresponde a un build retirado (Fractal 56,56 GiB), no a MaxQ-v4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Flash-0731-MaxQ-v4-64GB | 284,33B totales / 13,17B activos | 32K medido | PPL 6,8592; 7,68-8,88 tok/s CPU | MIT | GGUF, requiere llama-modchip |
| DeepSeek-V4-Flash-0731 (base) | 304,2B totales / 13,17B activos | no disponible | no disponible | MIT | safetensors |
| Synchopate/Qwen3.8-Flash-Next-MaxQ-64GB-GGUF | no disponible | no disponible | PPL wiki-alt 3,4325; 15,34 agg / 21,38 W1 tok/s | no disponible | GGUF |
| Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-MaxQ-16GB-GGUF | 30B (A3B) | no disponible | no disponible | no disponible | GGUF |

La comparativa se limita a los datos publicados por el mismo autor; no hay benchmarks cruzados con modelos de otros proveedores en la información disponible.

## Limitaciones y advertencias

- Compatibilidad restringida: no carga en llama.cpp upstream, Ollama ni LM Studio; requiere `llama-modchip v4.2.0+` por los tensores `ffn_down_exps.bias`.
- Presión de memoria: bajo un cgroup estricto de 60,0 GiB, el modelo evita OOM solo mediante refaults continuos de page cache (10,7-30,7 GiB por ejecución); el rendimiento bare-metal a 64 GB con tope de 60 GiB no está verificado.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o seguridad del modelo cuantizado; la cuantización ultra-baja (IQ1/IQ2) puede degradar la calidad frente al modelo base.
- Idiomas: no se especifican idiomas soportados; no hay garantía de rendimiento multilingüe.
- Licencia MIT: permite uso comercial según los términos del modelo base, pero el software de inferencia (`llama-modchip`) tiene licencia Apache 2.0, lo que debe verificarse en producción.
- Sesgos: no disponibles en la documentación.
- Contexto: 32K medido; contextos superiores escalan el KV cache y pueden exceder la RAM disponible.
- Builds anteriores retirados: los checkpoints Fractal, VQ3 y Abliterated-Fractal fueron retirados en noviembre de 2026; los resultados históricos de M5 Max no son aplicables a MaxQ-v4.

## Enlaces

- Hugging Face: https://huggingface.co/Synchopate/DeepSeek-V4-Flash-0731-MaxQ-v4-64GB-CPU-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4-Flash-0731
- Repositorio llama-modchip: https://github.com/synchopate/llama-modchip
- Release v4.2.0: https://github.com/synchopate/llama-modchip/releases/tag/v4.2.0
- Benchmarks cgroup 60G: https://github.com/synchopate/llama-modchip/blob/main/benchmarks/results/dsv4_64gb_cgroup60g_v311.json
- Log de perplejidad: https://github.com/synchopate/llama-modchip/blob/main/benchmarks/results/atomicchat_wikialt_ctx5632_51c_dsv4_maxq_v4.log
- Resultados Apple Silicon (build retirado): https://github.com/synchopate/llama-modchip/blob/main/apple-silicon/results/dsv4-m5max.md
- Modelo hermano 64GB: https://huggingface.co/Synchopate/Qwen3.8-Flash-Next-MaxQ-64GB-GGUF
- Modelo hermano 32GB: https://huggingface.co/Synchopate/Qwen3.8-Flash-Next-MaxQ-32GB-GGUF
- Modelo hermano Nemotron 64: https://huggingface.co/Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-VQ3-64-CPU-GGUF
- Modelo hermano Nemotron 16GB: https://huggingface.co/Synchopate/NVIDIA-Nemotron-3.5-30B-A3B-MaxQ-16GB-GGUF
