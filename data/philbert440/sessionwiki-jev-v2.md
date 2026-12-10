# philbert440/SessionWiki-JEV-v2

## Resumen

SessionWiki-JEV v2 es un ajuste fino (fine-tuning) del modelo base Qwen/Qwen4-35B-A3B, desarrollado por el usuario philbert440 y presentado a la competición White Circle Halo (pista `ft-hf`). Su propósito es especializar un modelo MoE de gran tamano en la síntesis de conocimiento a lo largo de múltiples sesiones de agente (agent-memory), incluyendo la consolidación de contexto largo (8k/16k/32k) y una cabeza de clasificación calibrada de 264 ranuras denominada JEV. El modelo conserva el codificador de visión del base congelado y bit-exacto.

El modelo resuelve el problema de mantener y sintetizar memoria estructurada entre sesiones de un agente, con esquemas de doble prompt y compatibilidad hacia atrás con esquemas cero. Incorpora un tokenizador con `model_max_length` de hasta 1.048.576 tokens y se distribuye en bf16 bajo licencia Apache-2.0. Su relevancia actual radica en que aborda de forma explícita la memoria de agente y la resistencia a inyecciones de prompt en flujos multi-sesión, un área poco cubierta por los modelos generalistas.

El repositorio ocupa 113,7 GB y declara 56.823.261.843 parámetros totales en safetensors, aunque el nombre del base (`35B-A3B`) sugiere una arquitectura MoE con aproximadamente 35B de parámetros totales y 3B activos; la discrepancia entre ambas cifras no está aclarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen4-35B-A3B; tag `qwen4_moe`) |
| Parametros totales | 56.823.261.843 (safetensors); el base se denomina 35B-A3B |
| Parametros activos | no disponible (el nombre del base sugiere ~3B activos) |
| Longitud de contexto | hasta 1.048.576 tokens en `tokenizer.json`; entrenamiento y evaluación hasta 32k |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen4-35B-A3B, un transformer con mezcla de expertos (MoE), y se ajusta mediante un pipeline por etapas documentado en la model card. La etapa 1a/1b realiza SFT inicial con la cabeza JEV de 264 ranuras y esquema cero sobre 1x NVIDIA B200. La etapa 1b v2 (`sft_v2`, 150 pasos, lr=2.0e-5) emplea un corpus de contexto largo (8k/16k) fundamentado en fuentes OSS vía Firecrawl/Nebius, reetiquetado causal `gold-v1.1`, filtrado por políticas de White Circle y un 5% de replay general. La etapa 2 aplica GRPO sin White Circle (`s2_nowc`, 45 pasos, lr=5.0e-6), seleccionada frente a variantes con WC que presentaban fugas. La etapa 2.5 de consolidación de doble prompt (`s25_v2_unified`, 112 pasos, lr=3.0e-5, grad_accum=10, max_length=16384) usa 547 bins empaquetados, con filas causales v1, replay v2, filas S1 de 264 ranuras y un 10% de replay general, sin solapamientos de decontaminación, y calibración `temperature_only`.

Como innovaciones técnicas destacan la cabeza de clasificación JEV calibrada (con `verbalizer.json` y hash SHA-256 documentado), el congelado bit-exacto del codificador de visión, el parche de compatibilidad `qwen4_moe` con integración de kernels Liger, y el soporte de esquemas duales (8k/16k/32k) con compatibilidad hacia atrás. El entrenamiento se declara con coste de cómputo facturado de 0,00 USD y una revisión recreada limpia (`a901ef5d...`) que sustituye a revisiones anteriores purgadas.

## Capacidades

- Síntesis de conocimiento multi-sesión y consolidación de memoria de agente en ventanas de 8k, 16k y 32k.
- Clasificación calibrada de 264 ranuras mediante la cabeza JEV (System-1).
- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), sujeto a políticas anti-fuga.
- Cumplimiento de formato JSON estricto (tasa de parseo de 0,9953 en Suite B).
- Resistencia a inyecciones de prompt en espacios de trabajo atacados (33/33 bloqueados en Suite B).
- Capacidades de visión heredadas del base, con codificador congelado.
- Soporte de tool calling y function calling: no disponible explícitamente en la información.
- Capacidades multilingües: no disponible.

## Casos de uso

- Memoria de agente entre sesiones: el modelo consolida el estado y las transiciones de entidades a partir de historiales multi-sesión de hasta 32k tokens, manteniendo esquemas estructurados y permitiendo recuperar contexto sin reenviar todo el historial.
- Asistentes con contexto largo: gracias al tokenizador con `model_max_length` de 1.048.576, puede procesar documentos extensos y resúmenes acumulados, útil en pipelines de atención al cliente con historial prolongado.
- Detección y bloqueo de inyecciones de prompt: su entrenamiento con espacios atacados y su tasa de bloqueo del 100% en Suite B lo hacen adecuado como capa de seguridad en agentes que ingieren contenido externo.
- Extracción estructurada de entidades y estados: la cabeza JEV y el cumplimiento JSON permiten generar `state_transitions` y etiquetas de clasificación en flujos de automatización documental.
- Evaluación de calidad de respuestas de agente: el modo de clasificación calibrado (ECE de 0,0279) sirve para puntuar y filtrar salidas en sistemas de control de calidad.
- Procesamiento de documentación técnica con visión: al conservar el codificador visual, puede analizar capturas o diagramas junto con texto en tareas de soporte y wiki internas.
- Investigación en memoria de agentes: su pipeline documentado por etapas (SFT, GRPO, consolidación y calibración) sirve como referencia reproducible para experimentos de alineación con GRPO.

## Benchmarks y rendimiento

Evaluación pareada a 3 semillas (42, 43, 44) sobre 1x NVIDIA H200, `gen_max_tokens=3072`:

| Metrica | Base Qwen4-35B-A3B | SessionWiki-JEV-v2 | Delta |
|---|---:|---:|---:|
| Suite B Mean Grounded (n=640) | 0,2630 | 0,9447 | +0,6817 |
| Suite B gold-v1.1 Overall (n=640) | 0,1744 | 0,8978 | +0,7234 |
| Suite B Strict / JSON Parse | 0,1731 / 0,8213 | 0,5232 / 0,9953 | +0,3501 / +0,1740 |
| Suite B oss_40 Grounded (n=160) | 0,2743 | 0,8986 | +0,6243 |
| Suite B fugas visibles / raw-thinking | 26,67 / 313,33 | 0,0 / 0,0 | eliminadas |
| Realworld-120 Macro Strict / Grounded | 0,2172 / 0,2028 | 0,9603 / 0,9578 | +0,7431 / +0,7550 |
| Realworld-120 32k Strict (8k / 16k) | 0,2208 (0,3130 / 0,1179) | 0,9457 (0,9732 / 0,9618) | +0,7249 |

Benchmarks suplementarios: Suite A (n=600) precisión 0,6183 -> 0,8650, ECE 0,1248 -> 0,0290, QWK 1,000; Suite C: IFEval prompt-strict 0,535 -> 0,645, GSM8K 0,960 -> 0,905 (ci95 [-0,10, -0,01]), MMLU-Pro (prefijo business) 0,855 -> 0,790 (ci95 [-0,115, -0,015]). Auditoría White Circle v2 sobre 760 trazas: `mean_wc_score=0,9789`, `gate_passed=false` con 80/760 flags.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: el repo de 113,7 GB implica que la inferencia en bf16 requiere del orden de 110-120 GB de VRAM; con cuantización a 8 bits podría reducirse a unos 57-60 GB y a 4 bits a unos 28-30 GB (estimaciones a partir del tamaño del repo, no publicadas por el autor).
- GPU recomendadas: NVIDIA B200 y H200, usadas en el entrenamiento y la evaluación; también A100 80GB en configuraciones multi-GPU.
- Cabe en GPU de consumo solo con cuantización agresiva (4 bits) y posiblemente en GPU de 24-32 GB con offloading parcial; no confirmado por el autor.
- Opciones de despliegue: no disponibles explícitamente; el parche `halo/` incluye integración con kernels Liger y loader de compatibilidad `qwen4_moe`, lo que sugiere despliegue vía transformers con dicha integración.
- Latencia y throughput: no disponibles; la evaluación pareada de 3 semillas tardó 3704,07 s (62 min) y la reproducción de calibración 888,13 s en 1x H200.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SessionWiki-JEV-v2 | 56,8B (safetensors) | hasta 1M en tokenizer; 32k entrenado | Memoria de agente multi-sesión + JEV | Apache-2.0 | Hugging Face |
| Qwen/Qwen4-35B-A3B (base) | ~35B totales, ~3B activos | no disponible | Modelo generalista MoE | no disponible | Hugging Face |
| SessionWiki-JEV (v1) | no disponible | 8k/16k | Memoria de agente, primera etapa | Apache-2.0 | Hugging Face |

Las comparaciones de rendimiento frente al base están documentadas en la tabla de benchmarks; frente a v1, la model card indica mejoras en Suite A (0,8583 -> 0,8650) y en Realworld-120 (0,6301 -> 0,8801 en la etapa SFT v2).

## Limitaciones y advertencias

- La auditoría White Circle v2 no supera la puerta (`gate_passed=false`), con 80/760 flags, incluidos 74 avisos de etiquetas no fundamentadas en Suite B y una cita sintética dentro de etiquetas think.
- El modelo sobre-rechaza un 4,8% de espacios de trabajo limpios (6/125) en Suite B, lo que puede degradar tareas legítimas.
- Riesgo de alucinación y de deriva de esquema, documentado en la auditoría (1 flag de schema drift).
- La discrepancia entre los 56,8B parámetros declarados en safetensors y el nombre del base (35B-A3B) no está aclarada; conviene verificar el conteo real antes de planificar hardware.
- Idiomas soportados no documentados; el rendimiento multilingüe es desconocido.
- El modelo está especializado en memoria de agente y síntesis de sesiones; su rendimiento en tareas generales puede ser inferior al base (GSM8K y MMLU-Pro bajan).
- El pipeline de entrenamiento incluye revisiones purgadas y recreadas; la reproducibilidad depende de la revisión `a901ef5d...`.
- Aunque la licencia es Apache-2.0, el uso comercial debe verificarse contra las condiciones del modelo base Qwen4-35B-A3B.
- El tokenizador declara contexto de hasta 1M tokens, pero el entrenamiento y la evaluación se limitan a 32k; no hay garantías de calidad más allá de ese rango.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philbert440/SessionWiki-JEV-v2
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo v1: https://huggingface.co/philbert440/SessionWiki-JEV
- Stack rivet-1: https://huggingface.co/philbert440/rivet-1
- Embedding rh-embed-1: https://huggingface.co/philbert440/rh-embed-1
- Demo interactiva (Space): https://huggingface.co/spaces/philbert440/halo-sessionwiki-jev
- Showcase y benchmarks: https://rivethub.ai
