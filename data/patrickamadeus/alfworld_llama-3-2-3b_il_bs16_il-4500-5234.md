# patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.4500.5234

## Resumen

alfworld_Llama-3.2-3B_IL_bs16_IL.4500.5234 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a actuar como agente en el entorno ALFWorld, un benchmark de tareas de manipulacion de objetos en texto (TextWorld) en el que el modelo debe ejecutar secuencias de acciones validas para completar objetivos. Lo desarrolla el usuario patrickamadeus y se enmarca en la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que entrena agentes a partir de trayectorias expertas generadas por los recorridos dorados incluidos en los propios juegos de ALFWorld.

El modelo es un transformer decoder-only de la familia Llama 3.2, con 3.606.752.256 parametros reales en safetensors, entrenado mediante supervisión completa (full fine-tune) en bf16 sobre 21.335 filas expertas, con una longitud maxima de 4.096 tokens y una ventana de contexto heredada del modelo base (128.000 tokens segun la familia Llama 3.2, aunque el entrenamiento solo cubre 4.096). El checkpoint publicado corresponde a la actualizacion 4.500 de un calendario de 5.234, es decir, aproximadamente 3,37 epocas, y reporta una tasa de exito del 78,9% en 128 episodios del split `valid_seen` de ALFWorld.

Su relevancia es acotada pero concreta: es un artefacto de investigacion reproducible para estudiar imitacion de agentes en entornos textuales, no un modelo de proposito general. La licencia Llama 3.2 y el hecho de que solo se publiquen pesos (sin estado del optimizador) limitan su uso a experimentacion y evaluacion, no a despliegue de producto sin un trabajo adicional de adaptacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens en entrenamiento; el modelo base soporta hasta 128.000 tokens |
| Tipos de cuantizacion | No especificados por el autor; pesos en bf16 (compatibles con conversion a GGUF/AWQ/GPTQ, no verificada) |
| Idiomas soportados | No disponible (el modelo base Llama 3.2 cubre principalmente ingles y varios idiomas europeos, pero el ajuste esta orientado a texto de ALFWorld en ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion causal estandar y RoPE, y se somete a un ajuste fino supervisado de todos los parametros con LlamaFactory en bf16, usando gradient checkpointing y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB. El optimizador es paged AdamW de 8 bits con learning rate 1e-05, scheduler coseno con un 3% de warmup y semilla 0. El batch es de 16 filas por actualizacion (4 por GPU) y la longitud maxima de secuencia es de 4.096 tokens. La perdida se calcula sobre cada turno del asistente en filas multi-turno, de modo que cada respuesta intermedia tambien es objetivo de entrenamiento, algo relevante para que el modelo aprenda a emitir acciones paso a paso y no solo la respuesta final.

Los datos provienen del conjunto osunlp/early-experience, en concreto de las filas expertas de los juegos de entrenamiento de ALFWorld, derivadas de los recorridos dorados integrados en los propios juegos. Son 21.335 filas que, con batch 16, dan lugar a un calendario de 5.234 actualizaciones; el checkpoint publicado se detiene en la 4.500, lo que equivale a unas 3,37 epocas. No se incluye estado del optimizador, solo pesos. La evaluacion se realiza sobre 128 episodios del split `valid_seen`, muestreados con las semillas de validacion de verl-agent (1000+), con un maximo de 50 pasos, temperatura 0,4 y top-p 1,0. No existe un conjunto de validacion separado del de test, por lo que la seleccion del mejor checkpoint sobre ese mismo conjunto hace que la puntuacion reportada sea optimista.

## Capacidades

- Generacion de texto y razonamiento paso a paso en el dominio de ALFWorld: interpretar una observacion textual del entorno y emitir la siguiente accion valida.
- Planificacion de secuencias de acciones multi-paso dentro de un episodio de hasta 50 pasos.
- Seguimiento de instrucciones y objetivos expresados en lenguaje natural, heredado del ajuste instruct del modelo base.
- Formato de accion propio de ALFWorld (comandos de navegacion y manipulacion), aprendido por imitacion de trayectorias expertas.
- Capacidad conversacional general residual del modelo base, aunque degradada por el ajuste especifico.
- Soporte de tool calling y function calling: no documentado para este checkpoint.
- Capacidades multimodales, de audio o de vision: no disponibles.
- Modo thinking explicito: no disponible; el autor no menciona etiquetas think.
- Capacidades multilingues: no evaluadas; el entrenamiento es en ingles de ALFWorld.

## Casos de uso

- Investigacion en imitacion de agentes: reproducir el experimento de "early experience" sobre ALFWorld y comparar la tasa de exito con otros checkpoints del mismo calendario, ya que el autor publica la convencion de nombres y las actualizaciones intermedias.
- Evaluacion de agentes en entornos textuales: usar el modelo como politica de referencia en `valid_seen` con los mismos parametros de muestreo (temperatura 0,4, top-p 1,0, 50 pasos) para obtener una linea base de 78,9% de exito.
- Estudio de sobreajuste y seleccion de checkpoint: al no haber validacion separada, sirve para analizar como evoluciona la tasa de exito entre actualizaciones y cuanto de optimista es el mejor checkpoint.
- Generacion de trayectorias sinteticas: el modelo puede producir secuencias de acciones plausibles en ALFWorld que sirvan como datos de arranque para otros entrenamientos, siempre con filtrado por ejecucion real en el entorno.
- Analisis de fallos en planificacion: con 50 pasos maximos y tareas de manipulacion, es util para estudiar donde se rompe la cadena de acciones (objetos no encontrados, acciones invalidas, bucles).
- Docencia y demostraciones: ejemplo compacto (3,6B parametros) de ajuste fino completo de un agente sobre un benchmark conocido, ejecutable en una sola GPU de 40 GB en bf16 para inferencia.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld `valid_seen` | Tasa de exito | 78,9% | 128 episodios, max. 50 pasos, temperatura 0,4, top-p 1,0, checkpoint 4.500/5.234 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de proposito general para este checkpoint. Tampoco se ofrece comparacion con otros modelos en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; con 4.096 tokens de contexto el consumo realista se situa en 10-14 GB.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB de pesos; en 4 bits, 2-3 GB, aunque la calidad del agente en estos formatos no esta evaluada por el autor.
- GPU recomendadas: A100 40 GB (la usada en entrenamiento), H100, L40S o RTX 4090 (24 GB) para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 (24 GB) y previsiblemente en RTX 4080 (16 GB) con contexto reducido; en 8 GB haria falta cuantizacion.
- Opciones de despliegue: vLLM o TGI para serving en bf16; llama.cpp u Ollama si se convierte a GGUF; transformers con `device_map` para pruebas puntuales. El autor no documenta ninguna integracion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IL (este) | 3,6B | 4.096 en entrenamiento | Agente ALFWorld por imitacion | llama3.2 | Hugging Face, 40 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 | Proposito general, instrucciones | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 | Proposito general, multilingue | Apache 2.0 | Hugging Face |
| Modelos especificos de agente ALFWorld con RL | no disponible | no disponible | Agente ALFWorld | variable | no disponible |

La comparacion relevante es con el modelo base: este checkpoint sacrifica generalidad y contexto largo a cambio de una politica de agente medida en un unico benchmark. Frente a Qwen2.5-3B-Instruct, la diferencia clave es la licencia (Apache 2.0 frente a llama3.2) y el soporte multilingue, no el rendimiento en ALFWorld, que no se ha comparado.

## Limitaciones y advertencias

- Dominio muy estrecho: el ajuste esta hecho exclusivamente sobre filas expertas de ALFWorld; fuera de ese entorno el rendimiento cae y no esta medido.
- Puntuacion optimista: no hay conjunto de validacion separado del de test, y el checkpoint se selecciona sobre los mismos 128 episodios, por lo que el 78,9% sobreestima la generalizacion.
- Solo se publican pesos, sin estado del optimizador, lo que impide reanudar el entrenamiento exactamente donde se dejo.
- Riesgo de alucinacion de acciones: el modelo puede emitir comandos sintacticamente validos pero fisicamente imposibles en el estado actual del entorno; requiere validacion contra el simulador.
- Sesgos: no evaluados por el autor; hereda los del corpus de Llama 3.2 y los del texto generado por los recorridos dorados de ALFWorld.
- Idiomas: no se documenta soporte multilingue y el entrenamiento es en ingles; el uso en castellano no esta validado.
- Licencia Llama 3.2: impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); conviene revisar la politica de la licencia antes de cualquier despliegue.
- Sin pipeline declarado ni idiomas declarados en la ficha de Hugging Face, y con solo 40 descargas y 0 likes: es un artefacto de investigacion, no un modelo mantenido.
- Fecha de creacion registrada en 2026-12-02, posterior a la mayoria de referencias del ecosistema; verificar la procedencia y reproducibilidad del entrenamiento antes de confiar en los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.4500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Paper de referencia: Agent Learning via Early Experience (Zhang et al.), arXiv 2510.08558, https://arxiv.org/abs/2510.08558
- Framework de entrenamiento: LlamaFactory, https://github.com/hiyouga/LLaMA-Factory
- Entorno de evaluacion: ALFWorld, https://alfworld.github.io/
- Implementacion de validacion: verl-agent, https://github.com/langfengQ/verl-agent
- Licencia Llama 3.2: https://llama.meta.com/llama3_2/license/
