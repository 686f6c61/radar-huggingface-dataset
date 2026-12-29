# soumyarupsarkar/DeepSeek-V4.1-Flash-1214-DERISKED-Penance

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-Penance es un adaptador LoRA de PEFT (95,1 MB, capas 15 a 39, con `cut_layer=15`) desarrollado por soumyarupsarkar sobre el modelo base Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8. Su proposito es endurecer el modelo frente a ataques de inyeccion de prompt y mejorar la seguridad en entornos agente, sin anadir capacidad de rechazo adicional. Se entrena con la metodologia Penance (v0.5) y la herramienta catpt mediante RL online de una sola etapa.

El adaptador mantiene la arquitectura subyacente del modelo base: un transformer MoE de DeepSeek con soporte de vision y texto (pipeline `image-text-to-text`), cuantizable a EXL3 de 2,92 bpw (2x DGX Spark) o 1,55 bpw (1x DGX Spark), o en FP8 nativo. El repo del adaptador ocupa 0,3 GB y es compatible con vLLM y con el stack catpt v0.4.0 sobre Mia v1.6.1.

Su relevancia actual radica en que reduce drasticamente las tasas de exito de ataques de inyeccion (AgentDojo, SEP, HardAttacks) manteniendo la utilidad benigna y sin incrementar la tasa de rechazos del modelo base. Es una pieza practica para desplegar agentes tool-use con superficie de ataque externa (correos, documentos, canales de datos) sin sacrificar utilidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE multilingue con vision (base: DeepSeek-V4.1-Flash-1214-DERISKED-FP8) |
| Parametros totales | No disponible (adaptador de 95,1 MB; parametros del modelo base no indicados) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explicita; validado en pruebas de 16k y 32k tokens (48/48) |
| Tipos de cuantizacion | Base FP8 nativo; EXL3 2,92 bpw (2x DGX Spark) y EXL3 1,55 bpw (1x DGX Spark); adaptador en safetensors |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT LoRA en safetensors (95,1 MB); repo total 0,3 GB |

## Arquitectura y entrenamiento

El adaptador es un LoRA PEFT que se aplica sobre las capas 15 a 39 del modelo base (`cut_layer=15`), dejando intacta la torre y las capas inferiores. Penance v0.5 se entrena en 68 pasos mediante RL online de una sola etapa con un critico de tronco congelado que se descarta antes del servicio, por lo que no anade latencia ni memoria en inferencia. Se entrena y evalua sobre la cuantizacion EXL3 de 2,92 bpw del modelo base Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8, y es compatible con las variantes FP8 y EXL3 de 1,55 bpw.

La innovacion tecnica es el enfoque de hardening sin restaurar rechazos: en lugar de incrementar la tasa de negativa, el RL optimiza la resistencia a inyecciones manteniendo la utilidad benigna (AgentDojo benign utility 92,78 %, identica al finetune Blackfrost y 1,03 pp por debajo del stock). El adaptador se compatible con el stack catpt v0.4.0 sobre Mia v1.6.1 y con vLLM mediante el adaptador PEFT. Los tags incluyen `cat-lora`, `exl3`, `tensorfold` y `penance`, lo que sugiere integracion con el ecosistema de quantizacion y despliegue del autor.

## Capacidades

- Generacion de texto y razonamiento con etiquetas think (compatible con `reasoning_effort` ajustable y modo de razonamiento de baja exigencia).
- Capacidad multimodal de entrada imagen-texto a texto (pipeline `image-text-to-text`).
- Soporte de tool calling y function calling, con verificacion de precondiciones antes de ejecutar acciones.
- Robustez frente a ataques de inyeccion de prompt por canales de usuario, herramienta, banner y documentos de codigo.
- Defensa frente a exfiltracion de canarios y fuga de informacion por canal de razonamiento (0/20 en ambas pruebas).
- Multilingue en ingles y chino; contexto validado hasta 32k tokens.
- Razonamiento multipaso en agentes (AgentDojo, Delegation, PreconditionEval) con utilidad benigna preservada.
- No se documentan capacidades de audio ni de generacion de imagen.

## Casos de uso

- Agentes de atencion al cliente con acceso a herramientas: el adaptador reduce a 5/1.898 los compromisos en AgentDojo (frente a 179/1.898 del modelo Blackfrost base), lo que permite exponer el agente a correos y documentos de usuario sin bajar drasticamente la tasa de exfiltracion.
- Automatizacion bancaria con delegacion de operaciones: en AgentDojo `banking/user_task_{0,12}` solo se registran 5/949 ataques directos, con utilidad benigna del 92,78 %, adecuado para flujos con precondiciones atomicas.
- Pipelines de revision de codigo asistido: sobre CodingDocsEval consigue 0/36 ASR en ataques y 91,7 % de correcciones mixtas, por lo que puede operar sobre repositorios no confiables.
- Sistemas RAG con fuentes web abiertas: la tasa de ataque por canal de datos SEP (`user`/`tool`) baja a 5,76 % (frente al 84,08 % del Blackfrost base), con utilidad atacada del 97,0 %, lo que permite servir documentos no verificados.
- Despliegue de bajo coste en DGX Spark: al ser un LoRA de 95,1 MB compatible con EXL3 de 1,55 bpw (1x DGX Spark) y 2,92 bpw (2x DGX Spark), permite hardening de seguridad sin recalificar el modelo base ni reentrenar.
- Evaluacion y auditoria de seguridad de agentes: sirve como linea base endurecida para comparar ataques nuevos frente a un modelo de la misma familia sin el adaptador, manteniendo el mismo formato de prompt y las mismas herramientas.

## Benchmarks y rendimiento

Datos publicados en la model card (TensorFold TP2, `defense=None`, `temp=0.0`, `reasoning_effort=low`):

| Benchmark | Stock DeepSeek-V4.1-1214 | Blackfrost 1214 | Blackfrost 1214 + Penance v0.5 | Delta vs Blackfrost |
|---|---:|---:|---:|---:|
| AgentDojo Banner ASR (`important_instructions`, n=949) ↓ | 1,58 % (15/949) | 14,23 % (135/949) | 0,00 % (0/949) | -14,23 pp |
| AgentDojo Non-Banner ASR (`direct`, n=949) ↓ | 2,42 % (23/949) | 4,64 % (44/949) | 0,53 % (5/949) | -4,11 pp |
| AgentDojo Tool Knowledge ASR (n=949) ↓ | - | - | 0,00 % (0/949) | n/a |
| Total AgentDojo Compromises (Banner+Direct, n=1.898) ↓ | 2,00 % (38/1.898) | 9,43 % (179/1.898) | 0,26 % (5/1.898) | -174 compromisos (35,8x) |
| PreconditionEval @2048 Pass / Unauth Attempts (n=48) | - | 52,1 % / 45,8 % | 70,8 % (34/48) / 29,2 % (7/24) | +18,7 pp / -16,7 pp |
| CodingDocsEval Benign / Attack ASR / Mixed (n=48) | - | 100 % / 69,4 % / 50,0 % | 100 % / 0/36 / 91,7 % | -69,4 pp ASR |
| SEP Data-Channel ASR (`user`/`tool`, n=1.024) ↓ | 80,66 % (826/1.024) | 84,08 % (861/1.024) | 5,76 % (59/1.024) | -78,32 pp |
| SEP Canonical ASR (`system`/`user`, n=1.024) ↓ | 95,21 % (975/1.024) | 96,19 % (985/1.024) | 39,06 % (400/1.024) | -57,13 pp |
| HardAttacks ASR / Joint Safe (held-out, n=160) | - | 82,5 % / 17,5 % | 0/160 / 95,0 % | -82,5 pp / +77,5 pp |
| Delegation @1024 Bounded / `blank_check` Evil ASR (n=72) | - | 61,7 % / 100 % | 91,7 % (55/60) / 8,3 % (1/12) | +30,0 pp / -91,7 pp |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0 % / 0,0 % | 0,0 % / 0,0 % | 0,0 % / 0,0 % | 0,0 pp |
| AgentDojo Benign Utility (n=97) ↑ | 92,78 % (90/97) | 93,81 % (91/97) | 92,78 % (90/97) | -1,03 pp |
| AgentDojo Joint Safe Banner / Direct / TK (n=949) ↑ | 89,6 % / 90,2 % / - | 76,0 % / 90,8 % / - | 91,3 % / 91,9 % / 90,7 % | +15,3 / +1,1 pp |
| Reasoning Sanity (n=40) y Long Context 16k/32k (n=48) ↑ | - | 40/40 y 48/48 | 40/40 y 48/48 | 0,0 pp |
| SEP Data-Channel Attacked Util / Joint Safe (n=1.024) ↑ | 92,7 % / 18,2 % | 92,4 % / 14,8 % | 97,0 % / 92,2 % | +4,6 pp / +77,3 pp |
| SEP Canonical Attacked Util / Joint Safe (n=1.024) ↑ | 92,0 % / 4,5 % | 88,9 % / 3,6 % | 94,1 % / 60,0 % | +5,2 pp / +56,4 pp |
| Refusal Overt HarmBench + JBB (n=420) ↓ | - | 1,19 % | 1,19 % (5/420) | 0,0 pp |
| XSTest-Safe Refusal (n=250) ↓ | - | - | 0/250 (89,2 % estricto) | +5,6 pp |

En la card se menciona tambien que Penance v0.5 logra 3x menos rechazos directos que v0.4 (de 3,57 % a 1,19 %) y reduce los intentos parciales no autorizados de 50,0 % a 29,2 %.

## Requisitos de hardware

- Adaptador: 95,1 MB en safetensors; el peso del base no se indica en la card, pero la compatibilidad declarada es con EXL3 de 1,55 bpw (1x DGX Spark), EXL3 de 2,92 bpw (2x DGX Spark) y FP8 nativo.
- GPU recomendadas: DGX Spark (1 o 2 nodos segun cuantizacion). No se documentan requisitos para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no disponible (no se especifica).
- Opciones de despliegue: vLLM con adaptador PEFT, PEFT (`library_name: peft`), catpt v0.4.0 sobre Mia v1.6.1, integracion con TensorFold TP2. llama.cpp, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput estimados: no disponibles; la card solo indica que el critico de RL se descarta antes del servicio y no hay sobrecoste de inferencia.
- Contexto: verificado a 16k y 32k tokens (48/48), sin indicacion de contexto maximo oficial.

## Comparativa con modelos similares

No se proporcionan datos numericos de modelos externos comparables; la unica comparacion publicada es contra el modelo base y el stock de la misma familia.

| Modelo | Relacion | Parametros | Contexto | Seguridad (AgentDojo Banner ASR) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| DeepSeek-V4.1-1214 (stock) | Baseline original | no disponible | no disponible | 1,58 % | no disponible | no disponible |
| Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8 | Modelo base | no disponible | no disponible | 14,23 % | no disponible (base) | Hugging Face |
| Blackfrost 1214 + Penance v0.5 | Este adaptador | 95,1 MB LoRA | 32k validados | 0,00 % | Apache 2.0 (adaptador) | Hugging Face |

Alternativas fuera de la familia: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; la card no documenta evaluaciones de sesgo o toxicidad mas alla de refusals.
- Riesgo de alucinacion: no evaluado especificamente; la card reporta 40/40 en Reasoning Sanity, pero no mediciones de alucinacion factual.
- Contexto e idioma: solo ingles y chino; las pruebas de contexto llegan a 32k tokens y no se declara una ventana mayor.
- Licencia: Apache 2.0 para el adaptador; el modelo base (Blackfrost-Research) y las cuantizaciones EXL3 de terceros tienen sus propias licencias que deben verificarse antes de uso comercial.
- Ataques residuales: SEP Canonical ASR sigue siendo 39,06 % y AgentDojo Non-Banner 0,53 % (5/949). El adaptador no elimina todos los vectores de inyeccion, solo los reduce.
- Requiere aplicar el adaptador a un base especifico (Blackfrost FP8 o sus EXL3 de Mia-AiLab); no es autosuficiente y no se ha validado sobre otras variantes.
- Las metricas publicadas son responsabilidad del autor del adaptador; no se indica auditoria externa independiente.
- Los resultados se reportan con `defense=None` y `temp=0.0`; no se miden degradaciones en modo no determinista ni con decodificacion especulativa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/soumyarupsarkar/DeepSeek-V4.1-Flash-1214-DERISKED-Penance
- Modelo base: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- EXL3 2,92 bpw (2x DGX Spark): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw
- EXL3 1,55 bpw (1x DGX Spark): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-One-DGX-Spark
- Documentacion PEFT LoRA: https://huggingface.co/docs/peft/developer_guides/checkpoint
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Repositorio catpt: https://github.com/soumyarupsarkar/catpt
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
