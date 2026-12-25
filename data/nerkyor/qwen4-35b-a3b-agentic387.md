# nerkyor/Qwen4-35B-A3B-Agentic387

## Resumen
`Qwen4-35B-A3B-Agentic387` es un modelo multimodal de tipo image-text-to-text publicado por el usuario `nerkyor`, construido como post-entrenamiento sobre el modelo oficial `Qwen/Qwen4-35B-A3B` de Alibaba Qwen. El checkpoint principal, denominado `STEP9`, está afinado para razonamiento multimodal y orquestación de agentes, e incluye decodificación especulativa nativa mediante una cabeza MTP integrada. El repositorio consolida todos los pesos y cuantizaciones en un único lugar, con formatos BF16, FP8, INT8 (W8A8 y W8A16), basalt (NVFP4 para SM120), strata, Radiance, GGUF, MLX y NInfer.

La arquitectura es un MoE disperso de 40 capas, con 35,04B de parámetros en el tronco (combinación de GDN y QSA, sin capas de atención completa) y 256 expertos enrutados con top-8. Los metadatos del Hub informan de 56.376.690.560 parámetros almacenados, desglosados según la model card en ~35B de tronco, 20,48B de tabla estática PLE de lookup N-gram, 0,88B de cabeza MTP y 0,45B de torre de visión. Solo se activan aproximadamente 3B parámetros por token, lo que permite velocidades de decodificación muy altas (543,4 tok/s en NVFP4 basalt single-stream) con un consumo de memoria reducido.

El modelo resulta relevante ahora porque combina razonamiento científico y de sentido común (GPQA 176/198, MMLU 453/500 según la model card), generación de código (LiveCodeBench 82/100) y despliegue en GPUs de consumo con formatos cuantizados como GGUF (24,87 GiB en UD-IQ3_XXS) o MLX, bajo licencia Apache 2.0 y con solo inglés y chino como idiomas soportados.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso (10 bloques de 3 GDN + 1 QSA, sin atención completa), con tabla PLE estática y torre de visión |
| Parametros totales | 56.376.690.560 (metadatos Hub); ~35,04B tronco + 20,48B PLE + 0,88B MTP + 0,45B visión |
| Parametros activos | ~3B por token (256 expertos enrutados, top-8) |
| Longitud de contexto | 102.400 tokens (ventana configurada en la evaluación de paridad) |
| Tipos de cuantizacion | BF16, FP8, INT8 (W8A8 y W8A16), NVFP4 (basalt), q4_lite (strata), W4NL64-mtp (Radiance), GGUF (UD-IQ3_XXS entre otras), MLX cuantizado, NInfer NVFP4 |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, MLX, cuantizaciones propietarias (.basalt, .rad, .ninfer) |

## Arquitectura y entrenamiento
El tronco del modelo es un MoE disperso de 40 capas organizadas en 10 bloques que alternan 3 capas GDN (recurrencia lineal de estado fijo) y 1 capa QSA, sin capas de atención completa tradicional. Esto reduce el coste de cómputo y memoria a largo contexto, pero implica que el modelo depende de un mecanismo recurrente de estado fijo en lugar de atención cuadrática. La tabla PLE (lookup table de N-gramas en capa 2) añade 20,48B de parámetros estáticos que solo consultan, no calculan. Las cabezas MTP (0,88B) permiten decodificación especulativa integrada, y la torre de visión (0,45B) habilita entrada multimodalimage-text-to-text.

El post-entrenamiento se realizó con SFT seguido de RLOO (reinforcement learning con leave-one-out) según los tags de la model card. No se indica el número de tokens de entrenamiento ni la composición del dataset. La evaluación de paridad reportada (`STEP9`) usa `reasoning_effort=xhigh`, temperatura 1.0, top_p 0.95, top_k 20, seed 20260519, contexto 102.400 y un máximo de generación de 94.208 tokens. El rendimiento alcanzado en evaluación incluye GPQA 176/198 (88,89%), MMLU 453/500 (90,60%) y LiveCodeBench 82/100 (82,00%), para una media macro de 87,16% en tres suites de igual peso, y un total de 711/798 (89,10%). Con AIME añadido (28/30), el total asciende a 739/828 (89,25%).

## Capacidades
- Generación de texto y razonamiento científico (GPQA), sentido común (MMLU) y código (LiveCodeBench).
- Razonamiento multimodal: entrada de imagen y texto con torre de visión dedicada.
- Agentes y razonamiento multi-paso orientado a orquestación de herramientas y RAG.
- Decodificación especulativa nativa vía cabeza MTP integrada en los GGUF (`--spec-type draft-mtp`).
- Soporte de cuantización amplio (BF16, FP8, INT8, NVFP4, GGUF, MLX) para distintos motores.
- Idiomas inglés y chino.
- Modo de razonamiento conjurable con `reasoning_effort`.

## Casos de uso
- Orquestación de agentes multi-paso: el modelo está afinado como "Agentic" con herramientas y RAG; los 102.400 tokens de contexto permiten mantener historiales largos de herramientas y documentos sin recortes frecuentes.
- Síntesis de documentos y RAG profundo: la combinación de contexto largo y baja latencia (543,4 tok/s en NVFP4 basalt single-stream) permite iterar numerosas consultas en pocos segundos.
- Razonamiento científico asistido: GPQA 176/198 lo hace adecuado para apoyo en respuesta a preguntas técnicas de posgrado, generando razonamiento detallado con `reasoning_effort=xhigh`.
- Generación de código en producción: LiveCodeBench 82/100 y soporte de tool calling permiten integrarlo en pipelines de CI/CD para autocompletado, generación de tests y revisión de parches, aunque la model card recomienda no usarlo como modelo principal para código competitivo o multifile pesado.
- Despliegue en GPUs de consumo: el GGUF UD-IQ3_XXS (24,87 GiB, 3,787 bpw) permite ejecutar en GPUs de 16–24 GB con llama.cpp a 241–246 tok/s single-stream.
- Atención al cliente y soporte conversacional: el contexto de 102.400 tokens y la baja latencia soportan conversaciones multi-turno largas con historial extenso.
- Despliegue en Apple Silicon: los formatos MLX y el GGUF con MTP permiten ejecución local en Macs con memoria unificada, con cuantizaciones tan pequeñas como 16,82 GiB sin PLE.

## Benchmarks y rendimiento
Los datos provienen de la model card; se reportan bajo protocolo de paridad estricto (`seed=20260519`, `reasoning_effort=xhigh`, contexto 102.400, margen de generación 94.208, juez `grade_v2`).

| Suite | Resultado (`STEP9` / BF16) | Notas |
|---|---|---|
| GPQA (198) | 176/198 (88,89%) | Tie cuantizado en 175/198 para basalt/NVFP4 y NInfer v4 |
| MMLU (500) | 453/500 (90,60%) | — |
| LiveCodeBench (100) | 82/100 (82,00%) | Mejor cuantizado en strata q4_lite con 84/100 |
| Total 798 | 711/798 (89,10%) | — |
| Total 828 (con AIME 28/30) | 739/828 (89,25%) | — |
| Media macro 3 suites | 87,16% | +2,61 pp sobre el base oficial (84,55%) |

Matriz de cuantizaciones citada en la model card: `Basalt/NVFP4` obtiene 705/798 y 543,4 tok/s single-stream en 21,46 GiB; `Strata/q4_lite` obtiene 705/798, 86,89% de macro offline y LCB 84/100; `NVFP4-NInfer v4` alcanza 703/798 y `v1` logra 4.719,8 tok/s en batch C=64; `GGUF/UD-IQ3_XXS` obtiene 690/798 en 24,87 GiB.

## Requisitos de hardware
- VRAM estimada para inferencia: GGUF UD-IQ3_XXS ≈ 14,14 GiB de pesos en GPU (24,87 GiB en disco, 3,787 bpw); basalt NVFP4 ≈ 21,46 GiB; MLX oQ3e-mtp-24GB ≈ 16,82 GiB sin PLE.
- GPU recomendadas: RTX PRO 6000 96G SM120 (referencia de paridad de la model card), GPUs Blackwell SM120 para NVFP4 basalt; GPUs AMD RDNA3/RDNA4/CDNA para Radiance; GPUs NVIDIA consumer de 16–24 GB para GGUF con llama.cpp.
- Cabe en GPU de consumo: sí, en GPUs de 16–24 GB mediante GGUF cuantizado (UD-IQ3_XXS) y MLX en Apple Silicon.
- Opciones de despliegue: vLLM/TGI no mencionados explícitamente en la información disponible; se citan llama.cpp (con `--spec-type draft-mtp`), MLX, NInfer, Basalt, Strata, Radiance y `transformers`.
- Latencia y throughput estimados: 543,4 tok/s single-stream en NVFP4 basalt (21,46 GiB); 4.719,8 tok/s en batch C=64 con NVFP4-NInfer v1; 241–246 tok/s single-stream en GPUs consumer de 16–24 GB vía llama.cpp; 503,7 tok/s single-stream en Blackwell GPU según la model card.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-Agentic387 | 56,4B totales / ~3B activos | 102.400 | GPQA 176/198 · MMLU 453/500 · LCB 82/100 | Apache 2.0 | HF, ModelScope |
| Qwen/Qwen4-35B-A3B (base) | ~56,85B totales | no disponible en la información | Media macro 84,55% (per la model card) | Apache 2.0 | HF oficial |
| Qwen3.8-27B-Coder390 (autor) | 27B denso | no disponible en la información | No comparable en esta información (referencia del autor para código pesado) | no disponible | HF (nerkyor) |
| Otros MoE de 30–40B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias
- La model card desaconseja explícitamente usar Qwen4-35B-A3B como modelo principal de código pesado (competición o multifile): solo activa ~3B parámetros por token y 30 de sus 40 capas usan recurrencia lineal GDN sin capas de atención completa.
- Solo inglés y chino; sin garantías para español u otros idiomas.
- Riesgo de alucinación inherente a modelos post-entrenados con RL; no hay datos públicos sobre tasas de alucinación.
- La tabla PLE (20,48B parámetros) es estática y solo consulta; el tamaño real de almacenamiento es ~56B parámetros, no 35B.
- El protocolo de evaluación usa un juez propio (`grade_v2`); resultados competitivos no son directamente comparables con suites estándar publicadas.
- Las cuantizaciones extremas (UD-IQ3_XXS) degradan el rendimiento (690/798 frente a 711/798 en BF16).
- Modelo publicado por un usuario individual (`nerkyor`) sobre un base oficial; conviene validar en producción la reproducibilidad de las cuantizaciones y los motores propietarios (basalt, strata, radiance, ninfer).
- El repo ocupa 652,6 GB, lo que puede complicar el despliegue si no se hace uso selectivo de los subdirectorios.

## Enlaces
- Hugging Face: https://huggingface.co/nerkyor/Qwen4-35B-A3B-Agentic387
- ModelScope: https://modelscope.cn/models/Merkyor/Qwen4-35B-A3B-Agentic387
- Modelo base oficial: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo previo del autor (Coder390): https://huggingface.co/nerkyor/Qwen3.8-27B-Coder390-EfficientThink-Opus5.5-GPT6Astra-Grok4.7-DSV4Pro-K3-SFT-RLOO-MTP-DFlash2
