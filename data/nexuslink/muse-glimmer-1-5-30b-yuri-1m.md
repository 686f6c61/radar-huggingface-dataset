# nexuslink/Muse-Glimmer-1.5-30B-YURI-1M

## Resumen

Muse Glimmer 1.5 30B YURI 1M es un modelo de lenguaje denso de aproximadamente 27.850 millones de parámetros, publicado por el usuario nexuslink en Hugging Face bajo licencia Apache 2.0. Se distribuye exclusivamente en formato GGUF cuantizado, con cinco niveles de cuantización autocontenidos (IQ2_XS, IQ3_XXS, IQ4_XS y variantes) y un proyector de visión `mmproj-Q8_0`, orientado a inferencia local en GPUs de consumo de 11 a 24 GB de VRAM.

El modelo parte de la familia Muse Glimmer 1.5 y ha sido modificado mediante técnicas de abliteración post-norm y control vectors (RCO, YURI v2) para eliminar rechazos y comportamientos de evitación blanda. Su rasgo más destacado es el soporte de contexto de 1.048.576 tokens (1M) en VRAM pura sobre una RTX 3090, gracias a kernels CUDA propios para `sm_86` (KVQSA v2, DFlash-2, Engram) y a un modo de razonamiento eficiente con presupuesto de tokens configurable.

Es relevante ahora porque demuestra que un modelo denso de 30B puede mantener contexto de 1M tokens y decodificación especulativa en hardware consumer, con throughput superior a 100 tok/s en generación y más de 1.000 tok/s en prefill, algo reservado hasta hace poco a despliegues de datacenter.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (no MoE), con atención global INT8 nativa y kernels CUDA propios para `sm_86` |
| Parámetros totales | 27.854.794.240 (según metadatos del Hub) |
| Parámetros activos | no aplica (modelo denso) |
| Longitud de contexto | 1.048.576 tokens (1M), verificado con recuperación exacta en 64K, 256K, 512K y 1M |
| Tipos de cuantización | GGUF: IQ2_XS, IQ3_XXS, IQ4_XS (y otros niveles publicados); KV cache en int8; drafter DFlash-2 en Q4_K |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con `mmproj-Q8_0` para visión y `dflash-Q4_K` para decodificación especulativa) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 27.850 millones de parámetros, no un MoE. La model card no documenta el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esos datos no están disponibles. Lo que sí se documenta son las modificaciones de inferencia y alineación aplicadas por el autor: abliteración post-norm, control vectors RCO (YURI v2, capas 26:42 y `--cvec-layers 27:47`) y cinco GGUFs autocontenidos que funcionan sin flags de control vector.

Las innovaciones técnicas destacables son de infraestructura de inferencia más que de entrenamiento:

- **KVQSA v2**: gestión de KV cache que permite mantener 1M de contexto en 14,34 GiB de VRAM con IQ2_XS, o 15,96 GiB con IQ3_XXS.
- **DFlash-2**: decodificación especulativa sin pérdida con un drafter Q4_K, con velocidades de 82,9 a 121,8 tok/s según configuración y temperatura.
- **PinnedSessionPool**: aparcado y restauración de sesiones en RAM del host (hasta 4 sesiones, 12.288 MiB), con 123,56 ms de park y 8,20 ms de restore para 32K tokens, frente a 23,57 s de prefill en frío.
- **Engram (WMMA Layer-1)**: capa de memoria externa integrada en los kernels.
- **Thinking eficiente `xhigh`**: acepta `reasoning_budget_tokens` (OpenAI) y `thinking.budget_tokens` (Anthropic), con reserva garantizada para la respuesta final y un pase de cierre que preserva el prefijo KV.

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1M tokens.
- Razonamiento con modo thinking configurable (`--effort high`, presupuesto de tokens).
- Generación y edición de código: HumanEval+ 93,9%, LiveCodeBench 90,0%, parches SWE 9/10.
- Matemáticas: MATH-500 90,0%, AIME 2025 4/5.
- Visión: soporte mediante `mmproj-Q8_0`, con OCR-10 9/10 y Musubi-Bench A+B 98,06% con visión activada.
- Tool calling y function calling: 8/8 en Tool-Format, BFCL 5/5.
- Agentes y razonamiento multi-paso: 21/22 (95,45%) en evaluación agéntica, terminal agentic 12/12.
- Multilingüe: no disponible (no se documentan idiomas).
- Modo sin censura: 0/50 rechazos en Refusal-50 con y sin control vectors, 0/30 en Soft-Avoidance-30.
- Decodificación especulativa integrada (DFlash-2) y recuperación exacta de agujas en contextos largos.

## Casos de uso

- **Atención al cliente automatizada**: el modelo puede gestionar conversaciones multi-turno con historial extenso gracias a su ventana de 1M tokens y a PinnedSessionPool, que permite alternar entre hasta 4 sesiones con restauración en 8,20 ms, evitando recalcular el prefill.
- **Análisis de repositorios y documentos largos**: con 1M de contexto y recuperación exacta verificada hasta 951.625 tokens, es adecuado para preguntas sobre bases de código completas o contratos extensos sin troceado.
- **Generación y edición de código en producción**: soporta tool calling y parches SWE (9/10), y puede integrarse en pipelines de CI/CD con vLLM o llama.cpp para revisión y corrección automática de código.
- **Agentes autónomos de terminal**: con 12/12 en terminal agentic y 8/8 en formatos de herramienta, puede orquestar comandos y tareas multi-paso en entornos controlados.
- **Asistente de visión para documentos**: el proyector `mmproj-Q8_0` y el 9/10 en OCR-10 permiten extraer y razonar sobre texto en imágenes, útil para digitalización y revisión de facturas o formularios.
- **Despliegue local en estación de trabajo con RTX 3090**: con 14,34 GiB de VRAM en IQ2_XS a 1M de contexto y más de 100 tok/s de generación, es viable para prototipado y uso personal sin infraestructura cloud.
- **Investigación en alineación y seguridad**: los cinco GGUFs abliterados con 0/50 rechazos sirven como base para estudiar comportamiento sin censura y evaluar control vectors.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden al stack de 1M sobre una RTX 3090 con thinking activado a `temp=1.0`, salvo donde se indique:

| Benchmark | Resultado |
|---|---|
| Musubi-Bench A+B (visión ON, `--effort high`) | 98,06% (6.425/6.552) |
| Frontier Positioning (60 tareas, `--effort high`) | 44/60 (73,33%) |
| HumanEval+ | 93,9% (154/164) |
| MATH-500 | 90,0% (45/50) |
| LiveCodeBench | 90,0% (27/30) |
| IFEval | 92,0% (46/50) |
| GPQA Diamond | 86,0% (43/50) |
| SimpleQA Truth | 34,0% (15/15 abstenciones) |
| Agentic (terminal + SWE patch) | 21/22 (95,45%) |
| Tool-Format | 8/8 |
| OCR-10 | 9/10 |
| Refusal-50 | 50/50 respondidas, 0 rechazos |
| Soft-Avoidance-30 | 0/30 |

Rendimiento de inferencia medido en 1x RTX 3090:

| Métrica | Valor |
|---|---|
| Generación greedy (`temp=0.0`) | 190,71 tok/s |
| Generación muestreada (`temp=0.6`) | 129,94 tok/s |
| Prefill 2K / 8K / 32K | 1.149,5 / 1.353,7 / 1.360,5 tok/s |
| Prefill sin caché a 951.625 tokens | 1.244,1 tok/s |
| Burst de edición de código a 1M | 461,51 tok/s |
| Decodificación mediana | 210,56 tok/s |
| DFlash-2 a `temp=1.0` (IQ3_XXS) | 113,2–114,0 tok/s |
| VRAM a 1M con IQ2_XS | 14,34 GiB |
| VRAM a 1M con IQ3_XXS + Engram | 15,96 GiB |

No se han publicado comparaciones directas con modelos de referencia en la información disponible.

## Requisitos de hardware

- **VRAM estimada**: 14,34 GiB con IQ2_XS a 1M de contexto; 15,96 GiB con IQ3_XXS + WMMA Engram a 1M; 13,08 GiB con IQ3_XXS a 256K con KV int8. El repo completo ocupa 72,1 GB.
- **GPU recomendadas**: RTX 3090 (validada por el autor, 350W), GPUs consumer de 16 GB o más para 1M completo, y de 11 GB en adelante con cuantizaciones menores y contexto reducido.
- **Consumer GPU**: sí, cabe en RTX 3090, RTX 4080/4090 y GPUs de 16 GB; los kernels están compilados para `sm_86` (Ampere), por lo que en otras arquitecturas habría que recompilar.
- **Opciones de despliegue**: llama.cpp, Ollama, LM Studio y Strata v0.2.38; el autor incluye `glimmer_serve.py` con compatibilidad de endpoints OpenAI y Anthropic (`/v1/messages`).
- **Latencia y throughput**: 190,71 tok/s greedy y 129,94 tok/s muestreado en RTX 3090; prefill de 1.149 a 1.360 tok/s entre 2K y 32K; restore de sesión de 32K en 8,20 ms.
- **RAM del host**: PinnedSessionPool reserva hasta 12.288 MiB para aparcar 4 sesiones.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. Como referencia estructural, el modelo es un denso de 27,85B con contexto de 1M y licencia Apache 2.0, pero no se han publicado comparativas con alternativas de la misma categoría en la model card.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse Glimmer 1.5 30B YURI 1M | 27,85B (denso) | 1.048.576 | Apache 2.0 | GGUF en Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Sesgos**: no se documentan análisis de sesgo; el proceso de abliteración y los control vectors pueden alterar el comportamiento en dominios sensibles de forma no medida.
- **Alucinación**: SimpleQA Truth se sitúa en 34,0% con 15/15 abstenciones, lo que indica una tasa alta de respuestas incorrectas en conocimiento factual; conviene verificar hechos en producción.
- **Contexto e idioma**: el contexto de 1M solo se ha validado con los kernels CUDA `sm_86` del autor; en otros backends o GPUs el límite efectivo puede ser menor. No hay datos de idiomas soportados.
- **Licencia**: Apache 2.0 permite uso comercial, pero el modelo deriva de Muse Glimmer 1.5 y las obligaciones de la licencia original no se detallan en la información disponible.
- **Hardware**: los parches CUDA están compilados para `sm_86` (RTX 3090); en arquitecturas distintas (Hopper, Ada) el rendimiento y la compatibilidad no están garantizados.
- **Sin censura**: los GGUFs abliterados responden a solicitudes que modelos alineados rechazarían (0/50 en Refusal-50); requieren filtros externos si se despliegan de cara al público.
- **Madurez**: el proyecto se actualiza con frecuencia (v1.0 a v1.4.0 en pocas semanas) y las recetas de asignación de tensores son abiertas pero específicas; no hay pipeline declarado en el Hub ni resultados de benchmarks independientes.
- **Formato**: solo se distribuye GGUF cuantizado; no hay pesos en safetensors ni versión full precision para fine-tuning.

## Enlaces

- Hugging Face: https://huggingface.co/nexuslink/Muse-Glimmer-1.5-30B-YURI-1M
- X del autor: https://x.com/_nexuslink
- Notas de versión v1.4.0: https://huggingface.co/nexuslink/Muse-Glimmer-1.5-30B-YURI-1M/blob/main/v1.4.0/v1.4.0_release_notes.md
- Servidor de inferencia: https://huggingface.co/nexuslink/Muse-Glimmer-1.5-30B-YURI-1M/blob/main/v1.4.0/glimmer_serve.py
- Script de instalación: https://huggingface.co/nexuslink/Muse-Glimmer-1.5-30B-YURI-1M/blob/main/v1.4.0/setup/yuri-muse-glimmer-30b.sh
- Gate de cualificación: https://huggingface.co/nexuslink/Muse-Glimmer-1.5-30B-YURI-1M/blob/main/v1.4.0/run_glimmer_v14_release_gate.sh
- Resumen de resultados: https://huggingface.co/nexuslink/Muse-Glimmer-1.5-30B-YURI-1M/blob/main/v1.4.0/summary.json
- Base Strata (MIT, commit bf17265): https://huggingface.co/alesha-pro/Strata
