# spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-6.25bpw

## Resumen

Qwen4-35B-A3B-EXL3-KFC-v2-6.25bpw es una cuantización EXL3 de 6,25 bits por peso del modelo Qwen4-35B-A3B, una arquitectura MoE (Mixture of Experts) de 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. El checkpoint ha sido producido por el usuario spiritbuun mediante su pipeline EXL3-KFC v2 (Kronecker-Fisher Calibrated EXL3, generación 2), que aplica calibración basada en Fisher/Kronecker para preservar la fidelidad del modelo original tras la cuantización.

El modelo base Qwen4-35B-A3B está orientado a generación de texto, razonamiento, tool calling y flujos agénticos de múltiples pasos, e incluye un codificador visual BF16 y una cabeza especulativa MTP (multi-token prediction) destilada de 254 MiB. Esta variante de 6,25 bpw es la más alta de la línea EXL3-KFC v2, que cubre desde 2,50 hasta 6,25 bpw para un rango de VRAM de 12 a 32 GB.

Su relevancia radica en que, según los datos publicados por el autor, las variantes de 4,50 a 6,25 bpw superan al checkpoint oficial Qwen4-35B-A3B-FP8 en métricas de divergencia KL y "flips" de probabilidad, empleando entre 8 y 16 GiB menos de VRAM. La licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Qwen4 MoE), transformer con decodificador de texto de 40 capas, codificador visual BF16 y cabeza MTP |
| Parametros totales | 35B (metadatos Hub: 15.324.454.803 pesos almacenados) |
| Parametros activos | A3B (aproximadamente 3B activos por token) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 mul1 trellis con per-expert mixed-K y expertos MoE half-integer (2,5 / 3,5 bits); este repo a 6,25 bpw; `lm_head` en K=8; `embed_tokens` y `model.visual` en BF16; PLE en ng8 |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería exllamav3) |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE con 40 capas en el decodificador de texto y aproximadamente 3.000 millones de parámetros activos de un total de 35.000 millones. Incluye un codificador visual BF16 (`model.visual`, 0,83 GiB) y un módulo PLE (probablemente positional/embedding layer) almacenado en una tabla `ngram_embedding.safetensors` de 20,80 GB que reside en RAM del host (0 VRAM). La cuantización EXL3-KFC v2 emplea tensores trellis `mul1` con `K` mixto por experto y expertos MoE con bits medios (2,5 / 3,5), lo que requiere motores EXL3 compatibles (`buun-llama-cpp`, `llamAmpere`, `REXL3`).

El pipeline de calibración KFC v2 amplía la calibración de v1 para cubrir cargas agénticas multi-turno y de tool calling sin degradar el dominio general. Según el autor, frente a v1 a igual VRAM (14,86 GiB), v2 reduce la KLD media del asistente un 21,9 % en un panel OOD agéntico de 48 trazas (Claude Code, OpenHands, APIGen-MT), un 20,5 % en `<tool_call>` y un 34,3 % en trazas de Claude Code, mientras mejora simultáneamente `sealed_v3_140` en un 3,4 % de KLD mediana, 4,7 % de KLD media y 15,6 % menos flips severos (`m>2`). Cada tier incluye una cabeza MTP destilada on-policy de 254 MiB para decodificación especulativa, con `α(T=0,6)` de 74,5–75,0 %. No se dispone de datos sobre número de tokens de entrenamiento ni sobre el uso de RLHF/DPO en la información proporcionada.

## Capacidades

- Generación de texto y conversación multi-turno (pipeline `text-generation`, `conversational`).
- Razonamiento y matemáticas (capacidad implícita del modelo base Qwen4-35B-A3B; sin benchmarks específicos en la información disponible).
- Generación de código y tool calling / function calling, con fidelidad reforzada en la calibración KFC v2.
- Flujos agénticos multi-paso (etiquetas `agentic`, `tool-calling`).
- Capacidades visuales mediante el codificador `model.visual` en BF16.
- Decodificación especulativa mediante cabeza MTP destilada (`--spec-type draft-mtp`).
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar sistemas internos (pedidos, tickets, estado de cuenta) gracias a su calibración agéntica KFC v2, que reduce la divergencia en trazas de tool calling.
- Agentes de código en producción: integrable en pipelines de CI/CD o asistentes tipo Claude Code/OpenHands, ya que la calibración v2 reduce un 34,3 % la KLD en trazas de Claude Code frente a v1.
- Orquestación de APIs con APIGen-MT: el modelo está calibrado específicamente sobre trazas de APIGen-MT, lo que lo hace adecuado para agentes que encadenan llamadas a APIs con argumentos estructurados.
- Asistente de desarrollo local en GPU de consumo: con 26,52 GiB de VRAM core (28,56 GiB completos) cabe en GPUs de 32 GB (RTX 5090, A6000) o en configuraciones multi-GPU, ofreciendo fidelidad superior al FP8 oficial con menos VRAM.
- Procesamiento de documentos con componente visual: el codificador visual BF16 permite tareas de comprensión de imágenes y documentos mixtos texto-imagen.
- Servicio de inferencia de alto rendimiento: la cabeza MTP destilada (α 74,5–75,0 % a T=0,6) acelera la decodificación especulativa en `buun-llama-cpp` con `--spec-type draft-mtp`.
- Evaluación comparativa de cuantizaciones: útil como referencia de la frontera Pareto EXL3-KFC v2 para investigadores que comparan esquemas de cuantización (EXL3, EXLR8, FITQ, Unsloth UD, FP8 oficial).

## Benchmarks y rendimiento

Datos publicados por el autor en la model card (panel `sealed_v3_140`, 140 documentos × 2.048 tokens = 286.580 tokens; panel OOD agéntico de 48 trazas):

| Metrica | 6.25 bpw (este repo) | 4.50 bpw | FP8 oficial (34,32 GiB core) |
|---|---|---|---|
| VRAM core GPU | 26,52 GiB | 18,72 GiB | 34,32 GiB |
| `sealed140` Med KLD ↓ | 0,004553 | 0,006052 | 0,00779 |
| `sealed140` Mean KLD ↓ | 0,01815 | 0,02368 | 0,02840 |
| Flips `p≥0.90` ↓ | 0,009 % | 0,024 % | 0,039 % |
| OOD Agentic ↓ | 0,02848 | 0,03208 | no disponible |
| SLQ `EAR@10` ↑ | 96,17 % | 95,51 % | no disponible |

El autor indica que 4,50 bpw supera al FP8 oficial en todas las métricas con 15,6 GiB menos de VRAM (Med KLD −22,3 %, Mean KLD −16,6 %, 1,6× menos flips), y que 5,40 bpw reduce la Med KLD del FP8 un 36,3 % con 2,0× menos flips. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM core GPU: 26,52 GiB (decodificador de 40 capas + `lm_head`, con `embed_tokens` descargado).
- VRAM completa GPU: 28,56 GiB (core + `embed_tokens` BF16 0,95 GiB + `model.visual` BF16 0,83 GiB + MTP destilado 0,25 GiB).
- RAM del host: aproximadamente 21 GiB para la tabla PLE `ng8` (`ngram_embedding.safetensors`, 20,80 GB) que permanece fuera de la GPU.
- Disco: 30,67 GB de pesos + 51,47 GB incluyendo PLE (tamaño del repo: 51,5 GB).
- GPU recomendadas: RTX 5090 / RTX 4090 (24 GB, insuficiente para el tier completo; requeriría descargar `embed_tokens` y usar tiers inferiores), A6000 (48 GB), A100 40/80 GB, H100. Para este tier de 6,25 bpw se necesita una GPU de al menos 32 GB o reparto multi-GPU.
- Opciones de despliegue: `buun-llama-cpp` (servidor `llama-server` con `-ngl 99 -fa on --jinja --spec-type draft-mtp`), `llamAmpere`, `REXL3`. No es compatible con llama.cpp estándar, vLLM ni Ollama sin soporte EXL3 con mixed-K y expertos half-integer.
- Latencia y throughput: no disponible (solo se indica α(T=0,6) de 74,5–75,0 % para la cabeza MTP).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (Med KLD `sealed140`) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B EXL3-KFC v2 6.25 bpw (este) | 35B totales / ~3B activos | no disponible | 0,004553 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B EXL3-KFC v2 4.50 bpw | 35B / ~3B | no disponible | 0,006052 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B FP8 oficial | 35B / ~3B | no disponible | 0,00779 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B EXL3-KFC v2 2.50 bpw | 35B / ~3B | no disponible | 0,025417 | Apache 2.0 | Hugging Face |

La comparativa se limita a la propia línea EXL3-KFC v2 y al FP8 oficial, ya que la información proporcionada no incluye datos de otros modelos de la misma categoría (EXLR8 v3, FITQ 2.0 y Unsloth UD se mencionan como referencias del gráfico Pareto, pero sin cifras en el texto disponible).

## Limitaciones y advertencias

- Requiere motores EXL3 específicos con soporte de per-expert mixed-K y expertos MoE half-integer (`buun-llama-cpp`, `llamAmpere`, `REXL3`); no funciona en llama.cpp estándar, vLLM ni Ollama.
- El tier de 6,25 bpw exige 26,52 GiB de VRAM core y ~21 GiB de RAM de host para la tabla PLE, lo que descarta GPUs de consumo de 24 GB para esta variante concreta.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de seguridad o sesgo en la información disponible.
- Idiomas soportados no disponibles: no se puede garantizar cobertura multilingüe más allá de lo que ofrezca el modelo base.
- La calibración KFC v2 está optimizada para cargas agénticas y tool calling; el rendimiento en dominios muy alejados de la distribución de calibración no está documentado.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen4-35B-A3B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un checkpoint recién publicado (30 de diciembre de 2026) sin validación comunitaria independiente.
- Los benchmarks publicados son métricas de cuantización (KLD, flips, SLQ), no benchmarks de capacidad (MMLU, HumanEval, GSM8K), por lo que la calidad absoluta de la tarea no está verificada de forma independiente.

## Enlaces

- Hugging Face (este repo): https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-6.25bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier 2.50 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-2.50bpw
- Tier 3.50 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-3.50bpw
- Tier 4.50 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-4.50bpw
- Tier 5.40 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-5.40bpw
- Motor buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
- Motor llamAmpere: https://github.com/JakeATX/llamAmpere
- Motor REXL3: https://github.com/REXL3/REXL3
