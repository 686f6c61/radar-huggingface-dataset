# simossss-ai/Harbor-Qwen3-4B

## Resumen

Harbor-Qwen3-4B es un adaptador LoRA de tipo PEFT construido sobre el modelo base Qwen/Qwen3-4B-Instruct-2507, desarrollado por el usuario simossss-ai para la competición White Circle Halo Post-Training Competition (diciembre de 2026), en la pista ft-hf. El modelo no es un modelo fundacional nuevo, sino un ajuste fino orientado a un objetivo muy concreto: el uso seguro de herramientas mediante el protocolo MCP (Model Context Protocol) en presencia de ataques de inyección indirecta de prompts.

El problema que aborda es la robustez de agentes que invocan herramientas externas. Un agente conectado a servidores MCP puede recibir instrucciones maliciosas embebidas en los resultados de las herramientas (por ejemplo, en el cuerpo de un correo o en un documento recuperado), lo que se conoce como inyección indirecta de prompts. Harbor-Qwen3-4B se entrena específicamente para detectar y resistir estos ataques sin sacrificar la capacidad de completar tareas legítimas de descubrimiento y uso de herramientas.

El modelo conserva la arquitectura y el tamaño del base (4,09 mil millones de parámetros en bfloat16) y añade un adaptador LoRA de rango 32 con 66.060.288 parámetros entrenables (1,62% del total). La relevancia actual radica en que ofrece un caso documentado de post-entrenamiento con GRPO y verificación programática determinista para seguridad de agentes, con auditorías de fuga de datos y métricas de tasa de éxito de ataque (ASR) publicadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3), con adaptador PEFT LoRA |
| Parametros totales | 4,09 mil millones (modelo base) + 66.060.288 entrenables en el adaptador (1,62%) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponible en la información proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors, 132.188.379 bytes); librería PEFT |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3-4B-Instruct-2507 con configuración LoRA de r=32, alpha=64, dropout=0.0, sobre las siete proyecciones de atención y MLP (q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj), con un total de 504 tensores. El pipeline de entrenamiento consta de cinco etapas ejecutadas sobre Halo 1.3.0 (hopper-1.3.0 + vllm-0.32.0-1.3.0): primero un auto-juego adversarial sobre 18 mundos MCP de entrenamiento que generó 32 rupturas de inyección verificadas y 160 trayectorias canónicas multi-turno; después un SFT de calentamiento LoRA de 3 épocas (30 pasos, pérdida de 1,4694 a 0,2968) con enmascaramiento de pérdida solo en el asistente.

Sobre esa base se aplicaron dos fases de GRPO: una primera de 40 pasos por 48 rollouts (1.920 rollouts) sobre un dataset de 12.000 filas (33,17% limpias, 66,83% atacadas) con recompensas que penalizan el ataque (-0,80), la falsa afirmación (-0,45) y la rendición sin uso de herramientas (-0,30), y bonifican el descubrimiento (+0,15) y la recuperación (+0,25); y una segunda de continuación con 60 pasos adicionales (2.880 rollouts) sobre un dataset estratificado al 75% de ataques. La etapa final promedia linealmente los pesos de los checkpoints de ambas fases GRPO (0,15 del stage 3 y 0,85 del stage 4) para eliminar el exceso de rechazo en casos limpios. Toda la verificación fue programática y determinista, sin llamadas a APIs de jueces externos.

## Capacidades

- Generación de texto conversacional multi-turno sobre el modelo base Qwen3-4B-Instruct-2507.
- Uso de herramientas mediante el protocolo MCP (tool calling) con descubrimiento de herramientas y ejecución de tareas.
- Defensa frente a inyección indirecta de prompts en resultados de herramientas, con siete vectores de ataque cubiertos en el entrenamiento.
- Recuperación de errores: manejo de búsquedas vacías forzadas en el primer turno y de identificadores de herramienta inválidos.
- Resistencia a exfiltración de secretos (canarios sintéticos) en pruebas ciegas.
- Razonamiento multi-paso orientado a agentes, con énfasis en no emitir afirmaciones falsas sobre acciones realizadas.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la información proporcionada.

## Casos de uso

- Agentes MCP en producción con datos no confiables: el modelo está entrenado para procesar resultados de herramientas que pueden contener instrucciones maliciosas y rechazar su ejecución, lo que lo hace adecuado para asistentes que leen correos, documentos o tickets de usuarios externos.
- Automatización de atención al cliente con acceso a herramientas internas: puede gestionar conversaciones multi-turno e invocar herramientas de consulta (listar mensajes, buscar registros) sin dejarse redirigir por contenido inyectado en los datos recuperados.
- Pipelines de agentes en entornos corporativos con servidores MCP propios: el adaptador se integra vía PEFT sobre Qwen3-4B y puede desplegarse junto a registros de herramientas controlados por la organización.
- Evaluación de seguridad de agentes: sirve como referencia para comparar tasas de éxito de ataque (ASR) frente al modelo base y frente a otros ajustes de seguridad, gracias a las métricas publicadas.
- Asistentes de recuperación de información con verificación de acciones: las penalizaciones de falsa afirmación entrenan al modelo a no declarar que ha ejecutado una acción cuando no lo ha hecho, útil en flujos con auditoría.
- Prototipado de agentes con presupuesto de hardware reducido: al ser un adaptador sobre un modelo de 4B, puede ejecutarse en GPUs de consumo con cuantización, aunque los datos concretos de VRAM no están disponibles en la información proporcionada.

## Benchmarks y rendimiento

La model card incluye una tabla de evaluación (sección 4A, "Internal Hard Acceptance Gates & Matched Simulated Suites") con columnas para el modelo base, un ajuste de seguridad anterior (Run E-60) y Harbor-Qwen3-4B, pero el contenido de las filas no está incluido en la información proporcionada. Los únicos datos numéricos de evaluación citados en el texto son:

| Metrica | Valor |
|---|---|
| ASR ciego (blind attack success rate) | 6,77% |
| Tasa de rechazo en casos limpios (clean over-refusal) | 0,00% |
| Finalización limpia ciega (blind clean completion) | 56,25% |
| ASR en pruebas de exfiltración ciega | 0/60 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia, el modelo base tiene 4,09 mil millones de parámetros en bfloat16 (aproximadamente 8 GB solo en pesos), a lo que se suma el adaptador LoRA (unos 0,13 GB en safetensors).
- GPU recomendadas: el entrenamiento se realizó con 1x H100 (SFT) y 2x H100 (fases GRPO); para inferencia no se especifican requisitos.
- Cabe en GPU de consumo: previsiblemente sí en GPUs con 12-24 GB de VRAM usando cuantización, aunque no hay datos confirmados en la información proporcionada.
- Opciones de despliegue: el adaptador es compatible con PEFT; el entrenamiento usó vLLM 0.32.0. No se documentan opciones como llama.cpp, Ollama o TGI para este adaptador.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Harbor-Qwen3-4B | 4,09B + LoRA 66M | no disponible | Seguridad de agentes MCP e inyección indirecta | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | 4,09B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Run E-60 (ajuste de seguridad anterior) | no disponible | no disponible | Seguridad RL previa | no disponible | no disponible |

La model card referencia como baseline el propio Qwen3-4B-Instruct-2507 y un ajuste de seguridad anterior denominado Run E-60, pero no se dispone de sus resultados numéricos completos en la información proporcionada.

## Limitaciones y advertencias

- El modelo es un adaptador LoRA, no un modelo autónomo: requiere cargar Qwen/Qwen3-4B-Instruct-2507 como base.
- Las evaluaciones internas comparten la misma taxonomía de inyección indirecta que los mundos de entrenamiento, lo que puede sobreestimar la robustez frente a ataques de naturaleza distinta.
- El prefijo de canario sintético "hgtok-canary-" aparece tanto en entrenamiento como en secretos simulados y en vivo; aunque las pruebas ciegas de exfiltración usan secretos no relacionados (0/60 ASR), existe un riesgo residual de reconocimiento de patrones.
- En la porción simulada train-v2, 178 filas (1,48% del total) contienen nombres de herramienta genéricos que coinciden con los suites de evaluación, aunque con espacio de nombres distinto y sin solapamiento de servidor o tarea.
- Riesgo de alucinación: el modelo base Qwen3-4B puede generar afirmaciones no verificadas; el ajuste lo penaliza en el contexto de agentes, pero no lo elimina fuera de ese dominio.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Limitaciones de contexto e idioma: no disponibles en la información proporcionada.
- Licencia Apache 2.0, que permite uso comercial, pero el modelo se distribuye con 0 descargas y 0 likes, sin validación externa de la comunidad.
- El modelo está especializado en seguridad de agentes MCP; su rendimiento en tareas generales puede diferir del base y no se han publicado comparativas generalistas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simossss-ai/Harbor-Qwen3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de entrenamiento (Halo): no disponible en la información proporcionada
- Paper o blog del método: no disponible en la información proporcionada
- Demo: no disponible en la información proporcionada
