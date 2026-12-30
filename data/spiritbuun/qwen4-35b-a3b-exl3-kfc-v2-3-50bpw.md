# spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-3.50bpw

## Resumen

Qwen4-35B-A3B-EXL3-KFC-v2-3.50bpw es una cuantización EXL3 de tercera generación del modelo base Qwen/Qwen4-35B-A3B, publicada por el usuario spiritbuun. El modelo base es un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (de ahí el sufijo A3B), orientado a generación de texto, razonamiento agéntico y tool calling. Esta versión concreta aplica la técnica EXL3-KFC v2 (Kronecker-Fisher Calibrated EXL3, generación 2) a 3,50 bits por peso (bpw), lo que reduce el modelo a unos 14,86 GiB de VRAM en el decodificador de texto y el `lm_head`.

La relevancia de esta ficha radica en que demuestra que una cuantización de 3,50 bpw calibrada con Kronecker-Fisher puede mantener una fidelidad muy alta frente al modelo en BF16: en el conjunto de evaluación `sealed_v3_140` (140 documentos retenidos, 2.048 tokens cada uno, 286.580 tokens en total) obtiene una KLD mediana de 0,009593 y una KLD media de 0,03641, con solo un 0,056 % de flips severos (`p ≥ 0,90`). Además, la versión v2 amplía la calibración a cargas agénticas y de tool calling sin penalizar el dominio general.

El checkpoint está pensado para motores EXL3 que soporten expertos MoE con `K` mixto por experto y bits medios (2,5 / 3,5), como `buun-llama-cpp`, `llamAmpere` y `REXL3`. Se distribuye bajo licencia Apache 2.0 y requiere mantener en RAM de host una tabla PLE (`ngram_embedding.safetensors`) de 20,80 GB, lo que condiciona su despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con MTP (Multi-Token Prediction) y tabla PLE de n-gramas; cuantización EXL3 `mul1` trellis con expertos de `K` mixto y bits medios |
| Parametros totales | 35B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | ~3B (según sufijo A3B del nombre; no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3-KFC v2 a 3,50 bpw (expertos MoE con `K` mixto y bits medios 2,5 / 3,5); `lm_head` en `K=8` de alta precisión; `embed_tokens` y encoder de visión en BF16; tabla PLE en `ng8` sin pérdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 trellis), librería `exllamav3` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de tipo Mixture-of-Experts con aproximadamente 35.000 millones de parámetros totales y unos 3.000 millones activos por token. Incluye un decodificador de texto de 40 capas, un `lm_head`, un encoder de visión (`model.visual`) en BF16, `embed_tokens` en BF16 y una tabla PLE de n-gramas (`ngram_embedding.safetensors`) residente en RAM de host. También incorpora una cabeza MTP (Multi-Token Prediction) destilada on-policy de 254 MiB que actúa como borrador especulativo, con una tasa de aceptación `α(T=0,6)` del 74,5–75,0 %.

La cuantización EXL3-KFC v2 aplica calibración Kronecker-Fisher sobre tensores EXL3 `mul1` trellis. Respecto a la generación v1, la v2 extiende el pipeline de calibración a trazas multi-turno agénticas y de tool calling: en un panel OOD de 48 trazas no vistas (Claude Code, OpenHands y APIGen-MT) reduce la KLD media del asistente un 21,9 %, la KLD de `<tool_call>` un 20,5 % y la KLD en trazas de Claude Code un 34,3 %, manteniendo el mismo consumo de VRAM (14,86 GiB). Simultáneamente mejora el dominio general en `sealed_v3_140`: −3,4 % en KLD mediana, −4,7 % en KLD media y −15,6 % en flips severos (`m > 2`, de 256 a 217). No se dispone de información sobre el número de tokens de entrenamiento del modelo base ni sobre si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento multi-paso y modo agéntico (etiquetas think, si el modelo base las soporta; no confirmado en la información disponible).
- Tool calling / function calling, con calibración específica para trazas de herramientas (`<tool_call>`).
- Soporte de agentes multi-turno (evaluado en Claude Code, OpenHands y APIGen-MT).
- Capacidades de visión a través del encoder `model.visual` en BF16.
- Decodificación especulativa mediante cabeza MTP destilada on-policy (hasta ~75 % de aceptación a temperatura 0,6).
- Capacidades multilingües: no disponible.
- Soporte de contexto largo: no disponible.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con tool calling para consultar pedidos, bases de datos o sistemas CRM, gracias a la calibración específica de trazas agénticas que reduce la KLD en `<tool_call>` un 20,5 % frente a v1.
- Agentes de programación autónomos: integrado en flujos tipo Claude Code u OpenHands, el checkpoint está calibrado sobre trazas reales de estos entornos, con una reducción del 34,3 % de KLD en trazas de Claude Code, lo que lo hace adecuado para tareas de edición de código multi-paso.
- Asistentes con visión: el encoder `model.visual` en BF16 permite tareas de descripción de imágenes, extracción de información de capturas o análisis de documentos escaneados, manteniendo la calidad visual sin cuantizar.
- Despliegue en GPU de consumo de gama alta: con 14,86 GiB de VRAM core (16,90 GiB completos), cabe en tarjetas de 24 GB como la RTX 4090, permitiendo servir un MoE de 35B en hardware de escritorio.
- Generación de código en producción: el soporte de tool calling y la cabeza MTP especulativa (74,5–75,0 % de aceptación) permiten integrarlo en pipelines de CI/CD con latencia reducida respecto a decodificación autoregresiva estándar.
- Evaluación comparativa de cuantizaciones: al formar parte de una línea de 5 niveles (2,50 a 6,25 bpw) con métricas públicas de KLD, flips y SLQ EAR@10, sirve como referencia para decidir el compromiso calidad/VRAM en despliegues propios.
- Razonamiento con contexto largo en RAM de host: la tabla PLE de 20,80 GB residente en host libera VRAM y permite mantener capacidades de memoria de n-gramas sin ocupar GPU.

## Benchmarks y rendimiento

Datos publicados en la model card para el conjunto `sealed_v3_140` (140 documentos retenidos × 2.048 tokens = 286.580 tokens) y el panel OOD agéntico:

| Metrica | 3.50 bpw (este repo) | 4.50 bpw | 5.40 bpw | 6.25 bpw | Qwen4-35B-A3B-FP8 oficial |
|---|---:|---:|---:|---:|---:|
| Core GPU VRAM | 14,86 GiB | 18,72 GiB | 22,52 GiB | 26,52 GiB | 34,32 GiB |
| `sealed140` Med KLD ↓ | 0,009593 | 0,006052 | 0,004964 | 0,004553 | 0,00779 |
| `sealed140` Mean KLD ↓ | 0,03641 | 0,02368 | 0,01969 | 0,01815 | 0,02840 |
| Flips `p ≥ 0,90` ↓ | 0,056 % | 0,024 % | 0,020 % | 0,009 % | 0,039 % |
| OOD Agentic ↓ | 0,04401 | 0,03208 | 0,02889 | 0,02848 | no disponible |
| SLQ `EAR@10` ↑ | 94,30 % | 95,51 % | 95,98 % | 96,17 % | no disponible |

Mejoras de v2 frente a v1 a igualdad de 14,86 GiB de VRAM core: −21,9 % de KLD media en el panel OOD agéntico (48 trazas), −20,5 % en KLD de `<tool_call>`, −34,3 % en trazas de Claude Code, −3,4 % en KLD mediana de `sealed_v3_140`, −4,7 % en KLD media y −15,6 % en flips severos (`m > 2`, de 256 a 217).

No se han publicado resultados de benchmarks clásicos (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 14,86 GiB core (decodificador de 40 capas + `lm_head`); 16,90 GiB completos incluyendo `embed_tokens` BF16 (0,95 GiB), `model.visual` BF16 (0,83 GiB) y la cabeza MTP destilada (0,25 GiB).
- RAM de host: ~21 GiB para la tabla PLE `ng8` (`ngram_embedding.safetensors`, 20,80 GB), que permanece fuera de la GPU.
- GPU recomendadas: RTX 4090 / RTX 3090 (24 GB) para el tier 3,50 bpw; A100 40 GB, H100 80 GB o RTX 6000 Ada para tiers superiores (4,50–6,25 bpw).
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con el tier 3,50 bpw; el tier 2,50 bpw (10,67 GiB core, 12,71 GiB completos) cabe en GPUs de 16 GB.
- Opciones de despliegue: `buun-llama-cpp` (recomendado, con `--spec-type draft-mtp` para decodificación especulativa), `llamAmpere` y `REXL3`. No es compatible con llama.cpp estándar, vLLM, TGI ni Ollama, al requerir soporte EXL3 con `K` mixto por experto y bits medios.
- Latencia y throughput: no disponible. Se conoce la tasa de aceptación de la cabeza MTP (`α(T=0,6)` = 74,5–75,0 %), pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM core | Med KLD (`sealed140`) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| Qwen4-35B-A3B-EXL3-KFC-v2-3.50bpw (este) | 35B MoE (~3B activos) | no disponible | 14,86 GiB | 0,009593 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-EXL3-KFC-v2-4.50bpw | 35B MoE (~3B activos) | no disponible | 18,72 GiB | 0,006052 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B-FP8 oficial | 35B MoE (~3B activos) | no disponible | 34,32 GiB | 0,00779 | Apache 2.0 | Hugging Face |
| Qwen4-35B-A3B (BF16 base) | 35B MoE (~3B activos) | no disponible | no disponible | referencia | Apache 2.0 | Hugging Face |

El tier 4,50 bpw de esta misma línea supera al FP8 oficial en todas las métricas publicadas con 15,6 GiB menos de VRAM core (−22,3 % Med KLD, −16,6 % Mean KLD, 1,6× menos flips). El tier 3,50 bpw objeto de esta ficha ocupa 19,46 GiB menos que el FP8 oficial, a costa de una KLD mediana un 23 % superior (0,009593 frente a 0,00779) y una KLD media un 28 % superior (0,03641 frente a 0,02840).

## Limitaciones y advertencias

- El recuento de parámetros (35B totales, ~3B activos) proviene del nombre del modelo y no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La longitud de contexto y los idiomas soportados no están documentados en la información disponible; no asumir capacidades multilingües ni ventanas largas sin verificación.
- La compatibilidad se limita a motores EXL3 que soporten `K` mixto por experto y bits medios (2,5 / 3,5): `buun-llama-cpp`, `llamAmpere` y `REXL3`. No funciona en llama.cpp estándar, vLLM, TGI ni Ollama.
- Requiere ~21 GiB de RAM de host para la tabla PLE `ng8`; en máquinas con menos memoria el despliegue fallará o degradará.
- Riesgo de alucinación no cuantificado en la información disponible; las métricas publicadas son de divergencia (KLD, flips) frente al modelo base, no de corrección factual.
- Sesgos conocidos: no disponibles.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia comunitaria de validación independiente.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen/Qwen4-35B-A3B, que pueden imponer términos adicionales.
- El tier 3,50 bpw presenta una KLD mediana y media superiores al FP8 oficial; para cargas sensibles a la fidelidad conviene evaluar los tiers 4,50–6,25 bpw.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-3.50bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier 2.50 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-2.50bpw
- Tier 4.50 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-4.50bpw
- Tier 5.40 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-5.40bpw
- Tier 6.25 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-6.25bpw
- Motor buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
- Motor llamAmpere: https://github.com/JakeATX/llamAmpere
- Motor REXL3: https://github.com/REXL3/REXL3
