# Private-AI-US/Inkling-2-Mini-Abliterated-ShortThink-GGUF

## Resumen

Inkling-2-Mini Abliterated & Short-Thinking (GGUF) es una redistribución cuantizada y post-procesada del modelo base thinkingmachines/Inkling-2-Mini, publicada por Private-AI-US. El modelo original, desarrollado por Thinking Machines Lab, es un Mixture of Experts (MoE) de 26.400 millones de parámetros con 128 expertos enrutados, 24 capas físicas y un mecanismo de bucle en el tronco central que produce 48 pasadas lógicas. Esta versión aplica tres etapas de post-procesamiento sobre los pesos FP16 dequantizados: abliteración quirúrgica de rechazos, un LoRA SimPO para reducir la verbosidad del razonamiento, y una cuantización mixta GSQ-RCO.

El resultado es un modelo "uncensored" que reduce la tasa de rechazos a 0/12 en inglés y chino, acorta la longitud del razonamiento un 56,6% y los tokens totales de finalización un 49,0% (1,80× más rápido de extremo a extremo), sin pérdida de precisión reportada. Los 128 expertos MoE enrutados (93% de los parámetros) permanecen intactos respecto al modelo base.

La relevancia de esta ficha radica en que ofrece builds GGUF listos para llama.cpp con un rango de cuantizaciones que van de 2,75 a 3,50 bpw, permitiendo ejecutar un MoE de 26B en GPUs de consumo de 10-16 GB de VRAM, algo imposible con los pesos FP16 originales. La licencia Apache 2.0 facilita su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle en tronco central (24 capas físicas, 3× looping = 48 pasadas lógicas), 128 expertos enrutados |
| Parametros totales | 26.070.385.152 (26,4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GSQ-RCO IQ3_S (3,50 bpw), GSQ-RCO IQ2_S (2,75 bpw), UD-Q4_K_XL (expertos NVFP4 nativos + atención Q8_0), draft Q8_0, mmproj BF16 |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un MoE con 128 expertos enrutados y una arquitectura de bucle: 24 capas físicas que se recorren tres veces en el tronco central, dando 48 pasadas lógicas. Los expertos MoE enrutados representan el 93% de los parámetros y están cuantizados a 1,5-3,0 bits en los builds GSQ-RCO, preservando los pesos optimizados con Gumbel-Softmax por ISTA-DASLab en clúster H200. El post-procesamiento de Private-AI-US actúa solo sobre las 120 matrices de atención modificadas y los 288 proyectores densos de atención y puertas de mensaje del bucle (17,0M parámetros entrenables, 0,0644% del total).

El entrenamiento del LoRA SimPO se realizó on-policy con pares de preferencia (elegido con media de 141 caracteres de razonamiento frente a rechazado con 1.838 caracteres) en inglés, chino y matemáticas, usando SimPO con beta=2,0, gamma=0,5 y sft_weight=0,1. El merge se hizo a escala 3,0 con un cambio relativo medio de pesos del 0,285%. La abliteración aplica una proyección ortogonal de rango 1 sobre 18 matrices de salida de atención (layers 4 a 21, attn.wo_ud), con un KL de primer token de 0,055. La cuantización usa el cuantizador ponderado por importancia de llama.cpp (imatrix recalibrada sobre el modelo FP16 fusionado), manteniendo los 144 controladores de bucle en F32 y los 24 sesgos de posición relativa en BF16 sin pérdida.

## Capacidades

- Generación de texto conversacional en inglés, chino y multilingüe.
- Razonamiento con modo "short-thinking": el LoRA SimPO reduce la verbosidad del razonamiento un 56,6% manteniendo la precisión.
- Capacidades de código y matemáticas preservadas tras la abliteración (4/4 tareas EN+ZH intactas según la model card).
- Sin rechazos: tasa de rechazo 0/12 en inglés y chino tras la abliteración.
- Soporte de tool calling y agentes multi-turno (la model card remite a la V2 para mejoras específicas en tool calling estilo Claude Code/Codex).
- Decodificación especulativa mediante draft models (dspark Q8_0/BF16, DFlash2) y multi-token prediction (MTP).
- Capacidades de visión mediante el proyector multimodal mmproj BF16 (heredado del modelo base, sin modificar).
- Compatible con endpoints (tag endpoints_compatible).

## Casos de uso

- Despliegue en GPU de consumo: el build IQ3_S (11,43 GB, ~10,50 GB VRAM) cabe en una RTX 4080 de 16 GB o Tesla P100 16GB, permitiendo ejecutar un MoE de 26B en hardware asequible con llama.cpp b12611+.
- Contextos largos con presupuesto de VRAM ajustado: el build IQ2_S (8,98 GB, ~8,05 GB VRAM) libera espacio para caché KV en GPUs de 10-12 GB, útil para conversaciones multi-turno extensas.
- Generación de código sin filtros: la abliteración elimina rechazos innecesarios, adecuado para pipelines de generación de código donde el modelo base pudiera negarse a completar tareas legítimas.
- Razonamiento eficiente en latencia: el modo short-thinking reduce tokens de completion un 49% (1,80× más rápido), apropiado para agentes que necesitan respuestas rápidas en bucles de tool calling.
- Atención al cliente multilingüe: soporte de inglés y chino con contexto conversacional, desplegable vía Ollama o LM Studio sobre el build IQ3_S.
- Procesamiento multimodal: con el mmproj BF16 (642 MB) se añade visión al modelo para tareas de descripción de imágenes o extracción de información visual en documentos.
- Aceleración con decodificación especulativa: usar el draft dspark Q8_0 (404 MB) con `-md` y `-ngld 99` en llama.cpp b12720+ para aumentar el throughput sin reentrenar nada.
- Investigación sobre alineación y censura: la abliteración quirúrgica documentada (KL 0,055, cambio de pesos 0,285%) sirve como caso de estudio reproducible de modificación mínima de comportamiento.

## Benchmarks y rendimiento

| Metrica | Resultado reportado |
|---|---|
| Tasa de rechazo EN+ZH | 0/12 (frente a rechazos del base) |
| KL de primer token tras abliteración | 0,055 |
| Tareas de código y matemáticas EN+ZH | 4/4 intactas |
| Reducción de verbosidad de razonamiento | −56,6% |
| Reducción de tokens de completion | −49,0% |
| Aceleración extremo a extremo | 1,80× |
| Cambio relativo medio de pesos (LoRA merge) | 0,285% |
| Throughput en AMD MI50 (gfx906), UD-Q4_K_XL | ~65-80 tok/s |
| Throughput en Tesla P100 16GB, IQ3_S + DFlash2 | ~55 tok/s (verificado) |
| Recuperación de expertos (IQ3_S) | 99,2% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~10,50 GB (IQ3_S), ~8,05 GB (IQ2_S), ~17,6 GB (UD-Q4_K_XL), ~0,4 GB (draft Q8_0), ~0,64 GB (mmproj BF16). En IQ3_S e IQ2_S, `token_embd.weight` (0,93 GB, BF16) reside en RAM del sistema y no consume VRAM.
- GPUs recomendadas: RTX 4080 16GB y Tesla P100 16GB para IQ3_S; GPUs de 10-12 GB para IQ2_S; AMD MI50 32GB o GPUs de 24GB+ para UD-Q4_K_XL con expertos NVFP4.
- Cabe en GPU de consumo: sí, en RTX 4080 16GB (IQ3_S) y en GPUs de 10-12 GB (IQ2_S).
- Opciones de despliegue: llama.cpp upstream b12611+ (recomendado), b12720+ para draft especulativo, Ollama, LM Studio, builds con soporte NVFP4 (`maya-ik2`), `strata-poly` y `strata-vision`.
- Latencia y throughput: ~65-80 tok/s en AMD MI50 con UD-Q4_K_XL; ~55 tok/s en Tesla P100 16GB con IQ3_S + DFlash2. Para otras configuraciones, no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini Abliterated ShortThink (este) | 26,4B (MoE) | no disponible | Apache 2.0 | GGUF | Sin rechazos, short-thinking, builds 2,75-3,50 bpw |
| thinkingmachines/Inkling-2-Mini (base) | 26,4B (MoE) | no disponible | Apache 2.0 | safetensors | Modelo original con rechazos y razonamiento verboso |
| ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF | 26,4B (MoE) | no disponible | Apache 2.0 | GGUF | Cuantización GSQ-RCO sin abliteración ni short-thinking |
| Private-AI-US/Inkling-2-Mini-Abliterated-ShortThink-V2-CodingAgent-GGUF | 26,4B (MoE) | no disponible | Apache 2.0 | GGUF | +10 pp tool calling, 93,3% Python Pass@1, −68% thinking |

## Limitaciones y advertencias

- La abliteración elimina rechazos por diseño: el modelo puede generar contenido que el base rechazaría, lo que exige filtrado externo en producción.
- Riesgo de alucinación no cuantificado en la información disponible; el acortamiento del razonamiento (−56,6%) podría reducir la profundidad de verificación en tareas complejas.
- El contexto máximo no se documenta en la información proporcionada; verificar en la model card del base antes de planificar ventanas largas.
- Idiomas limitados a inglés, chino y multilingüe genérico; el rendimiento en castellano no está verificado.
- Los builds IQ2_S (2,75 bpw) y los expertos a 1,5-3,0 bits implican pérdida de precisión; la recuperación de expertos reportada es del 99,2% solo para IQ3_S.
- Requiere versiones específicas de llama.cpp (b12611+ para IQ3_S/IQ2_S, b12720+ para draft); versiones antiguas pueden fallar al cargar los tensores GSQ-RCO.
- La model card remite a la V2 para tool calling y agentes; la V1 no incorpora esas mejoras.
- Aunque la licencia es Apache 2.0, el uso comercial de un modelo abliterated puede conllevar obligaciones de moderación según la jurisdicción.

## Enlaces

- Hugging Face: https://huggingface.co/Private-AI-US/Inkling-2-Mini-Abliterated-ShortThink-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Versión V2 CodingAgent: https://huggingface.co/Private-AI-US/Inkling-2-Mini-Abliterated-ShortThink-V2-CodingAgent-GGUF
- Cuantizaciones GSQ-RCO de ISTA-DASLab: https://huggingface.co/ISTA-DASLab/Inkling-2-Mini-GSQ-RCO-GGUF
- Sitio del autor: https://private-ai.us
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Papers referenciados (arXiv): arxiv:2604.18556, arxiv:2605.00649
