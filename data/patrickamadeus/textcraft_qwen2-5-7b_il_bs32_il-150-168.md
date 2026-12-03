# patrickamadeus/textcraft_Qwen2.5-7B_IL_bs32_IL.150.168

## Resumen

textcraft_Qwen2.5-7B_IL_bs32_IL.150.168 es un ajuste fino completo del modelo Qwen2.5-7B-Instruct, publicado por el usuario patrickamadeus, especializado en actuar como agente dentro del entorno TextCraft. El modelo resuelve tareas de manipulacion de objetos y crafteo expresadas en lenguaje natural, siguiendo el paradigma de "early experience" descrito en el articulo de Zhang et al. (arXiv 2510.08558). Se trata de un artefacto de investigacion: reproduce un brazo concreto (imitation learning sobre trayectorias expertas) de un estudio comparativo de metodos de aprendizaje para agentes.

El modelo conserva la arquitectura transformer densa de Qwen2.5-7B-Instruct (7.615.616.512 parametros) y se ha entrenado con supervisión completa sobre 2.992 filas de pasos expertos extraidos de 374 trayectorias del conjunto AgentTraj-L de AgentGym. No es un modelo de proposito general nuevo, sino una variante de Qwen2.5-7B-Instruct con sesgo hacia el formato de accion de TextCraft. Su relevancia es acotada: sirve como referencia reproducible para investigacion en agentes y para comparar imitation learning frente a otras estrategias de entrenamiento.

La ficha se limita a lo que la model card declara. Cualquier dato no publicado (idiomas, benchmarks generales, formato GGUF) se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso tipo Qwen2 (hereda de Qwen2.5-7B-Instruct) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; la ventana nativa de Qwen2.5-7B-Instruct es mayor, pero no se documenta aqui) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en bf16; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | no disponible (hereda el multilingue de Qwen2.5, pero no se declara en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 15,2 GB) |

## Arquitectura y entrenamiento

La arquitectura es la de Qwen2.5-7B-Instruct sin modificaciones estructurales: transformer denso con atencion por cabezas y sin mezcla de expertos. El ajuste es de parametros completos (full fine-tune) en bf16, con gradient checkpointing, usando LlamaFactory y DeepSpeed ZeRO-3 sobre 4 GPU A100 de 40 GB en paralelo de datos. El optimizador es paged AdamW de 8 bits con tasa de aprendizaje 5e-06, programacion coseno con 3% de warmup y semilla 0. El lote es de 32 filas por actualizacion (8 por GPU) y la longitud maxima de secuencia es de 4.096 tokens.

El conjunto de entrenamiento son las filas publicadas de TextCraft dentro de osunlp/early-experience: 374 trayectorias expertas de AgentTraj-L (AgentGym), una fila por paso, totalizando 2.992 pasos expertos. La perdida se calcula sobre cada turno del asistente, de modo que en filas multiturno todas las respuestas son objetivo. El checkpoint publicado corresponde a la actualizacion 150 de una programacion de 168 actualizaciones (1,60 epocas). No se incluye el estado del optimizador. El metodo de referencia es "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), y los datos provienen de osunlp/early-experience.

## Capacidades

- Generacion de texto y razonamiento propios de Qwen2.5-7B-Instruct, condicionados por el ajuste hacia el dominio TextCraft.
- Ejecucion de tareas de agente en el entorno TextCraft: interpretacion de objetivos, seleccion de acciones y manipulacion de objetos segun las reglas del juego.
- Razonamiento multi-paso dentro de un episodio de hasta 20 rondas, segun el protocolo de evaluacion declarado.
- Seguimiento de instrucciones en formato conversacional multiturno, ya que el entrenamiento supervisa todos los turnos del asistente.
- Soporte de tool calling y function calling: no disponible de forma explicita en la model card; se hereda potencialmente del modelo base, pero no se valida en este ajuste.
- Capacidades multilingues: no disponibles; no se declara nada especifico.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion en aprendizaje de agentes: el modelo sirve como brazo de comparacion (imitation learning) frente a otros metodos del estudio de early experience, permitiendo reproducir la tasa de exito del 56,5% en el conjunto de test de 170 objetivos.
- Evaluacion de entornos TextCraft: util para medir como un modelo de 7B ajustado con supervision experta se desenvuelve en tareas de crafteo con reglas deterministas, sin necesidad de infraestructura adicional.
- Generacion de trayectorias sinteticas: al estar entrenado sobre pasos expertos, puede emplearse para producir episodios candidatos que luego se filtren o anoten en pipelines de datos para agentes.
- Estudio de sobreajuste y generalizacion: al no haber conjunto de validacion separado, el modelo es un caso practico para analizar como se comporta un checkpoint intermedio (150 de 168) frente al final de la programacion.
- Base para ajustes posteriores: al ser un full fine-tune con licencia Apache 2.0, puede servir de punto de partida para experimentos de RL, DPO u otras tecnicas sobre el mismo dominio.
- Docencia y demostraciones: permite ilustrar en un cuaderno o demo el ciclo completo de un agente (observacion, accion, recompensa) en un entorno controlado y reproducible.

## Benchmarks y rendimiento

| Metrica | Valor | Contexto |
|---|---|---|
| Tasa de exito en TextCraft | 56,5% | Checkpoint 150/168, 170 objetivos de test, maximo 20 rondas, temperatura 0,4, top-p 1,0 |

No se han publicado resultados de benchmarks generales (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor advierte que no existe conjunto de validacion separado y que los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15-16 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 18-22 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: unos 8-9 GB; en 4 bits, unos 5-6 GB (cuantizaciones no publicadas oficialmente, tendrian que generarse a partir de los safetensors).
- GPU recomendadas: A100 40 GB u 80 GB, H100, L40S para produccion; en consumer, RTX 4090 (24 GB) o RTX 3090 (24 GB) en bf16 con secuencias moderadas.
- Cabe en GPU de consumo: si, en RTX 4090/3090 en bf16 con contexto recortado, o en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras convertir a GGUF, y transformers con LlamaFactory para evaluacion.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Qwen2.5-7B_IL_bs32_IL.150.168 | 7,6B | 4.096 (entrenamiento) | Agente TextCraft (imitation learning) | Apache 2.0 | Hugging Face, 34 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 nativo (segun modelo base) | Proposito general, instrucciones | Apache 2.0 | Ampliamente disponible |
| Otros brazos del estudio early-experience | no disponible | no disponible | Agentes en distintos entornos | no disponible | osunlp/early-experience |

La comparacion directa con el modelo base no es posible en TextCraft porque Qwen2.5-7B-Instruct no esta ajustado a ese entorno. Frente a otros brazos del mismo estudio, la model card solo aporta el resultado de este checkpoint (56,5%), sin cifras de los demas.

## Limitaciones y advertencias

- El modelo esta especializado en TextCraft; fuera de ese dominio su comportamiento es el de un Qwen2.5-7B-Instruct con posible deriva por el ajuste, y no se documenta su calidad general.
- No hay conjunto de validacion: la tasa de exito del 56,5% es optimista porque los checkpoints se compararon sobre el mismo test.
- El protocolo de evaluacion (temperatura 0,4, top-p 1,0, 20 rondas) no proviene del articulo de referencia, que no incluye TextCraft; la comparabilidad con otros trabajos es limitada.
- Riesgo de alucinacion: no se reporta ninguna evaluacion de fidelidad; en tareas de agente, una accion inventada puede fallar el episodio.
- Sesgos: no se documentan analisis de sesgo; hereda los del modelo base sin mitigacion adicional.
- Idiomas: no se declara soporte; el ajuste se hizo sobre datos en ingles presumiblemente, aunque no se confirma.
- Licencia Apache 2.0 permite uso comercial, pero el modelo es un artefacto de investigacion sin garantias de produccion.
- El checkpoint es intermedio (150 de 168 actualizaciones) y no se incluye el estado del optimizador, lo que impide reanudar el entrenamiento tal cual.
- No se publican cuantizaciones oficiales; cualquier GGUF o AWQ tendria que generarse y validarse por cuenta propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Qwen2.5-7B_IL_bs32_IL.150.168
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Articulo de referencia: https://arxiv.org/abs/2510.08558 (Agent Learning via Early Experience, Zhang et al.)
- Conjunto de datos: https://huggingface.co/datasets/osunlp/early-experience
- AgentGym / AgentTraj-L: no disponible en la informacion proporcionada (referenciado en la model card)
