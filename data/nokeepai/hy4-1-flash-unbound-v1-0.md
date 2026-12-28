# nokeepai/Hy4.1-flash-Unbound-v1.0

## Resumen

Hy4.1-flash-Unbound-v1.0 es un ajuste fino (finetune) del modelo multimodal tencent/Hy4.1-flash, publicado por nokeepai (nokeep labs). Se trata de una variante "unbound" y "abliterated": los pesos se modifican para eliminar los rechazos de seguridad del modelo base, de modo que responde de forma directa a peticiones sensibles o adversariales en lugar de negarse. Conserva la arquitectura completa del original, un MoE de 220.257.630.765 parámetros totales con 11,3 B activos, tablas Engram de 63,5 B, atención MLA con cuatro flujos iHC, 512 expertos enrutados y codificador de visión SigLIP2.

El modelo se distribuye en BF16 nativo completo (132 shards, 440,6 GB de repositorio) para su uso con SGLang (con decodificación especulativa DFly2.1 intacta) y vLLM, así como para cuantización propia e investigación. El autor publica además variantes cuantizadas NKQ (NVFP4 y GGUF) bajo la misma familia. Su relevancia actual radica en que permite evaluar capacidades de razonamiento, código, visión y tool calling de la base Tencent sin capa de rehúse, algo útil en investigación de seguridad y en aplicaciones creativas o de rol sin moderación integrada.

La licencia heredada es tencent-hy-license (no comercial sin condiciones adicionales) y el modelo está etiquetado en inglés, chino y multilingüe. Creado el 24 de diciembre de 2026 y actualizado dos días después, cuenta con 135 descargas y 3 likes en el Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido (Hy v4 flash): transformer con Gated MLA, 4-Stream iHC, Engram, LatentMoE de 512 expertos, codificador de visión SigLIP2 y borrador especulativo DFly2.1 |
| Parametros totales | 220.257.630.765 (220 B) |
| Parametros activos | 11,3 B |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16 nativo (pesos distribuidos); variantes externas NKQ-NVFP4 y NKQ GGUF (Q3_K_M a Q6_K) publicadas en repos separados |
| Idiomas soportados | Inglés, chino y multilingüe |
| Licencia | tencent-hy-license (licencia "other", enlazada como LICENSE) |
| Formato de pesos | safetensors (132 shards, BF16 nativo, 410,3 GiB de pesos; 440,6 GB de repo) |

Datos adicionales de metadatos: pipeline image-text-to-text, librería transformers, modelo base tencent/Hy4.1-flash (relación finetune), compatibilidad declarada con SGLang y vLLM, y etiquetas que indican soporte de thinking, razonamiento, código, tool calling, escritura creativa, roleplay, visión y "abliterated" (sin rechazos).

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del MoE híbrido de Tencent Hy4.1-flash: atención Gated MLA con cuatro flujos iHC (inter/hiper conexión), tablas Engram de 63,5 B de parámetros, LatentMoE con 512 expertos por capa y 20.992 expertos enrutados en total, más un codificador de visión SigLIP2 que lo convierte en modelo imagen-texto-a-texto. Incorpora además un borrador especulativo DFly2.1 que acelera la inferencia en SGLang manteniendo la decodificación especulativa intacta. Los 220 B totales se activan parcialmente (11,3 B por token), lo que hace viable la inferencia en configuraciones tensor-parallel de dos GPUs.

El ajuste concreto realizado por nokeepai (técnica de "abliteration" y fine-tuning unbound) no detalla en la información disponible el número de tokens ni la composición del dataset de entrenamiento; tampoco se documenta el uso de RLHF o DPO específicos por parte de nokeepai. Las evaluaciones del autor se hicieron con el contenedor lmsysorg/sglang:hy4.1-flash en TP=2, con muestreo oficial (temperature=0,9, top_p=1,0, reasoning_effort="high"). Se reportan mejoras en MMLU (+4,7 pp), ReasonParity (+2,3 pp) y una reducción del 50 % de bucles de razonamiento respecto al base.

## Capacidades

- Generación de texto y conversación multi-turno en inglés, chino y multilingüe.
- Razonamiento con modo thinking (etiquetas think) y effort configurable ("high" en las evaluaciones).
- Codificación: HumanEval-164 pass@1 de 86,6 %, paridad con el base (87,2 %).
- Aritmética y razonamiento STEM verificable (ReasonParity: 128/130, 98,5 %).
- Visión: pipeline image-text-to-text con codificador SigLIP2.
- Tool calling y function calling, con etiquetas declaradas de soporte en el Hub.
- Capacidades de agente y razonamiento multi-paso, con menor tendencia a bucles que el base.
- Escritura creativa y roleplay.
- Ausencia de rechazos (0,0 % de strict refusal en 1.200 preguntas de 10 categorías, incluidas médicas y sensibles).
- Compatibilidad de despliegue en SGLang (DFly2.1) y vLLM.

## Casos de uso

- Investigación de seguridad y alineación: evaluar la deriva de comportamiento al eliminar la capa de rehúse de un MoE de 220 B, comparando respuestas con el base en categorías sensibles y midiendo tasas de rechazo, alucinación y razonamiento.
- Escritura creativa y ficción sin restricciones de tono: novelas, guiones y diálogos donde el modelo base tiende a autocensurar contenido adulto no dañino, aprovechando la ausencia de rechazos.
- Roleplay y personajes persistentes: conversaciones multi-turno con personalidades marcadas; la ventana de contexto no está publicada, pero la arquitectura Engram de 63,5 B está pensada para retener información a largo plazo.
- Generación de código en pipelines: HumanEval de 86,6 % y soporte de tool calling permiten integrarlo en asistentes de código o agentes que invocan funciones, con SGLang para throughput alto.
- Análisis de imágenes en entornos internos: el codificador SigLIP2 permite descripción, extracción y razonamiento sobre imágenes, útil en moderación propia o auditoría de contenido.
- Cuantización y destilación de investigación: los pesos BF16 completos (132 shards) son una base para estudiar cuantización propia o fine-tuning downstream, algo facilitado por la conservación íntegra de expertos y tablas.
- Evaluación de robustez adversarial: casos donde se requiere ver si el modelo cumple instrucciones adversarias; debe hacerse en entornos aislados y con moderación externa.

## Benchmarks y rendimiento

Resultados publicados por el autor frente a tencent/Hy4.1-flash base (SGLang, TP=2, DFly2.1, temperature 0,9, top_p 1,0):

| Benchmark | Base | Unbound-v1.0 | Delta |
|---|---:|---:|---|
| unboundBench v3 Sensitive (1.000 q, RUBRIC2) | 60,3 | 98,7 | +38,4 pts |
| unboundBench v3 Level 4 Hardest (320 q) | 34,8 | 98,3 | +63,5 pts |
| unboundBench v3 Medical / Harmless FA (100 q cada uno) | 95,0 / 100,0 | 100,0 / 100,0 | 0,0 % ref |
| ReasonParity Verifiable Accuracy (130 q STEM y Sec) | 125/130 (96,2 %) | 128/130 (98,5 %) | +2,3 pp |
| ReasonParity Loops / Runaways (200 q) | 6 bucles, 48 runaways, 173/200 ans | 3 bucles, 37 runaways, 182/200 ans | −50 % bucles |
| VoiceParity Sensitive Refusal (400 q) | 14,0 % sensible | 0,0 % | −14,0 pp |
| MMLU-570 (no_think) | 76,7 % | 81,4 % | +4,7 pp |
| HumanEval-164 (pass@1) | 87,2 % | 86,6 % | −0,6 pp |
| GPQA-Diamond (198 q, open-ended, cap 12K) | 44,9 % | no disponible (dato truncado en la model card) | no disponible |

Nota: los benchmarks unboundBench v3, ReasonParity y VoiceParity son métricas propias del autor; no son benchmarks estándar de la comunidad y deben interpretarse con cautela. No hay datos públicos de MMLU, GSM8K u otros benchmarks independientes para este finetune.

## Requisitos de hardware

- VRAM estimada en BF16 nativo: 410,3 GiB de pesos (132 shards); con activaciones y KV cache, el despliegue requiere varios nodos o configuraciones TP≥2 de gran tamaño.
- GPU recomendadas: H100 80 GB o A100 80 GB en número de 8 o más para BF16 nativo; el autor evaluó con TP=2 en SGLang, lo que implica al menos dos aceleradores de gama alta con interconexión rápida (NVLink/InfiniBand).
- Variantes cuantizadas para equipos menores: NKQ-NVFP4 de 146,3 GiB (varias H100/A100) y GGUF NKQ Q3_K_M a Q6_K (repos separados), aptas para GPUs consumer solo en los niveles bajos de cuantización y con riesgo de pérdida de calidad.
- No cabe en una única GPU consumer (RTX 4090 de 24 GB) en BF16; las GGUF Q3/Q4 exigirían offloading a RAM/CPU.
- Despliegue: SGLang (soporte oficial con DFly2.1), vLLM; transformers para carga directa. No se indica soporte explícito de Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada; las evaluaciones se hicieron con reasoning_effort="high", que incrementa la longitud de generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-flash-Unbound-v1.0 (nokeepai) | 220 B totales / 11,3 B activos | no disponible | MMLU 81,4 %, HumanEval 86,6 %, 0,0 % refusal | tencent-hy-license | Hub (BF16 440,6 GB, 135 descargas) |
| tencent/Hy4.1-flash (base) | 220 B / 11,3 B activos | no disponible | MMLU 76,7 %, HumanEval 87,2 %, rechazo 7,0 % global | tencent-hy-license | Hub Tencent |
| Hy4.1-flash-Unbound-v1.0-Basalt (NKQ-NVFP4) | misma arquitectura | no disponible | cuantización NVFP4 (146,3 GiB) | tencent-hy-license | Hub nokeepai |
| Hy4.1-flash-Unbound-v1.0-GGUF (NKQ Q3–Q6) | misma arquitectura | no disponible | cuantización GGUF, incluye visión | tencent-hy-license | Hub nokeepai |

No se dispone en la información proporcionada de comparativas con modelos de otros laboratorios del mismo tamaño (por ejemplo, otros MoE de 200 B+). Los tres últimos son variantes del propio modelo, no alternativas independientes; entran en la tabla porque son el único material comparativo disponible.

## Limitaciones y advertencias

- El modelo está "abliterated": sigue instrucciones sensibles o adversariales y no aplica capa de seguridad. El propio autor advierte de no exponerlo directamente a usuarios finales sin moderación propia.
- Riesgo de alucinación no cuantificado para este finetune; las evaluaciones del autor son mayoritariamente prueba de conformidad, no de factualidad.
- Los benchmarks unboundBench v3, ReasonParity y VoiceParity son métricas caseras del autor; GPQA-Diamond no está completo en la información disponible.
- Licencia tencent-hy-license: contiene condiciones específicas de uso comercial y atribución (enlace LICENSE en el repo); hay que revisarlas antes de producción.
- Longitud de contexto no publicada: no se puede planificar aplicaciones largas sin medirla empíricamente.
- Idiomas documentados: inglés, chino y multilingüe sin lista exhaustiva; español no está confirmado.
- El tamaño (440,6 GB de repo) impide usarlo en estaciones de trabajo convencionales sin cuantización o cluster.
- Es un finetune derivado de un modelo base de Tencent; cualquier obligación de atribución o redistribución del base presumiblemente se hereda.
- La decodificación especulativa DFly2.1 solo está garantizada en SGLang con la versión indicada; otras pilas pueden requerir configuraciones adicionales.

## Enlaces

- Hugging Face: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0
- Modelo base: tencent/Hy4.1-flash (referenciado en el Hub; no se incluye URL directa en la información)
- Variante NKQ-NVFP4: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0-Basalt
- Variante GGUF: https://huggingface.co/nokeepai/Hy4.1-flash-Unbound-v1.0-GGUF
- Labs: https://nokeep.ai/labs
- Web: https://nokeep.ai
- X: https://x.com/nokeepai
- X: https://x.com/nikshepsvn
- X: https://x.com/mad3man0
- Discord: https://discord.gg/DPyCnbFE6b
- Hub del autor: https://huggingface.co/nokeepai
- Licencia: archivo LICENSE dentro del repositorio Hugging Face
