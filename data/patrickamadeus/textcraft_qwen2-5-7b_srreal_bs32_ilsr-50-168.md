# patrickamadeus/textcraft_Qwen2.5-7B_SRreal_bs32_ILSR.50.168

## Resumen

textcraft_Qwen2.5-7B_SRreal_bs32_ILSR.50.168 es un ajuste fino completo del modelo Qwen/Qwen2.5-7B-Instruct orientado a tareas de agente en el entorno TextCraft, un benchmark de planificacion y ejecucion de acciones en un mundo de texto. Lo desarrolla el usuario de Hugging Face patrickamadeus y forma parte de una linea de experimentos sobre "early experience": el modelo base genera autorreflexiones a partir de resultados reales de acciones alternativas, que se mezclan con trayectorias expertas para el entrenamiento supervisado.

El modelo tiene 7.615.616.512 parametros en formato safetensors y se distribuye bajo licencia Apache 2.0. El checkpoint publicado corresponde a la actualizacion 50 de un calendario de 168 actualizaciones (0,30 epocas sobre 5.369 filas de entrenamiento), y solo incluye los pesos, no el estado del optimizador. Su interes es acotado: es una pieza de investigacion reproducible sobre aprendizaje de agentes, no un modelo de proposito general.

La relevancia actual radica en que implementa el metodo descrito en "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) con datos del repositorio osunlp/early-experience, y publica el resultado de exito en un conjunto de test retenido de 170 objetivos de TextCraft. La tasa de exito reportada es del 20,0 % en este checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2) |
| Parametros totales | 7.615.616.512 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens de longitud maxima durante el entrenamiento (contexto nativo del modelo base no indicado en la informacion disponible) |
| Tipos de cuantizacion | no disponible (solo se publican pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (heredados del modelo base Qwen2.5-7B-Instruct, sin confirmacion en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 15,2 GB) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo Qwen2.5-7B-Instruct, un transformer decoder-only denso de aproximadamente 7.600 millones de parametros. El ajuste es completo (full fine-tune) de todos los parametros en bf16 con gradient checkpointing, usando LlamaFactory para el entrenamiento supervisado y DeepSpeed ZeRO-3 con paralelismo de datos sobre 4 GPU A100 de 40 GB. El optimizador es paged AdamW de 8 bits con learning rate 5e-06, calendario coseno con 3 % de warmup y semilla 0. El lote es de 32 filas por actualizacion (8 por GPU) y la longitud maxima de secuencia es de 4.096 tokens.

Los datos de entrenamiento combinan 2.992 pasos expertos liberados del conjunto TextCraft (374 trayectorias expertas de AgentTraj-L de AgentGym, una fila por paso) con 2.377 filas de reflexion escritas por el propio modelo base. Para generar esas reflexiones, el modelo base propuso acciones alternativas en cada estado experto, cada una se ejecuto en el entorno y el modelo escribio cinco reflexiones con el prompt de la seccion 4.3 del articulo; se conservo una reflexion si era completa, evitaba las palabras prohibidas del release y llevaba al mismo modelo a la accion experta. El checkpoint publicado corresponde a la actualizacion 50 de 168, es decir, 0,30 epocas sobre 5.369 filas. La perdida se calcula sobre cada turno del asistente en cada fila, incluyendo todas las respuestas en filas multiturno.

## Capacidades

- Generacion de texto y razonamiento de proposito general heredados del modelo base Qwen2.5-7B-Instruct.
- Ejecucion de tareas de agente en el entorno TextCraft: interpretacion de observaciones, seleccion de acciones y mantenimiento de estado a lo largo de episodios de hasta 20 rondas.
- Planificacion multi-paso en mundos de texto con acciones discretas y objetivos declarados.
- Autorreflexion sobre resultados de acciones alternativas, adquirida mediante el entrenamiento con filas de reflexion.
- Capacidad de seguir instrucciones y formatos de turno conversacional (entrenado sobre filas multiturno).
- Soporte de tool calling y function calling: no documentado en la informacion disponible para este ajuste.
- Capacidades multilingues: no documentadas en la informacion disponible para este ajuste.
- Vision, audio o modo thinking explicito: no documentados en la informacion disponible.

## Casos de uso

- Investigacion sobre aprendizaje de agentes: el modelo sirve como punto de comparacion reproducible para estudiar el efecto de las autorreflexiones generadas por el propio modelo base frente a entrenamiento solo con trayectorias expertas. Su tasa de exito del 20,0 % en 170 objetivos retenidos permite medir mejoras de forma controlada.
- Evaluacion de tecnicas de early experience: util para replicar el metodo de Zhang et al. (arXiv 2510.08558) y comprobar como escala con el numero de actualizaciones, ya que el autor publica checkpoints cada 50 actualizaciones.
- Prototipado de agentes en entornos textuales: permite probar bucles de observacion-accion sobre TextCraft antes de invertir en modelos mayores, con un coste de inferencia de 7.600 millones de parametros.
- Generacion de datos sinteticos de agente: el modelo puede producir trayectorias y reflexiones que alimenten pipelines de destilacion o de aumento de datos para entornos similares.
- Estudio de robustez y alucinacion en agentes: al ser un ajuste de dominio estrecho, es util para analizar como el modelo falla cuando el objetivo queda fuera de la distribucion de entrenamiento.
- Base para ajustes posteriores: al estar bajo Apache 2.0 y en safetensors, se puede reutilizar como inicializacion para fine-tunes en otros entornos de agente o para experimentos de RL sobre el mismo dominio.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Notas |
|---|---|---|---|
| TextCraft (170 objetivos retenidos) | Tasa de exito | 20,0 % | Una episodio por objetivo, maximo 20 rondas, temperatura 0,4, top-p 1,0; protocolo propio del autor, no del articulo |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor advierte que no existe conjunto de validacion separado y que los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 15,2 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica se recomienda al menos 20-24 GB.
- VRAM estimada en cuantizacion de 8 bits: en torno a 8 GB de pesos; en 4 bits, en torno a 4-5 GB, aunque no se publican variantes cuantizadas oficiales.
- GPU recomendadas para el ajuste completo: 4 x A100 40 GB con DeepSpeed ZeRO-3, configuracion usada por el autor.
- GPU de consumo: cabe en tarjetas con 24 GB o mas (RTX 3090, RTX 4090) en bf16 con cuidado de la longitud de contexto; en cuantizacion de 8 o 4 bits podria caber en GPU de 12-16 GB, aunque no hay variantes publicadas.
- Opciones de despliegue: no documentadas por el autor; al ser safetensors de Qwen2, es compatible con frameworks habituales como vLLM, TGI, llama.cpp u Ollama tras conversion, sin garantia de soporte oficial.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| textcraft_Qwen2.5-7B_SRreal_bs32_ILSR.50.168 | 7.615.616.512 | 4.096 tokens de entrenamiento | 20,0 % de exito en 170 objetivos de TextCraft | Apache 2.0 | Hugging Face, 36 descargas |
| Qwen/Qwen2.5-7B-Instruct (modelo base) | ~7.600 millones | Contexto nativo de Qwen2.5 (no confirmado en la informacion disponible) | No evaluado en TextCraft en la informacion disponible | Apache 2.0 | Hugging Face, ampliamente disponible |
| Otros checkpoints de la misma linea textcraft_Qwen2.5-7B | ~7.600 millones | 4.096 tokens de entrenamiento | No disponibles en la informacion proporcionada | Apache 2.0 | Hugging Face, bajo el mismo autor |

No se dispone de datos comparativos con otros modelos de agente en TextCraft en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta especializado en TextCraft; su rendimiento fuera de ese entorno no esta documentado y probablemente degrade las capacidades generales del modelo base.
- Tasa de exito del 20,0 %: cuatro de cada cinco objetivos fallan, lo que lo hace inadecuado para produccion sin supervision.
- El conjunto de test se uso tambien para comparar checkpoints, sin validacion separada; la metrica es optimista y no comparable directamente con resultados de terceros.
- El protocolo de evaluacion (temperatura 0,4, top-p 1,0, 20 rondas) es propio del autor y no procede del articulo original, que no incluye TextCraft.
- Riesgo de alucinacion en la seleccion de acciones y en la generacion de reflexiones, especialmente en estados no vistos durante el entrenamiento.
- Sesgos conocidos: no documentados en la informacion disponible; al heredar el modelo base, puede arrastrar sesgos de Qwen2.5-7B-Instruct.
- Idiomas soportados no confirmados para este ajuste; el entrenamiento se realizo sobre datos en ingles del entorno TextCraft.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye solo con pesos y sin garantias; el autor no ofrece soporte ni documentacion adicional.
- El checkpoint corresponde a la actualizacion 50 de 168, por lo que no representa el resultado final del calendario de entrenamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/textcraft_Qwen2.5-7B_SRreal_bs32_ILSR.50.168
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Articulo del metodo: https://arxiv.org/abs/2510.08558 (Agent Learning via Early Experience, Zhang et al.)
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Repositorio AgentGym (AgentTraj-L): no disponible en la informacion proporcionada
- Framework LlamaFactory: no disponible en la informacion proporcionada
