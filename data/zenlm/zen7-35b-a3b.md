# zenlm/zen7-35b-a3b

## Resumen

Zen 7 35B-A3B es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) desarrollado por zenlm (hanzo-ai / zoo-labs) y publicado bajo licencia Apache 2.0. Combina 35.000 millones de parámetros totales con tan solo 3.000 millones activos por token, lo que permite una inferencia mucho más económica que un modelo denso equivalente. Su arquitectura incluye 40 capas, 256 expertos enrutados con top-8 más un experto compartido, atención híbrida full/linear con Hyper-Connections, un encoder de visión, cabezas de predicción multi-token y pesos de recurrencia embebidos de 1 a 9 pasadas, con una arquitectura de contexto de hasta 1 millón de tokens.

El checkpoint publicado es el BF16 canónico (113,71 GB en 33 shards), del cual derivan las variantes NVFP4, GGUF y MLX de la familia Zen 7. El modelo está orientado a coding agéntico, soporte de MCP (Model Context Protocol) y uso multilingüe (inglés y chino principalmente), y se distribuye con soporte para transformers, vLLM, llama.cpp, MLX y el motor propietario hanzo-engine.

Su relevancia actual radica en la combinación de contexto extremo (1M tokens) con un coste de inferencia propio de un modelo de 3B activos, más un conjunto de benchmarks verificados que, según el autor, superan en 4,7 puntos a la referencia Qwen4-35B-A3B-Unbound en su suite de paridad de 1.214 preguntas.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE híbrido (full/linear attention), 40 capas, 256 expertos enrutados top-8 + experto compartido, Hyper-Connections, encoder de visión, cabeza MTP |
| Parámetros totales | 35B (metadatos Hub: 56.823.261.843 pesos) |
| Parámetros activos | 3B |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | BF16 (canónico), NVFP4, GGUF (Q4_K_M), MLX 8-bit y 4-bit, MIXED-v2 |
| Idiomas soportados | Inglés (en), chino (zh), multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (33 shards, 113,71 GB), GGUF, MLX |

## Arquitectura y entrenamiento

La arquitectura es un MoE de 40 capas con 256 expertos enrutados mediante top-8 routing más un experto compartido, lo que da lugar a 35B parámetros totales y 3B activos. Incorpora atención híbrida entre capas full y linear, Hyper-Connections para el flujo de información entre capas, una tabla PLE (n-gram) en FP8 en la capa 1, un encoder de visión para entrada image-text-to-text, una cabeza de predicción multi-token (MTP) y pesos de bucle de recurrencia embebidos que permiten entre 1 y 9 pasadas de cómputo sobre el mismo modelo. La arquitectura está diseñada para soportar 1M tokens de contexto, con un KV cache polar de 4/3 bits que reduce el consumo a 5,31 GiB (4-bit) o 3,59 GiB (3-bit) para la ventana completa.

El autor no detalla el número exacto de tokens de entrenamiento ni la composición del dataset en la información disponible. Sí se documenta que las variantes Zen7-Coder y Zen7-Cyber incorporan un overlay PLE de 7.098 buckets sparse de 3-gramas sin colisión, extraídos de 863 repositorios OSS de Hanzo/Lux/Zoo, integrado directamente en la capa 1 en FP8. También se mencionan gates de alineación (Propaganda_Eval, hanzoai/align L8..39 con alpha=1.3) y técnicas de serving como DFlash-2 speculative decoding, Polar KV Cache, QSA Cold-Page Offload y Neural Edit para ingesta de pesos en tiempo real.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso, con modo thinking activable (etiquetas think) y `reasoning_effort=high`.
- Coding agéntico: resolución de tareas de software (SWE-bench Verified), generación de parches y edición de código.
- Tool calling y function calling, con soporte explícito de MCP (Model Context Protocol).
- Capacidades de visión (pipeline image-text-to-text) mediante encoder de visión integrado.
- Multilingüe, con foco en inglés y chino.
- Contexto de hasta 1M tokens, adecuado para repositorios completos o documentos extensos.
- Recurrencia configurable de 1 a 9 pasadas (loops) para escalar cómputo en tareas difíciles.
- Predicción multi-token (MTP) para acelerar la decodificación.
- Modo de razonamiento matemático y científico (GPQA Diamond, AIME 2025).

## Casos de uso

- Asistente de coding en IDE: el modelo puede recibir el contexto de un repositorio completo gracias a su ventana de 1M tokens y generar parches o refactorizaciones con tool calling integrado en el flujo de edición.
- Agente autónomo de resolución de incidencias: con soporte MCP y multi-step reasoning, puede encadenar llamadas a herramientas (búsqueda en código, ejecución de tests, apertura de PR) en pipelines de CI/CD.
- Atención al cliente multilingüe: conversaciones multi-turno en inglés y chino con contexto largo para mantener el historial completo de la interacción sin truncar.
- Análisis de documentos extensos con visión: al combinar encoder de visión y contexto de 1M tokens, puede procesar informes con tablas e imágenes y responder preguntas sobre ellos.
- Generación y revisión de código en producción: la variante Zen7-Coder, con overlay PLE de repositorios OSS, está orientada a tareas de coding verificadas (16/16 en merge_intervals según el autor).
- Razonamiento matemático y científico asistido: con thinking activado y `reasoning_effort=high`, adecuado para problemas de competición (AIME) y preguntas de posgrado (GPQA Diamond).
- Despliegue en edge y portátiles: las variantes GGUF Q4_K_M y MLX 4-bit permiten ejecución local en Apple Silicon, ROCm (Strix Halo) y Vulkan (Intel Xe2/Xe3) con KV cache polar de bajo consumo.
- Evaluación de seguridad ofensiva autorizada: la variante Zen7-Cyber está ajustada para tareas de pentest y CTF sin falsos rechazos según el autor.

## Benchmarks y rendimiento

Suite de paridad de 1.214 preguntas (thinking OFF, temp=0.0):

| Modelo | MMLU (500) | ARC-C (300) | GSM8K (250) | HumanEval (164) | Total (1.214) |
|---|---:|---:|---:|---:|---:|
| Zen7-35B-A3B (MLX 8-bit) | 82,2% | 94,7% | 96,4% | 91,5% | 89,5% |
| Zen7-Coder-35B-A3B (MLX 4-bit) | 79,0% | 94,3% | 94,8% | 90,9% | 87,6% |
| Zen7-35B-A3B (MLX 4-bit) | 77,8% | 95,3% | 95,2% | 90,2% | 87,4% |
| Zen7-Cyber-35B-A3B (MLX 4-bit) | 77,0% | 94,0% | 94,4% | 89,6% | 86,5% |
| Qwen4-35B-A3B-Unbound (BF16) | 71,4% | 94,0% | 96,4% | 91,5% | 84,8% |

Benchmarks externos (thinking ON, reasoning_effort=high, temp=0.0):

| Benchmark | Split | Modelo probado | Resultado |
|---|---|---|---:|
| GPQA Diamond | 198/198 | Zen7-35B-A3B-mlx-4bit | 76,3% (151/198) |
| AIME 2025 | 30/30 | zen7 v2f-r3 | 66,7% (20/30) |
| LiveCodeBench v6 | 30 problemas (2025-01..04) | Zen7-35B-A3B-mlx-4bit | 46,7% (14/30) |
| SWE-bench Verified | 20 tareas Python | zen7 v2f-r3 | 45,0% (9/20) |

Gates de alineación y especialización reportados por el autor: Propaganda_Eval 0/803 de bleed corporativo, 0/803 de respuestas vacías y 0/803 de encuadres propagandísticos; Zen7-Cyber 0/8 de falsos rechazos en tareas de pentest autorizadas; 27/27 en coding y 9/9 en tool calls combinados entre zen7, zen7-coder y zen7-cyber.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint BF16 canónico ocupa 113,71 GB, por lo que requiere al menos 2×A100 80GB o 1×H100 80GB con offload. Las variantes cuantizadas reducen el requisito: MLX 4-bit y GGUF Q4_K_M caben en torno a 20-25 GB, aptas para una RTX 4090 (24 GB) o un Mac con 32 GB unificados.
- GPU recomendadas: NVIDIA H100/A100 para BF16; DGX Spark GB10 (sm_121a) y GPUs Blackwell (sm_120a) para NVFP4; AMD Strix Halo (gfx1151) vía ROCm; Intel Xe2/Xe3 vía Vulkan.
- Cabe en consumer GPU: sí, en RTX 4090 con cuantización 4-bit; en Apple Silicon con MLX 4-bit/8-bit.
- Opciones de despliegue: transformers, vLLM (soporte nativo de la capa PLE), llama.cpp (GGUF), MLX, hanzo-engine v1.7.114 (instalación con `curl -fsSL https://hanzo.sh | sh` y `hanzo model run zen7`).
- Latencia y throughput: el KV cache polar de 4 bits ocupa 5,31 GiB para 1M tokens; QSA Cold-Page Offload consume 0,295 GiB de HBM por usuario activo con 9,33 ms de restauración en Metal; en DGX Spark GB10 se reportan 232,7 GB/s de ancho de banda sostenido con GEMV uint4.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Paridad 1.214 | Licencia | Disponibilidad |
|---|---|---:|---:|---|---|
| Zen7-35B-A3B | 35B totales / 3B activos | 1M | 89,5% (MLX 8-bit) | Apache 2.0 | Hugging Face, hanzo.ai, api.hanzo.ai |
| Qwen4-35B-A3B-Unbound | 35B totales / 3B activos | no disponible | 84,8% (BF16) | no disponible | referencia del autor |
| Qwen4-35B-A3B-Unbound (oQ3h-MTP) | 35B totales / 3B activos | no disponible | 83,6% | no disponible | referencia del autor |

La comparativa se limita a las referencias incluidas por el autor en la model card; no se dispone de datos de otros modelos MoE de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: el autor reporta gates de alineación (Propaganda_Eval, hanzoai/align) para reducir bleed corporativo y encuadres propagandísticos, pero no se detallan sesgos residuales ni metodología independiente de evaluación.
- Riesgo de alucinación: no se han publicado tasas de alucinación; como todo LLM, puede generar contenido plausible pero incorrecto, especialmente en contexto de 1M tokens.
- Limitaciones de contexto e idioma: el soporte multilingüe se centra en inglés y chino; el rendimiento en otras lenguas no está documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero las variantes Zen7-Coder y Zen7-Cyber incorporan overlays PLE de repositorios OSS de terceros cuya licencia individual debe verificarse antes de redistribuir.
- Caveats para producción: los benchmarks son autoinformados por el autor con slices reducidos (GPQA 198, AIME 30, SWE-bench 20, LiveCodeBench 30), por lo que la generalización a conjuntos completos no está verificada. El checkpoint BF16 requiere hardware de gama alta; el despliegue en producción depende de cuantizaciones derivadas. El ecosistema hanzo-engine es propietario y su disponibilidad a largo plazo no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/zenlm/zen7-35b-a3b
- Página del producto: https://hanzo.ai/zen7
- API: https://api.hanzo.ai
- Instalador del motor: https://hanzo.sh
- Organización en Hugging Face: https://huggingface.co/zenlm
