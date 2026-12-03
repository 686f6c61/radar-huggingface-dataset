# patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32_IL.100.148

## Resumen

textcraft_Llama-3.2-3B_IL_bs32_IL.100.148 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a tareas de agente en el entorno TextCraft, un benchmark de fabricacion de objetos por composicion de recetas dentro de Minecraft. Lo publica el usuario patrickamadeus como parte de la reproduccion del metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) sobre el dataset osunlp/early-experience. El modelo no es un asistente generalista: es un checkpoint intermedio de un experimento de aprendizaje por imitacion sobre trayectorias expertas.

Se trata de un fine-tune de parametros completos en bf16 sobre los 3.606.752.256 parametros del modelo base, entrenado con LlamaFactory y DeepSpeed ZeRO-2 sobre 2 x A100 40GB. El checkpoint publicado corresponde a la actualizacion 100 de un calendario de 148 (1,07 epocas sobre 2.992 filas de entrenamiento). El autor declara una tasa de exito del 50,0% en el conjunto de test de 170 objetivos retenidos de TextCraft.

Su relevancia es acotada y experimental: sirve para estudiar el comportamiento de agentes de lenguaje pequenos en entornos con acciones discretas y estado parcialmente observable, y como referencia para reproducir el pipeline de early experience. No esta pensado para uso en produccion general, y su model card no documenta idiomas, cuantizaciones ni benchmarks estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2, modelo base meta-llama/Llama-3.2-3B-Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens de longitud maxima de entrenamiento; el contexto nativo del base es 131.072 tokens, no validado en este fine-tune |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible (la model card no los declara) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors (tamano del repo: 7,2 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Llama 3.2 de 3B: transformer decoder-only denso con atencion por grupos (GQA), normalizacion RMSNorm por capa previa y activacion SwiGLU. El fine-tune es de parametros completos en bf16, no un adaptador LoRA, con gradient checkpointing y paged AdamW de 8 bits. Se uso una tasa de aprendizaje de 5e-06 con calendario coseno y un 3% de warmup, semilla 0, y un batch de 32 filas por actualizacion (16 por GPU) con longitud maxima de 4.096 tokens. El entrenamiento se distribuyo en 2 x A100 de 40 GB con DeepSpeed ZeRO-2 en paralelo de datos.

Los datos proceden de las 374 trayectorias expertas del subconjunto textcraft/ de osunlp/early-experience, derivadas de AgentTraj-L de AgentGym, convertidas en una fila por paso: 2.992 filas de entrenamiento en total. La perdida se calcula sobre cada turno del asistente, de modo que en las filas multiturno cada respuesta es un objetivo. No se documenta RLHF ni DPO; el paradigma es aprendizaje por imitacion supervisado sobre acciones expertas. El checkpoint publicado corresponde a la actualizacion 100 de 148, es decir, un estado intermedio del calendario, y solo incluye pesos, sin estado del optimizador.

## Capacidades

- Generacion de texto y razonamiento de proposito general, heredados del modelo base Llama-3.2-3B-Instruct.
- Ejecucion de tareas de agente en el entorno TextCraft: interpretar el estado del juego y emitir comandos de fabricacion de objetos.
- Razonamiento multi-paso dentro de un episodio de hasta 20 rondas, segun el protocolo de evaluacion del autor.
- Formato de conversacion multiturno: el entrenamiento cubre cada turno del asistente en filas con varios turnos.
- Capacidades multilingues: no disponibles; la model card no las declara y el entrenamiento se limita a trayectorias del entorno TextCraft.
- Tool calling y function calling: no documentados en la model card; el modelo base los soporta, pero este fine-tune no los valida.
- Modo thinking, vision o audio: no disponibles.

## Casos de uso

- Investigacion en aprendizaje por imitacion para agentes: usar el checkpoint como linea base reproducible del metodo early experience sobre TextCraft, comparando la actualizacion 100 con las 148 del calendario completo.
- Evaluacion de agentes en entornos con acciones discretas: medir la tasa de exito en los 170 objetivos retenidos de TextCraft con el protocolo del autor (20 rondas, temperatura 0,4, top-p 1,0) para contrastar variantes de entrenamiento.
- Estudio de generalizacion en modelos pequenos: analizar como un modelo de 3B fine-tuneado con 2.992 pasos expertos resuelve objetivos sin trayectoria de entrenamiento, con una tasa declarada del 50%.
- Ablaciones de hiperparametros: reutilizar la receta (lr 5e-06, batch 32, coseno con 3% de warmup, ZeRO-2 en 2 x A100 40GB) como punto de partida para experimentos con otras tasas o tamanos de batch.
- Generacion de datos sinteticos de trayectorias: emplear el modelo como generador de episodios candidatos en TextCraft para filtrar posteriormente por exito y ampliar el conjunto de imitacion.
- Docencia y divulgacion sobre agentes LLM: ilustrar el ciclo completo estado-accion-recompensa en un entorno controlado y de bajo coste computacional con un modelo de 3B.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| TextCraft (170 objetivos retenidos) | Tasa de exito | 50,0% | Checkpoint en la actualizacion 100 de 148; 20 rondas maximo, temperatura 0,4, top-p 1,0 |
| MMLU, HumanEval, GSM8K y otros | no disponible | no disponible | No publicados en la informacion disponible |

El autor advierte que no existe conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista. El protocolo de evaluacion no proviene del paper original, que no incluye TextCraft.

## Requisitos de hardware

- VRAM para inferencia en bf16: aproximadamente 7,2 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos de 4.096 tokens.
- VRAM en cuantizacion de 8 bits: en torno a 4 GB de pesos; en 4 bits, en torno a 2,5 GB (no se publican pesos cuantizados, habria que generarlos).
- GPU recomendadas: A100 40GB u H100 para reproducir el entrenamiento; para inferencia basta una RTX 3090, RTX 4090, L4 o A10G.
- Cabe en GPU de consumo: si, en RTX 3060 de 12 GB, RTX 4070, RTX 4080 y RTX 4090 en bf16 o cuantizado.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama tras convertir los pesos a GGUF; transformers con accelerate para inferencia simple.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Llama-3.2-3B_IL_bs32_IL.100.148 | 3,6B | 4.096 tokens de entrenamiento | 50,0% de exito en TextCraft (170 objetivos) | llama3.2 | Hugging Face, 38 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 131.072 tokens | no evaluado en TextCraft; referencia generalista | llama3.2 | Hugging Face, ampliamente disponible |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens | no evaluado en TextCraft | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 131.072 tokens | no evaluado en TextCraft | MIT | Hugging Face |

La comparacion con alternativas generalistas es limitada: ninguno de los modelos de la tabla tiene resultados publicados en TextCraft dentro de la informacion disponible, y este checkpoint esta especializado en ese entorno concreto, por lo que su ventaja en la tarea no implica superioridad en capacidades generales.

## Limitaciones y advertencias

- Especializacion estrecha: el fine-tune esta entrenado exclusivamente sobre trayectorias de TextCraft; su comportamiento fuera de ese entorno no esta validado y puede degradarse respecto al modelo base.
- Checkpoint intermedio: corresponde a la actualizacion 100 de 148, no al modelo final del calendario; el autor no publica resultados de las actualizaciones restantes en esta ficha.
- Evaluacion optimista: sin conjunto de validacion separado, la tasa del 50% se obtuvo comparando checkpoints sobre el mismo test, lo que infla la cifra.
- Riesgo de alucinacion: como todo modelo de 3B, puede emitir acciones o estados inexistentes en el entorno; el autor no documenta filtros de validacion de acciones.
- Sesgos: no documentados; no hay analisis de sesgos ni de datos de preentrenamiento en la model card.
- Idiomas: no declarados; el entrenamiento se limita a texto del entorno TextCraft, mayoritariamente en ingles.
- Licencia: la Llama 3.2 Community License impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); revisar los terminos antes de cualquier despliegue productivo.
- Sin cuantizaciones publicadas: usar el modelo en entornos con poca VRAM requiere convertir los pesos a GGUF o AWQ por cuenta propia.
- Madurez: 38 descargas y 0 likes en el momento de la consulta; no hay senales de uso comunitario ni mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Llama-3.2-3B_IL_bs32_IL.100.148
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo: Agent Learning via Early Experience (Zhang et al.), https://arxiv.org/abs/2510.08558
- Dataset: https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
