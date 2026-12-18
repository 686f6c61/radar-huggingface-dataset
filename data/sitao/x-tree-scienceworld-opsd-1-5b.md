# sitao/X-Tree-ScienceWorld-OPSD-1.5B

## Resumen

X-Tree-ScienceWorld-OPSD-1.5B es un modelo de lenguaje especializado en agentes para el entorno ScienceWorld, desarrollado por el autor de Hugging Face `sitao` (Sitao Cheng) como parte del artículo de ICLR 2027 *X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization*. Se trata de un ajuste fino del modelo base Qwen/Qwen2.5-1.5B-Instruct (arquitectura Qwen2, 1.543.714.304 parámetros) orientado a tareas de razonamiento científico interactivo con acciones secuenciales.

El modelo resuelve el problema de la generalización eficiente de agentes: en lugar de depender de llamadas a un LLM para extraer habilidades reutilizables, X-Tree mina las rutinas recurrentes de las trayectorias del agente en un árbol de habilidades reutilizables y lo emplea para guiar el entrenamiento mediante destilación propia on-policy (OPSD) combinada con GRPO. El checkpoint publicado es una de las tres semillas de entrenamiento del artículo, concretamente la más cercana a la media reportada.

Su relevancia radica en que demuestra que un modelo de 1.5B parámetros puede especializarse en control de agentes en entornos científicos con un presupuesto de entrenamiento reducido (100 pasos de GRPO, 8 rollouts por tarea), lo que lo hace útil para investigación en agentes y para despliegues ligeros en entornos simulados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen2 (transformer decoder-only, modelo base Qwen/Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-1.5B-Instruct) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B-Instruct, un transformer decoder-only de la familia Qwen2 con 1.543.714.304 parámetros. Sobre esa base se aplica un calentamiento SFT con 200 trayectorias y posteriormente un entrenamiento de refuerzo en dos fases combinadas: destilación propia on-policy (OPSD) guiada por el banco de habilidades X-Tree y GRPO sobre la recompensa de resultado. La señal de destilación añade un término `0.01 × mean_t g_t (log π_teacher − log π_student)`, donde `g_t = sigmoid(5 (δ_t − 0.1))` y `δ_t` es el mismo log-ratio mantenido fijo. El profesor es la política SFT congelada que lee la tarjeta de habilidades X-Tree de la tarea en su prompt, mientras que el estudiante solo ve la tarea.

El entrenamiento se realizó durante 100 pasos de GRPO con 8 rollouts por tarea sobre el arnés ScienceWorld de RLVMR, usando los tipos de tarea vistos (configuración de pliegues G0/G1). La innovación técnica principal es el árbol X-Tree: un mecanismo que mina rutinas recurrentes de las trayectorias del agente sin realizar llamadas a un LLM, generando una estructura de habilidades reutilizables que actúa como guía de entrenamiento. La receta completa está en `sciworld/scripts/run_opsd.sh` del repositorio de código (`SCALE=1.5b FOLD=g01`).

## Capacidades

- Generación de texto en inglés orientada a la toma de decisiones secuencial en entornos ScienceWorld.
- Control de agente interactivo: el modelo emite acciones dentro del entorno simulado (hasta 30 acciones por episodio en la evaluación).
- Razonamiento de múltiples pasos para completar tareas científicas (experimentos, mediciones, manipulación de objetos).
- Formato de prompt específico de RLVMR para ScienceWorld, construido por `sciworld/eval/eval_sciworld.py`.
- Capacidades heredadas del modelo base Qwen2.5-1.5B-Instruct (generación de texto general, conversación), aunque el ajuste está especializado en el dominio ScienceWorld.
- No se documenta soporte de tool calling, function calling, visión, audio ni modo de razonamiento explícito en la información proporcionada.

## Casos de uso

- Evaluación de agentes en ScienceWorld: el modelo puede ejecutarse con el arnés RLVMR (`FOLDS="0 1" bash sciworld/eval/run_eval.sh`) para medir la tasa de éxito en tareas de los pliegues G0 y G1, sirviendo como línea base reproducible para investigación en agentes.
- Investigación en destilación propia on-policy: al ser un checkpoint de una de las tres semillas del artículo, permite reproducir y analizar el efecto de OPSD con bancos de habilidades X-Tree frente a entrenamiento GRPO puro.
- Entrenamiento de agentes con presupuesto reducido: su tamaño de 1.5B y su receta de 100 pasos de GRPO lo hacen adecuado como punto de partida para experimentos de ajuste fino en entornos simulados con recursos limitados.
- Despliegue ligero en entornos de simulación científica: puede integrarse en pipelines de evaluación de agentes donde se requiera un modelo pequeño que quepa en una GPU consumer y ejecute episodios de hasta 30 acciones.
- Generación de trayectorias sintéticas para minería de habilidades: el modelo puede emplearse para producir trayectorias sobre las que aplicar el algoritmo X-Tree y extraer rutinas reutilizables.
- Estudio de generalización a variaciones de tarea: el pliegue G1 (tipos vistos con nuevas variaciones) permite analizar la capacidad de generalización del agente a configuraciones no vistas durante el entrenamiento.
- Comparación de semillas de entrenamiento: al ser la semilla más cercana a la media del artículo, sirve como referencia para estudiar la varianza entre semillas en entrenamiento con GRPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe el protocolo de evaluación (decodificación greedy, máximo 30 acciones, éxito = puntuación de tarea 100, pliegues G0 y G1) y el comando para reproducirlo, pero no incluye cifras numéricas de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.543.714.304 parámetros en precisión completa (fp32) serían aproximadamente 6,2 GB, en fp16/bf16 unos 3,1 GB (coincide con el tamaño del repo de 3,1 GB) y en cuantización de 8 bits alrededor de 1,5 GB (estimaciones derivadas del número de parámetros, no publicadas por el autor).
- GPU recomendadas: no especificadas por el autor. Por tamaño, el modelo cabe en GPU consumer como RTX 4090, RTX 3090 o RTX 4080 en fp16, y en GPUs de datacenter como A100 o H100 sin problema.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU con 4 GB o más de VRAM en fp16 y en GPUs de 8 GB o más con margen amplio; no confirmado por el autor.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se mencionan llama.cpp, Ollama, vLLM ni TGI de forma explícita en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-ScienceWorld-OPSD-1.5B | 1.543.714.304 | no disponible | Agente ScienceWorld | Apache 2.0 | Hugging Face (0 descargas, 0 likes en el momento de la consulta) |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B (aprox.) | no disponible en la informacion proporcionada | Generacion de texto general | Apache 2.0 | Hugging Face (modelo base) |
| Otros agentes ScienceWorld de RLVMR | no disponible | no disponible | Agente ScienceWorld | no disponible | no disponible |

La comparativa se limita al modelo base, ya que la información proporcionada no incluye otros checkpoints de agentes ScienceWorld con datos verificables. El modelo base Qwen2.5-1.5B-Instruct es de propósito general, mientras que este checkpoint está especializado en el entorno ScienceWorld mediante SFT más OPSD/GRPO.

## Limitaciones y advertencias

- Especialización estrecha: el ajuste está orientado exclusivamente a ScienceWorld con el formato de prompt de RLVMR; su rendimiento fuera de ese entorno no está documentado.
- Solo inglés: el modelo declara únicamente el idioma `en`, por lo que no se garantiza un comportamiento correcto en castellano u otros idiomas.
- Riesgo de alucinación: como todo modelo de lenguaje de 1.5B, puede generar acciones o razonamientos incorrectos dentro del entorno; la evaluación usa un máximo de 30 acciones y éxito solo con puntuación 100.
- Checkpoint de una sola semilla: el modelo publicado es una de las tres semillas del artículo (la más cercana a la media), por lo que el rendimiento individual puede variar respecto a la media reportada.
- Presupuesto de entrenamiento limitado: 100 pasos de GRPO con 8 rollouts por tarea sobre tipos de tarea vistos (G0/G1); no hay evidencia de generalización a tipos de tarea no vistos.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen2.5-1.5B-Instruct también es Apache 2.0, por lo que no se identifican restricciones adicionales en la información disponible.
- Sin datos de benchmarks publicados en la información disponible, lo que impide verificar cuantitativamente su rendimiento frente a alternativas.
- Cero descargas y cero likes en el momento de la consulta: el modelo es reciente (creado el 2026-12-18) y no cuenta aún con validación de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sitao/X-Tree-ScienceWorld-OPSD-1.5B
- Artículo (arXiv): https://arxiv.org/abs/2609.32993
- Página del artículo en Hugging Face: https://huggingface.co/papers/2609.32993
- Repositorio de código: https://github.com/sitaocheng/X-Tree
- Página del proyecto: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
