# trxcc2002/DEAL-RS-Qwen

## Resumen

DEAL-RS-Qwen es el checkpoint final de Qwen3.5-9B tras un proceso de entrenamiento por refuerzo en linea sobre el flujo de tareas DEAL-RS, un conjunto de 1.800 tareas de investigacion en IA ejecutadas en un entorno de agente real. Lo desarrolla trxcc2002 (Rong-Xi Tan y colaboradores) en el marco del trabajo "Agent Learning from Single-Feedback Deployment Experience", con el apoyo del Shanghai Artificial Intelligence Laboratory. El modelo resuelve el problema de aprender de retroalimentacion escasa en produccion: el agente ejecuta cada tarea una sola vez y recibe unicamente un resultado externo binario o de calidad, sin acceso a etiquetas detalladas.

La innovacion central es Self-Rewarded Exploration (SRE): a partir de ese unico feedback externo, el sistema expande 7 rollouts adicionales en copias aisladas del estado inicial de la tarea, construye una rubrica anclada al feedback usando el modelo inicial congelado y puntua candidatos internos sin exponer el resultado externo. La actualizacion de politica se hace con GRPO interno. El resultado es un modelo de 9.653 millones de parametros, con ventana de contexto de 80K en evaluacion y 16K de salida maxima, empaquetado en safetensors por shards bajo licencia Apache 2.0.

Es relevante porque demuestra que un modelo de ~9B puede mejorar de forma continua durante el despliegue sin un pipeline de anotacion humana, superando a metodos como REINFORCE++, CASCADE o EvoSkill tanto en el dominio de entrenamiento (DEAL-RS) como en benchmarks fuera de distribucion (AARRI-Bench, ClawGym-Bench, PinchBench).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen3.5) |
| Parametros totales | 9.653.104.368 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 72K en entrenamiento; 80K en evaluacion held-out |
| Salida maxima | 16K tokens |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors por shards, con index, tokenizer, chat template y configs de modelo/procesador; `RELEASE-MANIFEST.json` con checksums SHA-256 |
| Tamano del repo | 19,3 GB |
| Modelo base | Qwen/Qwen3.5-9B |
| Metodo de entrenamiento | Self-Rewarded Exploration (SRE), GRPO interno con 1 ancla ground-truth + 7 rollouts self-rewarded |
| Dataset de despliegue | trxcc2002/DEAL-RS (1.800 tareas en linea, 200 held-out) |
| Libreria | transformers |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen3.5-9B, un transformer denso de 9.653 millones de parametros. Sobre esa base, DEAL-RS-Qwen aplica un proceso de aprendizaje por refuerzo en linea durante el despliegue: para cada tarea t, el agente realiza un unico intento real a traves del harness `nanobot` y recibe un feedback externo F_t = (u_t, c_t). El metodo SRE expande K = 7 rollouts adicionales en copias aisladas del snapshot inicial de la tarea y utiliza el modelo inicial congelado pi_theta_0 para construir una rubrica de evaluacion anclada al feedback, puntuando los candidatos internos sin exponer F_t al scorer. La actualizacion de parametros se realiza con GRPO usando exclusivamente recompensas internas, lo que evita el colapso por sobreajuste al feedback escaso.

El entrenamiento se ejecuta en una unica pasada sobre el flujo de 1.800 tareas de investigacion en IA del dataset DEAL-RS, con contexto de 72K tokens y salida de 16K. El checkpoint publicado corresponde al estado final tras ese despliegue; se omiten los estados del optimizador. No se detalla en la informacion disponible la composicion exacta del dataset de preentrenamiento original de Qwen3.5-9B ni si hubo etapas adicionales de RLHF o DPO sobre la base.

## Capacidades

- Generacion de texto, razonamiento y resolucion de tareas de investigacion en IA en entornos de agente.
- Ejecucion de tareas de agente con tool calling, segun los esquemas de herramientas de Qwen3.5 (`--model-family qwen35` en el harness de evaluacion).
- Razonamiento multi-paso en entornos con estado (snapshots de tarea aislados, ejecucion de comandos, lectura de resultados).
- Procesamiento image-text-to-text segun los tags del repositorio (pipeline declarado en Hugging Face).
- Aprendizaje continuo en despliegue: el propio proceso SRE permite adaptar la politica con feedback externo escaso.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking: la model card no lo menciona de forma explicita; no disponible.

## Casos de uso

- Agentes de investigacion automatica: el modelo esta entrenado sobre tareas de investigacion en IA (DEAL-RS), por lo que puede ejecutar pipelines de experimentacion, lectura de resultados y ajuste de hipotesis dentro de un harness de agente con contexto de 72K-80K tokens.
- Mejora continua en produccion sin anotacion: SRE permite desplegar el modelo y actualizarlo con el feedback binario o de calidad que genera el propio entorno, reduciendo la dependencia de etiquetado humano en flujos de agente.
- Automatizacion de tareas de ingenieria con tool calling: al heredar los esquemas de herramientas de Qwen3.5, puede integrarse en pipelines que requieran invocar APIs, ejecutar comandos y encadenar pasos multi-turno con contexto largo.
- Evaluacion y reproduccion de investigacion: el repositorio incluye scripts de evaluacion (`scripts/eval_deal_rs.py`) y servido con SGLang, lo que facilita reproducir los resultados held-out de 200 tareas y comparar contra checkpoints base.
- Sustitucion de modelos mayores en agentes con restricciones de coste: con ~9,6B de parametros y licencia Apache 2.0, es viable desplegarlo en infraestructura propia para tareas de agente donde un modelo de 30B+ seria prohibitivo.
- Base para experimentos de RL en agentes: al publicarse pesos, configs y manifiesto de checksums, sirve como punto de partida para investigar variantes de SRE, GRPO interno o rubricas ancladas a feedback.
- Procesamiento multimodal image-text-to-text: segun los tags del repo, puede emplearse en tareas que combinen imagen y texto dentro de flujos de agente, aunque la model card no detalla el alcance de esta capacidad.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes de exito):

| Metodo | DEAL-RS (ID) | AARRI-Bench (OOD) | DEAL-WS (ID) | ClawGym-Bench (OOD) | PinchBench (OOD) |
|---|---:|---:|---:|---:|---:|
| Base (Qwen3.5-9B) | 56,04 | 45,44 | 57,74 | 59,28 | 79,65 |
| EvoSkill | 57,08 | 39,94 | 56,69 | 58,16 | 79,77 |
| CASCADE | 55,43 | 46,38 | 67,64 | 57,75 | 80,97 |
| REINFORCE++ | 59,53 | 44,90 | 66,21 | 62,69 | 84,22 |
| SRE (DEAL-RS-Qwen / DEAL-WS-Qwen) | 60,56 | 48,31 | 68,50 | 63,12 | 85,82 |

SRE supera al base en los cinco benchmarks y al mejor metodo alternativo en todos ellos, con una mejora de +4,52 puntos en DEAL-RS (ID) y +2,87 en AARRI-Bench (OOD) frente al base. No se han publicado resultados de benchmarks clasicos (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: los pesos en safetensors ocupan 19,3 GB, por lo que en bf16 se necesitan aproximadamente 20 GB solo para pesos, mas KV cache para contexto de 72K-80K; en la practica se recomienda al menos 40-48 GB de VRAM para contexto largo.
- GPU recomendadas: A100 40/80 GB, H100 80 GB, L40S 48 GB. En consumer, una RTX 4090 (24 GB) solo es viable con cuantizacion agresiva y contexto reducido, dado el tamano del modelo y la ventana de contexto.
- Cabe en consumer GPU: marginal; requiere cuantizacion (no se publican pesos GGUF oficiales) y recorte de contexto.
- Opciones de despliegue: SGLang es el servidor usado en los scripts oficiales (`scripts/serve_frozen_model.sh`); tambien es compatible con endpoints tipo OpenAI (`endpoints_compatible`). vLLM, llama.cpp, Ollama y TGI no se mencionan en la informacion disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | DEAL-RS (ID) | AARRI-Bench (OOD) | Licencia |
|---|---|---:|---:|---:|---|
| DEAL-RS-Qwen | 9,65B | 80K (eval) | 60,56 | 48,31 | Apache 2.0 |
| Qwen3.5-9B (base) | 9,65B | no disponible | 56,04 | 45,44 | Apache 2.0 |
| EvoSkill (sobre Qwen3.5-9B) | 9,65B | no disponible | 57,08 | 39,94 | no disponible |
| CASCADE (sobre Qwen3.5-9B) | 9,65B | no disponible | 55,43 | 46,38 | no disponible |
| REINFORCE++ (sobre Qwen3.5-9B) | 9,65B | no disponible | 59,53 | 44,90 | no disponible |

Las alternativas comparadas son variantes de entrenamiento sobre el mismo base, no modelos independientes; la comparativa mide el efecto del metodo de RL, no diferencias de arquitectura o tamano.

## Limitaciones y advertencias

- El entrenamiento se realizo sobre un unico flujo de tareas de investigacion en IA (DEAL-RS); el rendimiento fuera de ese dominio depende de la transferencia medida en benchmarks OOD, que es positiva pero limitada (+2,87 puntos en AARRI-Bench).
- Riesgo de alucinacion inherente a un modelo de ~9,6B; no se publican evaluaciones de factualidad ni de calibracion.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingue equivalente al del base.
- La licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin estados del optimizador y sin garantias de soporte.
- El pipeline declarado es reinforcement-learning, no text-generation; integrarlo requiere adaptar el servido y el harness de herramientas (esquemas Qwen3.5 y timeouts especificos).
- El repo tiene 63 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion con validacion externa limitada.
- No se publican pesos cuantizados oficiales; el despliegue en hardware consumer exige cuantizacion propia con posible perdida de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trxcc2002/DEAL-RS-Qwen
- Paper: https://arxiv.org/abs/2611.35765
- PDF del paper: https://arxiv.org/pdf/2611.35765
- Codigo: https://github.com/trxcc/SRE
- Coleccion HF: https://huggingface.co/collections/trxcc2002/sre-deal
- Dataset DEAL-RS: https://huggingface.co/datasets/trxcc2002/DEAL-RS
- Dataset DEAL-WS: https://huggingface.co/datasets/trxcc2002/DEAL-WS
- Checkpoint DEAL-WS-Qwen: https://huggingface.co/trxcc2002/DEAL-WS-Qwen
- Checkpoint DEAL-RS-Gemma: https://huggingface.co/trxcc2002/DEAL-RS-Gemma
- Checkpoint DEAL-WS-Gemma: https://huggingface.co/trxcc2002/DEAL-WS-Gemma
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Licencia del codigo: https://github.com/trxcc/SRE/blob/main/LICENSE
