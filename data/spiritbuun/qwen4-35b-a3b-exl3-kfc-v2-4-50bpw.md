# spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-4.50bpw

## Resumen

Qwen4-35B-A3B-EXL3-KFC-v2-4.50bpw es una cuantización de precisión mixta (4,50 bits por peso) del modelo MoE Qwen/Qwen4-35B-A3B, publicada por el usuario spiritbuun bajo el nombre de su pipeline EXL3-KFC v2 (Kronecker-Fisher Calibrated EXL3, generación 2). El checkpoint está pensado para ejecutarse en motores EXL3 que soportan tensores `mul1` con `K` mixto por experto y expertos MoE de medio bit, como `buun-llama-cpp`, `llamAmpere` y `REXL3`.

El modelo base es un transformer de mezcla de expertos de la familia Qwen4, con 35.000 millones de parámetros totales y 3.000 millones activos por token, orientado a generación de texto, razonamiento, tool calling y flujos agénticos. Esta variante cuantizada reduce el peso en disco a 22,29 GB (frente a los 43,09 GB con la tabla PLE incluida) y requiere 18,72 GiB de VRAM para el decodificador de texto y el `lm_head`, lo que la hace viable en GPU de consumo de gama alta.

La relevancia de esta versión radica en que el autor afirma que el nivel de 4,50 bpw supera al checkpoint oficial Qwen/Qwen4-35B-A3B-FP8 en métricas de divergencia KL con 15,6 GiB menos de VRAM, y que la generación v2 mejora la fidelidad en tool calling y cargas agénticas respecto a la v1 sin penalizar el dominio general. Incluye además una cabeza MTP destilada de 254 MiB para decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`) |
| Parametros totales | 11.136.868.243 segun metadatos del Hub (el nombre del repo indica 35B-A3B; discrepancia no aclarada) |
| Parametros activos | 3B (segun el nombre del modelo, no confirmado en los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (trellis `mul1`) a 4,50 bpw, con `K` mixto por experto y expertos MoE de medio bit; `lm_head` en `K=8`; `embed_tokens` y codificador visual en BF16; tabla PLE en `ng8` |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria `exllamav3`) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura transformer de mezcla de expertos con 40 capas de decodificador de texto, un `lm_head` y un codificador visual (`model.visual`) en BF16, lo que indica capacidades multimodales de entrada. Incluye una tabla PLE (probablemente *positional/parallel lookup embedding*) de 20,80 GB almacenada en RAM del host en formato `ng8`, que ocupa 0 VRAM. El checkpoint cuantizado conserva `embed_tokens` en BF16 (0,95 GiB) y el codificador visual en BF16 (0,83 GiB), y añade una cabeza MTP destilada on-policy de 254 MiB con una tasa de aceptación `α(T=0.6)` de 74,5–75,0 % para decodificación especulativa.

El proceso de cuantización EXL3-KFC v2 aplica calibración Kronecker-Fisher sobre cargas agénticas y de tool calling, según el autor, sin degradar el dominio general. No se dispone de información sobre el número de tokens de entrenamiento del modelo base, la composición del dataset ni si hubo RLHF o DPO. La versión v2 amplía el pipeline de calibración para cubrir trazas multi-turno de Claude Code, OpenHands y APIGen-MT.

## Capacidades

- Generación de texto conversacional y de propósito general.
- Razonamiento y matemáticas (capacidad inferida del modelo base; sin datos específicos).
- Generación de código (inferida del modelo base; sin datos específicos).
- Tool calling y function calling, con fidelidad mejorada en la versión v2 según el autor.
- Flujos agénticos multi-paso, con calibración específica sobre trazas de Claude Code, OpenHands y APIGen-MT.
- Capacidades multimodales de entrada mediante el codificador visual BF16 (`model.visual`).
- Decodificación especulativa mediante cabeza MTP destilada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Agentes de código en producción: el modelo puede integrarse en pipelines de CI/CD y asistentes tipo Claude Code u OpenHands, ya que la calibración v2 está específicamente orientada a trazas agénticas y tool calling, con una reducción del 21,9 % en KLD medio de asistente en el panel OOD agéntico.
- Atención al cliente automatizada: la naturaleza MoE con 3B de parámetros activos permite servir conversaciones multi-turno con coste computacional reducido por token, aunque la longitud de contexto no está documentada y debe verificarse antes de desplegar.
- Asistente de desarrollo con function calling: el soporte de tool calling y la cabeza MTP para decodificación especulativa reducen la latencia en bucles de llamada a herramientas, adecuado para entornos de IDE o terminal.
- Inferencia en GPU de consumo: con 18,72 GiB de VRAM para el decodificador y 20,76 GiB en total, el modelo cabe en tarjetas de 24 GB como la RTX 4090 o la RTX 3090, lo que permite desplegar un MoE de 35B en hardware de escritorio.
- Despliegue en servidores con RAM abundante: la tabla PLE de 20,80 GB reside en RAM del host, por lo que servidores con ~21 GiB de RAM libre pueden servir el modelo con menor presión de VRAM.
- Evaluación de cuantizaciones: el checkpoint forma parte de una serie de cinco niveles (2,50 a 6,25 bpw) con métricas públicas de KLD y flips, útil como referencia para estudiar el compromiso entre VRAM y fidelidad.
- Generación multimodal de entrada: el codificador visual BF16 permite procesar imágenes como entrada en tareas de descripción o razonamiento visual, aunque no se documentan benchmarks de visión.

## Benchmarks y rendimiento

El autor publica métricas de divergencia KL sobre `sealed_v3_140` (140 documentos retenidos × 2.048 tokens = 286.580 tokens) y un panel agéntico OOD de 48 trazas. No se publican resultados de benchmarks estándar como MMLU, HumanEval o GSM8K.

| Metrica | EXL3-KFC v2 4.50 bpw (este repo) | Official Qwen4-35B-A3B-FP8 | Diferencia |
|---|---|---|---|
| VRAM core | 18,72 GiB | 34,32 GiB | -15,6 GiB |
| `sealed140` Med KLD ↓ | 0,006052 | 0,00779 | -22,3 % |
| `sealed140` Mean KLD ↓ | 0,02368 | 0,02840 | -16,6 % |
| Flips `p≥0.90` ↓ | 0,024 % | 0,039 % | 1,6× menos |
| OOD Agentic KLD ↓ | 0,03208 | no disponible | no disponible |
| SLQ `EAR@10` ↑ | 95,51 % | no disponible | no disponible |

Mejoras de la v2 frente a la v1 a igual VRAM (14,86 GiB, nivel 3,50 bpw): -21,9 % en KLD medio de asistente en el panel OOD agéntico, -20,5 % en KLD de etiquetas tool_call y -34,3 % en trazas de Claude Code. En `sealed_v3_140`, la v2 mejora -3,4 % en Med KLD, -4,7 % en Mean KLD y reduce los flips severos `m>2` de 256 a 217.

## Requisitos de hardware

- VRAM para inferencia (este nivel 4,50 bpw): 18,72 GiB de VRAM core para el decodificador de 40 capas y el `lm_head`; 20,76 GiB en total incluyendo `embed_tokens` BF16 (0,95 GiB), codificador visual BF16 (0,83 GiB) y cabeza MTP (0,25 GiB).
- RAM del host: ~21 GiB para la tabla PLE `ng8` (`ngram_embedding.safetensors`, 20,80 GB), que se mantiene fuera de la GPU.
- GPU recomendadas: RTX 4090 (24 GB) o RTX 3090 (24 GB) para el nivel 4,50 bpw; A100 40 GB, H100 o RTX A6000 para mayor margen y mayor longitud de contexto.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con el nivel 4,50 bpw; los niveles 2,50 bpw (10,67 GiB core) y 3,50 bpw (14,86 GiB core) caben en GPUs de 12–16 GB.
- Opciones de despliegue: `buun-llama-cpp` (servidor `llama-server` con `-ngl 99 -fa on --jinja --spec-type draft-mtp`), `llamAmpere` y `REXL3`. No es compatible con vLLM, TGI, Ollama o llama.cpp estándar, ya que requiere soporte de EXL3 con `K` mixto por experto.
- Latencia y throughput: no disponibles; la cabeza MTP con `α(T=0.6)` de 74,5–75,0 % sugiere aceleración por decodificación especulativa, pero no se publican cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM core | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-EXL3-KFC-v2-4.50bpw (este) | 35B-A3B (segun nombre) | no disponible | 18,72 GiB | apache-2.0 | Hugging Face, motores EXL3 |
| Qwen/Qwen4-35B-A3B-FP8 | 35B-A3B | no disponible | 34,32 GiB | no disponible | Hugging Face, motores FP8 |
| Qwen4-35B-A3B-EXL3-KFC-v2-3.50bpw | 35B-A3B | no disponible | 14,86 GiB | apache-2.0 | Hugging Face, motores EXL3 |
| Qwen4-35B-A3B-EXL3-KFC-v2-6.25bpw | 35B-A3B | no disponible | 26,52 GiB | apache-2.0 | Hugging Face, motores EXL3 |

Frente al checkpoint oficial FP8, este nivel ofrece 15,6 GiB menos de VRAM con mejor Med KLD y Mean KLD segun las métricas del autor. Frente a los otros niveles de la misma serie, el 4,50 bpw es el punto intermedio: el 3,50 bpw ahorra 3,86 GiB de VRAM a costa de un Med KLD 1,6× mayor, y el 6,25 bpw mejora el Med KLD un 25 % adicional con 7,8 GiB más de VRAM.

## Limitaciones y advertencias

- Los metadatos del Hub indican 11.136.868.243 parámetros de pesos, mientras que el nombre del repositorio indica 35B-A3B; la discrepancia no está aclarada y debe verificarse antes de planificar recursos.
- La longitud de contexto no está documentada; no debe asumirse ninguna ventana concreta sin consultar la model card del modelo base.
- Los idiomas soportados no están documentados.
- La compatibilidad está restringida a motores EXL3 con soporte de `K` mixto por experto y expertos MoE de medio bit (`buun-llama-cpp`, `llamAmpere`, `REXL3`); no funciona en vLLM, TGI, Ollama ni llama.cpp estándar.
- Requiere ~21 GiB de RAM del host para la tabla PLE, lo que puede ser un cuello de botella en máquinas con poca memoria.
- Los benchmarks publicados son métricas de divergencia KL y flips de probabilidad, no evaluaciones de tareas estándar (MMLU, HumanEval, GSM8K); el rendimiento real en tareas downstream no está cuantificado.
- Riesgo de alucinación y sesgos: no disponible; no se han publicado análisis específicos para esta cuantización.
- La licencia apache-2.0 permite uso comercial, pero debe verificarse que la licencia del modelo base Qwen/Qwen4-35B-A3B sea compatible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en producción ni validación independiente de las métricas del autor.

## Enlaces

- Hugging Face (este checkpoint): https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-4.50bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Nivel 2,50 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-2.50bpw
- Nivel 3,50 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-3.50bpw
- Nivel 5,40 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-5.40bpw
- Nivel 6,25 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-6.25bpw
- Motor buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
- Motor llamAmpere: https://github.com/JakeATX/llamAmpere
- Motor REXL3: https://github.com/REXL3/REXL3
