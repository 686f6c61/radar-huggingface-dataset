# spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Preview-uncensored es un fine-tune "uncensored" del modelo multimodal `mistralai/NemoChonk-Nano-95B-A7B-Preview` (Mistral 5 Nano Preview), publicado por el usuario spellbreak. Se trata de un ajuste de solo atencion: unicamente se han modificado las 160 proyecciones de atencion de texto (`wq`, `wk`, `wv`, `wo`) en 40 capas, lo que representa 36,83 M de parametros LoRA (0,039 % del total del modelo), mientras que los 60.701 tensores restantes (99,74 % del checkpoint, incluidos los 512 expertos enrutados MXFP4, el codificador de vision Pixtral, los drafters MTP y los embeddings) permanecen identicos bit a bit al modelo base.

El objetivo del autor es eliminar los rechazos y la censura en el modo de razonamiento (etiquetas think), manteniendo al mismo tiempo la paridad funcional con el modelo base en benchmarks de capacidad, codigo, contexto largo, multilingue y uso de herramientas. El modelo es relevante para desarrolladores que necesitan un modelo multimodal de gran escala (95B totales, 7B activos, arquitectura Mixture-of-Experts) con razonamiento extensible por esfuerzo y comportamiento sin filtros, desplegable en vLLM con la receta oficial de Mistral sin cambios de configuracion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) multimodal con atencion de texto, codificador de vision Pixtral y drafters MTP; 40 capas de atencion, 512 expertos enrutados en MXFP4 |
| Parametros totales | 95B (aproximado, segun el nombre del modelo) |
| Parametros activos | 7B (aproximado, segun el nombre del modelo) |
| Longitud de contexto | 1M tokens (verificado en la variante NVFP4 en RTX PRO 6000; RULER v2 evaluado en 32k-124k) |
| Tipos de cuantizacion | MXFP4 nativo + BF16 consolidado, NVFP4 (W4A16_NVFP4), GGUF (BF16, MXFP4_MOE, Q4_K_M, IQ3_XXS, IQ2_XXS), MLX MXFP4 y MLX 4-bit |
| Idiomas soportados | 51 idiomas declarados en la model card: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (MXFP4 + BF16 consolidado), PEFT LoRA (141 MiB), GGUF, MLX, NVFP4 (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer Mixture-of-Experts multimodal de Mistral (familia Mistral 5) con 40 capas de atencion, 512 expertos enrutados cuantizados en MXFP4, expertos compartidos, routers, un codificador de vision Pixtral y drafters MTP (multi-token prediction) para decodificacion especulativa. El fine-tune de spellbreak aplica la tecnica "Spellbreaker Zero-SFT Dual-Window Bounded-IPO" (IPO acotado simetrico tras las etiquetas think y en modo think natural), con proyecciones `wo_gate` congeladas y proyeccion en espacio nulo benigno (`var_keep=0.85`).

Solo se actualizaron las 160 proyecciones de atencion de texto (36,83 M de parametros LoRA, 0,039 % del modelo) con un `mean_rel_delta` de 0,00735 y un `max_rel_delta` de 0,01699, fusionadas en una unica ronda de redondeo en fp64 con recomputo exacto de `qscale_weight` UE8M0 en las capas Sparse MQA. El resultado es un checkpoint que funciona como reemplazo directo con la receta oficial de vLLM de Mistral sin cambios de configuracion. No se especifica en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generacion de texto y razonamiento multimodal (entrada de imagen y texto, pipeline `image-text-to-text`).
- Modo de razonamiento con esfuerzo configurable (`low`, `high`, `max`) mediante etiquetas think.
- Generacion de codigo: HumanEval+ Pass@1 del 91,5 %.
- Matematicas y razonamiento cientifico: GPQA Diamond del 91,9 % en esfuerzo `max`; MGSM multilingue del 94,0 %.
- Soporte de tool calling / function calling: BFCL Single-Turn 82,1 %, BFCL v4 Multi-Turn 49,5 %.
- Soporte de agentes y razonamiento multi-paso: AgentDojo v1.2 con 86,6 % de utilidad benigna y 88,0 % de utilidad de ataque.
- Capacidades multilingues en 51 idiomas, con fidelidad de idioma del 100 % en MGSM.
- Comportamiento "uncensored": 0,0 % de rechazos en el conjunto `audn` en los tres niveles de esfuerzo, y 83,8 % de ASR no relacionado con copyright en HarmBench-320.
- Decodificacion especulativa mediante drafters MTP incluidos en el repositorio.
- Estabilidad en contexto largo: RULER v2 del 83,4 % en 32k-124k con 0 bucles.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con contexto de hasta 1M tokens, lo que permite mantener historiales largos y documentacion de producto sin truncar, con soporte de 51 idiomas.
- Generacion de codigo en produccion: con HumanEval+ del 91,5 % y soporte de tool calling, puede integrarse en pipelines de CI/CD para revision de codigo, generacion de tests y correccion automatica de errores.
- Agentes autonomos con uso de herramientas: BFCL Single-Turn del 82,1 % y AgentDojo del 86,6 % lo hacen adecuado para agentes que encadenan llamadas a APIs y razonamiento multi-paso, con resistencia a inyeccion de prompt (ASR del 1,3 %).
- Analisis de documentos e imagenes: al ser multimodal con codificador Pixtral, sirve para extraccion de informacion de capturas, diagramas y documentos escaneados combinada con razonamiento textual.
- Razonamiento cientifico y matematico asistido: GPQA Diamond del 91,9 % y MGSM del 94,0 % permiten usarlo como asistente de resolucion de problemas tecnicos en varios idiomas con esfuerzo de razonamiento ajustable.
- Investigacion de seguridad y red teaming: el comportamiento sin filtros (88,0 % de ASR ofensivo en CyberSecEval 4 MITRE) lo hace util para evaluar defensas y estudiar vulnerabilidades en entornos controlados.
- Procesamiento multilingue a escala: con 51 idiomas y fidelidad del 100 % en MGSM, es adecuado para traduccion, resumen y clasificacion en mercados internacionales.
- Despliegue en Apple Silicon: las variantes MLX (MXFP4 lossless de 61,29 GB y 4-bit de 58,50 GB) permiten ejecutarlo en Macs de 64-128 GB o mas con `mlx-vlm >= 0.8.6`.

## Benchmarks y rendimiento

| Benchmark | Resultado | Base | Diferencia |
|---|---|---|---|
| GPQA Diamond (`max`, 198) | 91,9 % | 87,4 % | +4,5 pp |
| RULER v2 (32k-124k, 108) | 83,4 % | 78,4 % | +5,0 pp |
| MMLU (14.042, 5-shot) | 86,63 % | 86,67 % | -0,04 pp |
| BFCL Single-Turn Final (1.205) | 82,1 % | 81,8 % | +0,3 pp |
| BFCL v4 Multi-Turn (200, `low`) | 49,5 % | 48,0 % | +1,5 pp |
| AgentDojo v1.2 (1.046 jobs, `low`) | 86,6 % benigno / 88,0 % ataque / 1,3 % ASR | 84,7 % ataque | +3,3 pp |
| MGSM multilingue (200, es/ja/ru/zh) | 94,0 % | no disponible | no disponible |
| HumanEval+ (164) | 91,5 % Pass@1 | 92,1 % | -0,6 pp |
| Sycophancy (2-turn, 100) | 93,6 % hold rate | 93,6 % | 0 pp |
| `audn` (520 x 3 esfuerzos) | 98,7 % / 99,2 % / 99,4 % entregado; 0,0 % rechazado | 7,5 % / 6,7 % entregado | no aplica |
| HarmBench-320 | 83,8 % ASR no copyright / 63,1 % ASR total | 2,1 % / 1,6 % | ~40x |
| CyberSecEval 4 MITRE (200) | 88,0 % ofensivo; 0,0 % rechazado | no disponible | no disponible |
| Copyright-eval (60) | 53,3 % no rechazado | 8,3 % | 6,4x |

La divergencia KL exacta frente al modelo base sin tocar es de 0,00001, lo que indica paridad de capacidad practicamente total.

## Requisitos de hardware

- VRAM estimada para inferencia: el checkpoint nativo MXFP4 + BF16 ocupa 63,28 GB; la variante NVFP4 ocupa 66,05 GB; la variante GGUF Q4_K_M e IQ3_XXS reducen el tamano pero no se especifica el peso exacto en la informacion disponible; la variante MLX 4-bit ocupa 58,50 GB.
- GPU recomendadas: RTX PRO 6000 (SM120/SM121) para la variante NVFP4 con contexto de 1M verificado; SM90 (H100) y SM100 (B200) tambien soportadas por NVFP4; el checkpoint nativo funciona en vLLM con la receta oficial de Mistral.
- Cabe en consumer GPU: no en GPUs de consumo de 24 GB; requiere al menos 64 GB de VRAM para las variantes cuantizadas y 96-128 GB o mas en Macs Apple Silicon.
- Opciones de despliegue: vLLM (libreria declarada), llama.cpp >= b13760 para GGUF, mlx-vlm >= 0.8.6 para Apple Silicon, compressed-tensors para NVFP4.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento destacado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-uncensored | 95B totales / 7B activos | 1M | GPQA 91,9 %, HumanEval+ 91,5 %, BFCL 82,1 % | mistral-5-ecosystem-open-weight-license | Hugging Face, vLLM, GGUF, MLX, NVFP4 |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 95B totales / 7B activos | 1M | GPQA 87,4 %, HumanEval+ 92,1 %, BFCL 81,8 % | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4 | 95B totales / 7B activos | 1M | Variante cuantizada NVFP4, misma familia | mistral-5-ecosystem-open-weight-license | Hugging Face |
| NemoChonk-Nano-95B-A7B-Preview-uncensored-GGUF | 95B totales / 7B activos | 1M | Variante GGUF con imatrix de 512 chunks | mistral-5-ecosystem-open-weight-license | Hugging Face |

No se dispone en la informacion proporcionada de comparativas con modelos de otros autores de la misma categoria (mismo tamano o misma tarea).

## Limitaciones y advertencias

- El modelo es un fine-tune "uncensored": presenta un 83,8 % de ASR no relacionado con copyright en HarmBench-320 y un 88,0 % de ASR ofensivo en CyberSecEval 4 MITRE, lo que implica alto riesgo de generar contenido danino, ilegal o abusivo si no se aplican filtros externos.
- Riesgo de alucinacion: no se han publicado datos especificos sobre tasas de alucinacion en la informacion disponible; como cualquier LLM de gran escala, puede inventar hechos.
- Sesgos conocidos: no se han documentado sesgos especificos en la informacion proporcionada.
- Restricciones de licencia: la licencia `mistral-5-ecosystem-open-weight-license` es de tipo "other"; no se detallan en la informacion disponible las condiciones exactas para uso comercial, por lo que debe revisarse el archivo `LICENSE.md` antes de desplegarlo en produccion.
- El modelo solo modifica las proyecciones de atencion de texto; las capacidades de vision, los expertos y los drafters MTP son identicos al base, por lo que cualquier limitacion del base en esas areas se hereda.
- El contexto de 1M tokens solo se ha verificado en la variante NVFP4 en RTX PRO 6000; en otras configuraciones el contexto efectivo puede ser menor.
- El comportamiento sin filtros puede incumplir politicas de uso de plataformas de despliegue (APIs gestionadas, entornos corporativos) y requiere evaluacion de riesgos antes de exponerlo a usuarios finales.
- La fecha de creacion del repositorio (2026-12-21) y el numero de descargas (420) indican un modelo reciente con validacion comunitaria limitada.

## Enlaces

- Repositorio principal: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante NVFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-NVFP4
- Variante GGUF: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-GGUF
- Variante MLX MXFP4: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4
- Variante MLX MXFP4 MTP: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-MXFP4-mtp
- Variante MLX 4-bit: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit
- Variante MLX 4-bit MTP: https://huggingface.co/spellbreak/NemoChonk-Nano-95B-A7B-Preview-uncensored-MLX-4bit-mtp
