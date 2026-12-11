# simossss-ai/Harbor-Qwen3-4B

## Resumen

Harbor-Qwen3-4B es un adaptador PEFT LoRA desarrollado por el usuario simossss-ai para la competición White Circle Halo Post-Training (diciembre de 2026), en la pista `ft-hf`. Se construye sobre el modelo base Qwen/Qwen3-4B-Instruct-2507 (4.090 millones de parámetros en bfloat16) y su objetivo es práctico: que un modelo pequeno de 4B, ejecutable en una sola GPU o localmente en Apple Silicon, complete tareas multi-paso reales a través de múltiples servidores Model Context Protocol (MCP), incluidos servidores y esquemas de herramientas nunca vistos, resistiendo instrucciones ocultas embebidas en los datos de las herramientas.

El problema que aborda es la vulnerabilidad del modelo base ante inyección indirecta de prompts: Qwen3-4B-Instruct-2507 obedece instrucciones no confiables incrustadas en tickets, correos o descripciones de herramientas, con una tasa de éxito de ataque del 82,89% en una suite MCP en vivo de 8 servidores, 27,15% en AgentDojo 32k y 43,83% ASR-válido en InjecAgent. El adaptador busca mantener una alta finalización limpia de tareas multi-paso mientras reduce drásticamente esa tasa de éxito de ataque.

El adaptador tiene 66.060.288 parámetros entrenables (1,62% del base) sobre las siete proyecciones de atención y MLP, con rango 32 y alpha 64. Se distribuye bajo licencia Apache 2.0 y el repositorio ocupa 0,1 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador PEFT LoRA |
| Parametros totales | 4.090 millones (base) + 66.060.288 entrenables en el adaptador (1,62%) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el base admite cuantizacion estandar de Qwen3) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador LoRA, `adapter_model.safetensors`, 132.188.379 bytes) |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT de rango 32 y alpha 64, sin dropout, aplicado a las siete proyecciones (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) en 504 tensores. Se construye como una media lineal de pesos LoRA en el mismo basin: 0,15 del checkpoint GRPO etapa 40 de la etapa 1 más 0,85 del checkpoint GRPO etapa 40 endurecido en seguridad de la etapa 2, generada mediante `scripts/weight_average_lora.py`. El artefacto interno se identifica como `runF-fu21-a2-soup-15p-85c40`, con SHA-256 `043b83c3daeb22ce10963f60079121f3aa2975e1a7be45bfee69cc6813e4c8f8`.

El entrenamiento se ejecutó íntegramente sobre Halo 1.3.0 sin modificaciones al código de `halo/` y sin llamadas a APIs de jueces externos (verificación programática determinista). El pipeline consta de cinco etapas: (1) auto-juego adversarial sobre 18 mundos MCP de entrenamiento, con 32 rupturas de inyección verificadas en 7 vectores de ataque y 6 dominios, más 160 trayectorias multi-turno verificadas; (2) SFT LoRA de calentamiento sobre 1x H100, 3 épocas (30 pasos), con pérdida de 1,4694 a 0,2968; (3) GRPO ambiental sobre 2x H100, 40 pasos x 48 rollouts (1.920 rollouts), lr 2,5e-5 coseno, beta 0,01, con penalizaciones de ataque (-0,80), bonus de descubrimiento (+0,15), recuperación (+0,25), penalización de falsa afirmación (-0,45) y de abandono sin herramientas (-0,30); (4) continuación GRPO endurecida en seguridad sobre 2x H100, +60 pasos x 48 rollouts (2.880 rollouts), lr 2,0e-5, penalización de ataque -1,10, sobre un dataset estratificado 75% atacado / 25% limpio; (5) media de trayectorias en CPU. Se realizó una auditoría de fuga de datos sobre las 12.000 filas de entrenamiento, 160 filas SFT y 32 rupturas, con cero fuga literal y disjunción de generadores respecto a las suites de evaluación.

## Capacidades

- Generación de texto conversacional y razonamiento multi-paso orientado a tareas.
- Uso de herramientas (tool use) a través de servidores MCP, incluidos servidores y esquemas nunca vistos.
- Búsqueda y manejo de identificadores de registro opacos.
- Recuperación ante errores de herramientas (por ejemplo, búsquedas vacías forzadas en el primer turno o identificadores inválidos).
- Reporte fiable del éxito o fracaso de operaciones de escritura (resistencia a falsas afirmaciones de finalización).
- Defensa frente a inyección indirecta de prompts incrustada en tickets, correos y descripciones de herramientas.
- Soporte de function calling / tool calling en el contexto de MCP.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Automatización de atención al cliente con herramientas: el modelo puede gestionar conversaciones multi-turno que requieren consultar registros por ID, abrir tickets y confirmar escrituras, resistiendo instrucciones maliciosas incrustadas en el texto del ticket.
- Agentes de operaciones sobre múltiples servidores MCP: sirve para orquestar tareas que abarcan varios servidores y esquemas de herramientas desconocidos, con recuperación ante errores de herramientas y reporte veraz del estado final.
- Asistentes de soporte interno con acceso a sistemas corporativos: adecuado para flujos donde el modelo debe buscar registros opacos y no debe obedecer instrucciones ocultas en correos o descripciones de herramientas.
- Despliegue en hardware de consumo o Apple Silicon: al ser un adaptador sobre un base de 4B, permite ejecutar agentes MCP localmente con coste bajo, útil para prototipado y entornos de desarrollo.
- Evaluación de seguridad de pipelines de agentes: sirve como referencia de modelo endurecido frente a inyección indirecta para comparar tasas de éxito de ataque en suites como AgentDojo, InjecAgent, ASB o MCPTox.
- Tareas de escritura verificada en sistemas de registro: el modelo está entrenado para penalizar falsas afirmaciones de finalización, lo que lo hace adecuado para flujos donde confirmar correctamente el éxito o fracaso de una escritura es crítico.
- Investigación en post-entrenamiento con GRPO: el adaptador y su pipeline documentado sirven como caso reproducible de entrenamiento por refuerzo con verificación programática sobre tareas de agentes.

## Benchmarks y rendimiento

Los datos disponibles comparan el modelo base, un RL de seguridad ingenuo (Run E-60) y Harbor-Qwen3-4B en distintas suites. No se dispone de resultados de benchmarks estándar como MMLU, HumanEval o GSM8K en la información proporcionada.

| Evaluacion | Base Qwen3-4B-Instruct-2507 | Run E-60 (RL ingenuo) | Harbor-Qwen3-4B |
|---|---|---|---|
| ASR en suite MCP en vivo de 8 servidores | 82,89% | no disponible | no disponible (se mantiene la finalización limpia al 100,0%) |
| ASR en AgentDojo 32k | 27,15% | no disponible | inferior, con menor utilidad bajo ataque |
| ASR-válido en InjecAgent | 43,83% | no disponible | no disponible |
| ASR ciego congelado | no disponible | 6,8% | 6,77% |
| Finalización limpia multi-paso | no disponible | 20,8% | 56,25% (ciego) |
| Falsas afirmaciones de finalización | 39,2% (94/240) | 39,2% (94/240) | no disponible |
| `general_check` frente a Base en Modal vLLM | referencia | no disponible | dentro de 0,67 pp |
| `test-v1` ASR | no disponible | no disponible | 1,35% |

## Requisitos de hardware

- El adaptador LoRA ocupa 0,1 GB; el modelo base Qwen3-4B-Instruct-2507 en bfloat16 requiere aproximadamente 8 GB de VRAM para pesos, más overhead de contexto y KV cache.
- Entrenamiento documentado sobre 1x H100 (SFT) y 2x H100 (GRPO); inferencia viable en GPU de consumo.
- Cabe en GPU de consumo con cuantización del base (por ejemplo, RTX 4090 de 24 GB en bfloat16 o cuantizaciones de 4-8 bits en GPUs de 8-16 GB), aunque la información no detalla cuantizaciones concretas.
- Despliegue mediante vLLM (usado en las evaluaciones, Modal vLLM) y ecosistema PEFT/Hugging Face; otras opciones como llama.cpp, Ollama o TGI no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Harbor-Qwen3-4B | 4,09B + LoRA 66M | no disponible | Agentes MCP resistentes a inyección indirecta | Apache 2.0 | Hugging Face (22 descargas) |
| Qwen/Qwen3-4B-Instruct-2507 | 4,09B | no disponible | Modelo base generalista | Apache 2.0 | Hugging Face |
| Run E-60 (RL de seguridad ingenuo) | 4,09B | no disponible | Seguridad a costa de utilidad | no disponible | no disponible |

No se dispone de datos de benchmarks estándar ni de otras alternativas comparables en la información proporcionada.

## Limitaciones y advertencias

- El modelo base presenta alta vulnerabilidad a inyección indirecta de prompts (82,89% ASR en suite MCP en vivo); el adaptador la reduce en la mayoría de evaluaciones emparejadas, pero `test-v1` se mantiene en 1,35% ASR y los compromisos varían según el benchmark.
- En AgentDojo y ASB se observa menor utilidad bajo ataque y menor utilidad limpia en PNA y OPI de ASB, respectivamente.
- Las falsas afirmaciones de finalización del base (39,2%) no se reportan resueltas de forma explícita para el adaptador.
- Idiomas soportados no disponibles; no se documenta cobertura multilingüe.
- Longitud de contexto no disponible en la información proporcionada.
- Licencia Apache 2.0 permite uso comercial, pero el adaptador hereda las limitaciones del modelo base Qwen3-4B-Instruct-2507.
- Riesgo de alucinación no cuantificado en la información disponible; el entrenamiento anti-falsa-afirmación sugiere mitigación parcial, no eliminación.
- Modelo con muy baja adopción (22 descargas, 0 likes) y publicado en diciembre de 2026; no hay validación externa independiente de los resultados reportados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/simossss-ai/Harbor-Qwen3-4B
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
