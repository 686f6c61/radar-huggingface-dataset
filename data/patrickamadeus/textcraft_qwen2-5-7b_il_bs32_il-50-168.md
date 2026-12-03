# patrickamadeus/textcraft_Qwen2.5-7B_IL_bs32_IL.50.168

## Resumen

textcraft_Qwen2.5-7B_IL_bs32_IL.50.168 es un ajuste fino completo (full fine-tune) del modelo Qwen2.5-7B-Instruct, desarrollado por el usuario patrickamadeus, orientado a tareas de agente en el entorno TextCraft. El modelo se entrena mediante aprendizaje por imitacion (imitation learning) sobre trayectorias expertas del conjunto de datos early-experience de osunlp, y representa el checkpoint correspondiente a la actualizacion 50 de un calendario de 168 actualizaciones.

El modelo resuelve el problema de dotar a un LLM generico de la capacidad de ejecutar tareas multi-paso en un entorno de texto estructurado (TextCraft), donde el agente debe manipular objetos y recetas mediante acciones secuenciales. Es relevante como ejemplo reproducible de como un ajuste fino supervisado sobre datos de agente puede elevar la tasa de exito en tareas de planificacion, y por la publicacion abierta de los pesos bajo licencia Apache 2.0.

Con 7.615.616.512 parametros y una ventana de contexto de 4.096 tokens durante el entrenamiento, es un modelo de tamano medio adecuado para experimentacion en agentes. El checkpoint publicado es solo de pesos, sin estado del optimizador, lo que facilita su redistribucion pero impide reanudar el entrenamiento exactamente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only con atencion causal estandar y RoPE. Sobre esa base se aplica un ajuste fino completo (todos los parametros) mediante LlamaFactory en modo supervisado, con precision bf16 y gradient checkpointing. El entrenamiento se ejecuto en 4 GPU A100 de 40 GB con DeepSpeed ZeRO-3 en paralelo de datos, optimizador paged AdamW de 8 bits, learning rate 5e-06, calendario coseno con 3% de warmup y semilla 0. El lote fue de 32 filas por actualizacion (8 por GPU) con longitud maxima de 4.096 tokens, y la perdida se calcula sobre cada turno del asistente en filas multiturno.

Los datos de entrenamiento son las 374 trayectorias expertas de TextCraft incluidas en osunlp/early-experience (procedentes de AgentTraj-L de AgentGym), convertidas en una fila por paso, lo que suma 2.992 filas de entrenamiento. El checkpoint publicado corresponde a la actualizacion 50 de 168, equivalente a 0.53 epocas sobre esas 2.992 filas. El metodo sigue el trabajo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558). No se incluye estado del optimizador, solo pesos.

## Capacidades

- Generacion de texto y razonamiento multi-paso en entornos de agente de texto.
- Ejecucion de trayectorias de accion secuenciales para el benchmark TextCraft (manipulacion de objetos y recetas).
- Aprendizaje por imitacion de trayectorias expertas, lo que le permite replicar estrategias de planificacion del experto.
- Soporte de conversaciones multiturno, ya que la perdida se aplica a cada turno del asistente.
- Capacidades heredadas de Qwen2.5-7B-Instruct (generacion, codigo, matematicas, tool calling) potencialmente preservadas, aunque no verificadas en esta ficha.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de agentes en TextCraft: el modelo sirve como referencia para medir la tasa de exito en las 170 metas reservadas del benchmark, con un 51.8% reportado, util para comparar metodos de aprendizaje por imitacion.
- Investigacion en aprendizaje por imitacion: permite reproducir y extender el pipeline de early experience sobre trayectorias expertas, al estar publicados los pesos y la receta de entrenamiento.
- Generacion de trayectorias sinteticas: el modelo puede producir secuencias de acciones que sirvan como datos adicionales para entrenar agentes mas pequenos o para aumentar el conjunto de entrenamiento.
- Prototipado de agentes de planificacion: su contexto de 4.096 tokens y su entrenamiento multiturno lo hacen adecuado para entornos donde la tarea se resuelve en pocas decenas de pasos.
- Baseline en competiciones o benchmarks de agentes: al ser un checkpoint intermedio documentado, sirve como punto de comparacion para metodos de RL o busqueda.
- Estudio de degradacion por ajuste fino: permite analizar como un fine-tune especifico de dominio afecta a las capacidades generales del modelo base Qwen2.5-7B-Instruct.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| TextCraft (170 metas reservadas) | Tasa de exito | 51.8% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que no existe conjunto de validacion separado y que los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15-16 GB solo para pesos, mas overhead de activaciones y cache KV; se recomienda al menos 24 GB para contexto completo de 4.096 tokens.
- VRAM estimada en cuantizacion 8 bits: alrededor de 8-9 GB; en 4 bits: alrededor de 4-5 GB (estimaciones teoricas, no verificadas en la informacion).
- GPU recomendadas: A100 40 GB u 80 GB para entrenamiento o inferencia de alta concurrencia; H100 para mayor throughput.
- GPU de consumo: cabe en RTX 4090 (24 GB) en bf16 con contexto moderado; en RTX 3090 (24 GB) de forma similar; en GPUs de 12-16 GB requeriria cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversion a GGUF), transformers con accelerate.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Qwen2.5-7B_IL_bs32_IL.50.168 | 7.6B | 4.096 | Agente TextCraft (imitation learning) | apache-2.0 | Hugging Face |
| Qwen2.5-7B-Instruct | 7.6B | 32.768 (nativo) | LLM generalista con instrucciones | apache-2.0 | Hugging Face |
| Qwen2.5-7B (base) | 7.6B | 32.768 (nativo) | LLM base | apache-2.0 | Hugging Face |

La comparacion directa con otros agentes TextCraft no esta disponible en la informacion proporcionada. Frente a su modelo base, este checkpoint sacrifica parte de la ventana de contexto nativa (32.768 frente a 4.096 tokens de entrenamiento) a cambio de especializacion en el entorno TextCraft.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste fino esta orientado exclusivamente a TextCraft, por lo que su rendimiento en tareas generales puede degradarse respecto al modelo base.
- Sin conjunto de validacion: la tasa de exito del 51.8% se mide sobre el mismo conjunto usado para seleccionar checkpoints, por lo que es optimista.
- Checkpoint intermedio: corresponde a la actualizacion 50 de 168 (0.53 epocas), no al modelo final del calendario.
- Solo pesos: no incluye estado del optimizador, lo que impide reanudar el entrenamiento de forma exacta.
- Contexto limitado: 4.096 tokens de entrenamiento, inferior al contexto nativo de Qwen2.5, lo que puede afectar a tareas que requieran ventanas mas largas.
- Idiomas soportados no documentados; el autor no especifica evaluacion multilingue.
- Riesgo de alucinacion y sesgos heredados del modelo base Qwen2.5-7B-Instruct, no evaluados en esta ficha.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni evaluacion de robustez en produccion.
- El protocolo de test (temperatura 0.4, top-p 1.0, maximo 20 rondas) no proviene del paper original, que no incluye TextCraft, por lo que la comparabilidad con otros trabajos es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Qwen2.5-7B_IL_bs32_IL.50.168
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper del metodo: Agent Learning via Early Experience (Zhang et al., arXiv 2510.08558), https://arxiv.org/abs/2510.08558
- Dataset: https://huggingface.co/datasets/osunlp/early-experience
- Framework de entrenamiento: LlamaFactory, https://github.com/hiyouga/LLaMA-Factory
