# patrickamadeus/textcraft_Qwen2.5-7B_SR_bs32_ILSR.100.187

## Resumen

textcraft_Qwen2.5-7B_SR_bs32_ILSR.100.187 es un ajuste fino completo de Qwen/Qwen2.5-7B-Instruct orientado a tareas de agente en el entorno TextCraft, un benchmark de planificacion y ejecucion de recetas dentro de un mundo de texto. Lo publica el usuario patrickamadeus como parte de la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina trayectorias expertas con filas de autorreflexion generadas por el propio modelo para mejorar el comportamiento agentico. El checkpoint publicado corresponde a la actualizacion 100 de un calendario de 187, es decir, aproximadamente 0,54 epocas sobre 5.967 filas de entrenamiento.

El modelo mantiene la arquitectura original de Qwen2.5-7B-Instruct, un transformer denso de 7.615.616.512 parametros con atencion causal estandar y ventana de contexto de 32.768 tokens en su version base. El ajuste se realizo con LlamaFactory en precision bf16, con checkpointing de gradientes y DeepSpeed ZeRO-3 sobre 4 GPU A100 de 40 GB. No se incluye el estado del optimizador, solo los pesos finales en safetensors.

Su relevancia es doble: por un lado, documenta un punto intermedio de un experimento de investigacion sobre aprendizaje por experiencia temprana en agentes; por otro, ofrece un checkpoint funcional de un agente especializado en TextCraft con una tasa de exito reportada del 47,6 % en un conjunto de 170 objetivos retenidos. No es un modelo de proposito general, sino una pieza de investigacion reproducible para quien quiera estudiar el efecto del ajuste fino en tareas de planificacion textual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2), atencion causal, ajuste fino completo |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens durante el entrenamiento; 32.768 tokens en el modelo base Qwen2.5-7B-Instruct |
| Tipos de cuantizacion | no disponible (el repo solo publica safetensors en bf16) |
| Idiomas soportados | no disponibles (el modelo base Qwen2.5 soporta multiples idiomas, pero el ajuste esta centrado en texto en ingles de TextCraft) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-7B-Instruct, un transformer decoder-only denso con 7.615 millones de parametros, normalizacion RMSNorm, activacion SwiGLU y atencion con query/key/value bias. El ajuste fino es completo (todos los parametros), no LoRA ni adaptadores, en bf16, con checkpointing de gradientes y DeepSpeed ZeRO-3 en modo data parallel sobre 4 A100 de 40 GB. El optimizador es paged AdamW de 8 bits con learning rate 5e-06, scheduler coseno con 3 % de warmup y semilla 0. El batch es de 32 filas por actualizacion (8 por GPU) y la longitud maxima de secuencia es de 4.096 tokens.

Los datos de entrenamiento provienen del conjunto osunlp/early-experience, carpeta textcraft/: 374 trayectorias expertas de AgentGym AgentTraj-L, un total de 2.992 pasos expertos publicados y 2.975 filas de reflexion generadas por el propio modelo, mezcladas con las filas expertas. La perdida se calcula sobre cada turno del asistente en filas multiturno, de modo que cada respuesta es objetivo de entrenamiento. El checkpoint publicado corresponde a la actualizacion 100 de 187, lo que equivale a 0,54 epocas sobre 5.967 filas. No se incluye el estado del optimizador, solo los pesos.

La innovacion metodologica subyacente es el aprendizaje por experiencia temprana: el modelo se entrena con sus propias reflexiones sobre las trayectorias expertas, no solo con las acciones optimas, lo que busca mejorar la capacidad de recuperacion ante errores en entornos de agente. El nombre del checkpoint codifica el brazo experimental (SR, self-reflection), el batch (bs32) y la etiqueta de datos (ILSR.100.187).

## Capacidades

- Generacion de texto y razonamiento en el dominio de TextCraft: planificacion de recetas, seleccion de acciones y ejecucion de pasos en un mundo textual.
- Comportamiento agentico multiturno: el modelo esta entrenado para responder en cada turno de una trayectoria, con hasta 20 rondas por episodio en evaluacion.
- Autorreflexion: el ajuste incorpora filas de reflexion generadas por el propio modelo, orientadas a corregir errores y replantear estrategias.
- Seguimiento de instrucciones heredado de Qwen2.5-7B-Instruct, incluido el formato de chat de Qwen.
- Capacidades multilingues del modelo base, aunque el ajuste esta centrado en el texto en ingles de TextCraft.
- No se documenta soporte especifico de tool calling, function calling, vision ni audio en este checkpoint.

## Casos de uso

- Investigacion sobre aprendizaje por experiencia temprana: el checkpoint permite reproducir y comparar el efecto de las filas de autorreflexion frente a un ajuste solo con datos expertos, usando el mismo conjunto de 170 objetivos retenidos y la misma configuracion de evaluacion (temperatura 0,4, top-p 1,0, 20 rondas).
- Evaluacion de agentes en TextCraft: sirve como baseline ajustado para medir tasas de exito en el benchmark y comparar con el modelo base sin ajustar o con otros brazos experimentales del mismo autor.
- Estudio de estabilidad de checkpoints intermedios: al publicarse la actualizacion 100 de 187, permite analizar como evoluciona la tasa de exito a lo largo del calendario de entrenamiento y detectar sobreajuste o mesetas.
- Generacion de trayectorias sinteticas para aumento de datos: el modelo puede producir pasos y reflexiones en el dominio TextCraft que, filtrados por exito, alimenten posteriores iteraciones de entrenamiento.
- Analisis de recuperacion ante errores: las filas de reflexion permiten estudiar como el modelo replantea acciones tras un paso fallido, un caso de interes en investigacion de agentes robustos.
- Docencia y experimentacion con LlamaFactory y DeepSpeed ZeRO-3: el repo documenta la configuracion exacta (bf16, paged AdamW 8-bit, learning rate 5e-06), lo que facilita replicar el pipeline en entornos academicos con 4 A100 de 40 GB.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Configuracion |
|---|---|---|---|
| TextCraft (170 objetivos retenidos) | Tasa de exito | 47,6 % | 20 rondas maximo, temperatura 0,4, top-p 1,0 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general para este checkpoint. El autor advierte que no existe conjunto de validacion separado: los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 18 y 24 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 8 GB de pesos; en 4 bits, alrededor de 4,5 GB, aunque el repo no publica versiones cuantizadas.
- GPU recomendadas: A100 40 GB u 80 GB, H100, L40S para despliegue en bf16; RTX 4090 (24 GB) y RTX 3090 (24 GB) son suficientes para inferencia en bf16 con secuencias moderadas.
- Cabe en GPU de consumo: si, en RTX 4090, RTX 3090 y, con cuantizacion, en GPUs de 12-16 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp (tras conversion a GGUF), Ollama (tras conversion), Transformers con accelerate.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Qwen2.5-7B_SR_bs32_ILSR.100.187 | 7,6 B | 4.096 en entrenamiento; 32.768 en base | Agente TextCraft | apache-2.0 | Hugging Face, 39 descargas |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 | Proposito general | apache-2.0 | Hugging Face, ampliamente disponible |
| Qwen/Qwen2.5-7B | 7,6 B | 32.768 | Proposito general (base) | apache-2.0 | Hugging Face |
| Otros brazos del mismo autor (misma familia textcraft_Qwen2.5-7B) | 7,6 B | 4.096 en entrenamiento | Agente TextCraft | apache-2.0 | Hugging Face, no disponible el listado completo |

No se dispone de datos de benchmarks comparativos con otros agentes TextCraft en la informacion proporcionada. La comparacion con el modelo base Qwen2.5-7B-Instruct en TextCraft no se reporta en la model card.

## Limitaciones y advertencias

- Especializacion estrecha: el ajuste esta orientado a TextCraft; su rendimiento en tareas generales de texto o codigo puede degradarse respecto al modelo base.
- Puntuacion optimista: no hay conjunto de validacion separado y los checkpoints se comparan sobre el mismo test de 170 objetivos, por lo que el 47,6 % no es una estimacion insesgada.
- Checkpoint intermedio: corresponde a la actualizacion 100 de 187 (0,54 epocas); no es el modelo final del calendario de entrenamiento.
- Riesgo de alucinacion: como todo modelo generativo, puede inventar acciones o ingredientes no validos en el entorno TextCraft.
- Sesgos: no se documentan analisis de sesgo; el modelo hereda los del base Qwen2.5-7B-Instruct, entrenado principalmente con datos en ingles y chino.
- Idiomas: el ajuste se realizo sobre texto en ingles de TextCraft; el soporte multilingue del base no esta garantizado tras el ajuste fino.
- Licencia: apache-2.0 permite uso comercial, pero el modelo base Qwen2.5-7B-Instruct tiene su propia licencia Apache 2.0, compatible; conviene revisar los terminos del dataset osunlp/early-experience para uso derivado.
- Sin estado de optimizador: no se puede reanudar el entrenamiento desde este checkpoint tal cual.
- Advertencia de seguridad: al ser un modelo de investigacion con pocas descargas y sin validacion externa, no se recomienda su despliegue en produccion sin evaluacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Qwen2.5-7B_SR_bs32_ILSR.100.187
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Paper de la metodologia: Agent Learning via Early Experience (Zhang et al., arXiv 2510.08558), https://arxiv.org/abs/2510.08558
- Dataset: https://huggingface.co/datasets/osunlp/early-experience
- Framework de entrenamiento: LlamaFactory, https://github.com/hiyouga/LLaMA-Factory
- DeepSpeed: https://github.com/microsoft/DeepSpeed
