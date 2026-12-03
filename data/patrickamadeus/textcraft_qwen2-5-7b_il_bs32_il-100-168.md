# patrickamadeus/textcraft_Qwen2.5-7B_IL_bs32_IL.100.168

## Resumen

textcraft_Qwen2.5-7B_IL_bs32_IL.100.168 es un ajuste fino completo de Qwen/Qwen2.5-7B-Instruct realizado por el usuario patrickamadeus para la tarea de agente TextCraft, un entorno de sintesis de objetos mediante crafteo por pasos. El modelo no es un modelo de proposito general nuevo, sino un checkpoint intermedio (actualizacion 100 de un calendario de 168) de un experimento de aprendizaje por imitacion sobre trayectorias expertas del conjunto osunlp/early-experience, enmarcado en el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558).

El interes es fundamentalmente de investigacion: demuestra como un Qwen2.5-7B-Instruct puede adaptarse mediante SFT completo (bf16, ZeRO-3 sobre 4 x A100 40GB) a un dominio de agente concreto con solo 2.992 filas de entrenamiento, alcanzando una tasa de exito del 55,3% en 170 objetivos de test reservados. No hay datos publicados de rendimiento general (MMLU, HumanEval, etc.), ni idiomas declarados, ni pipeline definido en la model card.

La relevancia ahora es metodologica: sirve como referencia reproducible para estudiar el ajuste fino de agentes con datos escasos y para comparar estrategias de imitacion frente a otros paradigmas de aprendizaje por experiencia temprana. Su licencia Apache 2.0 y su base Qwen2.5 lo hacen facilmente reutilizable, aunque su especializacion limita el uso fuera de TextCraft.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), ajuste fino completo |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento); contexto nativo de Qwen2.5-7B: no confirmado en la informacion disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible (heredados de Qwen2.5-7B-Instruct, pero no declarados en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 15,2 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7,6 mil millones de parametros, y se somete a un ajuste fino supervisado de todos los parametros en bf16 con gradient checkpointing, usando LlamaFactory y DeepSpeed ZeRO-3 en paralelismo de datos sobre 4 x A100 de 40 GB. El optimizador es paged AdamW 8-bit con learning rate 5e-06, calendario coseno con 3% de warmup y semilla 0. El lote es de 32 filas por actualizacion (8 por GPU) y la longitud maxima de secuencia es de 4.096 tokens.

Los datos son las 2.992 filas liberadas del conjunto TextCraft de osunlp/early-experience, derivadas de 374 trayectorias expertas de AgentTraj-L (AgentGym), con una fila por paso. La perdida se calcula sobre cada turno del asistente, de modo que en filas multiturno cada respuesta es objetivo. El checkpoint publicado corresponde a la actualizacion 100 de un calendario de 168 (aproximadamente 1,07 epocas); solo se incluyen pesos, no el estado del optimizador. No se menciona RLHF, DPO ni decodificacion especulativa; la innovacion es el propio metodo de aprendizaje por experiencia temprana aplicado a un dominio de agente.

## Capacidades

- Generacion de texto y razonamiento multi-turno dentro del entorno TextCraft (planificacion de pasos de crafteo).
- Ejecucion de tareas de agente con hasta 20 rondas por episodio en la evaluacion.
- Aprendizaje por imitacion de trayectorias expertas (no aprendizaje por refuerzo).
- Soporte de tool calling / function calling: no confirmado en la informacion disponible; heredado potencialmente de Qwen2.5-7B-Instruct, pero no verificado tras el ajuste.
- Capacidades multilingues: no disponibles como dato declarado; el ajuste se realizo sobre datos en ingles del entorno TextCraft.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir el experimento de early experience con el checkpoint 100/168 y comparar curvas de exito frente a otros checkpoints del mismo calendario.
- Evaluacion de imitacion con datos escasos: usar las 2.992 filas expertas como referencia para medir cuanto puede aprender un 7B con SFT completo y una sola epoca.
- Baseline para TextCraft: emplear la tasa de exito del 55,3% como punto de partida en 170 objetivos reservados para comparar nuevas tecnicas de agente.
- Estudio de sobreajuste y seleccion de checkpoint: al no existir conjunto de validacion separado, el modelo sirve para analizar el sesgo optimista de seleccionar el mejor checkpoint sobre el mismo test.
- Generacion de trayectorias sinteticas: el modelo puede producir pasos de crafteo que, filtrados por un verificador del entorno, alimenten pipelines de datos para otros agentes.
- Despliegue experimental en entornos controlados: integracion en un bucle de agente con maximo de 20 rondas y temperatura 0,4 para tareas de planificacion de recetas de crafteo.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| TextCraft (170 objetivos reservados, 1 episodio, max. 20 rondas, temp. 0,4, top-p 1,0) | Tasa de exito | 55,3% (checkpoint 100/168) |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que, al no existir conjunto de validacion separado, la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 15-16 GB solo para pesos, mas cache KV y activaciones; se recomienda al menos 24 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantizacion 8 bits: aproximadamente 8-9 GB de pesos; en 4 bits, en torno a 4-5 GB, aunque no hay cuantizaciones publicadas por el autor.
- GPU recomendadas: A100 40GB u 80GB, H100 para mayor throughput; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16 con cuidado en secuencias largas.
- Cabe en GPU consumer: si, en RTX 4090/3090 con bf16 y secuencias moderadas; en GPUs de 16 GB requeriria cuantizacion no publicada.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama previa conversion a GGUF (no publicada), y transformers con aceleracion estandar.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Qwen2.5-7B_IL_bs32_IL.100.168 | 7,6B | 4.096 (entrenamiento) | 55,3% exito en TextCraft (170 objetivos) | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6B | no confirmado en la informacion disponible | no evaluado en TextCraft por el autor | Apache 2.0 | Hugging Face |
| Otros checkpoints del mismo calendario (50, 100, 168) | 7,6B | 4.096 | no disponibles en la informacion proporcionada | Apache 2.0 | Hugging Face (autor) |

No se dispone de comparaciones con otros agentes TextCraft de la literatura en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion extrema: el ajuste se limita a TextCraft; el rendimiento en tareas generales de texto o codigo no esta documentado y puede haberse degradado.
- Sesgo de seleccion de checkpoint: al comparar checkpoints sobre el mismo conjunto de test sin validacion separada, la tasa del 55,3% es optimista.
- Riesgo de alucinacion: en entornos de agente, el modelo puede generar pasos de crafteo invalidos; se requiere un verificador del entorno.
- Contexto limitado: el entrenamiento usa 4.096 tokens; no se confirma el contexto nativo tras el ajuste.
- Idiomas: no declarados; los datos de entrenamiento estan en ingles, por lo que el rendimiento en castellano no esta garantizado.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene sus propios terminos que deben respetarse.
- Checkpoint intermedio: corresponde a la actualizacion 100 de 168 y no incluye estado del optimizador, lo que limita reanudar el entrenamiento.
- Sin pipeline declarado ni cuantizaciones oficiales: la integracion en produccion requiere trabajo adicional de conversion y validacion.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Qwen2.5-7B_IL_bs32_IL.100.168
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Paper del metodo: Agent Learning via Early Experience (Zhang et al., arXiv 2510.08558), https://arxiv.org/abs/2510.08558
- AgentGym / AgentTraj-L: no disponible enlace directo en la informacion proporcionada
- LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- DeepSpeed: https://github.com/microsoft/DeepSpeed
