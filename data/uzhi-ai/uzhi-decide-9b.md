# Uzhi-AI/Uzhi-Decide-9B

## Resumen

Uzhi-Decide-9B es un modelo de decisiones calibradas de 9B parámetros desarrollado por Uzhi-AI, obtenido por post-entrenamiento sobre Qwen/Qwen3.5-9B en BF16 sin pérdida (19,3 GB, 4 shards) mediante un weight soup de conectividad de modo lineal (0,75 × v2.2 + 0,25 × v2.3). El modelo está especializado en tareas de decision-making tipificado: señales de confianza calibradas, enrutado, clasificación y retail de seguridad.

Su relevancia reside en que ocupa el primer puesto del ranking oficial `apolinario/decision-index` Edition 0.3 (suite Full 37 benchmarks, 140.178/140.178 ok) con un Decision Index de 65,16 (Raw Index 73,56), superando a modelos 3 veces más grandes como Torchcast Decision 27B (65,10). Mantiene latencia limpia de c=1 con p50 de 145,13 ms y media de 679,25 ms.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen3.5-9B), con latent-registers y adaptive-depth decision head |
| Parametros totales | 9.653.104.368 |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (checkpoint publicado; no se declaran GGUF ni otras) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (4 shards, 19,3 GB en BF16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B como base multimodal y aplica un post-entrenamiento en BF16 sin pérdida mediante un weight soup de conectividad de modo lineal entre dos checkpoints previos (0,75 × v2.2 + 0,25 × v2.3). Se verifica explícitamente que los 333 pesos nativos de visión permanecen intactos bit a bit (`visual_keys_modified = 0`, `all_finite = true`).

El sistema se apoya en un motor de decisión propio (Uzhi-Decide Engine, configuración Option A-v4.3) con enrutado estructural sin nombres de dataset ni de herramienta, y sin fragmentos de prompt de benchmark. Está orientado a "system-1" rápido con profundidad adaptativa, salidas tipificadas (typed-decisions) y probabilidades calibradas. Se evaluó sobre vLLM v0.17.1 sin modificar (BF16 en pesos, FP8 en KV-cache).

## Capacidades

- Clasificación de texto y decisiones tipificadas con probabilidades calibradas.
- Enrutado (routing) y evaluación como modelo juez (judge) o reward model.
- Guardrails y retail de seguridad.
- Comprensión de lenguaje, razonamiento (GSM8K 90,81) y conocimiento general (MMLU 76,97% Skill / 82,73% Raw).
- Capacidades multimodales nativas: pesos de visión internos conservados del base Qwen3.5-9B; pipeline declarado image-text-to-text en el Hub además de text-classification.
- Soporte de tool calling y automatización de herramientas (Tools 83,92; When2Call 85,47, API-Bank 87,76).
- Profundidad adaptativa y modo "system-1" de baja latencia.
- Multilingüe únicamente en inglés y chino.

## Casos de uso

- Atención al cliente automatizada con enrutado inteligente: clasificación de intenciones y derivación a flujos o agentes de forma rápida (p50 de 145 ms) gracias a las decisiones tipificadas y calibradas.
- Guardrails en producción: filtrado y retail de peticiones entrantes a modelos generativos, empleando la salida de probabilidad calibrada para bloquear casos de riesgo.
- Modelo juez y reward model: evaluación automática de respuestas y rankings en pipelines de RLHF/DPO o A/B de contenido.
- Enrutado de herramientas en agentes: decidir cuándo el agente debe invocar una API (When2Call 85,47, API-Bank 87,76) antes de pasar a un modelo de razonamiento profundo.
- Clasificación de documentos y mensajes en pipelines de ingesta: categorización rápida con umbrales de confianza calibrada para automatizar revisión humana.
- Verificación multimodal: uso en combinación con Uzhi-Verify-9B (auditor system-2) para flujos de verificación empresarial con rails deterministas.
- Detección de phishing y contenido malicioso: con la puntuación de PhishNChips (88,00) aplicable a filtrado de seguridad en mensajería.

## Benchmarks y rendimiento

Resultados oficiales (Decision Index Edition 0.3, Full 37 benchmarks, 140.178/140.178 ok):

| Benchmark | Puntuación (Uzhi-Decide-9B v2.4) |
|---|---|
| Decision Index (Skill) | 65,16 (#1 global) |
| Raw Index | 73,56 |
| Knowledge & Reasoning | 49,06 |
| Language Understanding | 65,71 |
| Retrieval & Classification | 71,17 (#1) |
| Tools & Automation | 83,92 |
| Arts & Human Taste | 59,07 (#1) |
| GSM8K | 90,81 (+10,53 vs #2) |
| PhishNChips | 88,00 (+8,00 vs #2) |
| POP909-CL | 76,67 (+6,66 vs #2) |
| Humicroedit | 35,16 (+2,05 vs #2) |
| When2Call MCQ | 85,47 (+0,19 vs #2) |
| ARC-Easy (display-only) | 98,15% |
| ARC-Challenge (display-only) | 94,65% |
| MMLU (display-only) | 76,97% Skill / 82,73% Raw |
| SGD (display-only) | 63,98% |
| RouterBench (display-only) | 52,52% |
| SimpleBench (display-only) | 4,00% |

Latencia limpia c=1 (n=200): p50 145,13 ms, p80 534,59 ms, media 679,25 ms, p95 2307,35 ms, tokens medios 49,98.

## Requisitos de hardware

- VRAM para inferencia en BF16: ~19,3 GB de pesos más KV-cache; el checkpoint se publica en 4 shards (tamaño de repo 57,9 GB incluyendo ficheros auxiliares).
- GPU recomendadas: A100 40/80 GB, H100, L40S o doble RTX 4090 (24 GB cada una no cabe un shard completo; se recomienda cuantización o tensor parallelism).
- GPU de consumo: RTX 4090 (24 GB) es insuficiente en BF16 completo sin offload; sería viable con cuantización GGUF (no publicada oficialmente) o en setups multi-GPU.
- Despliegue: vLLM v0.17.1 (validado con BF16 + FP8 KV-cache), transformers; Ollama/llama.cpp/TGI no constan como validados oficialmente (sin pesos GGUF publicados).
- Latencia observada en vLLM stock: p50 145,13 ms, media 679,25 ms, p95 2307,35 ms en tareas de decisión c=1.
- Throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Params | Decision Index | Raw Index | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uzhi-Decide-9B (v2.4) | 9B | 65,16 | 73,56 | Apache-2.0 | Abierto (HF) |
| Torchcast Decision 27B | 27B | 65,10 | 73,64 | No disponible | No disponible |
| Perplexity Decider v1.1 | 27B | 62,25 | 71,66 | No disponible | No disponible |
| Cloudflare clef | Cerrado | 61,71 | 71,07 | Cerrado | Propietario |
| Fastino GLiDE 28B | 28B | 59,06 | No disponible | No disponible | No disponible |
| JPT-9B (mismo tamaño) | 9B | 46,96 | No disponible | No disponible | No disponible |

Uzhi-Decide-9B logra el mejor Decision Index con un cuarto de los parámetros de Torchcast Decision 27B, y supera en +18,20 puntos a JPT-9B del mismo tamaño.

## Limitaciones y advertencias

- Solo soporta inglés y chino; no hay cobertura multilingüe declarada.
- Riesgo de alucinación en tareas generativas abiertas: la especialización es en decisiones calibradas, no en generación libre; SimpleBench 4,00% indica poca capacidad de razonamiento complejo de sentido común.
- Sesgos: no se publica análisis de sesgos en la model card; el base Qwen aporta sesgos conocidos de su entrenamiento.
- Licencia Apache-2.0 permite uso comercial sin restricciones adicionales conocidas.
- El ranking "World #1" es auto-reportado por Uzhi-AI; los benchmarks provienen de una suite propia de reproducibilidad y no de terceros independientes.
- Los datos de latencia proceden de vLLM stock con configuración concreta (BF16+FP8 KV, Option A-v4.3); la latencia puede variar con hardware y cuantización.
- No se publican pesos GGUF, pesos cuantizados ni contexto máximo, lo que limita el despliegue en GPUs de consumo y la planificación de ventanas largas.
- La arquitectura interna exacta del "decision head" y los latent-registers no está detallada técnicamente en la model card.

## Enlaces

- Hugging Face del modelo: https://huggingface.co/Uzhi-AI/Uzhi-Decide-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Variante 4B: https://huggingface.co/Uzhi-AI/Uzhi-Decide-4B
- Repositorio del motor: https://github.com/Uzhi-AI/uzhi-decide
- Dataset de reproducibilidad DI-0.3: https://huggingface.co/datasets/Uzhi-AI/Uzhi-Decide-DI03-Runs
- Auditor companion: https://huggingface.co/Uzhi-AI/Uzhi-Verify-9B
- Suite de evaluación: apolinario/decision-index Edition 0.3 (referenciada en la model card)
