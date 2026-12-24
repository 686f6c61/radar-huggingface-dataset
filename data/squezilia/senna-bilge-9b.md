# Squezilia/Senna-Bilge-9B

## Resumen
Senna-Bilge-9B es un modelo de lenguaje de 9.030 millones de parámetros desarrollado por el usuario Squezilia como post-entrenamiento de la comunidad sobre BILGEM-AI/Bilge-9B-base, un checkpoint de arquitectura Qwen3 Causal LM con vocabulario de 144.000 tokens y ventana de contexto nativa de 40.960 tokens. Se dirige específicamente al turco como idioma principal, manteniendo el inglés como segundo idioma, e incorpora un modo de razonamiento híbrido conmutable mediante etiquetas think junto con soporte nativo de tool calling y function calling.

El modelo se entrenó íntegramente en BF16, sin atajos de cuantización, mediante un pipeline de cinco etapas: cuatro fases SFT a parámetros completos, anclaje de pesos WiSE-FT y una etapa de DPO por rechazo muestreado on-policy (RS-DPO) con recompensas verificables deterministas. Es relevante porque aporta a la comunidad turca un modelo de 9B con capacidades de razonamiento y agentes que alcanza cifras competitivas en matemáticas y tool calling en ese idioma.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Qwen3 Causal LM (transformer causal, decoder-only) |
| Parámetros totales | 9.031.693.312 (9,03B) |
| Parámetros activos | No disponible (no es MoE según la información proporcionada) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantización | Pesos publicados en BF16; el resto no disponible (el modelo se entrenó sin cuantización) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | bilge-community-1.0 (licencia "other", enlace oficial en bilge.gov.tr) |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento
El modelo parte de BILGEM-AI/Bilge-9B-base, un transformer causal tipo Qwen3 con 9,03B de parámetros, vocabulario de 144.000 tokens y contexto nativo de 40.960 tokens. Sobre ese checkpoint se aplicó un post-entrenamiento en cinco etapas: cuatro etapas de SFT a parámetros completos en BF16, un anclaje de pesos WiSE-FT con un 5% del modelo base (con `embed_tokens` y `lm_head` bloqueados al 100% respecto a la etapa 4) y una etapa final de RS-DPO on-policy anclada con KL (β=0,1, rpo_alpha=0,1, LoRA r=32, α=64, fusionada de nuevo a BF16). Los datasets de entrenamiento son públicos (Squezilia/senna-bilge-sft-datasets), junto con todos los checkpoints intermedios, registros de evaluación y scripts de entrenamiento (Squezilia/senna-bilge-checkpoints).

La etapa de DPO utilizó 1.718 pares on-policy estrictamente descontaminados por n-gramas de 10 y verificados de forma determinista. No se dispone en la información proporcionada del número de tokens de entrenamiento ni de la composición detallada de los datasets SFT, más allá de que están publicados en el Hub.

## Capacidades
- Generación de texto en turco e inglés.
- Modo de razonamiento híbrido conmutable mediante etiquetas think (`enable_thinking=True` para cadena de pensamiento explícita y `False` para respuestas directas), usando la plantilla Jinja ChatML oficial de Qwen3.
- Tool calling y function calling nativos y bilingües (turco e inglés) con los tokens `<tools>`, `<tool_call>` y `<tool_response>`, así como llamadas simples, múltiples y paralelas.
- Capacidad de abstención ante herramientas irrelevantes (92,92% en BFCL v3 Irrelevance).
- Razonamiento matemático práctico en turco (70,99% en GSM8K-TR).
- Razonamiento multi-step y comportamiento orientado a agentes.
- Comprensión lectora y sentido común en turco (Belebele-TR, INCLUDE-TR, Global PIQA-TR).

## Casos de uso
- Atención al cliente automatizada en turco: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana de 40.960 tokens, y su buen desempeño en abstención ante herramientas irrelevantes reduce llamadas erróneas a sistemas de soporte.
- Agentes con herramientas empresariales en turco e inglés, como reservas o consultas de pedidos: el soporte nativo de llamadas paralelas y múltiples permite orquestar varios servicios en una sola interacción.
- Tutoría o asistencia matemática en turco: con casi un 71% en GSM8K-TR y razonamiento híbrido conmutable, puede resolver problemas paso a paso o responder de forma directa según el caso de uso.
- Extracción y razonamiento sobre documentación en turco, apoyándose en el contexto de 40.960 tokens para documentos extensos.
- Generación de contenidos bilingües turco-inglés en aplicaciones que requieran respuestas directas de baja latencia (modo sin razonamiento).
- Investigación sobre post-entrenamiento: los scripts, checkpoints y datasets públicos permiten reproducir y estudiar el pipeline SFT/WiSE-FT/RS-DPO.

## Benchmarks y rendimiento

Evaluaciones en BF16 con `lm-evaluation-harness` (0-shot), razonamiento generativo CoT (T=0,6, top_p=0,95, top_k=20, max_new_tokens=1536), GSM8K-TR completo (1.319 problemas), BFCL v3 Non-Live (1.240 ítems) y massive-agents tr-TR.

| Modelo | Params | TurkishMMLU (0-shot) | Belebele-TR | INCLUDE-TR | TokSuite-TR | Global PIQA-TR | GSM8K-TR | BFCL-AST | BFCL-Irrel | Massive-TR-Fn |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Senna-Bilge-9B (Final) | 9,0B | 30,33% (CoT: 43,56%) | 63,00% | 44,16% | 55,72% | 40,59% | 70,99% | 60,88% | 92,92% | 40,21% |
| Bilge-9B-base | 9,0B | 34,78% | 71,11% | 54,20% | 76,65% | 32,04% | 51,48% | — | — | — |
| Qwen3-8B | 8,2B | 60,00% | 81,00% | 55,47% | 68,28% | 35,59% | 71,07% | 90,94% | 85,00% | 69,84% |
| Trendyol-LLM-8B-T1 | 8,2B | 55,11% | 78,11% | 55,29% | 68,76% | 38,58% | 63,78% | — | — | — |
| Turkish-Gemma-9b-T1 | 9,2B | 55,00% | 78,33% | 59,12% | 79,07% | 51,48% | — | — | — | — |
| GLM-Z1-9B-0414 | 9,4B | 37,00% | 61,33% | 46,72% | 53,30% | 34,11% | 67,65% | — | — | — |
| Ministral-8B-Instruct-2410 | 8,0B | 31,44% | 67,89% | 46,72% | 64,57% | 36,05% | 62,34% | — | — | — |
| DeepSeek-R1-Distill-Llama-8B | 8,0B | 24,33% | 46,00% | 35,77% | 44,44% | 33,61% | 47,30% | — | — | — |
| Gemma-3-12b-it | 12,2B | 61,78% | 85,33% | 58,58% | 78,74% | 48,90% | 84,13% | — | — | — |

Ablación etapa 4 (SFT) frente a etapa 5 (RS-DPO):

| Métrica | Bilge-9B-base | Etapa 4 (SFT) | Etapa 5 (RS-DPO) | Δ (etapa 5 vs. 4) |
|---|---:|---:|---:|---:|
| GSM8K-TR | 51,48% | 65,68% | 70,99% | +5,31% |
| TurkishMMLU-CoT (T=0,6) | 34,78% (raw) | 38,22% | 43,56% | +5,34% |
| Tasa de respuesta parseada (≤1536 tok) | — | 60,22% | 68,67% | +8,45% |

## Requisitos de hardware
- VRAM estimada para inferencia en BF16: aproximadamente 18 GB solo para los pesos, más memoria para el KV cache y activaciones; el repositorio ocupa 18,1 GB.
- GPU recomendadas: A100 (40/80 GB) o H100 para BF16 con contexto largo; RTX 4090 (24 GB) solo para inferencia en BF16 con contexto moderado.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB (p. ej. RTX 4090) con cuantización o gestión cuidadosa de memoria; no cabe en tarjetas de 16 GB en BF16.
- Opciones de despliegue: transformers (librería oficial, con la plantilla ChatML de Qwen3), text-generation-inference (el tag indica endpoints_compatible); vLLM, llama.cpp u Ollama no aparecen confirmados en la información proporcionada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Aspecto | Senna-Bilge-9B | Qwen3-8B | Turkish-Gemma-9b-T1 | Trendyol-LLM-8B-T1 |
|---|---|---|---|---|
| Parámetros | 9,03B | 8,2B | 9,2B | 8,2B |
| Contexto | 40.960 tokens | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha |
| GSM8K-TR | 70,99% | 71,07% | no evaluado | 63,78% |
| BFCL-AST | 60,88% | 90,94% | no disponible | no disponible |
| BFCL-Irrelevancia | 92,92% | 85,00% | no disponible | no disponible |
| Licencia | bilge-community-1.0 | no disponible en la ficha | no disponible en la ficha | no disponible en la ficha |
| Disponibilidad | Hugging Face (16 descargas, 0 likes a fecha de ficha) | ampliamente disponible | disponible en Hub | disponible en Hub |

Además, en TurkishMMLU 0-shot (30,33%) y Belebele-TR (63,00%) el modelo queda por debajo de sus alternativas turcas y multilingües, aunque recupera hasta el 43,56% con CoT en TurkishMMLU-CoT.

## Limitaciones y advertencias
- En tareas de conocimiento turco en 0-shot (TurkishMMLU, Belebele-TR, INCLUDE-TR, TokSuite-TR) el modelo queda por debajo incluso de su propio checkpoint base, con excepción de Global PIQA-TR y GSM8K-TR.
- El rendimiento en tool calling queda muy por detrás de Qwen3-8B en BFCL-AST (60,88% frente a 90,94%) y Massive-TR-Fn (40,21% frente a 69,84%).
- Riesgo de alucinación: no se han publicado tasas de alucinación en la información disponible; conviene aplicar validación en producción.
- Limitaciones de idioma: solo turco e inglés; el rendimiento en otros idiomas puede degradarse.
- Licencia bilge-community-1.0: incluye posibles restricciones de uso comercial; deben revisarse los términos en bilge.gov.tr antes de desplegar.
- El modelo es un post-entrenamiento de comunidad con pocas descargas y sin validación externa; no se detalla la composición de los datasets SFT.
- El modo de razonamiento consume más tokens y aumenta la latencia; el modo CoT también registra una tasa de respuesta parseada del 68,67%, lo que implica fallos ocasionales de formato.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Squezilia/Senna-Bilge-9B
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Dataset de entrenamiento: https://huggingface.co/datasets/Squezilia/senna-bilge-sft-datasets
- Checkpoints, logs y scripts: https://huggingface.co/Squezilia/senna-bilge-checkpoints
- Licencia: https://bilge.gov.tr/license
