# xfalcox/NemoChonk-Nano-95B-A7B-Preview-Ampere-Mixed

## Resumen

NemoChonk-Nano-95B-A7B-Preview-Ampere-Mixed es una cuantización mixta de precisión reducida del checkpoint oficial mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por el usuario xfalcox. El modelo base es un transformer de arquitectura MoE con 95,2B de parámetros totales y 6,7B activos, ventana de contexto de 1.048.576 tokens, torre de visión Pixtral de 30 capas y un cabezal de predicción multi-token (MTP) de 3 tokens. La variante cuantizada está diseñada específicamente para GPU NVIDIA Ampere (sm_80, A100 80GB) y reduce el espacio en disco de 58,94 GiB a 53,15 GiB.

El objetivo de esta cuantización es doble: por un lado, permitir ejecutar el modelo completo con contexto de 1M de tokens en una única A100 80GB; por otro, mejorar el rendimiento de decodificación. Con el perfil `ampere_production`, el autor reporta 191,0 tok/s de decodificación en B=1 frente a 160,5 tok/s del checkpoint oficial en el mismo motor, y una capacidad de caché KV de 2.151.694 tokens, es decir, 2,05 veces la concurrencia de ventana completa de 1M.

La relevancia de esta publicación radica en que combina técnicas de cuantización (GPTQ, SmoothQuant, transformadas de Hadamard por bloques, MXFP4 nativo de los expertos enrutados) con kernels Triton y CUTLASS optimizados para SM80, algo poco habitual en modelos de este tamaño orientados a hardware Ampere. El repositorio ocupa 57,1 GB y utiliza la librería vLLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención GDP, atención dispersa DSA, torre de visión Pixtral de 30 capas y cabezal MTP de 3 tokens |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B (MoE) |
| Longitud de contexto | 1.048.576 tokens |
| Tipos de cuantizacion | Mixta: MXFP4 nativo (expertos enrutados, bit-exactos), W4A8 INT4 (atención y FFN denso), W8A8 INT8 (atención dispersa, MTP, visión y adaptador), BF16 sin cuantizar (embeddings, LM head, routers e indexer) |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et |
| Licencia | mistral-5-ecosystem-open-weight-license (campo `other`) |
| Formato de pesos | No especificado en la información disponible; librería declarada: vllm; tamaño del repo: 57,1 GB (53,15 GiB en disco según la model card) |

## Arquitectura y entrenamiento

El modelo base sigue una arquitectura MoE de 95,2B parámetros totales con 6,7B activos, atención GDP (Gated Dot-Product Attention) con 32 capas, atención dispersa DSA en 8 capas orientada a contexto largo, 512 expertos enrutados por capa en 28 capas, expertos compartidos y FFN denso, más un cabezal MTP de 3 tokens en la capa 40. La torre de visión proviene de Pixtral y consta de 30 capas más adaptador, lo que habilita la tarea image-text-to-text. Los expertos enrutados fueron entrenados por Mistral con QAT en MXFP4, dato que el autor aprovecha para mantener sus 59.392 tensores bit-exactos (46,22 GiB).

La cuantización se realizó con calibración basada en Hessianas exactas ($H = X^T X / n$) y perfilado de activaciones outlier por canal sobre un corpus multidisciplinar disjunto que incluye WikiText-2 train, código Python, GSM8K train, prosa técnica en portugués de Brasil y ChartQA train. Las capas de atención GDP y densas combinan SmoothQuant, transformadas de Hadamard de bloque 128 y GPTQ en W4A8 o W8A8 según sensibilidad, ejecutándose sobre kernels Humming y CUTLASS para SM80. La atención dispersa DSA se mantiene en W8A8 INT8 para proteger la fidelidad en contexto de 1M, y el MTP-3 y la torre de visión se cuantizan en W8A8 INT8 con SQNR de 40,9 dB y 57,0-63,4 dB respectivamente. No se detalla en la información disponible qué proceso de alineación (RLHF, DPO u otro) recibió el modelo base.

## Capacidades

- Generación de texto en 30 idiomas, con especial cobertura de lenguas europeas y asiáticas.
- Razonamiento matemático y de competición, validado en GSM8K (98,4%) y MATH-500 (86,0%).
- Generación y ejecución de código, con 92,7% pass@1 en HumanEval.
- Comprensión de imagen: pipeline image-text-to-text con torre Pixtral, evaluado en ChartQA (92,7%) y AI2D (88,0%).
- Tool calling y function calling con esquemas OpenAI, reportado 25/25 en tareas multimherramienta.
- Recuperación de aguja en contexto largo: 25/25 en 5-needle NIAH entre 64k y 1M tokens.
- Decodificación especulativa mediante cabezal MTP-3 integrado.
- Modo thinking no mencionado en la información disponible.
- Soporte multimodal de audio no disponible.

## Casos de uso

- Atención al cliente con memoria de conversación extensa: la ventana de 1M tokens permite mantener historiales completos de interacción sin resumir; la cuantización Ampere Mixed deja espacio para una caché KV de 2,15M tokens en una A100, lo que habilita concurrencia real de sesiones largas.
- Análisis de repositorios de código: el modelo puede procesar ficheros y múltiples dependencias dentro de un único contexto, y su soporte de tool calling permite integrarlo en flujos que consultan el repositorio, ejecutan tests o generan parches.
- Document intelligence sobre gráficos y diagramas: la torre Pixtral, mantenida en W8A8 con SQNR superior a 57 dB, permite extraer datos de informes con ChartQA o diagramas científicos manteniendo la fidelidad visual.
- Agentes multi-paso con herramientas: la combinación de tool calling perfecto en las pruebas y decodificación especulativa MTP-3 reduce la latencia percibida en bucles de razonamiento iterativo.
- Asistentes multilingües europeos: los 30 idiomas declarados, junto a la evaluación en PT-BR del corpus de calibración, lo hacen adecuado para despliegues en portugués, castellano, francés, alemán o neerlandés con un único modelo.
- Búsqueda documental aumentada sobre corpus extensos: el 100% de recuperación en NIAH hasta 1M permite concatenar decenas de documentos en una sola pasada, sustituyendo pipelines de RAG con ventana reducida.
- Evaluación interna de modelos: su fidelidad frente al checkpoint oficial (KL media 0,01926, acuerdo top-1 96,27%) lo hace utilizable como sustituto de bajo coste en experimentos, manteniendo resultados casi idénticos.

## Benchmarks y rendimiento

Evaluación en una única A100 80GB, con contexto de 1M, MTP-3 y KV en FP8, comparando el checkpoint oficial con la versión cuantizada:

| Benchmark | Split / verificador | Oficial (58,94 GiB) | Ampere Mixed (53,15 GiB) | Delta |
|---|---|---:|---:|---:|
| GSM8K | 250 problemas (exact match) | 245/250 (98,0%) | 246/250 (98,4%) | +0,4 pp |
| MATH-500 | 100 problemas L1-L5 (SymPy) | 85/100 (85,0%) | 86/100 (86,0%) | +1,0 pp |
| MMLU-Pro | 200 preguntas de 10 opciones | 160/200 (80,0%) | 160/200 (80,0%) | 0,0 pp |
| HumanEval | 164 tareas (pass@1) | 152/164 (92,7%) | 152/164 (92,7%) | 0,0 pp |
| ChartQA (visión) | 150 gráficos reales | 140/150 (93,3%) | 139/150 (92,7%) | -0,7 pp |
| AI2D (visión) | 100 diagramas científicos | 88/100 (88,0%) | 88/100 (88,0%) | 0,0 pp |
| Visión sintética | 10 pruebas OCR y conteo | 10/10 (100,0%) | 10/10 (100,0%) | 0,0 pp |
| Tool calling | 25 tareas multiherramienta | 25/25 (100,0%) | 25/25 (100,0%) | 0,0 pp |
| 5-Needle NIAH (64k-1M) | 25 agujas, 5 profundidades | 25/25 (100,0%) | 25/25 (100,0%) | 0,0 pp |

Perplejidad y KL en cuatro dominios (21.268 tokens):

| Dominio | Tokens | PPL oficial | PPL Ampere Mixed | KL media (top-10) | Acuerdo top-1 |
|---|---:|---:|---:|---:|---:|
| WikiText-2 (inglés) | 6.254 | 9,1313 | 9,1646 (+0,36%) | 0,02786 | 94,31% |
| Código Python | 7.795 | 2,6421 | 2,6574 (+0,58%) | 0,01776 | 97,23% |
| Matemáticas de competición | 4.956 | 2,3970 | 2,4076 (+0,44%) | 0,01283 | 96,79% |
| Portugués (PT-BR) | 2.263 | 2,4923 | 2,4945 (+0,09%) | — | — |

Rendimiento evaluado en la misma A100 80GB con contexto completo: 191,0 tok/s de decodificación en B=1 (frente a 160,5 tok/s del oficial con el motor `duggasco`, +19,0%, y 124,6 tok/s del PR upstream 15+16, +53,3%); 7.129 tok/s de prefill y 230,1 tok/s de decodificación con 995k tokens en contexto.

## Requisitos de hardware

- Peso en disco: 53,15 GiB según la model card (el repositorio declara 57,1 GB).
- GPU objetivo: NVIDIA Ampere sm_80, con la A100 80GB como referencia declarada. Los kernels Humming y CUTLASS requieren sm_80.
- VRAM para inferencia: al menos los 53,15 GiB del checkpoint, más el espacio de la caché KV. En una A100 80GB quedan aproximadamente 26 GiB para KV, suficientes para 2,15M tokens en FP8 según el autor.
- Compatibilidad con GPU de consumo: no disponible. La cuantización está diseñada para sm_80 y no se menciona soporte en RTX 3090 o 4090, ni formatos GGUF.
- Opciones de despliegue: vLLM con el motor SM80 de `duggasco` (parámetros `VLLM_MTP_DRAFT_HEAD=int4` y `--max-model-len 1048576`); llama.cpp, Ollama y TGI no están mencionados.
- Latencia y throughput: 191,0 tok/s en decodificación B=1 y 7.129 tok/s de prefill a ~1M tokens, medidos en A100 80GB.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Estado | Notas |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview (oficial) | 95,2B / 6,7B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Disponible | 58,94 GiB; 160,5 tok/s B=1 en mismo motor |
| NemoChonk-Nano-95B-A7B-Preview-Ampere-Mixed | 95,2B / 6,7B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Disponible | 53,15 GiB; 191,0 tok/s B=1; benchmark de calidad casi idéntico al oficial |
| Mistral 5 Nano (nombre explícito en la model card) | 95,2B / 6,7B activos | 1.048.576 | mistral-5-ecosystem-open-weight-license | Disponible | Es la misma familia que el modelo base |

Otros modelos comparables de la misma categoría (MoE de ~100B con contexto de 1M y visión) no están referenciados en la información proporcionada.

## Limitaciones y advertencias

- La cuantización está orientada a sm_80 (Ampere). No hay evidencia en la información disponible de soporte en arquitecturas Hopper, Blackwell o GPU de consumo no Ampere.
- El repositorio declara la licencia `mistral-5-ecosystem-open-weight-license`; las condiciones exactas de uso comercial no se detallan en la información disponible y deben consultarse en el fichero LICENSE.md del repositorio.
- El modelo base no es de código abierto en sentido estricto y hereda las restricciones del ecosistema Mistral 5.
- No se han reportado evaluaciones independientes ni en regímenes adversariales, de sesgo o de toxicidad; los benchmarks provienen del autor de la cuantización.
- La calibración del corpus incluye portugués de Brasil, inglés, código y matemáticas, pero no se detalla cobertura de los otros 26 idiomas declarados; la fidelidad en idiomas distintos del inglés y el portugués no está verificada en la información disponible.
- El uso de kernels custom (Humming, CUTLASS SM80) introduce dependencias específicas de versión de vLLM y del fork `duggasco/Mistral5-NemoChonk-A100`; actualizaciones del motor pueden romper la compatibilidad.
- Las métricas de rendimiento se midieron en una única A100 80GB; no hay datos de escalado multi-GPU ni de throughput agregado en producción.
- Riesgo de alucinación inherente a modelos de este tamaño; la KL top-10 se mantiene por debajo de 0,03 en los cuatro dominios evaluados, pero no hay estudio de alucinaciones abiertas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xfalcox/NemoChonk-Nano-95B-A7B-Preview-Ampere-Mixed
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Toolkit de cuantización y serving: https://github.com/falcosfailsafe/nemochonk-ampere-quant
- Motor SM80 de referencia: https://github.com/duggasco/Mistral5-NemoChonk-A100
- Fichero de licencia (referenciado en la model card): LICENSE.md
