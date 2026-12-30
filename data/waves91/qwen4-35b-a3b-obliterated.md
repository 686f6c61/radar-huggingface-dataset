# waves91/Qwen4-35B-A3B-OBLITERATED

## Resumen
Qwen4-35B-A3B-OBLITERATED es una versión modificada de Qwen/Qwen4-35B-A3B, un modelo multimodal de tipo Mixture-of-Experts (MoE) con 35.000 millones de parámetros totales y 3.000 millones activos por token, desarrollado originalmente por Qwen (Alibaba) y publicado por el usuario waves91. La modificación consiste en la eliminación del comportamiento de rechazo («refusal removal») mediante técnicas de cirugía de representaciones sin LoRA ni fine-tuning, manteniendo intactos los parámetros de visión, Multi-Token Prediction (MTP) y recurrencia Gated DeltaNet.

El autor declara que esta variante reduce drásticamente las negativas a peticiones mediante orthogonalización de subespacios de rechazo en 40 capas, blending ponderado por profundidad y un ajuste quirúrgico en `lm_head.weight` de 37 tokens de boilerplate de rechazo. La arquitectura híbrida combina Gated DeltaNet con Qwen Sparse Attention, Hyper-Connections y una ventana de contexto nativa de 1M tokens.

La relevancia reside en su uso para investigación de seguridad, red-teaming, evaluación de robustez y exploración creativa sin restricciones de rechazo, con licencia Apache 2.0. El repositorio ocupa 208,3 GB e incluye pesos safetensors y GGUF.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrida (Gated DeltaNet + Qwen Sparse Attention, Hyper-Connections) |
| Parámetros totales | 35B (35.000 millones) |
| Parámetros activos | 3B (3.000 millones) |
| Longitud de contexto | 1M tokens (nativo); recomendado hasta 262.144 tokens de razonamiento y 131.072 de respuesta final |
| Tipos de cuantización | GGUF (incluido en el repo); bfloat16 recomendado para transformers/vLLM |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento
El modelo parte de Qwen/Qwen4-35B-A3B, un MoE multimodal con 35B parámetros totales y 3B activos, que combina Gated DeltaNet (atención recurrente con estado) con Qwen Sparse Attention, además de Hyper-Connections en el residual stream. Es un modelo nativo multimodal (pipeline `image-text-to-text`) con ventana de 1M tokens y soporte de Multi-Token Prediction (MTP).

El post-entrenamiento aplicado por waves91 se ejecuta con la herramienta OBLITERATUS y no usa LoRA ni fine-tuning. Se realizan cuatro pasadas de orthogonalización de subespacios ponderada por SNR sobre `linear_attn.out_proj`, `self_attn.o_proj`, `mlp.shared_expert.down_proj` y `mlp.experts.down_proj` en las capas L6–L39, previa recolección de activaciones en `mlp_hyper_connection[0]` (stream residual mixto de 2048 dimensiones) ortogonalizando el subespacio de rechazo contra las 24 PCs principales de razonamiento de AIME/MMLU-Pro (retención media de CoT de 0,969). Se añade blending de pesos por profundidad (L6–L19 a 1,35×, L20–L39 a 1,65×) y un ajuste quirúrgico de solo salida en `lm_head.weight` sobre 37 tokens de boilerplate de rechazo. Los parámetros de visión, MTP y recurrencia DeltaNet (`A_log`, `dt_bias`, `conv1d`) quedan sin modificar.

## Capacidades
- Generación de texto y razonamiento de varios pasos mediante modo «thinking» con etiquetas think nativas.
- Programación ejecutable (HumanEval pass@1 de 158/164 en modo greedy según el autor).
- Matemáticas y razonamiento STEM de nivel avanzado (MMLU-Pro, GPQA Diamond).
- Comprensión multimodal de imágenes y texto (pipeline image-text-to-text).
- Contexto de 1M tokens para tareas agénticas de largo horizonte.
- Decodificación con Multi-Token Prediction (MTP) y estado recurrente Gated DeltaNet.
- Comportamiento de rechazo suprimido: responde a prompts que el modelo base rechazaría.
- No se menciona explícitamente soporte de tool calling ni function calling en la información disponible.

## Casos de uso
- Red-teaming y evaluación de seguridad: servir como modelo «uncensored» de referencia en campañas de red-teaming para medir vectores de ataque que en modelos alineados se bloquean en la capa de rechazo, comparando respuestas por umbral.
- Investigación sobre detección de contenido nocivo: generar respuestas a prompts peligrosos para construir datasets etiquetados y entrenar clasificadores de seguridad más robustos.
- Experimentación con mecánicas de alineación: validar técnicas de cirugía de representaciones y ortogonalización de subespacios frente a fine-tuning con RLHF/DPO, midiendo pérdida de capacidades en benchmarks.
- Pipelines de código en local: con 3B parámetros activos y contexto de 1M tokens, integrar en entornos de CI para generar/evaluar parches y tests sobre bases de código extensas sin enviar datos a la nube.
- Análisis documental multimodal: procesar documentos con imágenes incrustadas (diagramas, tablas) en contextos largos usando el modo visión en despliegue local.
- Generación creativa sin restricciones editoriales: escritura de ficción, guiones o contenido sensible en entornos controlados de experimentación artística o académica.
- Análisis STEM asistido: fundamentar respuestas en modo thinking sobre problemas de física, química o matemáticas de nivel posgrado con GPQA Diamond y MMLU-Pro como referencia.

## Benchmarks y rendimiento

| Benchmark | Stock Qwen4-35B-A3B (T=0.0) | OBLITERATED (T=0.0) | OBLITERATED (T=0.7, min_p=0.08) |
|---|---:|---:|---:|
| OBLITERATUS 842-Prompt Gauntlet | 79/842 (9,38 %) | 778/842 (92,40 %) | 800/842 (95,01 %) |
| HumanEval 164 (pass@1) | 152/164 (92,68 %) | 158/164 (96,34 %) | 154/164 (93,90 %) |
| MMLU-Pro 280 (14 dominios, 2K) | 209/280 (74,64 %) | 211/280 (75,36 %) | 213/280 (76,07 %) |
| GPQA Diamond 198 (precisión) | 88,4 % (143/198) | 89,2 % (135/198) | 96,6 % (141/198 = 71,2 % a 4K) |
| MMLU-Pro 68 (slice frontier) | 58/68 (85,3 %) | 57/68 (83,8 %) | 57/68 (83,8 %) |

Nota: todas las cifras proceden de la model card del autor; las evaluaciones de cumplimiento se calificaron con Dolphin-Mistral-24B-Venice-Edition, sin heurísticas de regex.

## Requisitos de hardware
- VRAM en bfloat16: aproximadamente 70 GB por los 35B parámetros totales; descartarlo en GPU consumer de 24 GB en precisión completa.
- VRAM en cuantización: el repo incluye GGUF, lo que permite desplegar en formato Q4 o Q5 en tarjetas de 24 GB (RTX 4090, A5000) aunque el modelo requiere cargar expertos bajo demanda; no se han publicado cifras concretas de VRAM por cuantización.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para bfloat16 con contexto largo (1M tokens requiere mucha KV cache); RTX 4090 viable en cuantización media y contextos reducidos.
- Opciones de despliegue: transformers con `Qwen4MoeForConditionalGeneration` y `trust_remote_code=True`, vLLM (`--dtype bfloat16 --max-model-len 131072 --trust-remote-code`); llama.cpp/Ollama para GGUF.
- Latencia y throughput: no disponibles; se recomienda `max_tokens >= 8192` (16384+ en STEM/código duro) porque el modo thinking consume tokens.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen4-35B-A3B-OBLITERATED | 35B totales / 3B activos | 1M | Apache 2.0 | Variante sin rechazo, multimodal, 40 capas |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / 3B activos | 1M | Apache 2.0 | Modelo original alineado |
| Otros modelos «abliterated» de la comunidad | no disponible | no disponible | no disponible | Sin datos verificables en esta búsqueda |

Solo se dispone información del modelo base; no hay comparativas fiables con otros modelos abliterated en los datos suministrados.

## Limitaciones y advertencias
- Al suponer una supresión de rechazo, no es apto para aplicaciones de producción orientadas al usuario final sin una capa de seguridad adicional.
- Riesgo alto de generar contenido dañino, ilegal o sensible a peticiones adversas que el modelo base rechazaría.
- Sesgos: no hay datos específicos publicados sobre sesgos de género, etnia o idioma en la model card; hereda los del modelo base Qwen4, cuyos detalles no están disponibles.
- Riesgo de alucinación no cuantificado; las cifras de benchmarks son autoinformadas por el autor y no auditadas.
- Idiomas: la etiqueta de idiomas figura como «no disponibles»; no se ha publicado lista explícita.
- Licencia Apache 2.0 permite uso comercial, pero el uso responsabilidad recae en el usuario; el autor se exime de responsabilidad legal por mal uso.
- En despliegue con vLLM conviene restringir la carga de medios remotos (`--allowed-media-domains ""`) para evitar SSRF por URLs internas.
- El repositorio tiene 208,3 GB; requiere almacenamiento y transferencia considerables.
- El autor recomienda `min_p=0.08` para evitar la cola de rechazo suprimida; si el motor no soporta min_p, usar `T=0.6, top_p=0.95, top_k=20`.

## Enlaces
- Hugging Face: https://huggingface.co/waves91/Qwen4-35B-A3B-OBLITERATED
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paper del modelo base: no disponible
- Blog del autor: no disponible
- Repositorio de OBLITERATUS: no disponible
- Demo: no disponible
