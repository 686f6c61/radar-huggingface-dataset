# Squezilia/Senna-Bilge-9B-2612

## Resumen

Senna-Bilge-9B-2612 es un modelo de lenguaje de 9.031 millones de parámetros desarrollado por el usuario Squezilia como post-entrenamiento comunitario del checkpoint base BILGEM-AI/Bilge-9B-base, de arquitectura Qwen3 Causal LM. El modelo está orientado al turco como idioma principal, con soporte bilingüe turco-inglés, y se distribuye en pesos BF16 puros (sin cuantización) bajo la licencia bilge-community-1.0.

Su rasgo diferencial es la combinación de razonamiento híbrido conmutable (modo con etiquetas think activado o desactivado mediante el parámetro `enable_thinking`) y capacidades nativas de tool calling y function calling en turco e inglés. El entrenamiento se realizó en cinco etapas: cuatro fases de SFT de parámetros completos en BF16, anclaje de pesos con WiSE-FT y una fase final de DPO con muestreo por rechazo on-policy y recompensas verificables deterministas.

El modelo resulta relevante porque cubre un hueco poco poblado: modelos de ~9B con razonamiento explícito y agentic tool calling de calidad en turco, un idioma con menos recursos que el inglés. Según la model card, alcanza un 70,99% en GSM8K-TR y un 92,92% en BFCL v3 Irrelevance, compitiendo con Qwen3-8B en matemáticas en turco pese a su menor tamaño efectivo en tareas de conocimiento general.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 Causal LM (transformer decoder-only) |
| Parámetros totales | 9.031.693.312 (9,03B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens nativos |
| Tipos de cuantización | BF16 puro en el checkpoint publicado; no se documentan otras cuantizaciones oficiales |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (categoría "other" en el Hub) |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de BILGEM-AI/Bilge-9B-base, un checkpoint de arquitectura Qwen3 Causal LM con 9,03B parámetros, vocabulario de 144.000 tokens y ventana de contexto nativa de 40.960 tokens. El post-entrenamiento completo se ejecutó en BF16 puro, sin atajos de cuantización, mediante un pipeline de cinco etapas: cuatro fases de SFT de parámetros completos, anclaje de pesos base con WiSE-FT (5% de anclaje, con `embed_tokens` y `lm_head` bloqueados al 100% respecto a la etapa 4) y una etapa final de On-Policy Rejection-Sampling DPO con recompensas verificables deterministas.

La fase de DPO empleó anclaje KL con RPO-DPO (β=0,1, rpo_alpha=0,1, LoRA r=32, α=64, fusionado de vuelta a BF16 puro) sobre 1.718 pares on-policy estrictamente descontaminados por n-gramas de 10 y verificados de forma determinista. Las innovaciones destacables son el modo de razonamiento híbrido conmutable mediante `enable_thinking=True/False` con la plantilla Jinja ChatML oficial de Qwen3, el soporte nativo de tool calling bilingüe con etiquetas de herramientas y llamadas, y una fuerte abstención ante herramientas irrelevantes (92,92% en BFCL v3 Irrelevance), que reduce el riesgo de alucinación de funciones.

## Capacidades

- Generación de texto en turco e inglés con calidad conversacional.
- Razonamiento híbrido conmutable: modo con etiquetas think para cadena de pensamiento explícita o modo directo rápido.
- Razonamiento matemático en turco (GSM8K-TR al 70,99%).
- Tool calling y function calling nativos en turco e inglés, incluyendo llamadas simples, múltiples y paralelas.
- Abstención ante herramientas irrelevantes (BFCL v3 Irrelevance al 92,92%).
- Razonamiento multi-paso orientado a agentes.
- Capacidades multilingües limitadas al par turco-inglés.
- Soporte de plantilla de chat oficial Qwen3 ChatML.

## Casos de uso

- Atención al cliente automatizada en turco: el modelo gestiona conversaciones multi-turno con contexto de hasta 40.960 tokens, lo que permite mantener historiales largos de cliente sin truncar, con la ventaja de responder en turco nativo y abstenerse correctamente cuando una herramienta solicitada no aplica.
- Agentes de function calling en producción: su 60,88% en BFCL-AST y su 92,92% en Irrelevance lo hacen adecuado para pipelines donde el modelo debe decidir cuándo invocar herramientas y cuándo no, reduciendo llamadas espurias a APIs.
- Asistente de matemáticas educativas en turco: con un 70,99% en GSM8K-TR, puede usarse en plataformas de resolución de problemas escolares en turco, activando el modo de razonamiento para explicar el paso a paso.
- Generación de código y scripts con soporte de tool calling: integrable en flujos de CI/CD donde el modelo invoque herramientas de build o test, aunque su foco no es código de propósito general.
- Razonamiento de dominio público en turco: para tareas de clasificación y respuesta de opción múltiple con cadena de pensamiento (TurkishMMLU-CoT al 43,56%), útil en sistemas de evaluación educativa o QA turco.
- Despliegue en entornos con recursos moderados: al ser un 9B en BF16, puede servirse en una única GPU de 24 GB (RTX 4090, A10G) con cuantización o en A100/H100 para contexto completo, lo que lo hace viable para equipos pequeños que necesitan un modelo turco de calidad.

## Benchmarks y rendimiento

| Modelo | Params | TurkishMMLU (0-shot) | Belebele-TR | INCLUDE-TR | TokSuite-TR | Global PIQA-TR | GSM8K-TR | BFCL-AST | BFCL-Irrel | Massive-TR-Fn |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Senna-Bilge-9B (Final) | 9,0B | 30,33% (CoT: 43,56%) | 63,00% | 44,16% | 55,72% | 40,59% | 70,99% | 60,88% | 92,92% | 40,21% |
| Bilge-9B-base | 9,0B | 34,78% | 71,11% | 54,20% | 76,65% | 32,04% | 51,48% | no disponible | no disponible | no disponible |
| Qwen3-8B | 8,2B | 60,00% | 81,00% | 55,47% | 68,28% | 35,59% | 71,07% | 90,94% | 85,00% | 69,84% |
| Trendyol-LLM-8B-T1 | 8,2B | 55,11% | 78,11% | 55,29% | 68,76% | 38,58% | 63,78% | no disponible | no disponible | no disponible |
| Turkish-Gemma-9b-T1 | 9,2B | 55,00% | 78,33% | 59,12% | 79,07% | 51,48% | no disponible | no disponible | no disponible | no disponible |
| GLM-Z1-9B-0414 | 9,4B | 37,00% | 61,33% | 46,72% | 53,30% | 34,11% | 67,65% | no disponible | no disponible | no disponible |
| Ministral-8B-Instruct-2410 | 8,0B | 31,44% | 67,89% | 46,72% | 64,57% | 36,05% | 62,34% | no disponible | no disponible | no disponible |
| DeepSeek-R1-Distill-Llama-8B | 8,0B | 24,33% | 46,00% | 35,77% | 44,44% | 33,61% | 47,30% | no disponible | no disponible | no disponible |
| Gemma-3-12b-it | 12,2B | 61,78% | 85,33% | 58,58% | 78,74% | 48,90% | 84,13% | no disponible | no disponible | no disponible |

Ablación Stage 4 SFT vs. Stage 5 On-Policy RS-DPO:

| Métrica | Bilge-9B-base | Stage 4 (SFT) | Stage 5 (RS-DPO Final) | Δ (Stage 5 vs. Stage 4) |
|---|---:|---:|---:|---:|
| GSM8K-TR | 51,48% | 65,68% | 70,99% | +5,31% |
| TurkishMMLU-CoT (T=0,6) | 34,78% (raw) | 38,22% | 43,56% | +5,34% |
| Answer Parsed Rate (≤1536 tok) | no disponible | 60,22% | 68,67% | +8,45% |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: ~18 GB de pesos, por lo que se recomienda al menos 24 GB para contexto corto y 40-80 GB para contexto largo completo (40.960 tokens).
- GPU recomendadas: A100 40/80 GB o H100 para contexto completo y throughput alto; RTX 4090 (24 GB) o A10G para contexto moderado en BF16.
- En GPU consumer: cabe en RTX 4090 en BF16 con contexto reducido; para contexto completo o mayor comodidad es necesario cuantizar (no se documentan cuantizaciones oficiales).
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints compatibles con la API de chat; vLLM, llama.cpp u Ollama no están documentados oficialmente para este checkpoint.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Params | Contexto | GSM8K-TR | BFCL-AST | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| Senna-Bilge-9B | 9,03B | 40.960 | 70,99% | 60,88% | bilge-community-1.0 | Hugging Face |
| Qwen3-8B | 8,2B | no disponible | 71,07% | 90,94% | no disponible | Hugging Face |
| Trendyol-LLM-8B-T1 | 8,2B | no disponible | 63,78% | no disponible | no disponible | no disponible |
| Turkish-Gemma-9b-T1 | 9,2B | no disponible | no disponible | no disponible | no disponible | no disponible |

Senna-Bilge-9B destaca en matemáticas en turco frente a Trendyol-LLM-8B-T1 y Bilge-9B-base, pero queda por detrás de Qwen3-8B en conocimiento general y en precisión de argumentos en tool calling (60,88% frente a 90,94% en BFCL-AST). Su ventaja principal es el enfoque turco-first con razonamiento conmutable y abstención de herramientas.

## Limitaciones y advertencias

- Sesgos: al estar entrenado principalmente en turco e inglés, el rendimiento en otros idiomas no está evaluado y probablemente sea pobre.
- Alucinación: el modo de razonamiento con etiquetas think puede generar cadenas de pensamiento plausibles pero incorrectas; la tasa de respuesta parseada en TurkishMMLU-CoT es del 68,67%, lo que indica que un tercio de las respuestas no se parsean correctamente con 1536 tokens.
- Contexto: aunque la ventana nativa es de 40.960 tokens, no se documenta evaluación de rendimiento en contextos largos.
- Licencia: bilge-community-1.0 es una licencia comunitaria con condiciones no estándar; debe revisarse el texto en bilge.gov.tr/license antes de uso comercial.
- Caveats de producción: el modelo es un post-entrenamiento comunitario con 0 descargas y 0 likes en el momento de la ficha, sin validación externa; la precisión de argumentos en tool calling (60,88% BFCL-AST) es notablemente inferior a Qwen3-8B, lo que exige validación de argumentos en producción.
- El checkpoint se publica solo en BF16; no hay cuantizaciones oficiales, lo que limita el despliegue en GPUs de gama media.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Squezilia/Senna-Bilge-9B-2612
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Datasets de entrenamiento: https://huggingface.co/datasets/Squezilia/senna-bilge-sft-datasets
- Checkpoints intermedios y scripts: https://huggingface.co/Squezilia/senna-bilge-checkpoints
- Licencia: https://bilge.gov.tr/license
