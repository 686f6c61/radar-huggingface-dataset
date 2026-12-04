# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.5308.5308

## Resumen

alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.5308.5308 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en ALFWorld, un entorno de texto con tareas de manipulacion de objetos y navegacion por habitaciones. Lo publica el usuario de Hugging Face patrickamadeus y su interes es metodologico: aplica la tecnica de "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), en la que el modelo base explora acciones alternativas y un modelo profesor (Qwen3.8-27B) escribe reflexiones a partir de los resultados reales de esas acciones. Esas reflexiones se mezclan con las trayectorias expertas y se usan para entrenar por supervisión el modelo final.

El modelo conserva la arquitectura Llama 3.2 de 3.600 millones de parametros (3.606.752.256 segun los pesos en safetensors), con el tokenizador y la ventana de contexto de la familia Llama 3.2, y se distribuye unicamente como pesos en safetensors (7,2 GB de repositorio). No incluye estado del optimizador. El checkpoint publicado corresponde a la actualizacion 5.308 de un calendario de 5.308 actualizaciones, es decir, el entrenamiento esta completo (2,00 epocas sobre 42.457 filas).

Su relevancia es doble: por un lado demuestra que un modelo de 3B puede alcanzar un 82,8% de exito en el split valid_seen de ALFWorld, y por otro documenta de forma transparente el pipeline de generacion de datos y el protocolo de evaluacion. Es un artefacto de investigacion, no un modelo de proposito general: su utilidad esta acotada al dominio de ALFWorld y a la replicacion del metodo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el entrenamiento usa maximo 4.096 tokens) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2-3B-Instruct sin modificaciones estructurales: transformer decoder-only con atencion causal estandar, adaptado al ingles conversacional e instrucciones. El ajuste es completo (todos los parametros, no LoRA), en bf16 con gradient checkpointing, usando LlamaFactory y DeepSpeed ZeRO-2 sobre 4 x A100 de 40 GB en paralelo de datos. El optimizador es paged AdamW de 8 bits, con learning rate 1e-05, schedule coseno y 3% de warmup, semilla 0, batch de 16 filas por actualizacion (4 por GPU) y longitud maxima de 4.096 tokens. La perdida se calcula en todos los turnos del asistente, de modo que en las filas multiturno cada respuesta es objetivo de entrenamiento.

El dataset combina 21.335 filas expertas (las walkthroughs doradas incluidas en los juegos de entrenamiento de ALFWorld, del repositorio osunlp/early-experience) con 21.122 filas de reflexion generadas por Qwen3.8-27B (sin modo thinking) a partir de resultados reales de acciones alternativas propuestas por el modelo base y ejecutadas en el entorno. Cada reflexion se filtro por completitud, ausencia de palabras prohibidas del release y por conseguir que el modelo base llegara a la accion experta; se conservo la primera valida y se descarto el estado si ninguna lo era. El total son 42.457 filas, equivalentes a 2,00 epocas. La innovacion principal no esta en la arquitectura sino en el bucle de datos: experiencia temprana sintetizada por un profesor mas grande y verificada contra el entorno.

## Capacidades

- Generacion de texto y razonamiento de dominio general, heredados de Llama-3.2-3B-Instruct.
- Actuacion como agente textual en ALFWorld: interpretar observaciones, elegir acciones del espacio del entorno y encadenar pasos hasta completar la tarea.
- Razonamiento multi-paso con reflexion: el entrenamiento incluye filas de reflexion sobre acciones alternativas, lo que favorece la correccion de curso tras acciones fallidas.
- Seguimiento de instrucciones en formato conversacional multiturno (cada turno del asistente es objetivo de entrenamiento).
- Soporte de tool calling / function calling: no documentado especificamente para este ajuste; el modelo base lo soporta, pero no hay evidencia de que se conserve tras el fine-tuning.
- Capacidades multilingues: no disponibles; el entrenamiento es exclusivamente en ingles de ALFWorld.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en aprendizaje por experiencia temprana: replicar el pipeline de generacion de reflexiones (propuesta de alternativas, ejecucion en entorno, filtrado por exito) sobre otros entornos textuales, usando este checkpoint como referencia de resultado (82,8% en valid_seen).
- Evaluacion de agentes en ALFWorld: servir como linea base fuerte de 3B parametros para comparar metodos de entrenamiento (SFT puro frente a SFT con reflexiones) bajo el mismo protocolo de 128 episodios, 50 pasos maximos, temperatura 0,4 y top-p 1,0.
- Generacion de datos sinteticos para agentes: usar el modelo como generador de trayectorias candidatas que luego se validan en el simulador, aprovechando que fue entrenado para producir acciones plausibles en el espacio de ALFWorld.
- Docencia y divulgacion: ejemplo completo y reproducible de ajuste fino completo con LlamaFactory y DeepSpeed ZeRO-2 en 4 x A100 40GB, con hiperparametros y calendario documentados.
- Estudio de destilacion entre modelos: analizar como un profesor de mayor tamano (Qwen3.8-27B) transfiere conocimiento procedimental a un alumno de 3B mediante reflexiones filtradas, midiendo la ganancia frente al modelo base.
- Prototipado de asistentes de manipulacion de objetos en texto: para tareas de planificacion simbolica en dominios tipo cocina u oficina, el modelo puede adaptarse con un conjunto pequeno de trayectorias expertas del nuevo dominio.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld valid_seen (128 episodios) | Tasa de exito | 82,8% |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que no existe conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica conviene reservar 10-12 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB. Estas cuantizaciones no estan publicadas por el autor y requeririan conversion propia.
- GPU recomendadas: A100 40GB u 80GB, H100 o L40S para servir en produccion con concurrencia; una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para inferencia en bf16 de una sola peticion.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 8-12 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: vLLM y TGI para servicio de alto rendimiento; llama.cpp y Ollama tras convertir los pesos a GGUF; transformers con accelerate para scripts de evaluacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld valid_seen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.5308.5308 | 3.606.752.256 | no disponible | 82,8% | llama3.2 | Hugging Face (24 descargas) |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3.210 millones | 128.000 tokens | no disponible | llama3.2 | Hugging Face |
| Modelos de agente ALFWorld de referencia (por ejemplo, los del paper de early experience) | variable | no disponible | no disponible | variable | no disponible |

La comparacion con el modelo base no puede cerrarse numericamente porque el autor no publica la tasa de exito de Llama-3.2-3B-Instruct sin ajustar en el mismo protocolo. Tampoco se dispone de resultados de otros ajustes ALFWorld comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio cerrado: el modelo esta entrenado exclusivamente sobre ALFWorld en ingles; su rendimiento fuera de ese entorno no esta caracterizado y probablemente degrade el comportamiento conversacional general.
- Evaluacion optimista: no hay validacion separada y los checkpoints se seleccionan sobre el mismo conjunto de test de 128 episodios, lo que infla la cifra reportada.
- Sesgos: no documentados por el autor; al derivar de Llama 3.2 hereda los sesgos del modelo base, agravados por un corpus de entrenamiento muy especifico y sin filtrado de sesgo reportado.
- Alucinacion: en tareas de agente el riesgo se manifiesta como acciones invalidas o fuera del espacio de acciones de ALFWorld; el entrenamiento con reflexiones verificadas reduce pero no elimina este comportamiento.
- Idioma y contexto: sin soporte multilingue documentado y con entrenamiento limitado a 4.096 tokens, aunque la ventana nativa de Llama 3.2 sea mayor.
- Licencia: Llama 3.2 Community License, que impone restricciones de uso (por ejemplo, umbrales de usuarios mensuales para determinados usos) y obligaciones de atribucion; revisar antes de uso comercial.
- Artefacto de investigacion: 24 descargas y sin likes en el momento de la consulta; no hay garantia de mantenimiento ni de soporte.
- Pesos unicamente: no se incluye estado del optimizador, por lo que no es posible reanudar el entrenamiento desde este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.5308.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Dataset de early experience: https://huggingface.co/datasets/osunlp/early-experience
- Paper del metodo: Agent Learning via Early Experience (Zhang et al.), arXiv 2510.08558, https://arxiv.org/abs/2510.08558
- Framework de entrenamiento: LlamaFactory, https://github.com/hiyouga/LLaMA-Factory
- Entorno ALFWorld: https://github.com/alfworld/alfworld
