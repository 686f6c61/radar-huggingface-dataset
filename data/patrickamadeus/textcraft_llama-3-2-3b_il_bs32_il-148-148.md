# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32_IL.148.148

## Resumen

textcraft_Llama-3.2-3B_IL_bs32_IL.148.148 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct realizado por el usuario patrickamadeus para actuar como agente en el entorno TextCraft. El modelo no es un asistente generalista: es un checkpoint especializado en ejecutar trayectorias de agente (razonamiento multi-paso con acciones sobre un mundo de texto) mediante aprendizaje por imitacion sobre trayectorias expertas. El checkpoint publicado corresponde a la actualizacion 148 de un calendario de 148 actualizaciones, es decir, el final del entrenamiento programado (1,58 epocas sobre 2.992 filas).

El modelo parte de la arquitectura Llama 3.2 de 3B parametros (3.606.752.256 parametros reales segun los safetensors), un transformer denso con atencion por grupos (GQA) y ventana de contexto de 128.000 tokens en su version original. El ajuste se realizo con LlamaFactory en precision bf16, sin congelar parametros, sobre 2 GPUs A100 de 40 GB con DeepSpeed ZeRO-2. La relevancia actual del checkpoint es acotada: sirve como referencia reproducible de un experimento de "early experience" (Zhang et al., arXiv 2510.08558) aplicado a un benchmark de agentes, no como modelo de proposito general.

La unica metrica publicada es una tasa de exito del 50,6% sobre 170 objetivos de test de TextCraft reservados (sin trayectoria de entrenamiento), con un maximo de 20 rondas por episodio. El autor advierte que no hay conjunto de validacion separado y que el checkpoint se eligio comparando sobre el mismo test, por lo que la cifra es optimista. No se publican resultados de benchmarks de conocimiento general (MMLU, GSM8K, HumanEval) ni datos sobre capacidades multilingues.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only (Llama 3.2), con GQA y RoPE; ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; el entrenamiento uso maximo 4.096 tokens por fila |
| Tipos de cuantizacion | no disponible en el repo (solo safetensors en bf16); el base admite cuantizacion estandar (GGUF, AWQ, GPTQ) mediante herramientas externas |
| Idiomas soportados | no disponible (el modelo base soporta 8 idiomas oficiales: ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes; el ajuste no documenta impacto) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (repo de 7,2 GB) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino supervisado (SFT) de todos los parametros de Llama-3.2-3B-Instruct, sin LoRA ni adaptadores. El entrenamiento se ejecuto con LlamaFactory en bf16 con gradient checkpointing, sobre 2 x A100 40GB con DeepSpeed ZeRO-2 en paralelo de datos. Se uso el optimizador paged AdamW de 8 bits con learning rate 5e-06, calendario coseno con 3% de warmup y semilla 0. El lote fue de 32 filas por actualizacion (16 por GPU) con longitud maxima de 4.096 tokens, y la perdida se calculo sobre cada turno del asistente en filas multi-turno (cada respuesta es objetivo).

Los datos proceden del conjunto osunlp/early-experience, subconjunto textcraft: 374 trayectorias expertas de AgentTraj-L de AgentGym, convertidas en una fila de entrenamiento por paso, lo que da 2.992 filas. El regimen completo son 148 actualizaciones, equivalentes a 1,58 epocas. El metodo subyacente es "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que entrena al agente por imitacion de experiencias expertas previas. No se documenta RLHF, DPO ni ninguna innovacion de decodificacion (no hay decodificacion especulativa ni atencion lineal); el checkpoint publicado contiene solo pesos, sin estado del optimizador. Se guardaron checkpoints cada 50 actualizaciones y el ultimo, y cada uno se evaluo con el mismo protocolo de test.

## Capacidades

- Ejecucion de tareas de agente en el entorno TextCraft: interpretar el estado del mundo en texto, planificar y emitir acciones validas paso a paso.
- Razonamiento multi-paso dentro de episodios de hasta 20 rondas.
- Generacion de texto y respuestas conversacionales heredadas del modelo base Llama-3.2-3B-Instruct.
- Capacidad de seguir instrucciones en formato chat (plantilla de Llama 3.2 Instruct).
- Soporte de tool calling y function calling: no documentado en el ajuste; el base lo soporta, pero el fine-tune no lo preserva de forma verificada.
- Capacidades multilingues: no documentadas para este checkpoint.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- No se documenta soporte de agentes fuera del dominio TextCraft.

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir el experimento de early experience sobre TextCraft y comparar la tasa de exito del 50,6% con variantes del metodo o con el modelo base sin ajustar.
- Generacion de trayectorias sinteticas para TextCraft: usar el modelo como generador de episodios etiquetados que alimenten un entrenamiento posterior o un filtro de datos.
- Evaluacion de pipelines de agente: integrar el checkpoint como politica de referencia en un entorno de test con recompensa verificable (exito/fracaso por objetivo) para validar el bucle de ejecucion, el parseo de acciones y el limite de rondas.
- Estudio de sobreajuste en SFT de agentes: el autor senala que la seleccion de checkpoint se hizo sobre el mismo test, por lo que el modelo sirve para analizar cuanto se infla la metrica al no separar validacion.
- Baseline de bajo coste en investigacion: con 3,6B parametros y pesos en bf16 de 7,2 GB, se puede desplegar en una sola GPU consumer de 24 GB para experimentos exploratorios de agente.
- Analisis de generalizacion fuera de distribucion: comparar el comportamiento en los 170 objetivos reservados frente a los vistos en entrenamiento para medir la brecha de generalizacion del metodo.
- Docencia y divulgacion: ejemplo completo y reproducible de un fine-tune de agente con LlamaFactory, DeepSpeed e hiperparametros documentados.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| TextCraft (170 objetivos reservados) | Tasa de exito | 50,6% | Maximo 20 rondas, temperatura 0,4, top-p 1,0; sin validacion separada, cifra optimista |

No se han publicado resultados de MMLU, GSM8K, HumanEval ni otros benchmarks de conocimiento general en la informacion disponible. Tampoco se ofrecen comparaciones con el modelo base ni con otros agentes en el mismo protocolo.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 9 y 12 GB para contextos moderados.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: A100 40GB u 80GB y H100 para el entrenamiento o para lotes grandes; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes para inferencia en bf16 con contexto moderado.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso en GPUs de 12 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM y TGI para servido con throughput alto; llama.cpp y Ollama tras convertir los pesos a GGUF; transformers con la plantilla de chat de Llama 3.2 para uso directo.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL_bs32_IL.148.148 | 3,6B | 128k (base); 4k en entrenamiento | Agente TextCraft por imitacion | llama3.2 | Hugging Face, 34 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | Asistente generalista | llama3.2 | Hugging Face, ampliamente disponible |
| Otros fine-tunes de agente sobre Llama-3.2-3B | no disponible | no disponible | Agentes en AgentGym u otros entornos | variable | no disponible |

No se dispone de datos de rendimiento de alternativas en el mismo protocolo de TextCraft, por lo que la comparacion cuantitativa no esta disponible.

## Limitaciones y advertencias

- Especializacion estrecha: el modelo esta entrenado para TextCraft y no se ha verificado su comportamiento como asistente general; el ajuste fino completo puede degradar capacidades del base.
- Metrica optimista: no hay conjunto de validacion separado y el checkpoint se eligio sobre el mismo test de 170 objetivos, por lo que el 50,6% no es una estimacion insesgada.
- Sin datos de sesgo, alucinacion ni robustez: no se han publicado evaluaciones de seguridad, sesgo o tasas de alucinacion para este checkpoint.
- Idiomas no documentados: se desconoce el impacto del ajuste sobre el multilingueismo del base.
- Tool calling no verificado: aunque el modelo base lo soporta, el fine-tune no documenta su preservacion.
- Restricciones de licencia: la Llama 3.2 Community License impone condiciones de uso comercial, obligaciones de atribucion ("Built with Llama") y clausulas de escala de usuarios; conviene revisarlas antes de produccion.
- Reproducibilidad limitada: se publican solo pesos, sin estado del optimizador ni scripts de evaluacion; el protocolo de test no proviene del paper original (que no incluye TextCraft).
- Madurez baja: 34 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32_IL.148.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Early Experience, Zhang et al.): https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- AgentGym (origen de AgentTraj-L): https://github.com/WooooDyy/AgentGym
