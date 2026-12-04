# shkim0824/agentic-task

## Resumen

`shkim0824/agentic-task` es un snapshot de investigación publicado en Hugging Face que agrupa una colección de modelos entrenados para tareas de agente sobre el benchmark τ²-bench. No se trata de un único modelo, sino de un repositorio que contiene decenas de carpetas con checkpoints completos procedentes de distintos proyectos de investigación (SFT, RL con GRPO, modelos de decisión, escritores de rúbricas, reasoners UniR y estudiantes OPD). El autor, shkim0824, lo publica como material de reproducibilidad con fecha de corte 2026-11-30.

La mayor parte de los modelos derivan de la familia Qwen3 (Qwen3-4B, Qwen3-8B y Qwen3-30B-A3B) y de Qwen3.6-35B-A3B, por lo que heredan arquitecturas transformer densas o MoE según la variante. El foco es el uso de herramientas (tool-use) y la toma de decisiones multi-paso en entornos tipo τ²-bench, con técnicas como GRPO con crédito por árbol (P-tree), destilación y on-policy distillation (OPD).

El repositorio ocupa 610,7 GB y no incluye una model card convencional con especificaciones por modelo, sino una tabla de carpetas y ficheros de manifiesto (`RESTORE_MANIFEST.tsv`, `ALIASES.tsv`). Su relevancia es como artefacto de investigación reproducible para quienes trabajan en agentes con tool calling, no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (densa en Qwen3-4B/8B; MoE en Qwen3-30B-A3B y Qwen3.6-35B-A3B) |
| Parametros totales | Variable por carpeta: 4B, 8B, 30B-A3B (30B totales, 3B activos), 35B-A3B |
| Parametros activos | 3B en las variantes MoE (30B-A3B y 35B-A3B) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors, sin GGUF publicado) |
| Idiomas soportados | No disponible |
| Licencia | Mixta: cada modelo conserva la de su base (Qwen3 Apache-2.0; Qwen3.6 según su propia model card) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El repositorio agrupa checkpoints de varios pipelines. Por un lado, SFT sobre Qwen3-8B, Qwen3-30B-A3B y Qwen3-4B para τ²-bench, tomando el 8B como política base de proyectos posteriores. Sobre esa base se aplican variantes de RL con GRPO: outcome GRPO estándar, una variante "RL C" y P-tree credit GRPO con semilla 1, todas en el paso 100. También incluye modelos de decisión (DM-cmp y DM-Q) que eligen la mejor entre varias acciones candidatas, y un modelo de decisión entrenado desde cero (clean-room) sobre Qwen3-30B-A3B que emite una elección, una puntuación y probabilidades.

La rama UniR entrena reasoners junto a un backbone congelado Qwen3-30B-A3B-Thinking-2507 (con resultado τ² de 86,2), con variantes de 4B que actúan como profesor en los runs OPD. Los estudiantes OPD se obtienen por on-policy distillation. Los modelos UniR requieren el backbone público `Qwen/Qwen3-30B-A3B-Thinking-2507` y la carpeta `unir/` de serving colocada junto a ellos. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF/DPO más allá de GRPO.

## Capacidades

- Generación de texto y razonamiento orientado a tareas de agente.
- Tool calling y uso de herramientas en entornos τ²-bench.
- Toma de decisiones multi-paso con selección entre acciones candidatas (modelos DM).
- Emisión de elección, puntuación y probabilidades en los modelos de decisión clean-room.
- Escritura de rúbricas en puntos de decisión clave (writer_k3).
- Autoevaluación mediante checklists tras rondas de self-play (selfchk).
- Razonamiento con backbone Thinking-2507 en la familia UniR.
- Destilación y on-policy distillation para transferir capacidad a estudiantes más pequeños.
- Capacidades multilingües: no disponible.
- Modo thinking: presente solo en los modelos que dependen del backbone Thinking-2507.

## Casos de uso

- Investigación en agentes con tool use: usar los checkpoints SFT de Qwen3-8B como política base reproducible para comparar variantes de RL sobre τ²-bench.
- Evaluación de algoritmos de RL: los tres checkpoints de GRPO (outcome, RL C y P-tree) permiten comparar estrategias de asignación de crédito con el mismo punto de partida.
- Selección de acciones en pipelines agénticos: los modelos DM-cmp y DM-Q pueden integrarse como reranker de acciones candidatas generadas por otra política.
- Destilación a modelos pequeños: los reasoners UniR de 4B sirven como profesores para producir estudiantes OPD de menor coste.
- Generación de rúbricas de evaluación: writer_k3 puede emplearse para redactar criterios en puntos de decisión y alimentar pipelines de evaluación automática.
- Autoverificación de agentes: selfchk genera checklists que un agente puede usar para validar sus propios pasos antes de ejecutar acciones.
- Reproducibilidad de experimentos: el manifiesto `RESTORE_MANIFEST.tsv` permite reconstruir el estado exacto de los clusters de entrenamiento.

## Benchmarks y rendimiento

| Modelo / carpeta | Benchmark | Resultado |
|---|---|---|
| UniR 30B (tau2_unir_30b2507_30b2507_lr2e-5) | τ²-bench | 86,2 |
| DM-cmp (sft-cmp-rank3) | TTS@4 | +7,8 |
| DM-Q (sft-vq-rank3) | TTS@4 | +6,7 |

No se han publicado en la información disponible resultados de MMLU, HumanEval, GSM8K ni de los checkpoints SFT y GRPO individuales.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; orientativa según tamaño: ~8-10 GB para 4B en FP16, ~16-20 GB para 8B en FP16, ~60 GB para 30B-A3B en FP16 (3B activos reducen el coste de cómputo, no el de memoria).
- GPU recomendadas: A100 80 GB o H100 para los modelos de 30B/35B; RTX 4090 (24 GB) para los de 4B y 8B en FP16 o cuantizados.
- Consumer GPU: los modelos de 4B y 8B caben en RTX 4090 y en GPUs de 16 GB si se cuantizan; los MoE de 30B/35B no caben en consumer sin cuantización agresiva.
- Despliegue: los modelos UniR requieren el backbone `Qwen/Qwen3-30B-A3B-Thinking-2507` y la carpeta `unir/` de serving; para el resto, vLLM o TGI son opciones habituales para safetensors, aunque no se documenta soporte específico.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---|---|---|---|
| agentic-task (Qwen3-8B SFT/GRPO) | 8B | No disponible | Agentes τ²-bench, tool use | Apache-2.0 (base) |
| agentic-task (Qwen3-30B-A3B UniR) | 30B totales / 3B activos | No disponible | Razonamiento agéntico con backbone Thinking-2507 | Apache-2.0 (base) |
| Qwen3-8B base | 8B | No disponible en esta ficha | Modelo generalista | Apache-2.0 |
| Qwen3-30B-A3B-Thinking-2507 | 30B totales / 3B activos | No disponible en esta ficha | Razonamiento con modo thinking | Apache-2.0 |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un snapshot de investigación, no un modelo listo para producción; las carpetas son runs originales sin empaquetado uniforme.
- No hay model card por modelo con contexto, idiomas ni cuantizaciones; esos datos figuran como no disponibles.
- La licencia es mixta: cada checkpoint hereda la de su base (Qwen3 Apache-2.0; Qwen3.6 según su propia model card), lo que exige revisar caso por caso antes de uso comercial.
- Los modelos UniR no funcionan de forma aislada: dependen del backbone Thinking-2507 y de la carpeta `unir/` de serving.
- Riesgo de alucinación y sesgos: no documentado en la información disponible.
- El tamaño del repositorio (610,7 GB) dificulta la descarga y el almacenamiento; conviene usar `RESTORE_MANIFEST.tsv` para descargar solo las carpetas necesarias.
- Los resultados de τ²-bench (86,2) y TTS@4 (+7,8 / +6,7) proceden del autor y no se han verificado de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/shkim0824/agentic-task
- Backbone requerido por UniR: https://huggingface.co/Qwen/Qwen3-30B-A3B-Thinking-2507
