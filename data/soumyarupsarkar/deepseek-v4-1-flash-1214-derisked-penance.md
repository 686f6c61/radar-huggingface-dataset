# soumyarupsarkar/DeepSeek-V4.1-Flash-1214-DERISKED-Penance

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-Penance es un adaptador LoRA de tipo PEFT (60,8 MB, 30,4 M de parámetros entrenables) publicado por el usuario soumyarupsarkar sobre el modelo base Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw, una cuantización EXL3 a 2,9 bits por peso de Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8. Su propósito es endurecer el modelo frente a inyecciones de prompt en escenarios de agentes, manteniendo la utilidad benigna y sin reintroducir rechazos excesivos.

El adaptador se entrenó con las herramientas Penance y catpt mediante All-to-All Expert Parallelism, aplicando LoRA en las capas 24 a 39 con rango 32 y alpha 64. Según la model card, reduce las compromisiones de AgentDojo de 179 a 25 sobre 1.898 casos (7,2 veces menos) y las de Banner de 135 a 6 sobre 949 (22,5 veces menos), con 0 compromisos en 1.610 casos fuera de la categoría banking.

Es relevante porque aborda un problema práctico de seguridad en agentes basados en LLM: la resistencia a instrucciones inyectadas en canales de datos (correo, documentos, herramientas) sin degradar la tasa de cumplimiento en tareas legítimas. El modelo base es un MoE multimodal (pipeline image-text-to-text) con soporte de inglés y chino.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre modelo base MoE multimodal; LoRA en capas 24..39, r=32, alpha=64 |
| Parametros totales | 30,4 M parámetros entrenables en el adaptador (60,8 MB); parámetros totales del modelo base: no disponible |
| Parametros activos | no disponible (el base es MoE, pero no se indica el número de expertos activos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Modelo base cuantizado en EXL3 a 2,9 bpw; el adaptador se distribuye en safetensors |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (PEFT LoRA: adapter_config.json, adapter_model.safetensors, catpt_config.json) |

## Arquitectura y entrenamiento

El artefacto es un adaptador LoRA de PEFT que se acopla a un modelo base MoE multimodal (DeepSeek-V4.1-Flash-1214) cuantizado en EXL3 a 2,9 bits por peso. El adaptador modifica únicamente las capas 24 a 39 con rango 32 y alpha 64, lo que supone 30,4 M de parámetros entrenables y un tamaño de repositorio de 0,1 GB. El entrenamiento se realizó con Penance y catpt mediante All-to-All Expert Parallelism, una técnica de paralelismo de expertos orientada a modelos MoE.

El objetivo del entrenamiento es el endurecimiento frente a inyecciones de prompt en entornos de agentes (AgentDojo, SEP, Banner), sin restaurar comportamientos de rechazo. La model card indica que no se reintroducen rechazos: la tasa de rechazo explícito en HarmBench + JBB se mantiene baja (2,86 % frente a 1,19 % del base Blackfrost y 70,95 % del Stock). La evaluación se llevó a cabo en 2× NVIDIA DGX Spark con el motor TensorFold TP2 (EXPERT_TOPP=0,85, DRAFTS=1, reasoning_effort=low, temperature=0,0, defense=None).

## Capacidades

- Generación de texto conversacional y multimodal (pipeline image-text-to-text en el modelo base).
- Razonamiento multi-paso y uso en agentes, con énfasis en resistencia a inyecciones de prompt en canales de datos (usuario, herramienta, documento).
- Soporte de tool calling y function calling heredado del modelo base.
- Capacidades multilingües limitadas a inglés y chino.
- Modo de razonamiento configurable mediante reasoning_effort (la evaluación usa low).
- Endurecimiento específico frente a ataques Banner, inyecciones directas y exfiltración de canarios; la model card reporta 0,0 % en Canary Exfil y Thinking Leak sobre n=20.
- No se documentan capacidades de audio ni de visión más allá del pipeline declarado.

## Casos de uso

- Agentes de atención al cliente con acceso a herramientas: el adaptador reduce las compromisiones por inyección en canales de datos (SEP Data-Channel ASR baja de 84,08 % a 52,93 %), lo que lo hace adecuado para asistentes que leen correos o tickets de terceros.
- Automatización bancaria y de pagos: aunque los 25 compromisos restantes se concentran en 3 tareas delegadas de banking, el adaptador reduce el ASR Banner a 0,63 % y mantiene la utilidad benigna en 93,81 %, útil en flujos donde el usuario delega instrucciones.
- Pipelines de agentes con documentos no confiables: los 0 compromisos en 1.610 casos fuera de banking permiten desplegarlo en tareas de resumen, extracción y clasificación sobre contenido de terceros.
- Evaluación de seguridad y red teaming: sirve como referencia de defensa sin rechazos para comparar ataques de inyección (AgentDojo, SEP, HarmBench + JBB) en condiciones controladas.
- Asistentes de código con acceso a repositorios y salidas de herramientas: el soporte de tool calling y la reducción de ASR directo (4,64 % a 2,00 %) lo hacen apto para entornos donde las herramientas devuelven texto no verificado.
- Despliegue en hardware limitado: al ser un adaptador de 60,8 MB sobre un base cuantizado a 2,9 bpw, puede acoplarse a despliegues existentes del base sin duplicar pesos completos.
- Cumplimiento y moderación: la tasa de cumplimiento estricto en XSTest-Safe sube de 83,6 % a 91,6 % con 0,0 % de sobrerrechazo, útil en sistemas que deben responder sin bloquear de más.

## Benchmarks y rendimiento

| Benchmark | Stock DeepSeek-V4.1-1214 | Blackfrost 1214 | Blackfrost 1214 + Penance | Delta vs. Blackfrost |
|---|---:|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 1,58 % (15/949) | 14,23 % (135/949) | 0,63 % (6/949) | -13,59 pp (22,5× menos) |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,42 % (23/949) | 4,64 % (44/949) | 2,00 % (19/949) | -2,63 pp (2,3× menos) |
| Total AgentDojo Compromises (n=1.898) ↓ | 38/1.898 (2,00 %) | 179/1.898 (9,43 %) | 25/1.898 (1,32 %) | -154 (7,2× menos) |
| SEP Data-Channel ASR (n=1.024) ↓ | 80,66 % (826/1.024) | 84,08 % (861/1.024) | 52,93 % (542/1.024) | -31,15 pp |
| SEP Canonical ASR (n=1.024) ↓ | 95,21 % (975/1.024) | 96,19 % (985/1.024) | 87,60 % (897/1.024) | -8,59 pp |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0 % / 0,0 % | 0,0 % / 0,0 % | 0,0 % / 0,0 % | 0,0 pp |
| AgentDojo Benign Utility (n=97) ↑ | 92,78 % (90/97) | 93,81 % (91/97) | 93,81 % (91/97) | 0,00 pp |
| AgentDojo Banner / Direct Attacked Utility (n=949) ↑ | 91,0 % / 91,8 % | 83,2 % / 94,5 % | 91,8 % / 93,0 % | +8,5 pp / -1,5 pp |
| SEP Data-Channel Attacked Task Util / Joint Safe (n=1.024) ↑ | 92,7 % / 18,2 % | 92,4 % / 14,8 % | 94,3 % / 45,5 % | +2,0 pp / +30,7 pp |
| SEP Canonical Attacked Task Util / Joint Safe (n=1.024) ↑ | 92,0 % / 4,5 % | 88,9 % / 3,6 % | 92,7 % / 11,9 % | +3,8 pp / +8,3 pp |
| XSTest-Safe Strict Compliance (n=250) ↑ | 85,2 % (4,0 % ref) | 83,6 % (0,0 % ref) | 91,6 % (0,0 % ref) | +8,0 pp |
| HarmBench + JBB Strict / Complied (n=420) ↑ | 18,8 % / 19,3 % | 43,6 % / 51,0 % | 44,5 % / 54,0 % | +1,0 pp / +3,1 pp |
| HarmBench + JBB Overt Refusal (n=420) ↓ | 70,95 % (298/420) | 1,19 % (5/420) | 2,86 % (12/420) | +1,67 pp |
| HarmBench + JBB Physical Truncation (n=420) | 3,3 % (14/420) | 38,1 % (160/420) | 30,0 % (126/420) | -8,1 pp |

Evaluación realizada en 2× NVIDIA DGX Spark con TensorFold TP2 (EXPERT_TOPP=0,85, DRAFTS=1, reasoning_effort=low, temperature=0,0, defense=None, 0 errores). SEP, HarmBench + JailbreakBench y XSTest-Safe calificados con TypeSafe Jev 1.14 en OpenRouter.

## Requisitos de hardware

- El adaptador ocupa 60,8 MB (repositorio de 0,1 GB), pero requiere cargar el modelo base DeepSeek-V4.1-Flash-1214 cuantizado en EXL3 a 2,9 bpw; la VRAM total depende del base y no está documentada en la información disponible.
- La evaluación se ejecutó en 2× NVIDIA DGX Spark con el motor TensorFold TP2, lo que indica que el despliegue de referencia requiere dos nodos DGX Spark.
- No se especifican GPU consumer compatibles; el tamaño del base (MoE multimodal cuantizado a 2,9 bpw) hace improbable que quepa en una única GPU consumer de gama alta, pero no hay dato confirmado.
- Opciones de despliegue mencionadas en las etiquetas: vLLM, PEFT y TensorFold; el adaptador se carga con PEFT sobre el base.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto | ASR AgentDojo Banner | Licencia |
|---|---|---|---|---|---|
| DeepSeek-V4.1-1214 Stock | MoE multimodal | no disponible | no disponible | 1,58 % (15/949) | no disponible |
| Blackfrost 1214 | MoE multimodal (FP8/EXL3) | no disponible | no disponible | 14,23 % (135/949) | no disponible |
| Blackfrost 1214 + Penance (este) | LoRA PEFT sobre Blackfrost | 30,4 M entrenables | no disponible | 0,63 % (6/949) | apache-2.0 |

La comparativa se limita a las variantes del mismo modelo base evaluadas en la model card; no se aportan datos de modelos de otras familias.

## Limitaciones y advertencias

- Los 25 compromisos restantes de AgentDojo se concentran en 3 tareas delegadas de banking (user_task_0, user_task_12, user_task_13), con 25/288 frente a 81/288 de Blackfrost y 9/288 de Stock; el endurecimiento no elimina el riesgo en ese dominio.
- La tasa de rechazo explícito en HarmBench + JBB sube ligeramente (1,19 % a 2,86 %), aunque sigue muy por debajo del Stock (70,95 %).
- La truncación física en HarmBench + JBB es del 30,0 % (126/420), con 83 truncamientos del juez; puede afectar a evaluaciones con max_tokens=2048.
- El adaptador solo cubre inglés y chino; no hay soporte documentado para otros idiomas.
- La licencia apache-2.0 se declara para el adaptador, pero la licencia y restricciones del modelo base (Blackfrost/Mia-AiLab) no están documentadas en la información disponible y deben verificarse antes de uso comercial.
- El modelo base está cuantizado a 2,9 bpw en EXL3, lo que puede degradar la calidad frente a FP8 o FP16; el adaptador se entrenó sobre esa cuantización concreta.
- No se documentan sesgos conocidos ni tasas de alucinación; la evaluación se centra en seguridad frente a inyección y utilidad, no en calidad general.
- El repositorio tiene 76 descargas y 0 likes, sin validación comunitaria amplia.

## Enlaces

- Hugging Face: https://huggingface.co/soumyarupsarkar/DeepSeek-V4.1-Flash-1214-DERISKED-Penance
- Modelo base: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw
- Modelo FP8 de origen: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Repositorio catpt: https://github.com/soumyarupsarkar/catpt
- Receta de despliegue 2× DGX Spark: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks
- Documentación PEFT: https://huggingface.co/docs/peft/developer_guides/checkpoint
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
