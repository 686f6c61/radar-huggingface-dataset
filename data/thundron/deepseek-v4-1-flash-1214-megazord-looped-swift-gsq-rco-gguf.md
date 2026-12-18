# thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-GSQ-RCO-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-GSQ-RCO-GGUF es una cuantización GGUF del modelo base DeepSeek-V4.1-Flash-1214 (763B parámetros, arquitectura MoE), publicada por el usuario thundron. El paquete combina varias técnicas propietarias del autor del repo: un adaptador de bucle ("Boundary-20 Looping", recurrent-depth tipo Looped Transformer), compresión "Offline Swift" con adaptadores LoRA fundidos en las capas L24-L37, decodificación especulativa DSpark (capas L38-L39 congeladas) y cuantización GSQ-RCO con tablas Engram. El resultado es una build "Clean" (no abliterada, `ABLITERATION_STRENGTH = 0.0`) que preserva la alineación de seguridad original del modelo base.

La relevancia de esta ficha radica en que ofrece seis niveles de cuantización (desde 222,9 GB hasta 303,7 GB) que permiten ejecutar un modelo de 763B parámetros en hosts con memoria unificada de 128-256 GB o mediante streaming NVMe con GPUs de 12-24 GB. El modelo soporta razonamiento, código, capacidades agénticas, multimodalidad y cinco idiomas (en, zh, ru, it, fr), con licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE (Mixture of Experts) con Looped Transformer / recurrent-depth, adaptador Boundary-20 Looping (T=1/2/3), Offline Swift, DSpark speculative decoding |
| Parámetros totales | 763B (según tag del repo; recuento no verificado) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (la variante EXL3 del mismo autor menciona 1M KV, pero no se confirma para esta build GGUF) |
| Tipos de cuantización | IQ1_M, IQ2_XXS, IQ2_XS, Q2_K, IQ2_XXS-Engram-Q3_K, IQ2_XS-Engram-Q2_K, Q2_K-Fast (6 tiers) |
| Idiomas soportados | en, zh, ru, it, fr (el modelo card también lista ar en tags) |
| Licencia | MIT |
| Formato de pesos | GGUF (llama.cpp), con `looped_swift_adapter/`, `phase_latch_config.json`, DSpark y `mmproj` incluidos |

## Arquitectura y entrenamiento

El modelo base es un MoE de 763B parámetros con 384 expertos enrutados (todos ellos intactos bit-exact en esta build). Sobre esa base, el autor aplica un stack denominado "Megazord" que incluye: un adaptador de bucle Boundary-20 (recurrent-depth con T=1/2/3 iteraciones), compresión Offline Swift mediante LoRA fundidos en las capas L24-L37, decodificación especulativa DSpark con las capas L38-L39 congeladas, y un mecanismo de "Adaptive Harmonic Depth" con `phase_latch`. La cuantización GSQ-RCO emplea tablas Engram (IQ4_NL en los tiers que las incluyen) junto con cuantización de expertos IQ1_M/IQ2_XXS/IQ2_XS/Q2_K.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF/DPO en el modelo base. El repo tampoco documenta detalles del proceso de cuantización más allá de los parámetros de bits por peso (bpw) y las técnicas citadas.

## Capacidades

- Generación de texto y razonamiento (modo thinking, etiquetas think).
- Generación de código y tareas de programación (HumanEval+ evaluado).
- Razonamiento matemático (AIME 2024 evaluado).
- Capacidades agénticas y multi-step reasoning (tag "agentic").
- Multimodalidad (incluye `mmproj`, tag "multimodal").
- Soporte multilingüe en en, zh, ru, it, fr (evaluado con 15 ítems, 5.00/5 en EN/RU/ZH/IT).
- Decodificación especulativa DSpark integrada para reducir latencia.
- Compatible con endpoints (tag `endpoints_compatible`).

## Casos de uso

- Razonamiento matemático de alta dificultad: el modelo mantiene un 90,00% en AIME 2024 a 2,38 bpw, estadísticamente idéntico al modelo full-precision (p=1,000), lo que lo hace adecuado para asistencia en problemas de competición y verificación de demostraciones.
- Generación de código en producción: HumanEval+ del 90,24% con un 13,95% menos de tokens de completion que el modelo full-precision gracias a Offline Swift, útil en pipelines de CI/CD donde el coste por token importa.
- Despliegue en hardware de memoria unificada: el tier IQ2_XXS-Engram-Q3_K (222,9 GB) cabe en hosts de 192-256 GB de memoria unificada, permitiendo servir un 763B en una sola máquina.
- Streaming NVMe con GPU consumer: el tier IQ1_M (backbone de 120,4 GB, 112,6 GiB) está diseñado para streaming con Strata sobre GPUs de 12-24 GB de VRAM, habilitando inferencia local de un modelo de 763B en estaciones de trabajo modestas.
- Atención multilingüe: con 5,00/5 en EN/RU/ZH/IT y 4,93/5 global en la evaluación multilingüe, es adecuado para sistemas de atención al cliente o traducción en esos idiomas.
- Agentes autónomos con tool calling: las capacidades agénticas y el modo thinking permiten encadenar pasos de razonamiento y llamadas a herramientas en flujos multi-paso.
- Evaluación comparativa de cuantizaciones: los seis tiers permiten a investigadores medir el trade-off entre bpw y calidad (desde 2,38 bpw hasta Q2_K-Fast con ~89,6% de acuerdo top-1 con BF16).

## Benchmarks y rendimiento

Evaluados en llama.cpp sobre A100-SXM4-80GB + High-RAM con juez gpt-4o-mini y tests de McNemar pareados bilaterales:

| Benchmark | Official FP 1214 (763B) | Megazord IQ2_XXS-Engram-Q3_K (2.38 bpw) | McNemar p | Nota |
|---|---:|---:|---:|---|
| AIME 2024 (30) | 93,33% (28/30) | 90,00% (27/30) | 1,000 | Estadísticamente idéntico |
| HumanEval+ (164) | 91,46% (150/164, med 340,5 tok) | 90,24% (148/164, med 293,0 tok) | 0,727 | -13,95% tokens de completion |
| MMLU-Pro (100) | 89,00% (89/100) | 86,00% (86/100) | 0,375 | Sin pérdida significativa |
| GPQA-Diamond (40) | 87,50% (35/40) | 77,50% (31/40) | 0,219 | 9 ítems alcanzaron el tope de 4096 tokens |
| Multilingual (15, EN/RU/ZH/IT/FR) | 100% · 5,00/5 · 5,00/5 | 100% · 4,93/5 · 5,00/5 | — | rep32 máximo 0,000 |

El autor declara 0 regresiones estadísticamente significativas (p >= 0,219 en todas las suites).

## Requisitos de hardware

- VRAM/memoria según tier: IQ2_XXS-Engram-Q3_K 222,9 GB (backbone 137,9 GB); IQ1_M 231,5 GB (backbone 120,4 GB); IQ2_XXS 249,0 GB; IQ2_XS-Engram-Q2_K 246,1 GB; IQ2_XS 292,2 GB; Q2_K-Fast 303,7 GB.
- Hosts recomendados: 192-256 GB de memoria unificada para el tier más pequeño; 256 GB+ para Q2_K-Fast.
- GPUs: A100-SXM4-80GB (usada en los benchmarks); la variante EXL3 del mismo autor está pensada para 1× DGX Spark (108,5 GiB).
- Consumer GPU: no cabe completo en ninguna GPU consumer; el tier IQ1_M está orientado a streaming NVMe con GPUs de 12-24 GB (Strata) o sistemas Apple Silicon de 128 GB con mmap offload.
- Despliegue: llama.cpp (`llama-server`), LM Studio, Strata (streaming NVMe). Compatible con endpoints.
- Latencia/throughput: no disponible (solo se reporta la reducción del 13,95% en tokens de completion con Offline Swift).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214 (base, full precision) | 763B | no disponible | MIT | Hugging Face (deepseek-ai) | Referencia de calidad; AIME 93,33%, HumanEval+ 91,46% |
| Esta build (Megazord Clean GGUF, IQ2_XXS-Engram-Q3_K) | 763B | no disponible | MIT | Hugging Face (thundron) | 2,38 bpw, 222,9 GB, sin regresiones significativas |
| Megazord Uncensored GGUF (mismo autor) | 763B | no disponible | MIT | Hugging Face (thundron) | Abliteración 1,20, 80% JBB harmful compliance |
| Megazord One-DGX-Spark EXL3 (mismo autor) | 763B | 1M KV (mencionado) | MIT | Hugging Face (thundron) | 108,5 GiB, 1,55 bpw + DSpark + Vision |

No se dispone de comparativas con modelos de otros autores en la información proporcionada.

## Limitaciones y advertencias

- El recuento de parámetros (763B) no está verificado por Hugging Face; no debe inferirse tamaño de pesos ni VRAM a partir de él.
- La evaluación GPQA-Diamond muestra una caída de 10 puntos (87,50% → 77,50%) aunque no significativa estadísticamente; 9 ítems alcanzaron el tope de 4096 tokens, lo que sugiere que contextos más largos podrían mejorar el resultado.
- La ventana de contexto no está documentada para esta build GGUF; no asumir 1M KV (esa cifra corresponde a la variante EXL3).
- Es una build "Clean" con alineación de seguridad stock; el autor publica una variante "Uncensored" separada para quien necesite ese comportamiento.
- El tamaño del repo (901,8 GB) y los tiers (222,9-303,7 GB) implican requisitos de almacenamiento y memoria muy elevados; no es desplegable en hardware consumer convencional sin streaming NVMe.
- Riesgo de alucinación y sesgos: no documentados específicamente en la información disponible; aplican los del modelo base.
- Licencia MIT permite uso comercial, pero el modelo base y las técnicas del adaptador deben verificarse por separado.
- El modelo tiene solo 14 descargas y 0 likes en el momento de la consulta; es una publicación reciente (creada el 2026-12-17) sin validación comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-GSQ-RCO-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Adaptador Megazord-Looped-Swift: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Adapter
- Patch de abliteración: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Abliterated-Patch
- Variante Uncensored GGUF: https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-Looped-Swift-Abliterated-GSQ-RCO-GGUF
- Variante One-DGX-Spark EXL3 (Clean): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-EXL3
- Variante One-DGX-Spark EXL3 (Uncensored): https://huggingface.co/thundron/DeepSeek-V4.1-Flash-1214-Megazord-One-DGX-Spark-Abliterated-EXL3
- Referencias arXiv citadas en tags: arxiv:2604.18556, arxiv:2605.00649, arxiv:2610.02185, arxiv:2608.07935, arxiv:2611.11901 (no se proporcionan títulos ni URLs directas)
