# synthetic0x/NemoChonk-Nano-95B-A7B-Heretic-GGUF

## Resumen

NemoChonk-Nano-95B-A7B-Heretic-GGUF es un conjunto de cuantizaciones GGUF calibradas con imatrix del modelo `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic`, a su vez una ablación quirúrgica de rechazo (abliterated) sobre el checkpoint `mistralai/NemoChonk-Nano-95B-A7B-Preview` (revisión fijada `9cd610c3f4de49ebdaed5ca745acee74757713d6`). El autor de la cuantización es el usuario de Hugging Face `synthetic0x`, y el modelo base pertenece a la familia Mistral 5 con arquitectura Mixture-of-Experts (MoE), 98.492.739.727 parámetros totales y aproximadamente 7B activos por token, según la nomenclatura A7B.

El paquete resuelve dos problemas prácticos: por un lado, ofrece pesos GGUF listos para `llama.cpp` con cuantizaciones desde `MXFP4_MOE` (55,18 GB) hasta `IQ1_S` (22,33 GB), preservando de forma nativa los expertos MXFP4 y las proyecciones críticas de atención dispersa (DSA); por otro, incluye la cabeza de decodificación especulativa MTP (Multi-Token Prediction) de una capa dentro del propio GGUF, activable con `--spec-type draft-mtp` sin archivo borrador separado. Además incorpora soporte de visión Pixtral mediante `mmproj` en BF16 (3,38 GB), lo que habilita el pipeline `image-text-to-text`.

Es relevante ahora porque permite ejecutar un modelo MoE de casi 100B parámetros totales en hardware de gama alta de consumo o servidor con un solo GPU, con aceleración por decodificación especulativa integrada y cobertura de 49 idiomas, incluyendo español, catalán y euskera (gaélico, no euskera: la lista incluye `ga`, `lv`, `mt`, etc., pero no `eu`). La licencia es la `mistral-5-ecosystem-open-weight-license`, que restringe el uso comercial según sus términos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (Mixture-of-Experts) con atención dispersa DSA (Deep Sparse Attention) y capa MTP integrada; visión Pixtral mediante `mmproj` |
| Parametros totales | 98.492.739.727 (98,49B) |
| Parametros activos | ~7B (denominación A7B) |
| Longitud de contexto | No disponible en la información proporcionada; los ejemplos de uso emplean `-c 32768` |
| Tipos de cuantizacion | `MXFP4_MOE`, `Q8_0`, `Q6_K`, `Q5_K_M`, `Q4_K_M`, `Q3_K_M`, `IQ3_XXS`, `IQ2_M`, `IQ2_XXS`, `IQ1_S`; `mmproj` en BF16 |
| Idiomas soportados | 49 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | `mistral-5-ecosystem-open-weight-license` (etiquetada como `other` en el Hub) |
| Formato de pesos | GGUF (cuantizado con imatrix); `mmproj` GGUF BF16 para visión |
| Tamano del repositorio | 231,3 GB (todas las cuantizaciones) |
| Pipeline | `image-text-to-text` |
| Modelo base | `mistralai/NemoChonk-Nano-95B-A7B-Preview` (rev `9cd610c3f4de49ebdaed5ca745acee74757713d6`) y `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic` |
| Fecha de creacion | 2026-12-18 |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de Mistral 5 con 98,49B parámetros totales y ~7B activos, denominado NemoChonk-Nano. La model card describe elementos específicos de la arquitectura: logits de residual ancho en 3 flujos (`wide_residual`), matrices de mezcla 3×3 (`hc_*`), proyecciones de indexador de atención dispersa DSA (`indexer.attn_q_b`, `indexer.attn_k`, `indexer.proj`) que preservan la recuperación top-k por encima de 2048 tokens, y proyecciones de cuello de botella latente en los expertos enrutados (`routed_expert_down_proj`, `routed_expert_up_proj`). El checkpoint incluye además una capa MTP (Multi-Token Prediction) de decodificación especulativa en `blk.40`, con 512×29 expertos enrutados en formato MXFP4 nativo.

El checkpoint `Heretic` es una ablación de rechazo (refusal ablation) con protección de subespacio quirúrgica sobre el modelo base de Mistral; el código de ablación y el arnés de release gate están en el repositorio `synthetic0x/heretic-mistral5`. La cuantización GGUF se calibró con un `imatrix` propio calculado sobre el GGUF `BF16-MXFP4` del modelo abliterado (100×512 fragmentos, `calibration_datav3.txt`), manteniendo en F32 los logits de residual ancho, matrices de mezcla, normas, `A_log`, `dt_bias`, `conv1d` y sesgos de router; en BF16/F32 las proyecciones del indexador DSA (~32 MB); y en Q8_0 las proyecciones de cuello de botella latente. La variante `MXFP4_MOE` copia los 512×29 expertos MXFP4 enrutados bit a bit desde el checkpoint base, evitando doble cuantización, y cuantiza el tronco a Q8_0.

No se han publicado en la información disponible datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno en 49 idiomas, incluidos español, francés, alemán, portugués, italiano, japonés, coreano, ruso, chino, árabe, hindi, tailandés y hebreo.
- Razonamiento y matemáticas (capacidades inferidas del modelo base; no se detallan en la model card).
- Generación de código y soporte de tool calling / function calling (no se detalla explícitamente en la model card, pero el pipeline `conversational` y la etiqueta `endpoints_compatible` sugieren compatibilidad con APIs de chat estándar).
- Capacidad multimodal de visión: entrada de imagen y texto mediante el codificador Pixtral (`mmproj-NemoChonk-Nano-95B-A7B-Heretic-BF16.gguf`).
- Decodificación especulativa nativa mediante la capa MTP integrada en el GGUF (`--spec-type draft-mtp`), sin archivo borrador externo.
- Atención dispersa DSA con recuperación top-k preservada por encima de 2048 tokens.
- Modo de razonamiento: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.
- Comportamiento de rechazo atenuado (abliterated): el modelo no aplica los filtros de rechazo estándar del modelo base de Mistral, lo que permite respuestas a peticiones que el modelo original rechazaría.

## Casos de uso

- Atención al cliente automatizada multilingüe: con 49 idiomas y ventana de contexto configurable (los ejemplos usan 32.768 tokens), el modelo puede gestionar conversaciones multi-turno con historial extenso y clientes en español, francés, alemán, árabe o hindi sin cambiar de modelo.
- Asistente de visión para documentos: usando el `mmproj` Pixtral, el modelo puede procesar capturas de pantalla, facturas o diagramas y responder preguntas sobre ellos, integrándose en flujos de extracción de información.
- Generación de código en pipelines de CI/CD: la variante `MXFP4_MOE` (55,18 GB) cabe en una GPU de 80 GB y puede servir como backend de revisión de código o generación de parches mediante `llama-server` con API compatible con OpenAI.
- Investigación sobre alineación y seguridad: al ser una ablación de rechazo, es útil para estudios comparativos sobre comportamiento de rechazo, sesgos y robustez frente a jailbreaks, con el arnés de release gate del repositorio `heretic-mistral5`.
- Despliegue en hardware de consumo: las variantes `IQ2_XXS` (27,77 GB) e `IQ1_S` (22,33 GB) permiten ejecutar un MoE de ~100B en una RTX 4090 de 24 GB o en una RTX 3090, a costa de una degradación severa de calidad (PPL de 19,70 y 50,28 frente a 7,10 de referencia).
- Servicio de inferencia de alto rendimiento con decodificación especulativa: la capa MTP integrada acelera la generación (143,7 tok/s en `MXFP4_MOE` frente a 109,5 tok/s del BF16-MXFP4 de referencia en RTX PRO 6000 Blackwell) sin necesidad de un modelo borrador separado.
- Evaluación de cuantizaciones: el repositorio incluye `benchmarks.json` con KLD, PPL y acuerdo top-1 por cuantización, útil para elegir el compromiso tamaño/calidad en producción.

## Benchmarks y rendimiento

Los benchmarks publicados en la model card miden la degradación de cuantización frente al checkpoint `Heretic BF16-MXFP4` de referencia, con `llama-perplexity --kl-divergence` sobre 20×512 fragmentos (10.240 tokens de entrada, 5.100 posiciones puntuadas) y throughput `tg128` con `llama-bench -p 512 -n 128 -r 3` en una NVIDIA RTX PRO 6000 Blackwell Server Edition con `llama.cpp` `0e66caddc` y `-ngl 99`.

| Cuantizacion | Tamano en disco | PPL (ΔPPL) | KLD medio vs base | Acuerdo top-1 | tg128 (tok/s) |
|---|---:|---:|---:|---:|---:|
| `BF16-MXFP4` (ref.) | 59,90 GB | 7,1005 (+0,0000) | 0,0000 | 100,00% | 109,5 |
| `MXFP4_MOE` | 55,18 GB | 7,1037 (+0,0032) | 0,0413 ± 0,0013 | 91,80 ± 0,38% | 143,7 |
| `Q3_K_M` | 49,48 GB | 7,4212 (+0,3207) | 0,0874 ± 0,0026 | 86,71 ± 0,48% | 168,4 |
| `IQ3_XXS` | 38,76 GB | 8,1592 (+1,0587) | 0,1765 ± 0,0042 | 81,98 ± 0,54% | 173,5 |
| `IQ2_M` | 33,84 GB | 24,1016 (+17,0011) | 1,3092 ± 0,0194 | 52,20 ± 0,70% | 174,5 |
| `IQ2_XXS` | 27,77 GB | 19,7029 (+12,6025) | 1,0650 ± 0,0189 | 58,26 ± 0,69% | 184,5 |
| `IQ1_S` | 22,33 GB | 50,2837 (+43,1832) | 2,0754 ± 0,0271 | 43,77 ± 0,70% | 192,3 |
| `mmproj-BF16` | 3,38 GB | — | — | — | — |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible; la model card indica que se publicarán próximamente benchmarks de código, barridos de frontera de contexto largo DSA y evaluaciones con juez externo.

## Requisitos de hardware

- VRAM estimada para inferencia: entre ~22 GB (`IQ1_S`) y ~60 GB (`BF16-MXFP4`), según cuantización; `MXFP4_MOE` requiere ~55 GB y `IQ3_XXS` ~39 GB.
- GPU recomendadas: NVIDIA RTX PRO 6000 Blackwell (medida de referencia, 96 GB), H100 o A100 de 80 GB para las variantes `MXFP4_MOE`, `Q3_K_M` y superiores; RTX 4090 o RTX 3090 de 24 GB solo para `IQ1_S` (22,33 GB) con margen muy ajustado y calidad muy degradada.
- Cabe en GPU de consumo: sí, únicamente en las variantes `IQ1_S` (22,33 GB) e `IQ2_XXS` (27,77 GB, no cabe en 24 GB sin offload a RAM), ambas con PPL muy superior a la referencia (50,28 y 19,70 frente a 7,10).
- Opciones de despliegue: `llama.cpp` (compilación `0e66caddc+` con soporte NemoChonk `#35028` y MTP integrado `#35052`), `llama-server` con API compatible con endpoints, y `llama-bench` para medición; no se mencionan vLLM, TGI ni Ollama en la información disponible.
- Latencia y throughput estimados: 109,5 tok/s (`BF16-MXFP4`), 143,7 tok/s (`MXFP4_MOE`), 168,4 tok/s (`Q3_K_M`), 173,5 tok/s (`IQ3_XXS`) y hasta 192,3 tok/s (`IQ1_S`) en RTX PRO 6000 Blackwell con `tg128`; la decodificación especulativa MTP está activada en los ejemplos de `llama-server`.
- El `mmproj` de visión añade 3,38 GB de VRAM en BF16.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Heretic-GGUF | 98,49B / ~7B | No disponible | mistral-5-ecosystem-open-weight-license | GGUF cuantizado en Hugging Face |
| `mistralai/NemoChonk-Nano-95B-A7B-Preview` | 98,49B / ~7B | No disponible | mistral-5-ecosystem-open-weight-license | Checkpoint base con filtros de rechazo estándar |
| `synthetic0x/NemoChonk-Nano-95B-A7B-Heretic` | 98,49B / ~7B | No disponible | mistral-5-ecosystem-open-weight-license | Checkpoint abliterated en MXFP4/MXFP8/BF16 |
| Otros MoE de ~100B (p. ej. familias de 7B activos) | No disponible | No disponible | No disponible | No disponible |

No se dispone en la información proporcionada de datos comparativos con modelos de otras familias (DeepSeek, Qwen, Llama MoE) ni de benchmarks comunes que permitan una comparación cuantitativa.

## Limitaciones y advertencias

- Riesgo de alucinación: no se han publicado evaluaciones de factualidad en la información disponible; la degradación de PPL en cuantizaciones bajas (`IQ2_M` con PPL 24,10, `IQ1_S` con PPL 50,28) implica un riesgo elevado de generación incoherente.
- Sesgos conocidos: no se documentan en la model card; al ser una ablación de rechazo, el modelo puede producir contenido que el checkpoint base de Mistral rechazaría, lo que requiere filtros y políticas de uso adicionales en producción.
- Limitaciones de contexto: la longitud de contexto máxima no se especifica; los ejemplos usan 32.768 tokens. La atención dispersa DSA depende de que las proyecciones del indexador se mantengan en BF16/F32, y la model card advierte que `llama.cpp` upstream actualmente protege estas proyecciones en Kimi-K31 y GLM5-Next, no en NemoChonk, por lo que cuantizaciones externas podrían degradar la recuperación top-k por encima de 2048 tokens.
- Restricciones de licencia: `mistral-5-ecosystem-open-weight-license` (etiquetada como `other`), con condiciones específicas para uso comercial que deben revisarse en `LICENSE.md`; no es una licencia permisiva tipo Apache 2.0.
- Caveat de cuantización: la model card recomienda preferir `MXFP4_MOE` sobre `Q4_K_M`, `Q5_K_M`, `Q6_K` y `Q8_0` porque evita la doble cuantización de los expertos MXFP4 nativos y es más pequeño.
- Requisito de versión de `llama.cpp`: se necesita una compilación con soporte NemoChonk (`#35028`) y MTP integrado (`#35052`); versiones anteriores no cargarán el modelo correctamente.
- El modelo base es una versión Preview de Mistral 5, por lo que puede haber cambios de comportamiento o retirada del checkpoint.
- La fecha de creación del repositorio (2026-12-18) y el número de descargas (0) y likes (1) indican que la cuantización es muy reciente y con poca validación comunitaria.

## Enlaces

- Repositorio GGUF: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic-GGUF
- Checkpoint abliterated base: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic
- Modelo base de Mistral: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Repositorio de código de ablación y release gate: https://github.com/synthetic0x/heretic-mistral5
- Herramienta Heretic (creador original): https://github.com/p-e-w/heretic
- Benchmarks de cuantización: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic-GGUF/blob/main/benchmarks.json
- Checksums: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic-GGUF/blob/main/SHA256SUMS.txt
- Licencia: https://huggingface.co/synthetic0x/NemoChonk-Nano-95B-A7B-Heretic-GGUF/blob/main/LICENSE.md
- Soporte NemoChonk en llama.cpp: PR `#35028`
- Soporte MTP integrado en llama.cpp: PR `#35052`
