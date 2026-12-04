# pinkmeme/pplx-decider-flash-v1.3-verify-v1

## Resumen

pplx-decider-flash-v1.3-verify-v1 es un modelo verificador de 4B parámetros obtenido mediante post-entrenamiento sobre perplexity-ai/pplx-decider-flash-v1.3. Lo desarrolla el usuario pinkmeme para la competición White Circle Halo (pista ft-hf) y está diseñado para evaluar, en un único forward pass, si una respuesta generada por un agente de búsqueda/RAG está fundamentada en las fuentes recuperadas y si cumple las restricciones impuestas por el usuario. No es un modelo generativo de propósito general: es un clasificador de decisión (feature-extraction) que emite juicios estructurados sobre factuality, groundedness y adherencia a restricciones.

El interés técnico reside en su planteamiento como verificador nativo y ligero frente a los "jueces" LLM de frontera vía API: según la model card, alcanza un 77,4 % de accuracy en mcjudgebench con una latencia p50 de 59,1 ms en batch 16 sobre RTX PRO 6000 (32-41 veces más rápido que GPT-6.2-sol o Claude Haiku 5.5) y sin fallos de parseo JSON, a un coste autohospedado muy inferior. Incorpora calibración de temperatura ajustada (T=1,4109) y una función de pérdida compuesta que combina entropía cruzada, Brier score y OrdinalEMD.

La arquitectura subyacente es de la familia qwen3_5 (tag del repo), con 4.539.265.536 parámetros totales, atención bidireccional con FlashAttention-2 varlen y un módulo de lectura (readout) específico del stack Decider. La licencia Apache 2.0 y el formato safetensors lo hacen desplegable en infraestructura propia, aunque su alcance está muy acotado a la tarea de verificación en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia qwen3_5 (tag del repo), con atención bidireccional varlen y FlashAttention-2; stack Decider con módulo readout |
| Parametros totales | 4.539.265.536 (4B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible (evaluado con secuencias de hasta 8k tokens en longcontext_haldetect) |
| Tipos de cuantizacion | no disponible (repo en BF16 safetensors) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (BF16, stream-merged) |

## Arquitectura y entrenamiento

El modelo parte de perplexity-ai/pplx-decider-flash-v1.3 y se post-entrena con el stack nativo Decision SFT de Halo: entrenamiento con `padding_free: true`, atención bidireccional varlen con FlashAttention-2, optimizador SM120 multi-tensor AdamWBF16 y una función de pérdida compuesta `CE + 0.25*Brier + 0.5*OrdinalEMD`, seguida de temperature scaling post-hoc. Los pesos se fusionan de vuelta a BF16 mediante stream-merge, de modo que el checkpoint es 100 % compatible como drop-in con `Decider.from_pretrained()`; la model card reporta paridad de recarga con `max_abs_logit_diff = 0.09375` y `argmax_agreement = 1.000`.

El entrenamiento usa el dataset pinkmeme/decision-verify-fact-constraint-v1 (22.569 filas de train / 72.494 slots expandidos pplx_v4; 2.014 filas de validación / 6.467 slots), con verificación estricta de fuga mediante SHA-256 y MinHash LSH con J >= 0,80. Se aplica LoRA con r=32 y alpha=64 sobre q/k/v/o/gate/up/down_proj, dejando sin congelar readout.safetensors, con lr=1e-4, readout_lr=5e-4, decaimiento coseno, 1,0 época y 2.266 pasos con batch efectivo 32. Un 12,2 % del entrenamiento es replay antirregresión (HelpSteer2, banking77, AG News, SST-2, STS-B) y se reserva el formato JSON-dict crudo como 100 % no visto para evaluar generalización de formato.

## Capacidades

- Verificación de factuality y groundedness en un único forward pass: emite `is_grounded`, `error_type` en 4 clases (none, conflict, baseless_info, both) y `faithfulness_score` (0..4).
- Comprobación de adherencia a restricciones: evalúa `constraint_1..k`, `all_constraints_met`, `adherence_score` (0..4) y `primary_violation`.
- Detección de alucinaciones en respuestas de agentes RAG, incluyendo la distinción entre conflicto con la fuente e información sin base.
- Preservación de decisiones generales mediante replay antirregresión (clasificación de sentimiento, intención bancaria, noticias, similitud semántica).
- Manejo de estados en formato JSON-dict no visto en entrenamiento (evaluado en Tier 3B).
- Salida estructurada con probabilidades calibradas (temperature scaling ajustado), apta para umbrales operativos.
- No es un modelo generativo: no produce texto libre, código, matemáticas ni visión; su función es clasificar/decidir sobre una respuesta candidata.

## Casos de uso

- Verificación de respuestas en pipelines RAG: dado el estado con fuentes recuperadas y la respuesta candidata, el modelo emite `is_grounded` y `error_type` en ~59 ms, lo que permite filtrar respuestas no fundamentadas antes de mostrarlas al usuario final.
- Puerta de calidad en agentes de búsqueda: integrado como paso previo a la entrega, bloquea respuestas que contradicen las fuentes o incluyen información sin base, reduciendo alucinaciones en producción.
- Cumplimiento de restricciones de usuario: comprueba `all_constraints_met` y `primary_violation` en asistentes con instrucciones complejas (formato, longitud, tono), útil para sistemas con requisitos estrictos.
- Juez automático en evaluación de LLMs: sustituye a jueces vía API en benchmarks internos, con latencia 32-41 veces menor y sin fallos de parseo JSON, abaratando la evaluación a gran escala.
- Moderación de contenido factual en atención al cliente: valida que las respuestas sobre políticas o productos estén respaldadas por la documentación recuperada antes del envío.
- Detección de alucinaciones en resúmenes abstractivos: con `faithfulness_score` y `error_type` se prioriza la revisión humana de los resúmenes con menor puntuación de fidelidad.
- Filtrado en generación Best-of-N: usar el verificador para seleccionar la mejor de varias respuestas candidatas según groundedness y adherencia (la model card reporta mejoras de Pass@1 en Best-of-4 sobre ifeval_ppe).

## Benchmarks y rendimiento

Resultados de la model card (evaluación estrictamente out-of-distribution, Base vs Halo_v1):

| Suite / Métrica | Base (pplx-v1.3) | Halo_v1 | Delta |
|---|---:|---:|---:|
| Tier 1 Mean AUROC (6 suites OOD) | 0,8075 | 0,8622 | +0,0547 |
| Tier 1 Mean Macro-F1 (6 suites OOD) | 0,7012 | 0,7280 | +0,0268 |
| Tier 1 Mean ECE-15 (menor mejor) | 0,1362 | 0,0998 | -0,0365 |
| ifeval_ppe Acc / Macro-F1 / AUROC | 0,7435 / 0,7207 / 0,7974 | 0,8237 / 0,8029 / 0,8998 | +8,02 / +8,22 / +10,24 pts |
| ifeval_ppe Best-of-4 Pass@1 (all_met / composite) | 0,6975 / 0,7229 | 0,7548 / 0,7739 | +5,73 / +5,10 pts |
| ifbench_test (58 restricciones no vistas) Acc / AUROC | 0,7457 / 0,7999 | 0,7597 / 0,8525 | +1,40 / +5,26 pts |
| longcontext_haldetect (≤8k tok) Acc / AUROC / NLL | 0,7000 / 0,7606 / 1,0739 | 0,7333 / 0,8719 / 0,5615 | +3,33 / +11,14 / -0,5124 |
| ragtruth_test Macro-F1 / error_type F1 / AUROC | 0,6028 / 0,4871 / 0,8668 | 0,6721 / 0,5480 / 0,8963 | +6,92 / +6,09 / +2,95 pts |
| ragtruth_test Hal Escape @70% / Conf AURC (menor mejor) | 0,1952 / 0,1473 | 0,1667 / 0,0948 | -2,86 / -5,25 pts |
| mcjudgebench Constraints Acc / AUROC | 0,7789 / 0,8423 | 0,8082 / 0,8797 | +2,94 / +3,74 pts |
| halubench_ood Acc / NLL / ECE-15 / Hal Esc@70% | 0,7328 / 0,7065 / 0,1459 / 0,3904 | 0,7013 / 0,5873 / 0,0954 / 0,3668 | -3,15 Acc / -0,119 NLL / -5,05 ECE / -2,36 Esc |
| Tier 3A mixed_regression Acc / Macro-F1 | 0,8733 / 0,8102 | 0,8750 / 0,8153 | +0,17 / +0,51 pts |
| Tier 3B Unseen JSON-Dict Format Acc / AUROC | 0,7415 / 0,7957 | 0,7578 / 0,8267 | +1,62 / +3,10 pts |

Comparación de latencia y coste con jueces de frontera (OpenRouter, diciembre 2026):

| Modelo | Acc mcjudgebench | p50 | Coste / 1M checks | Fallos de parseo |
|---|---:|---:|---:|---:|
| openai/gpt-6.2-sol | 75,0 % (75,5 % constraints) | 2.401 ms | 2.651 USD | no disponible |
| anthropic/claude-haiku-5.5 | 82,0 % | 1.865 ms | 310 USD | 9 % |
| Halo_v1 (4B self-hosted) | 77,4 % (80,8 % constraints) | 59,1 ms | ~150-1.500× menor | 0 % |

## Requisitos de hardware

- VRAM estimada: el repo pesa 9,6 GB en BF16 safetensors; en BF16 se necesita aproximadamente 9-10 GB de VRAM para pesos, más overhead de activaciones (la inferencia reportada es a batch 16 con ~59 ms p50 en RTX PRO 6000). En cuantizaciones de 8 bits cabría en ~5-6 GB y en 4 bits en ~3 GB, aunque no se documentan cuantizaciones oficiales.
- GPU recomendadas: RTX PRO 6000 (referencia medida en la model card), A100, H100 para despliegue a gran escala; RTX 4090 (24 GB) es suficiente para BF16 en batch moderado.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en BF16 y en GPUs de 8-12 GB con cuantización, aunque el stack Decider requiere `pplx_decider` y atención bidireccional varlen (FlashAttention-2), lo que limita el soporte en backends genéricos.
- Opciones de despliegue: `pplx_decider.Decider.from_pretrained` es el método oficial; al ser un checkpoint transformers/safetensors es compatible con ecosistema transformers, pero no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: p50 de 59,1 ms a batch 16 en RTX PRO 6000; no se publican más cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pplx-decider-flash-v1.3-verify-v1 | 4B | no disponible (≤8k evaluado) | Verificador RAG/factuality | Apache 2.0 | Hugging Face, self-hosted |
| perplexity-ai/pplx-decider-flash-v1.3 (base) | 4B | no disponible | Verificador/decider | no disponible | Hugging Face |
| openai/gpt-6.2-sol (vía API) | no disponible | no disponible | Juez general | propietaria | API OpenRouter |
| anthropic/claude-haiku-5.5 (vía API) | no disponible | no disponible | Juez general | propietaria | API OpenRouter |

Frente a los jueces de frontera vía API, el modelo ofrece menor accuracy bruta en mcjudgebench que Claude Haiku 5.5 (77,4 % vs 82,0 %) pero mayor que GPT-6.2-sol (75,0 %), con latencia y coste muy inferiores y sin fallos de parseo. Frente a su modelo base, mejora en todas las suites OOD salvo en halubench_ood (accuracy -3,15 pts, aunque mejora NLL, ECE y Hallucination Escape).

## Limitaciones y advertencias

- Solo inglés: la model card declara únicamente `en`; no hay evidencia de rendimiento multilingüe.
- Es un clasificador, no un generador: no produce texto, código ni razonamiento libre; su uso está restringido a tareas de verificación y decisión.
- Calibración estricta de grounding que incrementa falsos positivos en paráfrasis abstractivas fieles: halubench_ood pierde 3,15 pts de accuracy pese a mejorar NLL, ECE y Hallucination Escape @70 %.
- Desplazamiento de prior en el umbral 0,5 para `all_constraints_met` en mcjudgebench: mejora el ranking (+7,85 pts AUROC) pero el umbral fijo puede no ser óptimo y requiere recalibración por caso de uso.
- Riesgo de alucinación del propio verificador no cuantificado en la información disponible; al ser un modelo de 4B, la fiabilidad en dominios muy alejados del entrenamiento es incierta.
- Dependencia del stack `pplx_decider` y de atención bidireccional varlen: no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI, lo que puede limitar el despliegue estándar.
- Contexto máximo no documentado: las evaluaciones cubren hasta 8k tokens, pero no se garantiza comportamiento más allá.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base (perplexity-ai/pplx-decider-flash-v1.3) debe verificarse por separado; la información disponible no detalla su licencia.
- Métricas reportadas por el propio autor en la model card, sin replicación independiente; descargas y likes a cero en el momento de la consulta.

## Enlaces

- Hugging Face: https://huggingface.co/pinkmeme/pplx-decider-flash-v1.3-verify-v1
- Modelo base: https://huggingface.co/perplexity-ai/pplx-decider-flash-v1.3
- Dataset de entrenamiento: https://huggingface.co/datasets/pinkmeme/decision-verify-fact-constraint-v1
- Paper, blog, repositorio o demo adicionales: no disponible en la información proporcionada.
