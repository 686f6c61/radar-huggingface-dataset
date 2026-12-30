# tablinum/Moon-Beam-1.5-8B-A1B-GGUF

## Resumen
Moon-Beam 1.5 (8B-A1B) es un modelo de lenguaje de tipo mixture-of-experts (MoE) de pesos abiertos desarrollado por tablinum. Cuenta con 7,89 mil millones de parametros totales y aproximadamente 1.000 millones de parametros activos por token, con una arquitectura hibrida denominada `bailing_hybrid` que combina 18 capas KDA y 6 capas MLA, con 128 expertos enrutados (top-8) mas 1 experto compartido. Supone una construccion desde cero sobre el checkpoint Moon-Beam 1.0 (`merged-r2`) con un entrenamiento de refuerzo GRPO en su iteracion `GRPO-R3`.

Esta ficha corresponde concretamente al repositorio GGUF de la version 1.5 en estado de vista previa. El repositorio distribuye una escalera completa de cuantizaciones Lite-Beam v3 que va desde BF16 hasta cuantizaciones de 1 bit (LB3-IQ1_S-Ultra con variante Healed), junto con una cabeza borrador MTP de capa 24 de 0,55 GB para decodificacion especulativa y un archivo `tablinum.json` con hashes SHA-256. El modelo resuelve tareas de razonamiento y generacion de texto en ingles con modos de auto-check y swarm adaptativo.

Resulta relevante porque combina un MoE de ~1B parametros activos con tecnicas de cuantizacion extrema (1 bit) y decodificacion especulativa integrada, reduciendo el coste por token activo y permitiendo despliegue en hardware muy limitado, si bien los resultados de benchmarks publicos de esta version de vista previa estan declarados como pendientes de publicacion en la model card.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | MoE hibrida `bailing_hybrid` (18 capas KDA + 6 capas MLA, 128 expertos enrutados top-8 + 1 experto compartido, cabeza MTP en capa 24) |
| Parametros totales | 7.893.392.800 (~7,89 B) |
| Parametros activos | ~1 B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M, IQ3_XXS, LB3-IQ2_M, LB3-IQ2_XXS, LB3-IQ1_M (-Healed), LB3-IQ1_S-Ultra (-Healed); FP8 Block-128 (ue8m0) y MLX 4b/8b en repositorios hermanos |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | GGUF (este repo), tamano 2,57–15,80 GB; repo de pesos: 56,9 GB totales con safetensors BF16 (15,81 GB), FP8 (8,43 GB) y MLX (4,93 / 8,88 GB) |

## Arquitectura y entrenamiento
El modelo emplea una arquitectura MoE hibrida llamada `bailing_hybrid`, que alterna 18 capas KDA (kernel differential attention, de atencion lineal) con 6 capas MLA (multi-head latent attention). El bloque MoE consta de 128 expertos enrutados con top-8 activos por token mas un experto compartido, lo que situa el coste por token en el orden de 1.000 millones de parametros activos pese a los 7,89 mil millones totales. Se incluye una cabeza MTP (multi-token prediction) en la capa 24, reentrenada, con un tamano de 0,55 GB, destinada a decodificacion especulativa.

El entrenamiento parte del checkpoint Moon-Beam 1.0 (`merged-r2`) y atraviesa fases etiquetadas como SFT (`ScopeA`, `SFT-W2`) seguidas de GRPO/DAPO. La version `GRPO-R3` reporta en la model card una reduccion del 31% en tokens de razonamiento (mediana de 894 a 617 tokens) y un 30% menos de FLOPs activos en ejecuciones Swarm (17,22T a 12,06T), con `early_exit` del 69,2%. La model card tambien menciona modos `RalphLoop` y `AdaptiveSwarm`, descritos como mecanismos de auto-verificacion y deliberacion, aunque no se detalla su implementacion.

## Capacidades
- Generacion de texto conversacional en ingles.
- Razonamiento y resolucion de problemas matematicos (GSM8K, MATH-500, HMMT, AIME en las mediciones declaradas).
- Modo de auto-check: el modelo revisa y corrige su primera respuesta (la model card reporta incrementos de exactitud tras esta pasada en todas las cuantizaciones).
- Modos de deliberacion `RalphLoop` y `AdaptiveSwarm` (ejecuciones multi-paso con evaluacion de FLOPs reportada).
- Decodificacion especulativa mediante cabeza MTP en capa 24.
- Despliegue extremadamente cuantizado: la escalera Lite-Beam v3 llega a 1 bit con variantes Healed.
- Soporte de tool calling / function calling: no disponible (no se documenta en la informacion proporcionada).
- Capacidades de agentes multi-paso: no disponible explicitamente; los modos swarm se mencionan pero sin documentacion tecnica detallada.
- Vision, audio y multimodalidad: no disponible.
- Multilingue: no; solo ingles.

## Casos de uso
- Razonamiento matematico en produccion: el modelo reporta ~95% en GSM8K y ~85% en MATH-500, util para pipelines de resolucion de problemas paso a paso con auto-check.
- Evaluacion de tecnicas de cuantizacion extrema: el repo expone una escalera comparativa BF16→1 bit, ideal para estudiar la degradacion de calidad por cuantizacion en modelos MoE.
- Despliegue en hardware very low-end: las variantes LB3-IQ1-M y LB3-IQ1-S-Ultra permiten ejecutar un MoE de 7,9B con ~1B activos en entornos sin GPU dedicada, mediante llama.cpp u Ollama.
- Investigacion sobre decodificacion especulativa: la cabeza MTP de 0,55 GB permite medir speedup de generacion en comparacion con decodificacion autoregresiva clasica.
- Experimentos con modos de deliberacion (Swarm / Ralph): util para comparar metodos de auto-verificacion y su coste en FLOPs frente a inferencia single-shot.
- Asistente conversacional en ingles de bajo coste: con ~1B parametros activos por token, el coste por peticion es inferior al de modelos densos de tamano comparable.
- Prototipado de cuantizacion para Apple Silicon: los repositorios MLX 4-bit/8-bit permiten pruebas locales en chips M-series.

## Benchmarks y rendimiento
Mediciones declaradas por el autor en la model card (BF16, T=1.0, top_p=0.95, top_k=20):

| Metrica | Moon-Beam 1.0 | Wave-1 SFT | GRPO-R1 | GRPO-R2 | GRPO-R3 (Preview) |
|---|---:|---:|---:|---:|---:|
| Single (n=268) | 65,67% | 71,27% | 70,52% | 69,78% | 69,78% |
| Mediana tokens | 894 | 676 | 631 | 620 | 617 |
| Swarm (n=120) | 75,00% | 77,50% | 80,00% | 76,67% | 79,17% |
| Swarm FLOP | 17,22T | 13,72T | 14,73T | 13,74T | 12,06T |
| Ralph (n=120) | — | — | 71,67% | 75,83% | 76,67% |
| W2-Hard (n=80) | — | — | 73,75% | 77,50% | 80,00% |
| MaxVio Drift | 5,4003 (base) | +0,30% | +0,23% | +0,55% | +0,58% |

Otros resultados declarados en la model card (Moon-Beam 1 vs 1.5, BF16):

| Benchmark | Moon-Beam 1 | Moon-Beam 1.5 |
|---|---:|---:|
| GSM8K | 95,5% | 95,3% |
| MATH-500 | 86,0% | 85,2% |
| HMMT Feb 2025 | 52,9% | 52,5% |
| Held-out tasks (one answer) | 65,7% | 69,8% |
| Held-out tasks (swarm) | 75,0% | 79,2% |

Rendimiento del auto-check segun cuantizacion (tasks resueltos en primera respuesta → tras self-check): BF16 67,5%→76,7%; Q4_K_M 66,1%→78,6%; LB3-IQ2_XXS 50,0%→62,5%; LB3-IQ1_M-Healed 39,3%→51,8%; LB3-IQ1_S-Ultra-Healed 32,1%→48,2%.

Nota: la model card indica que los resultados publicos de `RalphLoop`, `AdaptiveSwarm` (MATH-500, AIME 24/26, GPQA Diamond) y la prueba `hold` de LB3-IQ1_S-Ultra-Healed estan pendientes de publicacion.

## Requisitos de hardware
- VRAM estimada segun formato: BF16 ~16 GB (15,81 GB de pesos); Q8_0 ~15,8 GB; Q6_K ~12–13 GB; Q4_K_M ~8–9 GB; IQ3_XXS ~5–6 GB; LB3-IQ2_M/XXS ~3–4 GB; LB3-IQ1_M ~2,5–3 GB; LB3-IQ1_S-Ultra ~2,57 GB.
- GPU recomendadas: A100 40/80 GB o H100 para BF16 y contextos largos; RTX 4090 (24 GB) para BF16 con overhead limitado o Q8/Q6 con holgura; RTX 3090/4080 (16–24 GB) para Q4_K_M y cuantizaciones menores.
- Consumer GPU: si, ampliamente; las cuantizaciones de 4 bit o menos caben incluso en GPUs de 8 GB y las de 1–2 bit pueden ejecutarse en CPU o iGPU.
- Opciones de despliegue: llama.cpp y Ollama para GGUF; vLLM y TGI para BF16/FP8; MLX para Apple Silicon; la cabeza MTP permite decodificacion especulativa en los runtimes que la soportan.
- Latencia y throughput: no disponibles cifras concretas en la informacion proporcionada.

## Comparativa con modelos similares
| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Moon-Beam 1.5 8B-A1B | 7,89 B / ~1 B | no disponible | MIT | Pesos abiertos (BF16, FP8, GGUF, MLX) |
| Moon-Beam 1.0 (`merged-r2`) | ~7,89 B / ~1 B | no disponible | MIT | Pesos abiertos (base del 1.5) |
| Mixtral 8x7B (referencia similar) | 46,7 B / ~12,9 B | 32K | Apache 2.0 | Pesos abiertos |
| Qwen1.5-MoE-A2.7B (referencia) | 14,3 B / ~2,7 B | 32K | Apache 2.0 | Pesos abiertos |

Nota: la comparativa se ofrece como referencia de categoria MoE de pesos abiertos; los datos de Moon-Beam 1.5 sobre contexto y rendimiento frente a terceros no estan publicados, por lo que no se establece comparacion de benchmarks directa.

## Limitaciones y advertencias
- Version en estado Preview (revision privada): los benchmarks publicos (MATH-500, AIME, GPQA Diamond) estan pendientes de publicacion, por lo que las cifras actuales provienen solo de evaluaciones internas del autor.
- Solo soporta ingles; no se documenta capacidad multilingue.
- Longitud de contexto no disponible: no se puede garantizar comportamiento fiable en contextos largos.
- Riesgo de alucinacion: inherente a modelos de ~1B parametros activos; el modo auto-check mitiga parcialmente pero no elimina el problema (los resultados muestran degradacion notable en cuantizaciones de 1 bit).
- Cuantizaciones de 1 bit: la exactitud cae de forma significativa (LB3-IQ1_S-Ultra-Healed resuelve 48,2% tras self-check frente a 76,7% en BF16); las variantes Healed existen precisamente para mitigar este dano.
- Licencia MIT permite uso comercial sin restricciones significativas; no obstante, al ser una preview, el soporte y la estabilidad del proyecto no estan garantizados.
- No se documenta soporte de tool calling ni seguridad frente a prompt injection o jailbreaks en produccion.
- Descargas y likes en el momento de redaccion: 0, lo que implica ausencia de validacion externa de la comunidad.

## Enlaces
- Hugging Face (este repositorio): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-GGUF
- Modelo base: https://huggingface.co/tablinum/Moon-Beam-8B-A1B
- Version BF16 (safetensors): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B
- Version FP8 Block-128: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-FP8
- Version MLX (4b/8b): https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX
- Version MLX 8-bit: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-MLX-8bit
- Repositorio de imagenes y graficos: https://huggingface.co/tablinum/Moon-Beam-1.5-8B-A1B-GGUF/resolve/main/assets/moon-beam-1-5.webp
