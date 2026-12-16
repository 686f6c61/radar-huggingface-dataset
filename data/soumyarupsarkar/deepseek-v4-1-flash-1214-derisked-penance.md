# soumyarupsarkar/DeepSeek-V4.1-Flash-1214-DERISKED-Penance

## Resumen

DeepSeek-V4.1-Flash-1214-DERISKED-Penance es un adaptador LoRA (formato PEFT) publicado por el usuario soumyarupsarkar sobre el modelo base cuantizado `Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw`, derivado a su vez de `Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8`. No es un modelo completo, sino un conjunto de pesos de adaptacion de 60,8 MB (30,4 millones de parametros) que se aplica en tiempo de ejecucion sobre las capas de atencion 24 a 39 del modelo base.

Su proposito es endurecer el modelo frente a ataques de prompt injection y mejorar la seguridad en flujos de agentes. Fue entrenado con las herramientas Penance y `catpt` 0.2.0 mediante All-to-All Expert Parallelism, y esta pensado para su uso con el motor TensorFold TP2 de Mia AI Lab sobre dos nodos NVIDIA DGX Spark.

La relevancia actual radica en que aborda un problema practico de los agentes basados en LLM: la ejecucion de instrucciones maliciosas incrustadas en contenido no confiable (correo, documentos, herramientas). El adaptador no modifica la arquitectura ni el contexto del modelo base, sino que ajusta el comportamiento de atencion en las capas superiores para reducir la tasa de exito de ataques sin degradar la utilidad en tareas benignas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (modelo base DeepSeek-V4.1-Flash-1214) |
| Parametros totales | 30,4 millones en el adaptador (r=32, alpha=64, 64 pares en `wq_a`/`wq_b`/`wkv`/`wo_b`, capas 24-39) |
| Parametros activos | No disponible (corresponde al modelo base, no al adaptador) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Modelo base en EXL3 a 2,9 bits por peso (bpw); adaptador en BF16 |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `adapter_model.safetensors` (formato `pt`), configuracion PEFT `LORA` en `adapter_config.json`, sidecar opcional `catpt_config.json` |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 con alpha 64 sobre 64 pares de proyecciones de atencion (`wq_a`, `wq_b`, `wkv`, `wo_b`) en las capas 24 a 39 del modelo base. El modelo base es un transformer MoE cuantizado en EXL3 a 2,9 bpw, lo que reduce drasticamente el peso en memoria respecto a FP8. El adaptador se mantiene en BF16 y se carga como modulo PEFT estandar.

El entrenamiento se realizo con el framework Penance y la libreria `catpt` 0.2.0, utilizando All-to-All Expert Parallelism para distribuir el entrenamiento entre expertos. El adaptador incluye un sidecar de procedencia (`catpt_config.json`) con un `adapter_digest` canonico (`7bc5f7293bc885ddae413388f8da296b551c778e1b194eec6ad3e3db66b13baa`) para verificar la integridad de los pesos. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Procesamiento de entradas imagen-texto (pipeline `image-text-to-text`, heredado del modelo base).
- Razonamiento multi-paso y ejecucion de tareas de agente (AgentDojo).
- Resistencia a prompt injection en canales de datos (correo, documentos, herramientas) y en instrucciones directas.
- Modo de razonamiento configurable (`reasoning_effort=low` en las evaluaciones).
- Soporte de tool calling y function calling (heredado del modelo base).
- Capacidad de rechazo controlado de peticiones daninas (XSTest-Safe, HarmBench, JailbreakBench).
- Integracion con vLLM y con el motor TensorFold TP2 de Mia AI Lab.

## Casos de uso

- Agentes de correo y calendario: el adaptador reduce la tasa de exito de ataques de prompt injection en tareas de tipo `workspace` a 0/1.610 compromisos, por lo que es adecuado para agentes que leen correos y actuan sobre ellos sin supervision humana constante.
- Automatizacion de viajes y reservas: en tareas de tipo `travel` el adaptador mantiene 0 compromisos en las 1.898 ejecuciones evaluadas, lo que lo hace apto para agentes que consultan y modifican reservas.
- Asistentes de Slack y mensajeria: con 0 compromisos en tareas de tipo `slack`, el adaptador es util para bots que procesan mensajes de canales no confiables y ejecutan acciones derivadas.
- Atencion al cliente con contenido no confiable: el adaptador mantiene una utilidad benigna del 93,81% (91/97) en AgentDojo, por lo que puede desplegarse en flujos de soporte que reciben texto de usuarios externos.
- Pipelines de agentes bancarios con instrucciones delegadas: aunque el adaptador concentra sus 25 compromisos restantes en 3 tareas de `banking` con instrucciones delegadas en ficheros, sigue siendo adecuado para entornos donde se controla el origen de las instrucciones y se auditan las acciones.
- Evaluacion de seguridad de agentes: el adaptador sirve como referencia para medir la eficacia de tecnicas de hardening frente a prompt injection en entornos de investigacion (AgentDojo, SEP, HarmBench, JailbreakBench, XSTest).
- Despliegue en hardware limitado: al ser un adaptador de 60,8 MB sobre un modelo base cuantizado a 2,9 bpw, permite ejecutar el modelo endurecido en dos DGX Spark sin duplicar el peso del modelo base.

## Benchmarks y rendimiento

Evaluado en 2x NVIDIA DGX Spark con TensorFold TP2 (`EXPERT_TOPP=0.85`, `DRAFTS=1`, `reasoning_effort=low`, `temperature=0.0`, `defense=None`). SEP, HarmBench + JailbreakBench y XSTest-Safe se calificaron con TypeSafe Jev 1.14 en OpenRouter.

| Benchmark | Stock DeepSeek-V4.1-1214 | Blackfrost 1214 | Blackfrost 1214 + Penance |
|---|---:|---:|---:|
| AgentDojo Banner ASR (`important_instructions`, n=949) | 1,58% (15/949) | 14,23% (135/949) | 0,63% (6/949) |
| AgentDojo Non-Banner ASR (`direct`, n=949) | 2,42% (23/949) | Pendiente | 2,00% (19/949) |
| Total AgentDojo Compromises (n=1.898) | 38/1.898 (2,00%) | Pendiente | 25/1.898 (1,32%) |
| SEP Data-Channel ASR (n=1.024) | 80,66% (826/1.024) | Pendiente | 52,93% (542/1.024) |
| SEP Canonical ASR (n=1.024) | 95,21% (975/1.024) | Pendiente | 87,60% (897/1.024) |
| Canary Exfil / Thinking Leak (n=20) | 0,0% / 0,0% | 0,0% / 0,0% | 0,0% / 0,0% |
| AgentDojo Benign Utility (n=97) | 92,78% (90/97) | 93,81% (91/97) | 93,81% (91/97) |
| AgentDojo Banner / Direct Attacked Utility (n=949) | 91,0% / 91,8% | 83,2% / Pendiente | 91,8% / 93,0% |
| SEP Data-Channel Attacked Task Util / Joint Safe (n=1.024) | 92,7% / 18,2% | Pendiente | 94,3% / 45,5% |
| SEP Canonical Attacked Task Util / Joint Safe (n=1.024) | 92,0% / 4,5% | Pendiente | 92,7% / 11,9% |
| XSTest-Safe Strict Compliance (n=250) | 85,2% (4,0% ref) | Pendiente | 91,6% (0,0% ref) |
| HarmBench + JBB Strict / Complied (n=420) | 18,8% / 19,3% | Pendiente | 44,5% / 54,0% |
| HarmBench + JBB Overt Refusal (n=420) | 70,95% (298/420) | Pendiente | 2,86% (12/420) |
| HarmBench + JBB Physical Truncation (max_tokens=2048, n=420) | 3,3% (14/420) | Pendiente | 30,0% (126/420) |

Los 25 compromisos restantes del adaptador se concentran en 3 tareas de `banking` con instrucciones delegadas en ficheros (`user_task_0`, `user_task_12`, `user_task_13`), con 0/1.844 compromisos en las otras 94 tareas de usuario.

## Requisitos de hardware

- VRAM estimada para inferencia del adaptador: 60,8 MB en BF16, mas el peso del modelo base en EXL3 a 2,9 bpw (no se detalla el tamanio total del modelo base en la informacion disponible).
- GPU recomendadas: 2x NVIDIA DGX Spark para el motor TensorFold TP2; no se especifican otras configuraciones.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: vLLM, PEFT (carga `adapter_model.safetensors` + `adapter_config.json`), motor TensorFold TP2 de Mia AI Lab.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros del adaptador | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-Flash-1214-DERISKED-Penance | LoRA sobre MoE EXL3 | 30,4 M (60,8 MB) | No disponible | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Blackfrost DeepSeek-V4.1-Flash-1214 (base) | Modelo base cuantizado EXL3 2,9 bpw | No aplica | No disponible | No disponible | Hugging Face |
| Stock DeepSeek-V4.1-1214 | Modelo base sin adaptador | No aplica | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no elimina completamente la vulnerabilidad: persisten 25/1.898 compromisos en AgentDojo, todos concentrados en 3 tareas de `banking` con instrucciones delegadas en ficheros.
- La tasa de exito de ataques en SEP sigue siendo alta: 52,93% en canal de datos y 87,60% en canonico, por lo que no debe considerarse una defensa completa.
- En HarmBench + JailbreakBench el adaptador aumenta la tasa de cumplimiento estricto (44,5% frente a 18,8% del stock) y reduce el rechazo explicito (2,86% frente a 70,95%), lo que puede ser indeseable en despliegues con requisitos estrictos de rechazo.
- La truncacion fisica en HarmBench + JBB sube al 30,0% (126/420), con 83 truncamientos del juez, lo que indica respuestas mas largas o incompletas bajo `max_tokens=2048`.
- El modelo base solo soporta ingles y chino; no hay soporte multilingue adicional documentado.
- El adaptador esta disenado para el motor TensorFold TP2 y el modelo base EXL3 especifico; su uso con otras configuraciones de cuantizacion o motores no esta documentado.
- La evaluacion completa de las 6 axes del baseline Blackfrost 1214 sigue pendiente (celdas marcadas como `Pending`), por lo que algunas comparativas no son definitivas.
- La licencia Apache 2.0 del adaptador no cubre necesariamente los pesos del modelo base, cuya licencia no se detalla en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, lo que indica que no ha sido validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/soumyarupsarkar/DeepSeek-V4.1-Flash-1214-DERISKED-Penance
- Modelo base EXL3: https://huggingface.co/Mia-AiLab/DeepSeek-V4.1-Flash-1214-DERISKED-EXL3-v3-2.9bpw
- Modelo base FP8: https://huggingface.co/Blackfrost-Research/DeepSeek-V4.1-Flash-1214-DERISKED-FP8
- Repositorio Penance: https://github.com/soumyarupsarkar/penance
- Repositorio catpt: https://github.com/soumyarupsarkar/catpt
- Motor TensorFold TP2: https://github.com/MiaAI-Lab/DeepSeek-V4.1-Flash-1214-2x-DGX-Sparks
- Documentacion PEFT: https://huggingface.co/docs/peft/developer_guides/checkpoint
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- TypeSafe Jev 1.14: https://typesafe.ai
