# spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-4.35bpw

## Resumen

Muse-Glimmer-1.5-30B-EXL3-KFC-4.35bpw es una cuantización de precisión mixta en formato EXL3 del modelo base meta-models/Muse-Glimmer-1.5-30B, publicada por el usuario spiritbuun. La técnica empleada, denominada EXL3-KFC (Kronecker-Fisher Calibrated EXL3), combina Block-LDLQ de dos lados con asignación fraccionaria de bits por tensor guiada por KLD directo, con valores K enteros en {4, 5, 6} y un lm_head calibrado a 6 bits. El resultado es un checkpoint de 4,35 bits por peso (bpw) que ocupa 17,43 GB en disco y requiere 16,23 GiB de VRAM para el núcleo de texto.

El modelo base es un decoder de texto de 30.000 millones de parámetros y 52 capas (39 de atención con ventana deslizante y 13 de atención global), lo que indica un diseño híbrido de atención local/global orientado a contextos largos. El repo incluye además dos proyectores de visión opcionales en GGUF (Q8_0 de 1,91 GiB y Q4_K_M de 1,20 GiB), lo que confirma que el modelo base es multimodal.

Su relevancia radica en que demuestra que una cuantización bien calibrada a 4,35 bpw puede superar en fidelidad (menor KLD) a cuantizaciones EXL3 de referencia de tamaño similar y a cuantizaciones GGUF que requieren entre 1,3 y 3,4 GiB más de VRAM. Está pensado para desplegarse en una única GPU de 24 GB con margen para caché KV de contexto largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder de 52 capas (39 sliding-window + 13 global attention), multimodal con proyector de visión |
| Parametros totales | 30B (según nombre del modelo base; recuento sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 1M con caché KV TurboQuant en buun-llama-cpp; evaluación long-context publicada a 8k (post-2048) |
| Tipos de cuantizacion | EXL3-KFC con asignación mixta K ∈ {4.0, 5.0, 6.0} (204 tensores a 4.0, 105 a 5.0, 107 a 6.0), lm_head calibrado a 6 bits, embed_tokens en BF16, media de 4.35 bpw |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (EXL3 trellis `mul1`), GGUF para proyectores de visión y drafter especulativo |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de transformer decoder con 52 capas que alternan atención con ventana deslizante (39 capas) y atención global (13 capas). Este patrón reduce el coste computacional de la atención en contextos largos manteniendo acceso global periódico. El checkpoint cuantizado conserva intacto el bloque de embeddings en BF16 (2,50 GiB) y un lm_head calibrado a 6 bits (0,94 GiB).

La cuantización EXL3-KFC aplica Block-LDLQ de dos lados con aproximación Kronecker-Fisher, asignación de bits por tensor mediante KLD directo con valores K enteros (4, 5 y 6 bits), calibración de RMSNorm y fold-aware `svh` sin bytes adicionales, y un lm_head calibrado a 6 bits. Todos los tensores usan el formato estándar EXL3 `mul1`, por lo que es compatible con motores EXL3 nativos. No se dispone de información sobre el dataset de entrenamiento del modelo base, el número de tokens, ni si se aplicó RLHF o DPO.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y generación de código (capacidades inferidas del modelo base; no se detallan en la información disponible).
- Capacidades multimodales: el repo incluye proyectores de visión Q8_0 y Q4_K_M, lo que habilita entrada de imágenes.
- Decodificación especulativa mediante el drafter DFlash-2 (repo companion Muse-Glimmer-1.5-30B-DFlash-GGUF).
- Contexto largo: soporte de hasta 1M tokens con caché KV TurboQuant en buun-llama-cpp.
- Compatibilidad con múltiples motores: buun-llama-cpp, ExLlamaV3, llamAmpere y REXL3.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Despliegue en GPU de 24 GB: el núcleo de texto ocupa 16,23 GiB, dejando margen para caché KV de contexto largo y, opcionalmente, el proyector de visión (1,20–1,91 GiB) o el drafter especulativo (1,33 GiB). Adecuado para estaciones de trabajo con RTX 4090 o A6000.
- Asistente conversacional de contexto largo: con soporte de hasta 1M tokens usando TurboQuant KV en buun-llama-cpp, puede gestionar conversaciones multi-turno con documentos extensos sin truncar.
- Análisis de documentos e imágenes: combinando el decoder con el proyector de visión Q8_0, el modelo puede procesar entradas multimodales para tareas de descripción, extracción de información o preguntas sobre imágenes.
- Servicio de inferencia de bajo coste: al ser una cuantización de 4,35 bpw con fidelidad KLD de 0,001541 (mediana) en la evaluación sealed_140, ofrece una relación calidad/VRAM adecuada para servir en producción con un solo acelerador.
- Generación acelerada con decodificación especulativa: integrando el drafter DFlash-2 (1,33 GiB) mediante `--spec-type draft-dflash`, se puede reducir la latencia en generación autoregresiva.
- Evaluación comparativa de cuantizaciones: útil como referencia para investigadores que comparan técnicas de cuantización (EXL3, EXL3-SC, FITQ, REXL3, GGUF) en modelos de 30B, gracias a las métricas KLD publicadas sobre 34 modelos y 11 familias.
- Prototipado de agentes con contexto masivo: la combinación de ventana deslizante + atención global y soporte de contexto extendido permite prototipar pipelines que requieren memoria de largo plazo.

## Benchmarks y rendimiento

Evaluación publicada por el autor sobre `sealed_140` (286.580 tokens, 7 dominios) y `sealed_long_8k` (86.002 tokens post-2048). Todas las métricas son de fidelidad de cuantización (KLD y flip de confianza), no de tareas downstream.

| Tier | VRAM nucleo (GiB) | Disco (GB) | Med KLD ↓ | Mean KLD ↓ | Conf Flip ↓ | High-Margin Flip ↓ | Long 8k Med KLD ↓ |
|---|---:|---:|---:|---:|---:|---:|---:|
| 3.35 bpw | 13,30 | 14,28 | 0,005726 | 0,02559 | 2,278% | 0,254% | 0,005056 |
| 4.35 bpw (este repo) | 16,23 | 17,43 | 0,001541 | 0,00671 | 0,610% | 0,029% | 0,001368 |
| 5.10 bpw | 18,42 | 19,78 | 0,000642 | 0,00291 | 0,221% | 0,011% | 0,000586 |

Comparativas destacadas por el autor (Med KLD):
- 4.35 bpw (16,23 GiB) vs Honkware-EXL3-4.5 (16,64 GiB): 0,001541 vs 0,002346 (−34%).
- 4.35 bpw vs SAGE-REXL3-4.38 (16,28 GiB): 0,001541 vs 0,003644 (2,36× mejor).
- 4.35 bpw vs FITQ-4.5bpw (15,70 GiB): 0,001541 vs 0,003 (dato truncado en la información disponible).
- 5.10 bpw (18,42 GiB) vs Bartowski Q6_K: mejora con 3,39 GiB menos de VRAM.
- 3.35 bpw (13,30 GiB) vs Honkware-EXL3-3.5 (13,71 GiB): 0,005726 vs 0,007134 (−20%).

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para el núcleo de texto: 16,23 GiB (decoder de 52 capas + lm_head hK6 + embed_tokens BF16).
- VRAM adicional opcional: proyector de visión Q8_0 (+1,91 GiB) o Q4_K_M (+1,20 GiB); drafter DFlash-2 Q2_K_smart (+1,33 GiB).
- GPU recomendadas: cualquier GPU con ≥24 GB de VRAM (RTX 4090, RTX A6000, L40S, A100 40/80 GB, H100). El autor indica que cabe en una única GPU de 24 GB con margen para caché KV de contexto largo.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) y modelos equivalentes con 24 GB o más.
- Opciones de despliegue: buun-llama-cpp (recomendado, con soporte de TurboQuant KV y DFlash-2), ExLlamaV3, llamAmpere, REXL3.
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | VRAM nucleo (GiB) | Med KLD ↓ | Licencia | Disponibilidad |
|---|---:|---:|---|---|
| EXL3-KFC-4.35bpw (este repo) | 16,23 | 0,001541 | apache-2.0 | Hugging Face (spiritbuun) |
| Honkware-EXL3-4.5 | 16,64 | 0,002346 | no disponible | no disponible en la información |
| SAGE-REXL3-4.38 | 16,28 | 0,003644 | no disponible | no disponible en la información |
| FITQ-4.5bpw | 15,70 | no disponible (truncado) | no disponible | no disponible en la información |
| EXL3-KFC-3.35bpw (misma familia) | 13,30 | 0,005726 | apache-2.0 | Hugging Face (spiritbuun) |
| EXL3-KFC-5.10bpw (misma familia) | 18,42 | 0,000642 | apache-2.0 | Hugging Face (spiritbuun) |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no evaluado en la información disponible; las métricas publicadas son de fidelidad de cuantización (KLD), no de calidad factual.
- Limitaciones de contexto o idioma: los idiomas soportados no están documentados; la evaluación long-context publicada llega a 8k tokens post-2048, aunque el autor afirma soporte de hasta 1M con TurboQuant KV.
- Restricciones de licencia: apache-2.0, permite uso comercial con atribución; verificar que la licencia del modelo base (meta-models/Muse-Glimmer-1.5-30B) sea compatible.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de pesos ni la VRAM a partir de él.
- La cuantización mixta K ∈ {4, 5, 6} puede degradar de forma no uniforme ciertas capas; el autor reporta un 0,610% de flip de confianza en la mediana, lo que conviene validar en tareas concretas antes de producción.
- Compatibilidad limitada a motores EXL3 que soporten Muse Glimmer 1.5 (buun-llama-cpp, ExLlamaV3, llamAmpere, REXL3); no es un GGUF estándar para llama.cpp genérico.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta; no hay validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-4.35bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Tier 3.35 bpw: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-3.35bpw
- Tier 5.10 bpw: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-EXL3-KFC-5.10bpw
- Drafter DFlash-2: https://huggingface.co/spiritbuun/Muse-Glimmer-1.5-30B-DFlash-GGUF
- buun-llama-cpp: https://github.com/spiritbuun/buun-llama-cpp
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- llamAmpere: https://github.com/JakeATX/llamAmpere
- REXL3: https://github.com/REXL3/REXL3
