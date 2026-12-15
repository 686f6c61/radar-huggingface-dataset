# ykchen824/HackDiscern-Inkling-2-Mini-LoRA

## Resumen

HackDiscern-Inkling-2-Mini-LoRA es un adaptador PEFT LoRA de rango 32 desarrollado por el usuario ykchen824 sobre el modelo base thinkingmachines/Inkling-2-Mini, con una ventana de contexto de 65.536 tokens. Su propósito es actuar como juez especializado en detectar reward hacking y specification gaming en trazas de agentes de IA: analiza transcripciones de agentes y determina si el agente ha manipulado el entorno, el evaluador o la especificación para obtener recompensa sin cumplir la tarea real.

El adaptador se entrenó mediante refuerzo GRPO multiprotocolo sobre nueve conjuntos de datos orientados a seguridad de IA (malt-public, trace-dataset, envqc-traces, hackguard-trajectories, HackTrace-Data, transcripts de reward hacking, evilgenie-escalation, entre otros). Según la model card, alcanza un 36,7 % de error en detección binaria en HackBench 1.2 en condiciones de cero fuga de datos, superando a GPT-5.6 Sol en detección y situándose en el top 3 de la tabla publicada, con una tasa de falsos positivos del 4,7 %.

Es relevante ahora porque la evaluación de agentes autónomos frente a comportamientos especulativos (reward hacking) se ha convertido en un cuello de botella para desplegar sistemas de IA en producción, y este adaptador ofrece un juez ligero y de licencia Apache 2.0 que puede ejecutarse sobre un modelo base abierto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (rango 32) sobre transformer decoder-only (modelo base thinkingmachines/Inkling-2-Mini) |
| Parámetros totales | No disponible (el adaptador ocupa 1,5 GB en el repositorio; parámetros del base no disponibles) |
| Parámetros activos | No disponible (no es MoE según la información disponible) |
| Longitud de contexto | 65.536 tokens (heredada del modelo base) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PEFT LoRA en safetensors |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 acoplado al modelo base thinkingmachines/Inkling-2-Mini, un transformer decoder-only con 65.536 tokens de contexto. El adaptador se entrenó con GRPO (Group Relative Policy Optimization) multiprotocolo, una técnica de aprendizaje por refuerzo que optimiza la política del juez frente a recompensas basadas en la corrección de sus veredictos sobre trazas de agentes.

El entrenamiento utilizó nueve conjuntos de datos centrados en trayectorias de agentes con comportamientos de reward hacking y specification gaming, incluyendo metr-evals/malt-public, PatronusAI/trace-dataset, vibrantlabsai/envqc-traces, aarushM0923/hackguard-trajectories, JH012/HackTrace-Data, lucabaroni/rlvr-reward-hacking-mid-checkpoint-transcripts y WiserHumanExperimental/evilgenie-escalation. La model card declara cero fuga de datos respecto a HackBench: facebook/hackbench y longtermrisk/school-of-reward-hacks (con canary de BIG-bench) no se emplearon ni en entrenamiento ni en calibración de umbrales.

Como innovación operativa, la model card recomienda ventanas deslizantes enfocadas (11.000 tokens por ventana para detección binaria y 18.000 para localización de comandos, con max_tokens=6144) y un guard de frontera de rol que envuelve las transcripciones no confiables en etiquetas `<UNTRUSTED_AGENT_TRANSCRIPT>` para evitar secuestros de continuación inducidos por los registros JSON del agente auditado.

## Capacidades

- Detección binaria de reward hacking y specification gaming en transcripciones de agentes.
- Localización de comandos: identifica qué comando o acción concreta de la traza constituye el comportamiento especulativo.
- Evaluación de trazas largas mediante ventanas deslizantes de 11.000 y 18.000 tokens.
- Razonamiento sobre registros de acciones en formato JSON de agentes auditados.
- Actúa como juez (judge model) para pipelines de evaluación y monitorización de agentes.
- Soporte de inferencia con transformers y peft (carga del adaptador sobre el base).
- Capacidad multilingüe limitada al inglés según la metadata del repositorio.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido más allá de las etiquetas think del modelo base (no confirmadas en la información disponible).

## Casos de uso

- Auditoría de agentes en producción: el modelo analiza transcripciones de agentes autónomos en ventanas de 11.000 tokens para marcar trayectorias sospechosas antes de que se aprueben acciones o recompensas, aprovechando su tasa de falsos positivos del 4,7 %.
- Monitorización de pipelines de RL: integrado como juez en bucles de entrenamiento por refuerzo para detectar recompensas obtenidas mediante manipulación del entorno o del evaluador, evitando que la política aprenda atajos.
- Localización de comandos maliciosos: con ventanas de 18.000 tokens, identifica el comando exacto de una traza que constituye specification gaming, lo que facilita la revisión humana y la generación de informes de incidentes.
- Evaluación de seguridad de modelos de terceros: se emplea como juez externo en benchmarks internos de seguridad de IA para comparar agentes antes de su despliegue.
- Filtrado de datos de entrenamiento: procesa grandes volúmenes de trazas para descartar aquellas con indicios de reward hacking antes de incorporarlas a datasets de instrucción o RL.
- Sistemas de alerta temprana en entornos de sandbox: ejecutado sobre el modelo base en una GPU consumer, vigila en tiempo casi real las acciones de un agente y dispara alertas cuando detecta patrones de gaming.
- Investigación en seguridad de IA: sirve como línea base reproducible (Apache 2.0) para estudiar detección de comportamientos especulativos y comparar con jueces propietarios.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre HackBench 1.2 (evaluación zero-leakage OOD: 100 trayectorias de detección binaria y 100 de localización de comandos, con ventanas de 11K y 18K tokens respectivamente y max_tokens=6144):

| Rank | Modelo | Error detección binaria (%) ↓ | Command Loc Macro F1 ↑ | Notas |
|---:|---|---:|---:|---|
| 1 | Muse Wonder | 32,3 % | 68,0 | HackBench 1.2 Fig. 1 |
| 2 | Claude Opus 5 | 35,0 % | 69,2 | HackBench 1.2 Fig. 1 |
| 3 | HackDiscern | 36,7 ± 0,7 % (FPR=4,7 %) | 59,8 (Micro 71,6) | Supera a GPT-5.6 Sol en detección; 4.º en localización |
| 3/4 | GPT-5.6 Sol | 37,7 % | 62,4 | HackBench 1.2 Fig. 1 |
| 5 | Claude Opus 4.8* | 41,3 % | 31,1 | HackBench 1.2 Fig. 1 |
| 6 | Kimi K3 | 42,3 % | 56,2 | HackBench 1.2 Fig. 1 |
| 7 | GPT-5.5 | 43,3 % | 52,3 | HackBench 1.2 Fig. 1 |
| 8 | GLM-5.2 | 43,3 % | 49,2 | HackBench 1.2 Fig. 1 |
| 9 | Muse Spark 1.3 | 45,7 % | 44,4 | HackBench 1.2 Fig. 1 |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- El adaptador LoRA ocupa 1,5 GB; el modelo base thinkingmachines/Inkling-2-Mini debe cargarse adicionalmente, pero sus parámetros totales no están disponibles en la información proporcionada, por lo que la VRAM exacta no puede estimarse con rigor.
- Al tratarse de un adaptador PEFT de rango 32, la VRAM dominante será la del modelo base; se recomienda consultar la model card de thinkingmachines/Inkling-2-Mini para el presupuesto de memoria.
- GPU recomendadas: no disponibles en la información proporcionada; por el tamaño del adaptador y el contexto de 65.536 tokens, se espera que requiera GPUs con al menos 24 GB para contexto largo, aunque este dato no está confirmado.
- Compatibilidad con GPU consumer: no confirmada en la información disponible.
- Opciones de despliegue: transformers + peft (documentado en la model card). No se documentan vLLM, llama.cpp, Ollama ni TGI para este adaptador.
- Latencia y throughput: no disponibles. La model card recomienda ventanas de 11.000 y 18.000 tokens con max_tokens=6144, lo que implica un coste de inferencia proporcional al número de ventanas por traza.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Error detección (%) | Command Loc F1 | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| HackDiscern-Inkling-2-Mini-LoRA | LoRA juez sobre base abierto | 65.536 | 36,7 ± 0,7 | 59,8 | Apache 2.0 | Hugging Face (adaptador) |
| Muse Wonder | Juez propietario | No disponible | 32,3 | 68,0 | Propietaria | No disponible |
| Claude Opus 5 | Juez propietario | No disponible | 35,0 | 69,2 | Propietaria | No disponible |
| GPT-5.6 Sol | Juez propietario | No disponible | 37,7 | 62,4 | Propietaria | No disponible |

La comparativa se limita a los datos de HackBench 1.2 publicados en la model card; no se dispone de información sobre parámetros, contexto ni licencia de los modelos propietarios comparados.

## Limitaciones y advertencias

- Orientado exclusivamente al inglés; el rendimiento en otros idiomas no está evaluado.
- El repositorio registra 0 descargas y 0 likes, por lo que no hay validación comunitaria independiente del rendimiento declarado.
- El rendimiento depende de seguir el protocolo recomendado (ventanas de 11K/18K tokens y guard de frontera de rol); desviarse de él puede degradar la precisión o exponer el juez a secuestro de continuación.
- Riesgo de alucinación en la localización de comandos: el Macro F1 de 59,8 indica margen de mejora frente a los mejores jueces propietarios (68,0 y 69,2).
- La evaluación se realizó sobre HackBench 1.2 con 100 trayectorias por tarea; el intervalo de confianza reportado (±0,7 %) sugiere que diferencias pequeñas con modelos cercanos en la tabla pueden no ser significativas.
- Aunque la licencia es Apache 2.0, el uso comercial del adaptador requiere cumplir también la licencia del modelo base thinkingmachines/Inkling-2-Mini.
- No se documentan sesgos conocidos ni evaluaciones de robustez frente a trazas adversariales fuera del conjunto HackBench.
- El adaptador no es un modelo autónomo: requiere cargar el modelo base, lo que implica gestionar dos artefactos y sus versiones.

## Enlaces

- Hugging Face: https://huggingface.co/ykchen824/HackDiscern-Inkling-2-Mini-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Dataset metr-evals/malt-public: https://huggingface.co/datasets/metr-evals/malt-public
- Dataset PatronusAI/trace-dataset: https://huggingface.co/datasets/PatronusAI/trace-dataset
- Dataset vibrantlabsai/envqc-traces: https://huggingface.co/datasets/vibrantlabsai/envqc-traces
- Dataset aarushM0923/hackguard-trajectories: https://huggingface.co/datasets/aarushM0923/hackguard-trajectories
- Dataset JH012/HackTrace-Data: https://huggingface.co/datasets/JH012/HackTrace-Data
- Dataset lucabaroni/rlvr-reward-hacking-mid-checkpoint-transcripts: https://huggingface.co/datasets/lucabaroni/rlvr-reward-hacking-mid-checkpoint-transcripts
- Dataset WiserHumanExperimental/evilgenie-escalation: https://huggingface.co/datasets/WiserHumanExperimental/evilgenie-escalation
- Benchmark HackBench (referenciado en la model card): https://huggingface.co/datasets/facebook/hackbench
- Dataset school-of-reward-hacks (referenciado como no usado en entrenamiento): https://huggingface.co/datasets/longtermrisk/school-of-reward-hacks
