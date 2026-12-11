# saimcodes/Inkling-2-Mini-LA-REAP-64E

## Resumen

Inkling-2-Mini-LA-REAP-64E es un checkpoint podado del modelo multimodal thinkingmachines/Inkling-2-Mini, publicado por Muhammad Saim (saimcodes) bajo licencia Apache-2.0. Se trata de una variante de compresión que reduce de forma uniforme los expertos enrutados de 128 a 64 por capa (50% de esparsidad de expertos), manteniendo un total de aproximadamente 14.150 millones de parámetros. El modelo conserva la precisión nativa de almacenamiento NVFP4/MXFP8, la compatibilidad con el proyector de visión y el drafter especulativo DSpark (mtp.safetensors).

La técnica empleada, denominada Loop-Aware REAP (LA-REAP), se describe en un preprint de Zenodo y combina poda de expertos estratificada por pasada con destilación de escalas de bloque GGUF anclada en L2. El modelo base es un transformer con bucles (looped transformer) de tipo mezcla de expertos (MoE) y capacidad multimodal image-text-to-text. El resultado es un modelo que cabe en GPUs de consumo de 12 GB en cuantización de 4 bits, manteniendo un rendimiento razonable en tareas de razonamiento, código y comprensión visual.

Es relevante ahora porque demuestra que la poda agresiva de expertos en arquitecturas MoE con bucles puede preservar gran parte de las capacidades del modelo original a una fracción del coste de memoria, con telemetría detallada en hardware de consumo (RTX 3060 12 GB) y soporte para despliegue vía llama.cpp y llama-server.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con transformer con bucles (looped transformer) y capacidad multimodal |
| Parámetros totales | 14.154.512.936 (~14,15B) |
| Parámetros activos | no disponible |
| Longitud de contexto | hasta 64K (probado en telemetría: 4K, 16K, 32K, 64K) |
| Tipos de cuantización | NVFP4, MXFP8 (precisión nativa); GGUF LA-Q4_Mix, IQ4_XS; 8-bit (modelopt) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers); GGUF disponible en repo separado |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de mezcla de expertos con transformer con bucles, donde cada capa contiene 128 expertos enrutados en el checkpoint original. La variante LA-REAP reduce este número a 64 expertos por capa mediante una poda uniforme (50% de esparsidad) que estratifica la selección de expertos por pasada del bucle, en lugar de aplicar un criterio de frecuencia o de masa agregada. Según las ablaciones publicadas, la variante la_reap_hybrid_64e alcanza un KLD medio de 0,5260 y una concordancia top-1 del 73,41%, frente a 1,0628 y 70,27% de la poda por frecuencia simple.

El proceso incluye además una destilación de escalas de bloque GGUF anclada en L2, que permite generar cuantizaciones de 4 bits (LA-Q4_Mix) con pérdida de fidelidad reducida. Se preserva la precisión nativa NVFP4/MXFP8, el proyector de visión (mmproj) y el drafter especulativo DSpark para decodificación especulativa. No se dispone de información sobre el número total de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 64K tokens.
- Razonamiento y respuesta a preguntas (ARC-Challenge 84,8%, HellaSwag 56,5%).
- Razonamiento matemático (GSM8K 88,3% en configuración LA-Q4_Mix con reasoning_effort=low).
- Generación de código (HumanEval 44,0% con tests unitarios de Python ejecutados).
- Comprensión de imágenes (image-text-to-text) mediante proyector de visión compatible.
- Localización de elementos de interfaz (UI grounding) mediante Set-of-Marks, con 5/5 aciertos en pruebas con Playwright.
- Decodificación especulativa DSpark con tasas de aceptación del 45-55% según configuración.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente, aunque el UI grounding sugiere uso en pipelines de automatización.
- Capacidades multilingües: no disponible.

## Casos de uso

- Automatización de pruebas de interfaz: el modelo puede localizar elementos en capturas de pantalla mediante Set-of-Marks y generar acciones para Playwright, con 5/5 aciertos en las pruebas publicadas sobre RTX 3060 12 GB (15,48 s/paso). Es adecuado porque combina visión y razonamiento sobre coordenadas calibradas.
- Asistente conversacional local: con 64K de contexto y 46,4 tok/s en 4K sobre RTX 3060, puede gestionar conversaciones multi-turno en hardware de consumo sin depender de la nube.
- Generación de código en entornos con recursos limitados: HumanEval de 44,0% y decodificación a 48,7 tok/s en IQ4_XS permiten integrarlo en editores o pipelines de CI/CD locales para autocompletado y generación de tests.
- Razonamiento matemático y resolución de problemas: GSM8K de 88,3% con configuración de bajo esfuerzo de razonamiento lo hace viable para tutores o asistentes educativos en local.
- Prototipado de agentes multimodales: la combinación de visión, contexto largo y decodificación especulativa DSpark permite construir agentes que interpretan pantallas y ejecutan acciones en entornos de escritorio.
- Investigación en compresión de modelos: el checkpoint y su toolkit (inkling-prune) sirven como referencia reproducible para estudiar poda de expertos en arquitecturas MoE con bucles.
- Despliegue en servidores de gama baja: con 7,74 GB en IQ4_XS y pico de 9,5-10,3 GB de VRAM, cabe en GPUs de 12 GB y permite servir inferencia con llama-server a 48,7 tok/s.

## Benchmarks y rendimiento

| Benchmark | Puntuación | Notas |
|---|---|---|
| ARC-Challenge (250) | 84,8% | vs 95,2% del 128E sin podar |
| HellaSwag (200) | 56,5% | vs 64,0% del 128E sin podar |
| MMLU-Pro (200) | 19,0% | vs 36,5% del 128E sin podar |
| GSM8K (60) | 88,3% | LA-Q4_Mix GGUF, reasoning_effort=low |
| HumanEval (50) | 44,0% | LA-Q4_Mix GGUF, tests unitarios de Python ejecutados |
| Playwright UI Grounding (Set-of-Marks) | 5/5 (100%) | RTX 3060 12 GB + mmproj-F16 + DSpark, 15,48 s/paso |
| Playwright UI Grounding (coordenadas crudas) | 0/5 (0%) | Regresión de píxeles sin calibrar, 20,02 s/paso |

| Variante de poda | KLD medio ↓ | Concordancia top-1 ↑ | PPL WikiText-2 ↓ |
|---|---|---|---|
| freq_only_64e | 1,0628 | 70,27% | 13,15 |
| pooled_reap_mean_64e | 0,7337 | 66,62% | 14,82 |
| pooled_reap_mass_64e | 0,5793 | 72,47% | 12,94 |
| la_reap_mean_64e | 0,7108 | 67,75% | 14,69 |
| la_reap_mass_64e | 0,5484 | 72,79% | 12,93 |
| la_reap_hybrid_64e | 0,5260 | 73,41% | 12,93 |
| la_reap_max_only_64e | 0,5768 | 72,36% | 13,07 |
| la_reap_hybrid_64e_tier0_disk | 0,5255 | 73,36% | 12,94 |
| LA-REAP-64E-tier1_1epoch_step40_disk | 0,5193 | 73,46% | 12,88 |

## Requisitos de hardware

- VRAM estimada: 7,74 GB en IQ4_XS; pico de 9,5-10,3 GB en RTX 3060 12 GB según contexto (4K-32K); hasta 11,55 GB en LA-Q4_Mix a 64K.
- GPU recomendadas: RTX 3060 12 GB (probada), RTX 4090, A100, H100 para mayor throughput.
- Cabe en GPU de consumo: sí, en RTX 3060 12 GB con cuantización IQ4_XS o LA-Q4_Mix; requiere 16 GB de RAM de sistema.
- Opciones de despliegue: llama.cpp, llama-server (con mmproj y DSpark), transformers; vLLM, Ollama y TGI no confirmados en la información disponible.
- Latencia y throughput: 46,4 tok/s en LA-Q4_Mix a 4K; 48,7 tok/s en IQ4_XS a 16K sin drafter; 50,9 tok/s con DSpark draft_max_2 (55,3% de aceptación); 33,3 tok/s a 64K en LA-Q4_Mix.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | MMLU-Pro | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Inkling-2-Mini-LA-REAP-64E | ~14,15B | 64K | 19,0% | Apache-2.0 | Hugging Face |
| Inkling-2-Mini (128E sin podar) | no disponible | no disponible | 36,5% | Apache-2.0 | Hugging Face |
| Unpruned 128E UD-Q4_K_XL | no disponible | no disponible | no disponible | Apache-2.0 | GGUF (17,63 GB) |
| Unpruned 128E UD-IQ2_XXS | no disponible | no disponible | no disponible | Apache-2.0 | GGUF (8,49 GB) |

## Limitaciones y advertencias

- La poda de expertos degrada capacidades de razonamiento: MMLU-Pro cae de 36,5% a 19,0% y HellaSwag de 64,0% a 56,5% respecto al modelo sin podar.
- El UI grounding con coordenadas crudas falla completamente (0/5); es necesario usar Set-of-Marks.
- Riesgo de alucinación inherente a modelos de lenguaje; no se han publicado evaluaciones específicas de sesgo.
- Idiomas soportados no documentados; no se garantiza un rendimiento multilingüe equilibrado.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base y los datos de entrenamiento pueden tener restricciones adicionales no detalladas.
- El checkpoint conserva precisión NVFP4/MXFP8; la conversión a otros formatos puede alterar el rendimiento observado.
- El rendimiento en producción depende de la configuración de llama-server, el número de slots (-np 1) y el uso de DSpark; los valores de throughput son específicos de RTX 3060 12 GB.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Variante Coder: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder
- GGUF de la variante Coder: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-Coder-GGUF
- GGUF + Vision + DSpark: https://huggingface.co/saimcodes/Inkling-2-Mini-LA-REAP-64E-GGUF
- Toolkit de reproducción: https://github.com/saim-x/inkling-prune
- Paper (Zenodo): https://doi.org/10.5281/zenodo.25058774
- PDF del paper: https://github.com/saim-x/inkling-prune/blob/main/paper/saim2026_loop_aware_moe_compression.pdf
- ORCID del autor: https://orcid.org/0009-0002-0077-6012
- X del autor: https://x.com/saimcodes
