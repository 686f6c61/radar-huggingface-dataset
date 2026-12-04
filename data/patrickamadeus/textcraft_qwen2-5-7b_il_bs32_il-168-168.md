# patrickamadeus/textcraft_Qwen2.5-7B_IL_bs32_IL.168.168

## Resumen

textcraft_Qwen2.5-7B_IL_bs32_IL.168.168 es un ajuste fino completo del modelo Qwen/Qwen2.5-7B-Instruct realizado por el usuario patrickamadeus para la tarea TextCraft, un entorno de agentes basado en texto en el que el modelo debe completar objetivos mediante la manipulacion de objetos y la ejecucion de acciones encadenadas. El modelo se entrena mediante aprendizaje por imitacion (imitation learning) sobre trayectorias expertas del conjunto de datos osunlp/early-experience, en concreto 374 trayectorias de AgentGym AgentTraj-L que generan 2.992 filas de entrenamiento (una por paso). El checkpoint publicado corresponde a la actualizacion 168 de un calendario de 168 actualizaciones, es decir, 1,80 epocas sobre esas 2.992 filas.

El modelo parte de la arquitectura Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7.615.616.512 parametros (7,6 mil millones) con ventana de contexto nativa de 32.768 tokens en la familia Qwen2.5. El ajuste se realizo con LlamaFactory en modo de parametros completos, precision bf16, gradient checkpointing y DeepSpeed ZeRO-3 sobre 4 GPU A100 de 40 GB, con un batch de 32 filas por actualizacion y longitud maxima de 4.096 tokens. La relevancia de esta ficha radica en que documenta un caso concreto de aplicacion de la metodologia Early Experience a un entorno de agentes, con una tasa de exito reportada del 55,3% en el conjunto de prueba, y en que permite evaluar como se comporta un fine-tune de 7B en tareas de razonamiento multi-paso con herramientas.

No se trata de un modelo de proposito general ni de un lanzamiento oficial de Alibaba: es un artefacto de investigacion derivado, con licencia Apache 2.0 heredada del modelo base, publicado unicamente como pesos (sin estado del optimizador) y con un pipeline no declarado. Su interes practico es acotado al dominio TextCraft y a la investigacion en agentes, no al despliegue como asistente general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento; contexto nativo del base Qwen2.5-7B-Instruct: 32.768 tokens (no verificado en este checkpoint) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (el base soporta multiples idiomas, pero el fine-tune se limita a instrucciones en ingles del entorno TextCraft) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 15,2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo (full fine-tune) de Qwen2.5-7B-Instruct, un transformer decoder-only denso con atencion causal estandar, RoPE, normalizacion RMSNorm y activacion SwiGLU, tal como corresponde a la familia Qwen2.5. No se introducen cambios arquitectonicos: no hay mezcla de expertos, ni capas SSM, ni atencion lineal. El entrenamiento se realizo con LlamaFactory en modo de parametros completos, precision bf16, gradient checkpointing y DeepSpeed ZeRO-3 con paralelismo de datos sobre 4 A100 de 40 GB. El optimizador fue paged AdamW de 8 bits, con learning rate 5e-06, calendario coseno con 3% de warmup y semilla 0. El batch fue de 32 filas por actualizacion (8 por GPU) y la longitud maxima de 4.096 tokens. La perdida se calcula sobre cada turno del asistente de cada fila, de modo que en filas multi-turno cada respuesta es un objetivo independiente.

Los datos de entrenamiento son las 2.992 filas expertas liberadas del conjunto TextCraft de osunlp/early-experience, derivadas de 374 trayectorias expertas de AgentGym AgentTraj-L, con una fila por paso. El checkpoint publicado corresponde a la actualizacion 168 de 168, es decir, 1,80 epocas. No se aplico RLHF ni DPO: es aprendizaje por imitacion supervisado puro. La evaluacion se realizo sobre 170 objetivos TextCraft sin trayectoria de entrenamiento liberada, un episodio por objetivo, con un maximo de 20 rondas, temperatura 0,4 y top-p 1,0. El autor advierte que no hay conjunto de validacion separado y que los checkpoints se compararon sobre ese mismo conjunto de prueba, por lo que la puntuacion del mejor checkpoint es optimista.

## Capacidades

- Generacion de texto y razonamiento multi-paso dentro del entorno TextCraft: el modelo produce secuencias de acciones encadenadas para alcanzar objetivos de crafting.
- Aprendizaje por imitacion de trayectorias expertas: reproduce el estilo de accion de los agentes expertos de AgentGym.
- Soporte de tool calling / function calling: heredado del base Qwen2.5-7B-Instruct, aunque el fine-tune no lo refuerza explicitamente.
- Razonamiento de agente con multiples pasos: hasta 20 rondas por episodio en la evaluacion.
- Capacidades multilingues: no verificadas en este checkpoint; el entrenamiento se limita a instrucciones en ingles del entorno.
- Capacidad especial: no dispone de modo thinking, vision ni audio; es un modelo exclusivamente de texto.

## Casos de uso

- Investigacion en agentes de texto: sirve como referencia de ajuste por imitacion sobre TextCraft para comparar con otras variantes (otras semillas, otros tamanos de batch) del mismo autor.
- Evaluacion de la metodologia Early Experience: permite reproducir el resultado del 55,3% de exito y analizar el efecto del numero de actualizaciones sobre el rendimiento del agente.
- Generacion de trayectorias sinteticas: el modelo puede producir secuencias de acciones que sirvan como datos adicionales para entrenar agentes mas pequenos o para aumentar el conjunto de imitacion.
- Estudio de sobreajuste en fine-tuning de agentes: al no haber conjunto de validacion separado, el checkpoint es util para analizar como se degrada o mejora la tasa de exito con las actualizaciones en el mismo conjunto de prueba.
- Base para ajustes posteriores en entornos TextCraft: al ser un full fine-tune de Qwen2.5-7B-Instruct, puede servir de punto de partida para RL o DPO sobre el mismo entorno.
- Demostracion de pipelines de entrenamiento con LlamaFactory y DeepSpeed ZeRO-3: el modelo documenta una receta reproducible (batch, learning rate, hardware) para ajustar modelos de 7B en 4 A100 de 40 GB.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| TextCraft (170 objetivos retenidos) | 55,3% de tasa de exito | 1 episodio por objetivo, maximo 20 rondas, temperatura 0,4, top-p 1,0; sin conjunto de validacion separado, por lo que la cifra es optimista |

No se han publicado resultados de benchmarks en la informacion disponible para MMLU, HumanEval, GSM8K ni otras pruebas estandar. Tampoco se ofrecen comparaciones numericas con otros checkpoints o modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para los pesos, mas memoria para el contexto y el estado de atencion; en la practica se recomienda al menos 24 GB para secuencias de 4.096 tokens.
- En cuantizacion de 8 bits: alrededor de 8 GB de pesos; en 4 bits, alrededor de 4-5 GB, aunque no se publican versiones GGUF ni cuantizadas.
- GPU recomendadas: A100 40GB u 80GB, H100, L40S para produccion; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16 con cuidado de la longitud de contexto.
- Cabe en GPU consumer de 24 GB en bf16 para contextos moderados; en 16 GB requeriria cuantizacion no publicada.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama solo si se generan cuantizaciones propias a partir de los safetensors; el repo no incluye GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Qwen2.5-7B_IL_bs32_IL.168.168 (este modelo) | 7,6 B | 4.096 en entrenamiento (32.768 nativo del base) | 55,3% en TextCraft | Apache 2.0 | Hugging Face, 32 descargas |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6 B | 32.768 | no evaluado en TextCraft en esta ficha | Apache 2.0 | Hugging Face, ampliamente disponible |
| Otros checkpoints textcraft_Qwen2.5-7B del mismo autor | 7,6 B | 4.096 en entrenamiento | no disponible | Apache 2.0 | Hugging Face, segun el autor |

No se dispone de datos de rendimiento de los modelos comparables en TextCraft dentro de la informacion proporcionada, por lo que la comparacion numerica no es posible.

## Limitaciones y advertencias

- La tasa de exito del 55,3% se midio sobre el mismo conjunto usado para comparar checkpoints, sin validacion separada; el autor la califica de optimista.
- El modelo esta especializado en TextCraft y no conserva necesariamente las capacidades generales del base Qwen2.5-7B-Instruct; no debe usarse como asistente general sin evaluacion previa.
- Riesgo de alucinacion en la generacion de acciones: puede producir acciones no validas en el entorno o secuencias que no alcanzan el objetivo.
- Idiomas soportados no documentados; el entrenamiento se limita a instrucciones en ingles del entorno TextCraft.
- Contexto de entrenamiento de 4.096 tokens; no se verifica que el modelo mantenga el contexto nativo de 32.768 tokens del base tras el fine-tune.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene sus propios terminos que deben respetarse.
- No incluye estado del optimizador ni scripts de entrenamiento en el repo; solo pesos.
- Sesgos conocidos: no documentados en la model card; hereda los sesgos del base y de las trayectorias expertas de AgentGym.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Qwen2.5-7B_IL_bs32_IL.168.168
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Paper de la metodologia (Zhang et al., arXiv 2510.08558): https://arxiv.org/abs/2510.08558
- Repositorio AgentGym: no disponible en la informacion proporcionada
- Demo o espacio asociado: no disponible en la informacion proporcionada
