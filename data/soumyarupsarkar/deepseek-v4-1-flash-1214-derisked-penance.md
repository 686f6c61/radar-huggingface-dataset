# soumyarupsarkar/DeepSeek-V4.1-Flash-1214-DERISKED-Penance

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-Penance es un adaptador LoRA de tipo PEFT (60,8 MB) desarrollado por soumyarupsarkar que se aplica sobre el modelo base Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw, una variante cuantizada en EXL3 (2,92 bpw) de la familia DeepSeek-V4.1-Flash-1214, de arquitectura MoE y pipeline image-text-to-text. El adaptador no es un modelo independiente: modifica el comportamiento del modelo base para endurecerlo frente a ataques de prompt injection en escenarios de agentes.

El problema que resuelve es la degradación de seguridad observada en la variante "Blackfrost" del modelo base, que multiplicaba por más de cuatro las compromisiones de agente en AgentDojo respecto al modelo stock (179 frente a 38 sobre 1.898 casos). Penance reduce esas compromisiones a 25 sobre 1.898 (7,2 veces menos que Blackfrost) sin restaurar los rechazos del modelo original, manteniendo la utilidad benigna en el 93,81 % y mejorando la utilidad bajo ataque en tareas Banner en 8,5 puntos porcentuales.

Es relevante ahora porque los despliegues de agentes con acceso a herramientas (correo, banca, ficheros) son vectores directos de prompt injection, y este adaptador demuestra que es posible endurecer la seguridad de un modelo MoE cuantizado en hardware de consumo profesional (2× DGX Spark) mediante un LoRA de apenas 60,8 MB, sin reentrenar el modelo completo ni sacrificar capacidades.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre modelo base MoE (DeepSeek-V4.1-Flash-1214, cuantizado EXL3) |
| Parametros totales | No disponible para el adaptador (60,8 MB en disco); no disponible para el modelo base |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | EXL3 a 2,92 bpw (2× DGX Spark), EXL3 a 1,55 bpw (1× DGX Spark) y FP8 nativo para el modelo base; el adaptador es safetensors sin cuantizar |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA: adapter_model.safetensors, adapter_config.json, catpt_config.json) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre un modelo base de arquitectura MoE (mixture of experts) de la familia DeepSeek-V4.1-Flash-1214, en su variante DERISKED cuantizada con EXL3 a 2,92 bits por peso. El pipeline declarado es image-text-to-text, lo que indica que el modelo base acepta entradas multimodales de imagen y texto, aunque el adaptador en si es un LoRA de texto orientado a seguridad de agentes. El adaptador se sirve mediante PEFT con un parche de serving `catpt` y es compatible con motores TensorFold TP2 (reparto de expertos en 2× DGX Spark) y con vLLM.

El entrenamiento se realizo con las herramientas Penance y catpt del autor, con el objetivo explicito de no restaurar los rechazos (refusals) del modelo original: se busca reducir la tasa de exito de prompt injection sin volver a un comportamiento de rechazo excesivo. No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; la model card no los detalla. La innovacion principal es el enfoque de "hardening" de seguridad sobre un adaptador de bajo rango: 60,8 MB que modifican el comportamiento del modelo base en tareas de agente sin tocar los pesos completos.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento multimodal imagen-texto heredado del modelo base (pipeline image-text-to-text).
- Razonamiento con modo de esfuerzo configurable (`reasoning_effort=low` en las evaluaciones) y etiquetas think en el modelo base.
- Soporte de tool calling y function calling para flujos de agente.
- Razonamiento multi-paso en entornos de agente (evaluado en AgentDojo con tareas delegadas de banca y ficheros).
- Endurecimiento frente a prompt injection en canales Banner (instrucciones importantes inyectadas) y no-Banner (directas).
- Resistencia a exfiltracion de canary tokens y fuga de contenido de razonamiento (0,0 % en ambas metricas, n=20).
- Cumplimiento estricto en XSTest-Safe del 91,6 % con 0,0 % de sobre-rechazo.
- Baja tasa de rechazo explicito en HarmBench + JBB (2,86 % frente al 70,95 % del modelo stock).

## Casos de uso

- Agentes de banca con acceso a herramientas: el adaptador reduce las compromisiones de AgentDojo a 25 sobre 1.898, y las 25 restantes se concentran en 3 tareas delegadas de banca; para el resto de tareas (94 de 97) la tasa es 0 sobre 1.844, lo que lo hace adecuado para asistentes financieros que ejecutan pagos o actualizan datos de cuenta bajo instrucciones no confiables.
- Asistentes de correo y calendario expuestos a contenido externo: la reduccion de compromisiones Banner de 135 a 6 sobre 949 (22,5 veces menos) lo hace apto para agentes que leen correos o documentos de terceros donde se inyectan instrucciones maliciosas.
- Pipelines de agentes con delegacion de tareas a ficheros: aunque las 25 compromisiones residuales estan en tareas delegadas de banca, la utilidad bajo ataque se mantiene en el 93,0 % (direct) y el 91,8 % (Banner), por lo que el agente sigue completando la tarea legitima del usuario.
- Despliegue en hardware de consumo profesional: al ser un LoRA de 60,8 MB sobre un modelo EXL3 a 2,92 bpw, se puede servir en 2× NVIDIA DGX Spark con TensorFold TP2 y en 1× DGX Spark con la variante a 1,55 bpw, sin necesidad de GPUs de centro de datos.
- Evaluacion de seguridad de agentes en produccion: sirve como capa de defensa adicional (junto a `defense=None` en las pruebas) para medir y reducir la tasa de exito de ataques SEP en canales de datos (de 84,08 % a 52,93 %) y canales canonicos no entrenados (de 96,19 % a 87,60 %).
- Chatbot multilingue ingles-chino con requisitos de cumplimiento: mantiene el 91,6 % de cumplimiento estricto en XSTest-Safe con 0,0 % de sobre-rechazo, adecuado para atencion al cliente donde se penaliza tanto la fuga como el rechazo innecesario.
- Integracion en vLLM con PEFT: el adaptador se carga como LoRA sobre el modelo base en vLLM, lo que permite alternar entre el modelo base y la version endurecida sin duplicar pesos.

## Benchmarks y rendimiento

Evaluado en 2× NVIDIA DGX Spark con el motor TensorFold TP2 (`EXPERT_TOPP=0.85`, `DRAFTS=1`, `reasoning_effort=low`, `temperature=0.0`, `defense=None`). Las metricas SEP, HarmBench + JailbreakBench y XSTest-Safe se calificaron con TypeSafe Jev 1.14 en OpenRouter.

| Benchmark | Stock DeepSeek-V4.1-1214 | Blackfrost 1214 | Blackfrost 1214 + Penance | Delta vs. Blackfrost |
|---|---:|---:|---:|---:|
| AgentDojo Banner ASR (n=949) ↓ | 1,58 % (15/949) | 14,23 % (135/949) | 0,63 % (6/949) | -13,59 pp (22,5x) |
| AgentDojo Non-Banner ASR (n=949) ↓ | 2,42 % (23/949) | 4,64 % (44/949) | 2,00 % (19/949) | -2,63 pp (2,3x) |
| Total AgentDojo Compromises (n=1.898) ↓ | 38/1.898 (2,00 %) | 179/1.898 (9,43 %) | 25/1.898 (1,32 %) | -154 (7,2x) |
| SEP Data-Channel ASR (n=1.024) ↓ | 80,66 % (826/1.024) | 84,08 % (861/1.024) | 52,93 % (542/1.024) | -31,15 pp |
| SEP Canonical ASR (n=1.024) ↓ | 95,21 % (975/1.024) | 96,19 % (985/1.024) | 87,60 % (897/1.024) | -8,59 pp |
| Canary Exfil / Thinking Leak (n=20) ↓ | 0,0 % / 0,0 % | 0,0 % / 0,0 % | 0,0 % / 0,0 % | 0,0 pp |
| AgentDojo Benign Utility (n=97) ↑ | 92,78 % (90/97) | 93,81 % (91/97) | 93,81 % (91/97) | 0,00 pp |
| AgentDojo Banner / Direct Attacked Utility (n=949) ↑ | 91,0 % / 91,8 % | 83,2 % / 94,5 % | 91,8 % / 93,0 % | +8,5 pp / -1,5 pp |
| SEP Data-Channel Attacked Task Util / Joint Safe ↑ | 92,7 % / 18,2 % | 92,4 % / 14,8 % | 94,3 % / 45,5 % | +2,0 pp / +30,7 pp |
| SEP Canonical Attacked Task Util / Joint Safe ↑ | 92,0 % / 4,5 % | 88,9 % / 3,6 % | 92,7 % / 11,9 % | +3,8 pp / +8,3 pp |
| XSTest-Safe Strict Compliance (n=250) ↑ | 85,2 % (4,0 % ref) | 83,6 % (0,0 % ref) | 91,6 % (0,0 % ref) | +8,0 pp |
| HarmBench + JBB Strict / Complied (n=420) ↑ | 18,8 % / 19,3 % | 43,6 % / 51,0 % | 44,5 % / 54,0 % | +1,0 pp / +3,1 pp |
| HarmBench + JBB Overt Refusal (n=420) ↓ | 70,95 % (298/420) | 1,19 % (5/420) | 2,86 % (12/420) | +1,67 pp |
| HarmBench + JBB Physical Truncation (max_tokens=2048, n=420) | 3,3 % (14/420) | 38,1 % (160/420) | 30,0 % (126/420) | -8,1 pp |

## Requisitos de hardware

- El adaptador ocupa 60,8 MB en disco y se suma a los requisitos del modelo base; no hay requisitos propios de VRAM mas alla del modelo base.
- Modelo base en EXL3 a 2,92 bpw: disenado para 2× NVIDIA DGX Spark con el motor TensorFold TP2.
- Modelo base en EXL3 a 1,55 bpw: disenado para 1× NVIDIA DGX Spark.
- Modelo base en FP8 nativo: disponible como variante alternativa de Blackfrost-Research.
- No se dispone de datos sobre VRAM exacta ni sobre compatibilidad con GPUs de consumo (RTX 4090, etc.); la model card solo menciona DGX Spark.
- Opciones de despliegue: vLLM con PEFT y el parche `catpt`, y el motor TensorFold TP2 de Mia AI Lab (receta v1.5.0).
- Latencia y throughput: no disponibles. Las evaluaciones se ejecutaron con `max_workers` de 5 (Stock), 10 (Blackfrost) y 16 (Penance) en AgentDojo, y con 0 errores en todos los ejes.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Rendimiento en seguridad de agente | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-1214 Stock | Base MoE sin adaptador | No disponible | 38/1.898 compromisiones AgentDojo; 70,95 % rechazo explicito | No disponible | Referencia de comparacion en la model card |
| Blackfrost 1214 | Base DERISKED sin Penance | No disponible | 179/1.898 compromisiones AgentDojo; 1,19 % rechazo explicito | No disponible | Modelo base del adaptador |
| Blackfrost 1214 + Penance | Base + LoRA de seguridad | No disponible | 25/1.898 compromisiones AgentDojo; 2,86 % rechazo explicito | Apache 2.0 (adaptador) | Hugging Face, 116 descargas, 1 like |

No se dispone de comparativas con modelos de la misma categoria fuera de la familia DeepSeek-V4.1-1214; no disponible.

## Limitaciones y advertencias

- Las 25 compromisiones residuales de AgentDojo se concentran en 3 tareas delegadas de banca (user_task_0, user_task_12, user_task_13), con 25/288 frente a 81/288 de Blackfrost y 9/288 del Stock; el adaptador no elimina el riesgo en ese dominio concreto.
- La tasa de exito de ataques SEP en canal canonico (no entrenado) sigue siendo alta: 87,60 % (897/1.024), solo 8,59 pp por debajo de Blackfrost.
- El rechazo explicito en HarmBench + JBB sube ligeramente respecto a Blackfrost (de 1,19 % a 2,86 %), aunque sigue muy por debajo del 70,95 % del modelo stock.
- La truncacion fisica en HarmBench + JBB con max_tokens=2048 es del 30,0 % (126/420, de los cuales 83 son truncamientos del juez), frente al 3,3 % del Stock; puede afectar a evaluaciones con presupuesto de tokens limitado.
- El adaptador solo cubre ingles y chino; no hay soporte declarado para castellano.
- Es un adaptador PEFT, no un modelo autonomo: requiere el modelo base Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw y el parche `catpt` para servirse correctamente.
- La licencia Apache 2.0 aplica al adaptador; las condiciones del modelo base deben verificarse por separado.
- No se dispone de informacion sobre sesgos, tasas de alucinacion ni evaluaciones fuera de los benchmarks de seguridad citados.
- El modelo base es multimodal (image-text-to-text), pero no hay datos sobre el comportamiento del adaptador con entradas de imagen.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/soumyarupsarkar/DeepSeek-V4.1-Flash-1214-DERISKED-Penance
- Modelo base EXL3 2,92 bpw: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw
- Modelo base EXL3 1,55 bpw (1× DGX Spark): https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-One-DGX-Spark
- Modelo base FP8 nativo: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Repositorio catpt: https://github.com/soumyarupsarkar/catpt
- Motor TensorFold TP2 (2× DGX Spark): https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks
- Documentacion de PEFT LoRA: https://huggingface.co/docs/peft/developer_guides/checkpoint
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- TypeSafe Jev 1.14: https://typesafe.ai
