# nex-agi/Nex-N3-266B-Base

## Resumen

Nex N3-266B-Base es un modelo base de tipo Mixture-of-Experts (MoE) desarrollado por Shanghai Innovation Institute (SII) y publicado bajo el identificador nex-agi/Nex-N3-266B-Base. Cuenta con 265.432.180.897 parámetros totales según los pesos en safetensors (265,4B) y activa 13,8B parámetros por token, lo que lo sitúa en la categoría de modelos dispersos de gran escala pero con coste de inferencia contenido. Se entrenó desde cero sobre 15,8 billones de tokens en dos meses, incluyendo una etapa final de annealing coseno de 400B tokens con contexto de 1M.

El modelo parte de la arquitectura de atención dispersa con indexador aprendido de DeepSeek-V4-Flash, sustituye las tres primeras capas MoE con enrutado hash por capas densas SwiGLU, reemplaza Sinkhorn mHC por Identity HC (tasa de expansión 4) y omite el módulo MTP. Soporta una longitud de contexto máxima de 1.048.576 tokens (1M), lo que lo hace relevante para tareas de contexto largo, agentes y razonamiento multi-paso.

Su relevancia actual radica en que es un checkpoint base post-annealing pensado para post-entrenamiento directo (SFT/RL) y evaluación, con licencia Apache 2.0, y con resultados reportados que lo sitúan por delante de Nemotron-3-Ultra-Base (550B-A55B) en evaluaciones Tiny-SFT de capacidades generales y agénticas. Existe además un checkpoint pre-annealing (Nex-N3-266B-Phase3) para pre-entrenamiento continuado a gran escala.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | NexN3ForCausalLM (model_type nex_n3), MoE con atención dispersa de indexador aprendido |
| Parámetros totales | 265.432.180.897 (265,4B) |
| Parámetros activos | 13,8B por token |
| Longitud de contexto | 1.048.576 tokens (1M) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16) |
| Capas transformer | 43 (3 densas + 40 MoE) |
| Hidden size | 4.096 |
| FFN intermedio (denso / experto) | 14.336 / 2.048 |
| Expertos por capa MoE | 256 enrutados (6 activos) + 1 compartido |
| Patrón de atención | 2 SWA (ventana 128), luego alternancia 21 CSA / 20 HCA |
| Cabezas de atención / dimensión | 64 / 512 (Q LoRA rank 1.024, 8 grupos de salida / LoRA rank 1.024) |
| Indexador aprendido | 64 cabezas, dimensión 128, top-512 |
| Conexión residual | Identity HC (tasa de expansión 4) |
| Activación / normalización | SwiGLU / RMSNorm |
| Tamaño de vocabulario | 129.280 |
| Tokens de entrenamiento | 15,8T (7,5T a 64K + 4,9T a 256K + 3,0T a 1M + 400B annealing a 1M) |
| Dtype de pesos | BF16 |
| Tamaño del repo | 531,6 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer MoE de 43 capas con hidden size 4.096. Las tres primeras capas son densas con FFN SwiGLU de tamaño intermedio 14.336; las 40 restantes son capas MoE con 256 expertos enrutados (6 activos por token) más un experto compartido, con tamaño intermedio de experto 2.048. La atención sigue un patrón híbrido: dos capas de atención de ventana deslizante (SWA) con ventana 128, seguidas de una alternancia de 21 capas CSA y 20 capas HCA, apoyadas en un indexador aprendido de 64 cabezas con dimensión 128 y selección top-512. Las conexiones residuales usan Identity HC con tasa de expansión 4 y la normalización es RMSNorm.

El entrenamiento se realizó desde cero sobre 15,8T tokens en dos meses, con una progresión de longitud de contexto: 7,5T tokens a 64K, 4,9T tokens a 256K, 3,0T tokens a 1M y una etapa final de annealing coseno de 400B tokens a 1M. El checkpoint publicado es el post-annealing, destinado a SFT/RL y evaluación directa; para pre-entrenamiento continuado masivo con annealing personalizado se ofrece el checkpoint pre-annealing Nex-N3-266B-Phase3 (15,4T tokens, LR constante). La model card menciona cribado estricto de contaminación mediante sondas de recitación L3, con una tasa media de recitación del 0,35% y ningún benchmark por encima del 5%. No se detalla en la información disponible si hubo RLHF o DPO en este checkpoint base.

## Capacidades

- Generación de texto y modelado de lenguaje base: checkpoint base pensado para post-entrenamiento y evaluación, no alineado para diálogo.
- Razonamiento y matemáticas: evaluado en demostración formal de teoremas en Lean 4.35 (FATE-H, FATE-X, Putnam) tras Tiny-SFT.
- Capacidades agénticas: evaluado en benchmarks agénticos de entorno real (5 de 6 ganados en configuración Tiny-SFT) y en KernelBench (Fast@1.2 73,6%, speedup geométrico 2,60×).
- Contexto largo: ventana de hasta 1M tokens gracias al entrenamiento por etapas hasta 1M y a la atención dispersa con indexador aprendido.
- Multilingüismo limitado: inglés y chino declarados oficialmente.
- Soporte de tool calling / function calling: no disponible de forma explícita en la model card para este checkpoint base.
- Modo thinking: no disponible.
- Visión y audio: no disponible.

## Casos de uso

- Post-entrenamiento con SFT para asistentes de dominio: al ser un checkpoint base post-annealing, se puede afinar con datasets propios de instrucciones para construir asistentes especializados, aprovechando los 13,8B parámetros activos para reducir coste de inferencia frente a modelos densos de tamaño comparable.
- Razonamiento sobre repositorios y documentación extensa: la ventana de 1M tokens permite ingerir bases de código o manuales completos en una sola pasada, útil para análisis estático, generación de documentación y respuesta a preguntas sobre el repositorio.
- Agentes autónomos multi-paso: los resultados reportados en benchmarks agénticos (KernelBench, tareas de entorno real) lo hacen adecuado como política base para agentes que requieren planificación y ejecución de acciones encadenadas.
- Demostración formal de teoremas: su rendimiento en Lean 4.35 (FATE-H 93%/91%, FATE-X 47%/42%, Putnam 93,6%/91,6% tras Tiny-SFT) lo posiciona para pipelines de verificación formal y asistencia matemática.
- Generación y optimización de kernels: con Fast@1.2 del 73,6% y speedup geométrico de 2,60× en KernelBench, puede emplearse en tareas de síntesis y optimización de kernels de cómputo.
- Pre-entrenamiento continuado en dominios verticales: partiendo del checkpoint pre-annealing Phase3 se puede continuar el pre-entrenamiento con datos propios y annealing personalizado antes de la fase de decaimiento de learning rate.
- Evaluación comparativa de modelos base: sirve como referencia en pipelines de evaluación con lm-evaluation-harness y protocolos de recitación para medir contaminación.

## Benchmarks y rendimiento

| Evaluación | Resultado reportado |
|---|---|
| Evaluación base con prompting (media, lm-evaluation-harness, temperature=0) | 80,63 (#1 entre modelos base de 12B–15B activos) |
| Tiny-SFT capacidades generales (media, 18 tareas) | 76,30 (#1, gana 12 de 18) |
| Tiny-SFT agéntico | #1 en 5 de 6 benchmarks de entorno real; supera a Nemotron-3-Ultra-Base (550B-A55B) en los 6 |
| KernelBench (Fast@1.2 / speedup geométrico) | 73,6% / 2,60× |
| FATE-H (Lean 4.35, DeepSeek Harness / Codex) | 93% / 91% |
| FATE-X (Lean 4.35, DeepSeek Harness / Codex) | 47% / 42% |
| Putnam (Lean 4.35, DeepSeek Harness / Codex) | 93,6% / 91,6% |
| Tasa media de recitación (sonda L3) | 0,35% |

Los resultados detallados por tarea se presentan en las figuras de la model card (eval_base.png, eval_tinysft_general.png, eval_tinysft_agentic.png, eval_lean4_math.png, eval_ppl_uncheatable.png), no disponibles como cifras individuales en el texto proporcionado.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en BF16 ocupan aproximadamente 531 GB, por lo que la inferencia en precisión completa requiere múltiples GPUs de 80 GB (mínimo 7× A100/H100 de 80 GB, en la práctica 8 para margen de activaciones y caché KV).
- Cuantización: no se han publicado tipos de cuantización oficiales; a falta de GGUF/AWQ/GPTQ, no se puede estimar VRAM reducida con datos fiables.
- GPU recomendadas: clústeres de A100 80GB, H100 80GB o H200; el tamaño del repositorio (531,6 GB) hace inviable su carga en GPUs de consumo.
- GPU de consumo: no cabe en RTX 4090 (24 GB) ni en configuraciones multi-GPU de consumo razonables en BF16.
- Opciones de despliegue: transformers con custom_code (NexN3ForCausalLM); el tag endpoints_compatible sugiere compatibilidad con endpoints de Hugging Face. No se confirma soporte de vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Nex N3-266B-Base | 265,4B / 13,8B | 1M | Apache 2.0 | #1 en evaluación base (80,63) y Tiny-SFT general (76,30) |
| Nemotron-3-Ultra-Base | 550B / 55B | no disponible | no disponible | Superado por Nex N3 en Tiny-SFT general y en los 6 benchmarks agénticos, con ~4× parámetros activos |
| DeepSeek-V4-Flash | no disponible | no disponible | no disponible | Arquitectura de referencia (atención dispersa con indexador aprendido); Nex N3 modifica capas MoE, residual y omite MTP |
| Nex N3-266B-Phase3 | 265,4B / 13,8B | 1M | Apache 2.0 | Checkpoint pre-annealing (15,4T tokens, LR constante) para pre-entrenamiento continuado |

## Limitaciones y advertencias

- Es un checkpoint base, no alineado: no está optimizado para diálogo directo ni para seguir instrucciones sin SFT/RL previo.
- Idiomas limitados oficialmente a inglés y chino; el rendimiento en castellano no está evaluado ni garantizado.
- Riesgo de alucinación inherente a modelos base; la model card reporta baja recitación (0,35%) pero no elimina el riesgo en generación libre.
- La ventana de 1M tokens implica un coste de caché KV elevado; no se han publicado estimaciones de memoria por token de contexto.
- No se detallan tipos de cuantización oficiales, lo que limita el despliegue en hardware reducido.
- No se confirma soporte de tool calling ni de modo thinking en este checkpoint.
- Aunque la licencia es Apache 2.0, conviene revisar las condiciones de los datasets de pre-entrenamiento y del dataset Tiny-SFT para uso comercial.
- El tamaño del repositorio (531,6 GB) y la necesidad de custom_code en transformers añaden complejidad operativa en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nex-agi/Nex-N3-266B-Base
- Checkpoint pre-annealing Phase3: https://huggingface.co/nex-agi/Nex-N3-266B-Phase3
- Repositorio GitHub: https://github.com/sii-nex/Nex-N3-266B-Base
- Informe técnico (PDF): https://github.com/sii-nex/Nex-N3-266B-Base/tree/main/report.pdf
- Dataset de pre-entrenamiento: https://huggingface.co/datasets/nex-agi/Nex-N3-266B-Base-PretrainData
- Dataset Tiny-SFT: https://huggingface.co/datasets/nex-agi/Nex-N3-266B-Base-Tiny-SFT
- Space de exploración L0→L5: https://huggingface.co/spaces/nex-agi/Nex-N3-266B-Base-PretrainData
