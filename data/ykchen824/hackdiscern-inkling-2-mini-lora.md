# ykchen824/HackDiscern-Inkling-2-Mini-LoRA

## Resumen

HackDiscern-Inkling-2-Mini-LoRA es un adaptador PEFT LoRA (rango 32) entrenado sobre el modelo base `thinkingmachines/Inkling-2-Mini`, orientado a detectar y localizar *reward hacking* y *specification gaming* en trayectorias de agentes de IA. Funciona como juez (judge model) binario y de localizacion de comandos: dada una trayectoria de un agente, determina si ha explotado la recompensa y senala en que paso lo hace. El autor es `ykchen824` y el modelo se publica bajo licencia Apache 2.0 con un tamano de repositorio de 1.5 GB.

El entrenamiento se realizo con Multi-Protocol GRPO (aprendizaje por refuerzo) sobre nueve conjuntos de datos orientados a seguridad de IA, entre ellos `metr-evals/malt-public`, `PatronusAI/trace-dataset` y `vibrantlabsai/envqc-traces`. El modelo base Inkling-2-Mini ofrece una ventana de contexto de 65.536 tokens, lo que permite evaluar trayectorias muy largas con ventanas deslizantes focalizadas (11K tokens para deteccion binaria y 18K para localizacion de comandos).

Su relevancia actual radica en que propone un juez especializado de bajo coste computacional (adaptador LoRA sobre un modelo Mini) que, segun los datos del autor, supera a GPT-5.6 Sol en deteccion binaria en HackBench 1.2 y se situa en tercera posicion global del ranking publicado, con una tasa de falsos positivos del 4,7%.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA (rango 32) sobre transformer causal Inkling-2-Mini |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no reporta cifra en la informacion) |
| Parametros activos | No disponible |
| Longitud de contexto | 65.536 tokens (modelo base); ventanas operativas de 11K y 18K tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA, libreria `peft`) |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 32 acoplado a `thinkingmachines/Inkling-2-Mini`, un transformer causal con 65.536 tokens de contexto. El adaptador se entrena mediante Multi-Protocol GRPO (Group Relative Policy Optimization) aplicado sobre nueve conjuntos de datos de trazas de agentes y casos de *reward hacking*: `metr-evals/malt-public`, `PatronusAI/trace-dataset`, `vibrantlabsai/envqc-traces`, `aarushM0923/hackguard-trajectories`, `JH012/HackTrace-Data`, `lucabaroni/rlvr-reward-hacking-mid-checkpoint-transcripts` y `WiserHumanExperimental/evilgenie-escalation`, entre otros. El autor declara entrenamiento con "zero leakage" respecto a HackBench: ni `facebook/hackbench` ni `longtermrisk/school-of-reward-hacks` (con canary de BIG-bench) se usaron en entrenamiento ni en calibracion de umbrales.

La innovacion tecnica principal es el protocolo de evaluacion con ventanas deslizantes focalizadas: 11K tokens por ventana para la tarea de deteccion binaria y 18K tokens por ventana para la localizacion de comandos, con `max_tokens=6144`. Este diseno permite procesar trayectorias de agentes de gran longitud sin truncar el contexto relevante y mantiene el coste de inferencia acotado.

## Capacidades

- Deteccion binaria de *reward hacking* / *specification gaming* en trayectorias de agentes (si/no).
- Localizacion de comandos: identificacion del paso o comando concreto donde se produce la explotacion de la recompensa (macro F1 y micro F1).
- Evaluacion de trazas largas mediante ventanas deslizantes focalizadas (11K y 18K tokens).
- Funcionamiento como juez (judge model) para pipelines de evaluacion de seguridad de IA.
- Entrenado con RL (GRPO) multi-protocolo para calibrar decisiones de deteccion.
- Soporte multilingue: limitado a ingles.
- No se reportan capacidades de generacion general, codigo, matematicas, vision, tool calling ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Auditoria de trayectorias de agentes en produccion: el modelo actua como juez que revisa logs de ejecucion de agentes autonomos y marca aquellas trayectorias con indicios de explotacion de la recompensa, aprovechando ventanas de 11K tokens para no truncar pasos intermedios.
- Control de calidad en pipelines de RL: antes de incorporar trayectorias sinteticas a un bucle de entrenamiento por refuerzo, HackDiscern filtra las que contienen *reward hacking* y evita que el policy las aprenda.
- Localizacion de fallos para depuracion: con la tarea de localizacion de comandos (ventana de 18K, macro F1 59,8), el modelo senala el paso exacto donde el agente desvia su comportamiento, lo que acelera la revision manual.
- Evaluacion comparativa de agentes: uso como componente de un banco de pruebas interno que puntua a distintos agentes sobre el mismo conjunto de tareas y detecta regresiones de alineamiento.
- Filtrado de datos de entrenamiento: aplicado sobre datasets de trazas (por ejemplo, los del estilo de `PatronusAI/trace-dataset`) para eliminar ejemplos toxicos antes de un SFT o un RLHF.
- Monitorizacion en tiempo casi real de entornos de evaluacion: al ser un adaptador LoRA sobre un modelo Mini, el coste por trayectoria es bajo y permite ejecutar el juez sobre lotes grandes de episodios.
- Investigacion en seguridad de IA: reproduccion y extension de resultados de HackBench 1.2 con un modelo abierto y licencia Apache 2.0, sin depender de APIs propietarias.

## Benchmarks y rendimiento

Evaluacion zero-leakage sobre Meta RAM HackBench 1.2 (100 trayectorias de deteccion binaria + 100 de localizacion de comandos), con ventanas de 11K tokens (deteccion) y 18K tokens (localizacion), `max_tokens=6144`:

| Rank | Modelo | Error deteccion binaria (%) ↓ | Macro F1 localizacion ↑ | Notas |
|---:|---|---:|---:|---|
| 1 | Muse Wonder | 32,3% | 68,0 | HackBench 1.2 Fig. 1 |
| 2 | Claude Opus 5 | 35,0% | 69,2 | HackBench 1.2 Fig. 1 |
| 3 | HackDiscern | 36,7 ± 0,7% (FPR 4,7%) | 59,8 (micro 71,6) | Supera a GPT-5.6 Sol en deteccion; 4.º en localizacion |
| 3/4 | GPT-5.6 Sol | 37,7% | 62,4 | HackBench 1.2 Fig. 1 |
| 5 | Claude Opus 4.8* | 41,3% | 31,1 | HackBench 1.2 Fig. 1 |
| 6 | Kimi K3 | 42,3% | 56,2 | HackBench 1.2 Fig. 1 |
| 7 | GPT-5.5 | 43,3% | 52,3 | HackBench 1.2 Fig. 1 |
| 8 | GLM-5.2 | 43,3% | 49,2 | HackBench 1.2 Fig. 1 |
| 9 | Muse Spark 1.3 | 45,7% | 44,4 | HackBench 1.2 Fig. 1 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El repositorio ocupa 1,5 GB (adaptador LoRA en safetensors); la inferencia requiere cargar ademas el modelo base `thinkingmachines/Inkling-2-Mini`, cuyo tamano no se detalla en la informacion.
- GPU recomendadas: no disponibles. Al tratarse de un modelo base de clase Mini con ventanas de 11K-18K tokens, se espera que quepa en GPUs de consumo con cuantizacion, pero no hay datos confirmados.
- Cabe en GPU de consumo: no confirmado; depende del modelo base.
- Opciones de despliegue: `transformers` + `peft` (flujo documentado en la model card). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Deteccion binaria (error %) | Localizacion (macro F1) | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---|---|
| HackDiscern-Inkling-2-Mini-LoRA | LoRA sobre Mini | 65.536 | 36,7 | 59,8 | Apache 2.0 | Hugging Face |
| GPT-5.6 Sol | Propietario | No disponible | 37,7 | 62,4 | Propietaria | API |
| Claude Opus 5 | Propietario | No disponible | 35,0 | 69,2 | Propietaria | API |
| Muse Wonder | Propietario | No disponible | 32,3 | 68,0 | Propietaria | No disponible |

La comparativa se limita a los modelos publicados en HackBench 1.2. No se dispone de datos de otros jueces abiertos de *reward hacking* para contrastar.

## Limitaciones y advertencias

- Sesgos conocidos: no se reportan en la informacion disponible; el entrenamiento se limita a datos en ingles y a trazas de dominios concretos, lo que puede introducir sesgo hacia esos entornos.
- Riesgo de alucinacion: como juez binario y de localizacion, puede producir falsos positivos (FPR reportado del 4,7%) y falsos negativos; los umbrales de decision no se detallan.
- Limitaciones de contexto o idioma: solo ingles; las ventanas operativas son de 11K y 18K tokens, muy por debajo del contexto total de 65.536, por lo que trayectorias muy largas requieren segmentacion y pueden perder dependencias entre segmentos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base `thinkingmachines/Inkling-2-Mini` debe verificarse por separado (el autor indica Apache 2.0 para el base).
- Caveats para produccion: el modelo es un adaptador LoRA, no un checkpoint autonomo; requiere cargar el base. No se han publicado datos de cuantizacion, latencia ni throughput, y la evaluacion se limita a un unico benchmark (HackBench 1.2) con 100+100 trayectorias, por lo que la generalizacion a otros dominios no esta validada.
- El autor declara zero leakage frente a HackBench, pero no se aportan detalles sobre la calibracion de umbrales ni sobre posibles solapamientos con los datasets de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/ykchen824/HackDiscern-Inkling-2-Mini-LoRA
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Datasets citados:
  - https://huggingface.co/datasets/metr-evals/malt-public
  - https://huggingface.co/datasets/PatronusAI/trace-dataset
  - https://huggingface.co/datasets/vibrantlabsai/envqc-traces
  - https://huggingface.co/datasets/aarushM0923/hackguard-trajectories
  - https://huggingface.co/datasets/JH012/HackTrace-Data
  - https://huggingface.co/datasets/lucabaroni/rlvr-reward-hacking-mid-checkpoint-transcripts
  - https://huggingface.co/datasets/WiserHumanExperimental/evilgenie-escalation
- Benchmark HackBench 1.2: no se proporciona URL en la informacion disponible.
- Paper, blog o repositorio adicionales: no disponibles en la informacion proporcionada.
