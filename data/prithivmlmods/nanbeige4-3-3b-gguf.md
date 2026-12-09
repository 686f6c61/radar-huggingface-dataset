# prithivMLmods/Nanbeige4.3-3B-GGUF

## Resumen

Nanbeige4.3-3B es un modelo de lenguaje compacto de tipo agéntico desarrollado por Nanbeige, construido sobre Nanbeige4.2-3B y publicado como pesos abiertos. Emplea una arquitectura Looped Transformer con 3B de parámetros no de embedding y una ventana de contexto de 524.288 tokens (512K), lo que lo sitúa en una categoría poco habitual para su tamaño. La versión aquí documentada es la cuantización GGUF publicada por prithivMLmods, que además incluye pesos de un modelo borrador DFlash 2 para decodificación especulativa.

El modelo se entrena mediante una etapa de destilación on-policy ponderada por recompensa (Reward-Weighted On-Policy Distillation, OPD) posterior al SFT y previa al RL, a partir de Nanbeige4.3-33B. Según la model card, supera a todas las baselines de ≤4B en los 41 benchmarks evaluados y lidera frente a modelos de 9B–15B en tareas de código, uso de herramientas, trabajo de oficina, investigación profunda y razonamiento.

Su relevancia actual radica en la combinación de tamaño reducido, contexto muy largo, soporte de modo thinking conmutables, tool calling en XML/JSON y licencia Apache 2.0, lo que facilita su despliegue en entornos con recursos limitados y su uso como modelo borrador o agente local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped Transformer (transformer con bucles) |
| Parametros totales | 872.445.184 (según safetensors); 3B no de embedding según model card |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 524.288 tokens (512K) |
| Tipos de cuantizacion | BF16, Q3_K_S, Q3_K_M, Q3_K_L, Q4_0, Q4_1, Q4_K_S, Q4_K_M, Q5_0, Q5_1, Q5_K_S, Q5_K_M, Q6_K, Q8_0; además variantes dflash2 en BF16 y Q8_0 |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

El modelo se basa en una arquitectura Looped Transformer, una variante que reutiliza bloques de cómputo en bucle para incrementar la profundidad efectiva sin aumentar proporcionalmente el número de parámetros. Cuenta con 3B de parámetros no de embedding y una ventana de contexto de 512K tokens, lo que permite procesar documentos extensos y conversaciones multi-turno de gran longitud.

El entrenamiento parte de Nanbeige4.2-3B y aplica una etapa de Reward-Weighted On-Policy Distillation (OPD) posterior al SFT y previa al RL, destilando desde Nanbeige4.3-33B. Esta etapa combina alineación reverse-KL densa a nivel de token con ponderación por pares de respuestas en turnos de recuperación de fallos y planificación crítica. El modelo soporta modo thinking conmutable mediante `enable_thinking`, `preserve_thinking`, y dispone de un modo Non-Thinking rápido. La variante DFlash 2 es un drafter de block-diffusion para decodificación especulativa que predice un bloque de tokens candidatos en una sola pasada, con decodificación sin pérdida (la salida greedy coincide exactamente con el modelo objetivo).

## Capacidades

- Generación de texto y razonamiento avanzado, con modo thinking conmutable y modo Non-Thinking rápido.
- Codificación: Terminal-Bench 2.1 (68.57) y SWE-bench Pro (67.85) según la model card.
- Uso de herramientas: tool calling en XML y JSON, con Claw-Eval (71.97) y Toolathlon-verified (64.80).
- Razonamiento matemático y científico: GPQA Diamond (89.40) y AIME 2026 (95.08).
- Investigación profunda: DRACO (64.22) y BrowseComp (48.83).
- Trabajo de oficina: WorkspaceBench Lite (58.17) y GDPval (71.37).
- Capacidades agénticas multi-paso y recuperación de fallos en planificación.
- Soporte multilingüe limitado a inglés y chino.
- Compatibilidad con decodificación especulativa mediante el drafter DFlash 2.

## Casos de uso

- Agentes de código autónomos: el modelo puede integrarse en pipelines de CI/CD y entornos como Claude Code o CodeBuddy Code, resolviendo tareas de parcheo y pruebas con SWE-bench Pro y Terminal-Bench 2.1 como referencia de rendimiento.
- Automatización de atención al cliente: gracias a su contexto de 512K tokens puede mantener conversaciones multi-turno con historial extenso y documentación de producto sin truncar.
- Investigación profunda asistida: con soporte de tool calling y navegación, adecuado para tareas de búsqueda y síntesis tipo BrowseComp o DRACO.
- Generación de código en producción: el tool calling en XML/JSON y el modo Non-Thinking rápido permiten integrarlo en servicios de autocompletado y revisión de código con baja latencia.
- Procesamiento de documentos largos: análisis de contratos, informes o bases de código completas gracias a la ventana de 512K tokens.
- Despliegue local en hardware de consumo: las cuantizaciones Q4_K_M (2,57 GB) y Q5_K_M (2,99 GB) caben en GPUs de consumo y permiten ejecución en portátiles.
- Modelo borrador para decodificación especulativa: el drafter DFlash 2 acelera la inferencia de modelos objetivo mayores en llama.cpp con `--spec-type draft-dflash`.

## Benchmarks y rendimiento

| Benchmark | Nanbeige4.3-3B | Referencia citada |
|---|---|---|
| Media global (41 benchmarks) | 50.67 | 39.19 (MiniCPM5-15B-A2.5B) |
| Terminal-Bench 2.1 | 68.57 | no disponible |
| SWE-bench Pro | 67.85 | no disponible |
| Claw-Eval | 71.97 | no disponible |
| Toolathlon-verified | 64.80 | no disponible |
| WorkspaceBench Lite | 58.17 | no disponible |
| GDPval | 71.37 | no disponible |
| DRACO | 64.22 | no disponible |
| BrowseComp | 48.83 | no disponible |
| GPQA Diamond | 89.40 | no disponible |
| AIME 2026 | 95.08 | no disponible |

Los datos proceden de la model card del autor; no se han verificado de forma independiente en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5 GB en Q4_K_M, 3 GB en Q5_K_M, 3,4 GB en Q6_K y 4,4 GB en Q8_0; 8,3 GB en BF16.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para cuantizaciones de 4 bits; A100 o H100 para BF16 y contextos muy largos.
- Cabe en GPU de consumo: sí, en RTX 3060, RTX 4060, RTX 4090 y similares con cuantizaciones Q4–Q5.
- Opciones de despliegue: Transformers, vLLM, SGLang, llama.cpp, Ollama y text-generation-inference.
- Latencia y throughput: no disponibles; la decodificación especulativa con DFlash 2 está diseñada para acelerar la generación local, pero no se proporcionan cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B | 3B no embedding | 512K | 50.67 media (41 benchmarks) | Apache 2.0 | GGUF y safetensors |
| MiniCPM5-15B-A2.5B | 15B (2,5B activos) | no disponible | 39.19 media | no disponible | no disponible |
| Modelos ≤4B de referencia | ≤4B | no disponible | Inferiores según model card | no disponible | no disponible |

La model card afirma que Nanbeige4.3-3B supera a todas las baselines de ≤4B y a modelos de 9B–15B en la media global. No se dispone de datos verificables de otros modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Idiomas limitados a inglés y chino; el rendimiento en castellano no está garantizado ni evaluado.
- Riesgo de alucinación inherente a modelos de 3B, especialmente en tareas de investigación profunda y razonamiento factual.
- El contexto de 512K tokens puede degradar la calidad en los extremos de la ventana; no se documentan pruebas de aguja en pajar.
- Los benchmarks citados proceden del autor y no han sido verificados de forma independiente.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Nanbeige4.3-3B.
- El drafter DFlash 2 requiere flags específicos en llama.cpp (`-md` / `--model-draft` / `--spec-draft-model` con `--spec-type draft-dflash`) y no es compatible con todos los backends.
- El número de parámetros reportado en safetensors (872 millones) difiere del dato de 3B no embedding de la model card; conviene verificar la configuración real antes de dimensionar el despliegue.

## Enlaces

- Hugging Face (GGUF): https://huggingface.co/prithivMLmods/Nanbeige4.3-3B-GGUF
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- Pesos BF16: https://huggingface.co/prithivMLmods/Nanbeige4.3-3B-GGUF/blob/main/Nanbeige4.3-3B.BF16.gguf
- Pesos dflash2 BF16: https://huggingface.co/prithivMLmods/Nanbeige4.3-3B-GGUF/blob/main/Nanbeige4.3-3B-dflash2.BF16.gguf
- Pesos dflash2 Q8_0: https://huggingface.co/prithivMLmods/Nanbeige4.3-3B-GGUF/blob/main/Nanbeige4.3-3B-dflash2.Q8_0.gguf
