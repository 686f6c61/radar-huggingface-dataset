# rl-rollouts/Qwen3-1.7B-Base-Polaris-RLOO

## Resumen

Qwen3-1.7B-Base-Polaris-RLOO es el checkpoint final (step 1000) de un ajuste mediante aprendizaje por refuerzo online con el algoritmo RLOO sobre el modelo base Qwen3-1.7B-Base. Lo publica el usuario rl-rollouts como artefacto reproducible del articulo *Reinforcement Learning Can Be Recovered From Its Own Rollouts* (2027), cuyo objetivo es demostrar que el proceso de RL puede reconstruirse a partir de los propios rollouts generados durante el entrenamiento.

El modelo conserva la arquitectura y el tamano del base: 1.720.574.976 parametros en precision bf16 (3,5 GB en el repositorio), con pesos en safetensors y licencia Apache 2.0 heredada del modelo original. No es un modelo instruct ni un chat model: es un checkpoint de politica (policy) entrenado con recompensas en el dominio Polaris-53K, pensado para investigacion en RL para LLMs mas que para despliegue conversacional directo.

Su relevancia actual es metodologica: sirve como referencia reproducible para estudiar RLOO online, analizar la relacion entre rollouts y politica final, y comparar tecnicas de RL con ventaja de recompensa sin critico (critic-free) frente a PPO o GRPO en modelos pequenos de la familia Qwen3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3, modelo base Qwen/Qwen3-1.7B-Base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen3-1.7B-Base) |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16; cuantizaciones GGUF/INT8 no publicadas por el autor) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (bf16), fusionados desde 16 shards FSDP con `model_merger` de verl |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B-Base, un transformer decoder-only de 1.720.574.976 parametros. Sobre ese base se ejecuto un entrenamiento de aprendizaje por refuerzo online con RLOO (REINFORCE Leave-One-Out), un algoritmo sin modelo critico que estima la ventaja de cada respuesta restando la recompensa media de las demas muestras del grupo. El ajuste se realizo en el entorno Polaris-53K y se detuvo en el step 1000, el ultimo paso reportado en el articulo.

Los pesos finales se obtuvieron fusionando los 16 shards FSDP del actor (`global_step_1000/actor`) mediante `model_merger` de verl, en bf16 y sin incluir el estado del optimizador. El proceso de entrenamiento genero ademas un dataset de rollouts publico (`rl-rollouts/Qwen3-1.7B-Base-Polaris-RLOO-rollouts`), que permite reproducir o analizar el aprendizaje a partir de las trayectorias generadas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases previas de SFT o RLHF.

## Capacidades

- Generacion de texto autoregresiva en el dominio de la tarea Polaris-53K sobre la que se optimizo la recompensa.
- Razonamiento y resolucion de tareas de tipo matematica o logica, segun el formato del dataset Polaris-53K (detalle no disponible en la model card).
- No es un modelo instruct: no se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso con herramientas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- No se documenta modo thinking, vision ni audio.
- Capacidad especial: checkpoint de politica de RL reproducible, acompanado de los rollouts de entrenamiento, util para investigacion sobre algoritmos RLOO.

## Casos de uso

- Investigacion reproducible en RL para LLMs: replicar el entrenamiento RLOO del articulo a partir de los rollouts publicados y comparar la politica final (step 1000) con checkpoints intermedios.
- Estudio de algoritmos critic-free: comparar RLOO frente a PPO o GRPO en un modelo de 1,7B con presupuesto de computo reducido, usando el checkpoint como linea base.
- Analisis de la relacion rollouts-politica: examinar como las trayectorias generadas durante el entrenamiento permiten reconstruir la politica final, tal como propone el articulo.
- Evaluacion de tecnicas de ventaja por grupo: medir el efecto de distintas estimaciones de ventaja (leave-one-out frente a media del grupo) sobre la recompensa final en Polaris-53K.
- Generacion de datos sinteticos para RL: usar el modelo como generador de respuestas en nuevas rondas de RL o en procesos de destilacion sobre el dominio Polaris-53K.
- Punto de partida para ajuste posterior: continuar el entrenamiento (RL o SFT) desde este checkpoint como inicializacion en tareas de razonamiento con modelos de menos de 2B parametros.
- Docencia y formacion: ilustrar el flujo completo de RL con verl (shards FSDP, fusion con `model_merger`, publicacion de rollouts) en un caso real y de bajo coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,5 GB en bf16 solo para los pesos; unos 5-6 GB en bf16 con buffer de activaciones para secuencias moderadas; en GPU consumer de 8 GB cabe con cuantizacion de 8 bits (no publicada por el autor, habria que generar GGUF o INT8 con herramientas externas).
- GPU recomendadas para investigacion: A100 40/80 GB o H100 para entrenamiento con FSDP y servido; RTX 4090 (24 GB) para inferencia en bf16 sin problemas.
- Cabe en GPU consumer: si, en RTX 3090/4090/5090 en bf16, y en GPUs de 8 GB con cuantizacion.
- Opciones de despliegue: `transformers` con `AutoModelForCausalLM` (snippet oficial de la model card); vLLM, TGI y llama.cpp/Ollama serian compatibles tecnicamente al ser un transformer Qwen3, aunque el autor no lo documenta y requeririan conversion a GGUF en el caso de llama.cpp.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Nota: el repositorio publica un unico conjunto de pesos bf16 (3,5 GB) sin estado de optimizador, por lo que no es reanudable directamente como checkpoint de entrenamiento sin reconstruir el estado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rl-rollouts/Qwen3-1.7B-Base-Polaris-RLOO | 1,72B | No disponible | RL online RLOO (step 1000, Polaris-53K) | Apache 2.0 | Hub HF, 0 descargas, 0 likes |
| Qwen/Qwen3-1.7B-Base | 1,72B | No disponible en la informacion | Preentrenamiento base | Apache 2.0 | Hub HF (modelo base) |
| Qwen/Qwen3-1.7B (instruct) | 1,72B | No disponible en la informacion | Post-entrenamiento instruct | Apache 2.0 | Hub HF |
| Otros checkpoints RL de 1,7B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks para comparar el rendimiento numerico frente a alternativas.

## Limitaciones y advertencias

- Es un checkpoint de research: procede de un entrenamiento RL especifico sobre Polaris-53K y no esta alineado para uso conversacional general; se espera un comportamiento degradado fuera del dominio de entrenamiento.
- Riesgo de alucinacion elevado: al no haberse aplicado un post-entrenamiento instruct completo, el modelo puede generar texto incoherente o repetitivo en prompts genericos.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingue fiable.
- Sesgos: no se documenta ningun analisis de sesgos; al heredar los datos del base Qwen3, puede reproducir sesgos de su corpus.
- Licencia Apache 2.0: permite uso comercial, pero el articulo no incluye datos de evaluacion que respalden el rendimiento en produccion.
- No incluye estado de optimizador: no es reanudable como checkpoint de entrenamiento sin reconstruirlo.
- La informacion publicada es muy escasa (0 descargas, 0 likes, sin benchmarks ni evaluaciones), por lo que el rendimiento real no esta verificado por terceros.
- El articulo asociado tiene autor "TBD" y arXiv ID pendiente: la procedencia cientifica no puede citarse de forma completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rl-rollouts/Qwen3-1.7B-Base-Polaris-RLOO
- Dataset de rollouts del entrenamiento: https://huggingface.co/datasets/rl-rollouts/Qwen3-1.7B-Base-Polaris-RLOO-rollouts
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Repositorio de verl (herramienta de fusion FSDP): no disponible como enlace en la informacion proporcionada
- Articulo *Reinforcement Learning Can Be Recovered From Its Own Rollouts*: arXiv ID pendiente segun la model card
