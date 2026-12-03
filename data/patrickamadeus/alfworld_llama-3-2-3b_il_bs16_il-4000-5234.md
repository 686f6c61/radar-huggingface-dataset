# patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.4000.5234

## Resumen

alfworld_Llama-3.2-3B_IL_bs16_IL.4000.5234 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct especializado en actuar como agente dentro del entorno ALFWorld, un benchmark de tareas de manipulacion de objetos en texto (tipo TextWorld) donde el modelo debe navegar habitaciones, recoger objetos y ejecutar acciones encadenadas para cumplir un objetivo. Lo desarrolla el usuario patrickamadeus y se enmarca en el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), usando el dataset osunlp/early-experience como fuente de datos.

El modelo no es un LLM de proposito general: es un checkpoint intermedio (update 4.000 de una programacion de 5.234) de un entrenamiento por imitacion supervisada sobre las trayectorias expertas (gold walkthroughs) de los juegos de entrenamiento de ALFWorld. Con 3.606.752.256 parametros reales en safetensors, hereda la arquitectura Llama 3.2 de 3B y su ventana de contexto de 128.000 tokens, aunque el entrenamiento se realizo con longitud maxima de 4.096 tokens.

Su relevancia es acotada pero clara para investigacion en agentes: demuestra que un ajuste fino completo de un modelo de 3B con 21.335 filas expertas alcanza un 76,6% de tasa de exito en el split valid_seen de ALFWorld, una cifra competitiva para un modelo de este tamano en tareas de planificacion y ejecucion multi-paso. Es un artefacto de investigacion, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 128.000 tokens (heredada de Llama 3.2 3B); entrenado con maximo 4.096 |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en bf16) |
| Idiomas soportados | no disponible (el entrenamiento es en ingles, propio de ALFWorld) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only con atencion causal estandar, y se somete a un ajuste fino completo (todos los parametros, no LoRA) mediante LlamaFactory en bf16 con gradient checkpointing. El entrenamiento se ejecuto en 4 x A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos, optimizador paged AdamW de 8 bits, learning rate 1e-05, schedule coseno con 3% de warmup y semilla 0. El batch es de 16 filas por update (4 por GPU) con longitud maxima de 4.096 tokens.

Los datos son las 21.335 filas expertas liberadas del dataset osunlp/early-experience (subconjunto alfworld/), generadas a partir de los gold walkthroughs de los juegos de entrenamiento de ALFWorld. La perdida se calcula sobre cada turno del asistente en filas multiturno, de modo que cada respuesta intermedia es objetivo de entrenamiento. El checkpoint corresponde al update 4.000 de una programacion de 5.234 (3,00 epocas), es decir, el entrenamiento no se completo. Se guardaron checkpoints cada 500 updates y el ultimo, y cada uno se evaluo sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista (no hay conjunto de validacion separado).

## Capacidades

- Generacion de texto y razonamiento secuencial dentro de entornos textuales de tipo ALFWorld.
- Planificacion y ejecucion de acciones multi-paso: navegar entre habitaciones, localizar contenedores, recoger y colocar objetos.
- Formato de accion propio de ALFWorld (comandos como "go to", "take", "put", "examine"), aprendido por imitacion de las trayectorias expertas.
- Seguimiento de instrucciones de tarea en ingles, heredado del modelo base Instruct.
- Capacidades generales del modelo base (codigo, matematicas, tool calling, multilingue) potencialmente degradadas por el ajuste fino especializado; no verificadas en la informacion disponible.
- No se documenta soporte explicito de thinking mode, vision ni audio.

## Casos de uso

- Investigacion en agentes basados en LLM: servir como linea base de imitacion supervisada en ALFWorld para comparar con metodos de RL o de early experience. Su tasa de exito del 76,6% en valid_seen permite medir la brecha frente a enfoques mas sofisticados.
- Reproduccion de experimentos: al estar el nombre codificado con batch, etiqueta de datos y updates, permite replicar exactamente la configuracion de entrenamiento descrita en la model card.
- Ablaciones de datos: comparar este checkpoint (imitacion sobre filas expertas) con variantes entrenadas sobre datos de exploracion o de experiencia temprana para aislar el efecto del dataset.
- Evaluacion de agentes en entornos textuales: usar el modelo como policy en simuladores tipo TextWorld para estudiar planificacion a largo plazo con horizonte de hasta 50 pasos.
- Estudio de sobreajuste y seleccion de checkpoints: al no existir validacion separada, sirve como caso de analisis de como la evaluacion sobre el propio test infla las metricas.
- Docencia y demos de ajuste fino completo: ejemplo reproducible de SFT con LlamaFactory, DeepSpeed ZeRO-2 y 4 x A100 para mostrar el flujo completo de un agente especializado.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld valid_seen (128 episodios, max 50 pasos, temperatura 0,4, top-p 1,0) | Tasa de exito | 76,6% |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de proposito general para este checkpoint. Tampoco se ofrecen comparaciones numericas con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos (3,6B parametros x 2 bytes), mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB (aunque el autor no publica versiones cuantizadas).
- GPU recomendadas: A100 40 GB u H100 para entrenamiento o inferencia con contextos largos; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8 GB con cuantizacion 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras conversion a GGUF; transformers con PyTorch para prototipado.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IL (este) | 3,6B | 128k (entrenado a 4k) | Agente ALFWorld por imitacion | llama3.2 | Hugging Face, 40 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | Proposito general, instrucciones | llama3.2 | Hugging Face, ampliamente usado |
| Modelos de agente ALFWorld de referencia (p. ej. los del paper early-experience) | variable | no disponible | Agentes con RL o early experience | no disponible | no disponible |

No se dispone de datos de rendimiento de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de tasas de exito en ALFWorld.

## Limitaciones y advertencias

- Especializacion extrema: el ajuste fino completo sobre comandos de ALFWorld puede degradar las capacidades generales del modelo base (conversacion, codigo, matematicas); no se han evaluado.
- Checkpoint intermedio: corresponde al update 4.000 de 5.234, por lo que el entrenamiento no finalizo; el checkpoint final podria tener un comportamiento distinto.
- Metrica optimista: no hay conjunto de validacion separado; los checkpoints se compararon sobre el mismo test, de modo que el 76,6% sobreestima el rendimiento real.
- Riesgo de alucinacion de acciones: el modelo puede emitir comandos invalidos o bucles de accion en estados no vistos durante el entrenamiento.
- Idioma: el entrenamiento es en ingles y el vocabulario de acciones es fijo de ALFWorld; no hay soporte multilingue documentado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de la licencia Llama 3.2 antes de cualquier uso fuera de investigacion.
- Uso previsto de investigacion: sin pipeline declarado, sin demo y con solo 40 descargas; no hay garantias de mantenimiento ni soporte.
- Sesgos: no documentados por el autor; al derivar de Llama 3.2, hereda los sesgos del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.4000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset osunlp/early-experience: https://huggingface.co/datasets/osunlp/early-experience
- Framework LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- ALFWorld (entorno y benchmark): https://alfworld.github.io/
