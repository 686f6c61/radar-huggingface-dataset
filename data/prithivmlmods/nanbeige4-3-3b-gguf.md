# prithivMLmods/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje compacto de tipo agéntico desarrollado por Nanbeige, construido sobre Nanbeige4.2-3B. Emplea una arquitectura Looped Transformer con 3B de parámetros no de embedding y una ventana de contexto de 524.288 tokens (512K). Su entrenamiento incluye una etapa de destilación on-policy ponderada por recompensa (Reward-Weighted On-Policy Distillation, OPD) a partir del modelo mayor Nanbeige4.3-33B, aplicada tras el SFT y antes del RL.

El modelo está orientado a tareas de agente: uso de herramientas, planificación multi-paso, recuperación de fallos y trabajo de oficina. Según la model card, supera a todas las baselines de 4B o menos en los 41 benchmarks evaluados y lidera frente a modelos de 9B-15B en tareas de código, uso de herramientas, investigación profunda y razonamiento. Soporta modo de pensamiento conmutable mediante `enable_thinking`, `preserve_thinking` y tool calling en XML/JSON.

La ficha que nos ocupa es la cuantización GGUF publicada por prithivMLmods, que incluye pesos completos en BF16, una batería de cuantizaciones K-quant e I-quant con calibración por matriz de importancia (imatrix) y un modelo borrador DFlash 2 para decodificación especulativa. La licencia es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Looped Transformer |
| Parámetros totales | 872.445.184 (dato de safetensors); 3B no de embedding según la model card |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantización | BF16, Q8_0, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, IQ4_XS, IQ4_NL |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Looped Transformer, un diseño en el que determinados bloques se reutilizan en bucle, lo que permite aumentar la profundidad efectiva sin incrementar proporcionalmente el número de parámetros. Cuenta con 3B de parámetros no de embedding y una ventana de contexto de 512K tokens.

El entrenamiento parte de Nanbeige4.2-3B y añade una etapa de destilación on-policy ponderada por recompensa (OPD) desde Nanbeige4.3-33B, situada después del SFT y antes del RL. Esta etapa combina alineación densa a nivel de token mediante reverse-KL con ponderación por pares de respuestas, centrada en turnos de recuperación de fallos y planificación crítica. La model card no detalla el número de tokens de entrenamiento ni la composición del dataset. La variante GGUF incorpora además un modelo borrador DFlash 2, un drafter de difusión por bloques para decodificación especulativa que predice un bloque completo de tokens candidatos en un único forward pass; el modelo objetivo verifica el bloque en un paso, por lo que la decodificación es sin pérdida (lossless) para greedy y preserva la distribución en muestreo.

## Capacidades

- Generación de texto y razonamiento, con modo de pensamiento conmutable mediante `enable_thinking` y `preserve_thinking`.
- Razonamiento matemático y científico (AIME 2026, GPQA Diamond según la model card).
- Generación y edición de código, incluyendo tareas de terminal y repositorios (Terminal-Bench 2.1, SWE-bench Pro).
- Tool calling en formatos XML y JSON.
- Uso de agentes y razonamiento multi-paso (Claw-Eval, Toolathlon-verified).
- Investigación profunda y navegación (DRACO, BrowseComp).
- Tareas de oficina y productividad (WorkspaceBench Lite, GDPval).
- Capacidades multilingües limitadas a inglés y chino.
- Modo Non-Thinking rápido que, según la model card, supera a rivales de 4B o menos con thinking activado.
- Decodificación especulativa con el drafter DFlash 2 incluido en el repositorio.

## Casos de uso

- Agentes de código en producción: el modelo puede integrarse en pipelines de CI/CD para resolver issues y editar repositorios, apoyándose en sus resultados en SWE-bench Pro y Terminal-Bench 2.1 y en el tool calling XML/JSON.
- Automatización de tareas de terminal: con 68,57 en Terminal-Bench 2.1 según la model card, es adecuado para agentes que ejecutan comandos y corrigen errores de forma iterativa.
- Asistentes de oficina y ofimática: sus resultados en WorkspaceBench Lite y GDPval lo orientan a tareas de generación de documentos, hojas de cálculo y flujos administrativos.
- Investigación profunda asistida: con 512K de contexto y resultados en DRACO y BrowseComp, puede gestionar sesiones de navegación y síntesis de fuentes extensas.
- Atención al cliente multi-turno: la ventana de 512K tokens permite mantener conversaciones largas con historial completo sin truncar.
- Despliegue local en hardware de consumo: las cuantizaciones IQ4_XS e IQ4_NL (2,38-2,49 GB) permiten ejecución en equipos con poca VRAM o RAM mediante llama.cpp u Ollama.
- Aceleración de inferencia local: el drafter DFlash 2 permite decodificación especulativa sin pérdida en llama.cpp con `--spec-type draft-dflash`.

## Benchmarks y rendimiento

Resultados publicados en la model card (sin verificación independiente):

| Benchmark | Nanbeige4.3-3B | Referencia citada |
|---|---|---|
| Media en 41 benchmarks | 50,67 | 39,19 (MiniCPM5-15B-A2.5B) |
| Terminal-Bench 2.1 | 68,57 | no disponible |
| SWE-bench Pro | 67,85 | no disponible |
| Claw-Eval | 71,97 | no disponible |
| Toolathlon-verified | 64,80 | no disponible |
| WorkspaceBench Lite | 58,17 | no disponible |
| GDPval | 71,37 | no disponible |
| DRACO | 64,22 | no disponible |
| BrowseComp | 48,83 | no disponible |
| GPQA Diamond | 89,40 | no disponible |
| AIME 2026 | 95,08 | no disponible |

La model card afirma que el modelo ocupa el primer puesto en CodeBuddy Code, DeepSeek Harness y Claude Code. No se han publicado resultados de benchmarks independientes en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,4-2,5 GB con IQ4_XS o IQ4_NL; 2,0-2,3 GB con cuantizaciones de 3 bits; 8,34 GB con BF16.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más para cuantizaciones de 4 bits (RTX 3060, RTX 4060, RTX 4090); A100 o H100 para BF16 y contextos muy largos.
- Cabe en GPU consumer: sí, con cuantizaciones de 3 y 4 bits en GPUs de 4-8 GB.
- Opciones de despliegue: Transformers, vLLM, SGLang, llama.cpp, Ollama y text-generation-inference.
- Decodificación especulativa: drafter DFlash 2 en BF16 (1,75 GB) o Q8_0 (931 MB), cargado con `-md`/`--model-draft`/`--spec-draft-model` y `--spec-type draft-dflash` en llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Nanbeige4.3-3B | 3B no de embedding | 512K | Apache 2.0 | GGUF y safetensors |
| MiniCPM5-15B-A2.5B | 15B (2,5B activos, MoE) | no disponible | no disponible | no disponible |
| Modelos ≤4B de referencia | ≤4B | no disponible | no disponible | no disponible |

La model card sitúa a Nanbeige4.3-3B por delante de MiniCPM5-15B-A2.5B en media de benchmarks (50,67 frente a 39,19) y de todas las baselines de 4B o menos en los 41 benchmarks evaluados. No se dispone de datos independientes que permitan verificar estas comparaciones.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información proporcionada.
- Riesgo de alucinación: inherente a los modelos generativos; no se han publicado evaluaciones específicas de factualidad.
- Idiomas: solo inglés y chino; el rendimiento en castellano no está garantizado.
- Contexto: aunque la ventana es de 512K tokens, el rendimiento efectivo en contextos muy largos no está verificado de forma independiente.
- Licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Nanbeige4.3-3B.
- Benchmarks: todos los resultados proceden de la model card del autor; no hay validación externa.
- Despliegue: las cuantizaciones de 3 bits (IQ3_XXS, Q3_K_S) degradan la calidad y no se recomiendan para producción.
- Decodificación especulativa: el drafter DFlash 2 debe cargarse junto al modelo objetivo; su uso incorrecto puede anular la aceleración.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Cuantizaciones GGUF oficiales: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Pesos BF16: https://huggingface.co/prithivMLmods/Nanbeige4.3-3B-GGUF/blob/main/Nanbeige4.3-3B.BF16.gguf
- Drafter DFlash 2 BF16: https://huggingface.co/prithivMLmods/Nanbeige4.3-3B-GGUF/blob/main/Nanbeige4.3-3B-dflash2.BF16.gguf
- Drafter DFlash 2 Q8_0: https://huggingface.co/prithivMLmods/Nanbeige4.3-3B-GGUF/blob/main/Nanbeige4.3-3B-dflash2.Q8_0.gguf
