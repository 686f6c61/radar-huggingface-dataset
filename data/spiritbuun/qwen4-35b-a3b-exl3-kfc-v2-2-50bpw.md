# spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-2.50bpw

## Resumen

Qwen4-35B-A3B-EXL3-KFC-v2-2.50bpw es una cuantizacion de segunda generacion de la serie EXL3-KFC (Kronecker-Fisher Calibrated EXL3) aplicada al modelo base Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de Qwen con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos. El checkpoint lo publica el usuario spiritbuun y esta disenado para ejecutarse en motores EXL3 que soportan tensores trellis `mul1` con `K` mixto por experto y expertos MoE con cuantizacion de medio bit (2,5 y 3,5 bpw).

Con 2,50 bits por peso, esta variante ocupa 10,67 GiB de VRAM en el buffer de decodificador de texto y `lm_head`, y 12,71 GiB si se incluyen `embed_tokens`, el codificador visual y la cabeza MTP de decodificacion especulativa. El objetivo declarado es ofrecer una fidelidad de cuantizacion util para cargas agenticas y de tool calling en GPUs de gama consumer y profesional con 12 GB o mas de VRAM, manteniendo intactos en BF16 los modulos sensibles (`embed_tokens`, `lm_head` en `K=8` y el encoder visual) y delegando la tabla PLE en formato `ng8` a la RAM del host.

La relevancia de esta ficha radica en que la cuantizacion se calibra especificamente sobre trazas multi-turno de agentes (Claude Code, OpenHands, APIGen-MT) y no solo sobre texto general, lo que la hace interesante para despliegues de agentes con presupuesto de VRAM ajustado. El modelo base es Apache 2.0, aunque el checkpoint esta alojado con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (etiqueta `qwen4_moe`), con cabeza MTP de decodificacion especulativa y modulo visual |
| Parametros totales | 35B (segun nombre del modelo base Qwen/Qwen4-35B-A3B; no verificado en la informacion) |
| Parametros activos | ~3B (segun nombre del modelo base; no verificado en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 (trellis `mul1`) con `K` mixto por experto y expertos MoE de medio bit; 2,50 bpw en este checkpoint; `lm_head` en `K=8`; `embed_tokens` y `model.visual` en BF16; tabla PLE en `ng8` en RAM de host |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 / exllamav3), mas `ngram_embedding.safetensors` para la tabla PLE |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos de Qwen con 40 capas en el decodificador de texto, `embed_tokens` en BF16, un modulo `model.visual` (encoder visual) en BF16 y una tabla PLE (probablemente "parameter-level embedding" o embedding de n-gramas) almacenada en un fichero aparte `ngram_embedding.safetensors` de 19,37 GiB / 20,80 GB en formato `ng8`, pensada para residir en RAM del host y no consumir VRAM. El checkpoint incluye ademas una cabeza MTP (multi-token prediction) destilada on-policy de 254 MiB por cuantizacion, con una tasa de aceptacion `α(T=0,6)` reportada de 74,5–75,0 %, que permite decodificacion especulativa.

La innovacion principal es el pipeline de calibracion EXL3-KFC v2, que extiende la calibracion Kronecker-Fisher a trazas agenticas multi-turno y de tool calling sin degradar el dominio general. Segun la model card, frente a la version v1 a igualdad de 14,86 GiB de VRAM core (tier 3,50 bpw), la v2 reduce un 21,9 % la KLD media del asistente en un panel OOD de 48 trazas no vistas (Claude Code, OpenHands, APIGen-MT), un 20,5 % la KLD de las etiquetas `tool_call` y un 34,3 % en trazas de Claude Code. En el conjunto `sealed_v3_140` (7 dominios generales) mejora simultaneamente un 3,4 % la KLD mediana, un 4,7 % la KLD media y reduce un 15,6 % los flips severos `m>2` (de 256 a 217). No se detalla el numero de tokens de entrenamiento del modelo base ni la composicion del dataset.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline `text-generation`).
- Razonamiento y tool calling / function calling: la calibracion v2 esta orientada explicitamente a trazas agenticas y etiquetas `tool_call`.
- Soporte de agentes y razonamiento multi-paso (etiquetas `agentic`, `tool-calling`).
- Capacidades visuales: el checkpoint conserva el modulo `model.visual` en BF16, por lo que el modelo base parece ser multimodal, aunque no se detalla el alcance.
- Decodificacion especulativa mediante cabeza MTP destilada (74,5–75,0 % de aceptacion a T=0,6).
- Capacidades multilingues: no disponibles en la informacion proporcionada.

## Casos de uso

- Agentes de codigo en local: el checkpoint esta calibrado sobre trazas de Claude Code y OpenHands, por lo que es adecuado para asistentes de edicion de codigo con tool calling en un portatil o estacion con GPU de 12 GB, donde la VRAM es el cuello de botella.
- Atencion al cliente automatizada: al ser un MoE con ~3B activos y cuantizacion de 2,50 bpw, permite servir conversaciones multi-turno con latencia baja en GPUs consumer; la longitud de contexto debe consultarse en el modelo base, ya que no se especifica aqui.
- Orquestacion de llamadas a APIs: la fidelidad mejorada en etiquetas `tool_call` reduce errores de formato en pipelines que generan JSON de llamadas a funciones, algo critico cuando el agente encadena varias herramientas.
- Despliegue en entornos con RAM de host abundante y VRAM limitada: la tabla PLE de 20,80 GB en `ng8` se queda en RAM del host, lo que permite usar GPUs de 12 GB para el decodificador y mantener calidad de embeddings.
- Inferencia con decodificacion especulativa: activando `--spec-type draft-mtp` en `buun-llama-cpp` se acelera la generacion con la cabeza MTP incluida, util para aplicaciones interactivas.
- Evaluacion comparativa de cuantizaciones: la serie ofrece cinco tiers (2,50 a 6,25 bpw) con metricas KLD y flips publicadas, lo que permite elegir el punto de la frontera de Pareto segun el presupuesto de VRAM.

## Benchmarks y rendimiento

Datos publicados en la model card para el tier 2,50 bpw (este repo) y comparacion con otros tiers de la misma serie:

| Metrica | 2.50 bpw (este) | 3.50 bpw | 4.50 bpw | 5.40 bpw | 6.25 bpw |
|---|---:|---:|---:|---:|---:|
| Core GPU VRAM | 10,67 GiB | 14,86 GiB | 18,72 GiB | 22,52 GiB | 26,52 GiB |
| Full GPU VRAM | 12,71 GiB | 16,90 GiB | 20,76 GiB | 24,56 GiB | 28,56 GiB |
| `sealed140` Med KLD ↓ | 0,025417 | 0,009593 | 0,006052 | 0,004964 | 0,004553 |
| `sealed140` Mean KLD ↓ | 0,09128 | 0,03641 | 0,02368 | 0,01969 | 0,01815 |
| Flips `p≥0,90` ↓ | 0,356 % | 0,056 % | 0,024 % | 0,020 % | 0,009 % |
| OOD Agentic ↓ | 0,08232 | 0,04401 | 0,03208 | 0,02889 | 0,02848 |
| SLQ `EAR@10` ↑ | 90,82 % | 94,30 % | 95,51 % | 95,98 % | 96,17 % |

La model card indica que los tiers 4,50–6,25 bpw superan al checkpoint oficial `Qwen/Qwen4-35B-A3B-FP8` (34,32 GiB core) en todas las metricas con 8–16 GiB menos de VRAM. En concreto, el tier 4,50 bpw reduce un 22,3 % la KLD mediana y un 16,6 % la KLD media frente al FP8 oficial, con 1,6 veces menos flips `p≥0,90`. No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para este tier: 10,67 GiB de buffer core (decodificador de 40 capas + `lm_head`) y 12,71 GiB en total con `embed_tokens` (0,95 GiB), `model.visual` (0,83 GiB) y la cabeza MTP (0,25 GiB).
- RAM de host: aproximadamente 21 GiB para la tabla PLE `ng8` (fichero de 20,80 GB).
- GPU recomendadas: cualquier GPU con 12 GB o mas de VRAM para este tier; los tiers superiores cubren 14,86 a 26,52 GiB core, pensados para GPUs de 16–32 GB.
- Cabe en GPU consumer: si, en GPUs de 12 GB (por ejemplo, RTX 3060 12 GB, RTX 4070 12 GB) con el tier 2,50 bpw; tiers mayores requieren 16 GB o mas (RTX 4080, RTX 4090, RTX 5090).
- Opciones de despliegue: `buun-llama-cpp`, `llamAmpere` y `REXL3` (motores EXL3 con soporte de `K` mixto por experto y expertos de medio bit). No es compatible con llama.cpp estandar, vLLM ni Ollama segun la informacion disponible.
- Latencia y throughput: no disponibles; la model card menciona una tasa de aceptacion de la cabeza MTP de 74,5–75,0 % a T=0,6, pero no cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | VRAM core | Rendimiento (Med KLD `sealed140`) | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| EXL3-KFC v2 2.50 bpw (este) | 35B MoE (~3B activos) | no disponible | 10,67 GiB | 0,025417 | Apache 2.0 | Hugging Face (0 descargas) |
| EXL3-KFC v2 4.50 bpw | 35B MoE | no disponible | 18,72 GiB | 0,006052 | Apache 2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B-FP8 | 35B MoE | no disponible | 34,32 GiB | 0,00779 (segun card) | Apache 2.0 | Hugging Face |
| EXL3-KFC v1 3.50 bpw | 35B MoE | no disponible | 14,86 GiB | no disponible en la informacion | Apache 2.0 | Hugging Face |

La comparativa se limita a variantes del mismo modelo base; no se dispone de datos de modelos de otras familias con los que contrastar.

## Limitaciones y advertencias

- El tier 2,50 bpw es el mas agresivo de la serie: su KLD mediana (0,0254) es 2,6 veces la del tier 3,50 bpw y 4,2 veces la del 4,50 bpw, y sus flips `p≥0,90` (0,356 %) son 6 veces los del tier 3,50 bpw. Para tareas sensibles a fidelidad conviene subir de tier.
- Requiere motores EXL3 especificos (`buun-llama-cpp`, `llamAmpere`, `REXL3`); no funciona en llama.cpp estandar, vLLM, TGI ni Ollama.
- La tabla PLE debe residir en RAM de host (~21 GiB), lo que exige maquinas con al menos 32 GB de RAM para operar con comodidad.
- El checkpoint tiene 0 descargas y 0 likes en el momento de la consulta y fue creado el 30 de diciembre de 2026; no hay evidencia de uso en produccion.
- No se especifican idiomas soportados, longitud de contexto ni sesgos conocidos; deben consultarse en la model card del modelo base Qwen/Qwen4-35B-A3B.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; las metricas publicadas son de divergencia (KLD, flips) frente al modelo sin cuantizar, no de exactitud en tareas.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen4-35B-A3B por si anaden restricciones adicionales.

## Enlaces

- Hugging Face del checkpoint: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-2.50bpw
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Tier 3,50 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-3.50bpw
- Tier 4,50 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-4.50bpw
- Tier 5,40 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-5.40bpw
- Tier 6,25 bpw: https://huggingface.co/spiritbuun/Qwen4-35B-A3B-EXL3-KFC-v2-6.25bpw
- Motor `buun-llama-cpp`: https://github.com/spiritbuun/buun-llama-cpp
- Motor `llamAmpere`: https://github.com/JakeATX/llamAmpere
- Motor `REXL3`: https://github.com/REXL3/REXL3
