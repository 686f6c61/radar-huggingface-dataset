# sisizhang/klear-agentforge-8b-critic-v9-epoch2-5

## Resumen

Klear-AgentForge-8B-Critic-V9-Epoch2.5 es un modelo de valor (critic) derivado de `Kwai-Klear/Klear-AgentForge-8B-SFT`, que a su vez parte de la arquitectura Qwen3-8B. Lo publica el usuario `sisizhang` y su funcion no es generar texto ni resolver tareas directamente, sino estimar el valor de estado de trayectorias de agentes de codigo durante el entrenamiento con PPO (Proximal Policy Optimization). Es, por tanto, una pieza de infraestructura de RL: el componente que aprende a predecir la recompensa esperada a partir de senales de recompensa de proceso y recompensa final.

El modelo aprende a partir de recompensas de proceso derivadas de cambios en el progreso de los tests y de recompensas terminales, sobre un conjunto de aproximadamente 5.400 trayectorias de entrenamiento, 300 de validacion y 300 de test. El checkpoint publicado corresponde a la epoca 2.5 de la iteracion V9 y reporta un MSE de seleccion de aproximadamente 0,23 y un explained variance (EV) de aproximadamente 0,16; durante el PPO en linea el EV del critic ronda 0,15.

Su relevancia es acotada pero concreta: quien entrene agentes de codigo con RL necesita un critic inicializado y calibrado, y este repositorio libera pesos, configuracion, tokenizer y chat template bajo licencia MIT. No es un modelo para uso conversacional directo, sino un artefacto de investigacion reproducible para pipelines de RL sobre tareas de ingenieria de software (estilo SWE-bench/SWE-smith).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-8B, fine-tuning supervisado y posterior entrenamiento como critic) |
| Parametros totales | 7.568.409.601 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; el autor no documenta variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | en, zh (segun model card; los tags de Hugging Face solo listan en) |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 15,1 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-8B a traves del checkpoint SFT `Kwai-Klear/Klear-AgentForge-8B-SFT`. Sobre esa base se inicializa una cabeza de valor para PPO: en lugar de producir tokens, el modelo se entrena para predecir el retorno esperado de un estado dentro de una trayectoria de agente de codigo. La senal de aprendizaje combina recompensas de proceso, calculadas a partir de la variacion en el progreso de los tests, con recompensas terminales, lo que permite asignar credito a pasos intermedios y no solo al resultado final.

El entrenamiento se realizo sobre un dataset de trayectorias offline de aproximadamente 5.400 ejemplos de train, 300 de validacion y 300 de test, publicados como `sisizhang/swesmith-critic-ppo-tasks`. El checkpoint seleccionado es la epoca 2.5 de la iteracion V9, elegida por su MSE de seleccion (aprox. 0,23) y su EV (aprox. 0,16). No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni el uso de DPO u otras tecnicas de alineacion adicionales.

## Capacidades

- Estimacion de valor de estado (value function) para PPO en tareas de agente de codigo.
- Aprendizaje de recompensas de proceso basadas en el progreso de tests, ademas de recompensas terminales.
- Soporte de trayectorias multi-paso propias de agentes que editan codigo y ejecutan tests.
- Manejo de contexto de agente de codigo en ingles y chino (segun la model card).
- Integracion como critic inicial en pipelines de RL en linea (PPO).
- No esta disenado para generacion de texto, tool calling ni razonamiento autonomo como modelo de politica; esas capacidades corresponden al modelo de politica asociado (`klear-agentforge-8b-ppo-step17`).

## Casos de uso

- Inicializacion de un critic para PPO sobre agentes de codigo: se carga este checkpoint como modelo de valor y se entrena en linea contra el modelo de politica, usando las recompensas de progreso de tests como senal. Es adecuado porque ya viene calibrado sobre trayectorias de SWE-smith.
- Investigacion en recompensas de proceso: sirve como linea base para estudiar como el critic aprende a asignar credito a pasos intermedios en tareas de ingenieria de software, comparando su EV con variantes propias.
- Reproduccion de experimentos de RL: el repositorio incluye pesos, configuracion, tokenizer y chat template, lo que permite reproducir el setup de entrenamiento del autor sin reentrenar desde cero.
- Evaluacion de calidad de trayectorias: el critic puede puntuar trayectorias generadas por otros agentes para filtrar datos de entrenamiento o detectar trayectorias de baja calidad antes de usarlas en SFT.
- Investigacion academica sobre value models en agentes: util para comparar el EV de un critic de 8B frente a alternativas mas pequenas o de otra familia en tareas de codigo.
- Analisis de estabilidad de PPO: permite estudiar la varianza del critic y su impacto en la estabilidad del entrenamiento de la politica, dado que se documenta el EV en linea (aprox. 0,15).
- Base para destilacion o ajuste fino de criticos mas pequenos: al ser MIT, se puede usar como profesor para generar estimaciones de valor y entrenar un critic reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento documentados son metricas de calidad del critic:

| Metrica | Valor |
|---|---|
| MSE de seleccion (offline) | aprox. 0,23 |
| Explained variance de seleccion (offline) | aprox. 0,16 |
| Explained variance del critic en PPO en linea | aprox. 0,15 |

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 15-16 GB solo para pesos, mas overhead de activaciones y cache KV (depende de la longitud de contexto, no documentada).
- En cuantizacion de 8 bits: aproximadamente 8 GB de VRAM; en 4 bits: aproximadamente 4-5 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento de PPO con el critic; RTX 4090 (24 GB) o A6000 (48 GB) para inferencia en BF16 y experimentos pequenos.
- Cabe en GPU de consumo: si, en RTX 4090/3090 (24 GB) en BF16 con contexto moderado, y en GPUs de 12-16 GB con cuantizacion.
- Opciones de despliegue: al ser un value model, el uso tipico es mediante frameworks de RL (por ejemplo, TRL/PPO, verl o similares) cargando los safetensors; para inferencia aislada puede usarse vLLM o TGI solo si se adapta la cabeza de valor, y llama.cpp/Ollama no estan documentados para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Proposito | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Klear-AgentForge-8B-Critic-V9-Epoch2.5 | 7,57 B | no disponible | Critic/value model para PPO en agentes de codigo | MIT | Hugging Face (82 descargas) |
| Kwai-Klear/Klear-AgentForge-8B-SFT | aprox. 8 B | no disponible | Modelo SFT base para agentes de codigo | no disponible en la informacion | Hugging Face |
| sisizhang/klear-agentforge-8b-ppo-step17 | no disponible | no disponible | Politica final entrenada con PPO | no disponible en la informacion | Hugging Face |

No se dispone de datos publicados de otros criticos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de proposito general: no debe usarse para generacion de texto, chat o tool calling; su salida es una estimacion de valor.
- El EV reportado (aprox. 0,15-0,16) es bajo, lo que indica que el critic explica solo una parte de la varianza del retorno; puede introducir sesgo en las ventajas calculadas durante PPO.
- Entrenado sobre un dataset acotado (aprox. 5.400 trayectorias de SWE-smith), por lo que su calibracion puede no generalizar a otros dominios de agentes o distribuciones de tareas.
- Riesgo de sobreajuste a la senal de recompensa de progreso de tests; trayectorias con tests ruidosos o incompletos pueden recibir estimaciones de valor poco fiables.
- Idiomas documentados limitados a ingles y chino; el rendimiento en castellano no esta evaluado.
- Aunque la licencia es MIT y permite uso comercial, el modelo base y el dataset de origen pueden tener sus propias condiciones que conviene revisar antes de un despliegue en produccion.
- No se documentan sesgos especificos, pero al derivar de un modelo entrenado con datos web y de codigo puede heredar sesgos presentes en esos corpus.
- El autor indica que los costes de entrenamiento son autofinanciados y el proyecto es de investigacion; no hay garantias de soporte ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sisizhang/klear-agentforge-8b-critic-v9-epoch2-5
- Dataset de tareas: https://huggingface.co/datasets/sisizhang/swesmith-critic-ppo-tasks
- Modelo de politica final (PPO): https://huggingface.co/sisizhang/klear-agentforge-8b-ppo-step17
- Space del proyecto: https://huggingface.co/spaces/sisizhang/harbor-agent-ppo
- Modelo base SFT: https://huggingface.co/Kwai-Klear/Klear-AgentForge-8B-SFT
