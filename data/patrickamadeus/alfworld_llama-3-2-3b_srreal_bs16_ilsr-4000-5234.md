# patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.4000.5234

## Resumen

Este repositorio contiene un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` orientado a actuar como agente en el entorno ALFWorld, un benchmark de tareas de manipulacion de objetos en un mundo textual. El modelo ha sido entrenado por el usuario patrickamadeus siguiendo el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que combina trayectorias expertas con reflexiones generadas por el propio modelo base a partir de los resultados reales de acciones alternativas ejecutadas en el entorno. El checkpoint publicado corresponde a la actualizacion 4.000 de un calendario de 5.234 actualizaciones, es decir, 1,53 epocas sobre 41.872 filas de entrenamiento.

La relevancia de este modelo es acotada y muy especifica: no es un modelo de proposito general, sino un artefacto de investigacion que demuestra como el ajuste fino supervisado con datos de auto-reflexion filtrados puede elevar la tasa de exito de un agente de 3.000 millones de parametros hasta el 79,7% en el split `valid_seen` de ALFWorld. Su interes para desarrolladores e investigadores radica en la metodologia de generacion de datos (propuesta de acciones alternativas, ejecucion real en el entorno y filtrado de reflexiones) y en la reproducibilidad del pipeline con LlamaFactory y DeepSpeed ZeRO-2 sobre 4 GPU A100 de 40 GB.

El modelo hereda la arquitectura, el tokenizador y la licencia de Llama 3.2, con 3.606.752.256 parametros reales en safetensors y un tamano de repositorio de 7,2 GB. No se publican datos sobre idiomas soportados ni sobre el pipeline de inferencia en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2), ajuste fino completo |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens de longitud maxima de entrenamiento; contexto nativo de Llama 3.2 3B no especificado en la informacion disponible |
| Tipos de cuantizacion | no disponible (solo pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Metodo de entrenamiento | SFT completo (full fine-tune) con LlamaFactory |
| Precision de entrenamiento | bf16 con gradient checkpointing |
| Hardware de entrenamiento | 4 x A100 40GB, DeepSpeed ZeRO-2 (data parallel) |
| Optimizador | paged AdamW 8-bit, lr 1e-05, cosine con 3% warmup, seed 0 |
| Batch | 16 filas por actualizacion (4 por GPU) |
| Checkpoint publicado | actualizacion 4.000 de 5.234 (1,53 epocas) |
| Filas de entrenamiento | 41.872 (21.335 expertas + 20.537 de reflexion) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de todos los parametros de Llama-3.2-3B-Instruct, un transformer decoder-only de la familia Llama 3.2 con 3.606.752.256 parametros. No se introducen cambios arquitectonicos: se conserva el tokenizador, las cabezas de atencion y la configuracion original del modelo base. El entrenamiento se realizo con LlamaFactory en bf16, con gradient checkpointing y DeepSpeed ZeRO-2 sobre 4 A100 de 40 GB, usando paged AdamW 8-bit con tasa de aprendizaje 1e-05, calendario cosine con 3% de warmup y semilla 0. La perdida se calcula sobre cada turno del asistente en filas multiturno, de modo que cada respuesta es un objetivo de entrenamiento.

El dataset combina 21.335 filas expertas extraidas de las partidas de entrenamiento de ALFWorld publicadas en `osunlp/early-experience` (walkthroughs dorados incluidos en las partidas) con 20.537 filas de reflexion generadas por el propio modelo base. Para producir estas reflexiones, el metodo propone acciones alternativas en cada estado experto, las ejecuta realmente en el entorno y pide al modelo base que escriba cinco reflexiones con el prompt de la seccion 4.3 del paper. Una reflexion se conserva solo si es completa, evita las palabras prohibidas del release y lleva al mismo modelo a la accion experta; se usa la primera valida y se descarta el estado si no hay ninguna. El checkpoint publicado corresponde a la actualizacion 4.000 de 5.234, con evaluacion intermedia cada 500 actualizaciones.

## Capacidades

- Generacion de texto y razonamiento en el dominio de agentes textuales, heredado del modelo base Instruct.
- Planificacion y ejecucion de acciones en entornos tipo ALFWorld: navegar entre habitaciones, localizar y manipular objetos, encender/apagar dispositivos, limpiar, calentar o enfriar objetos y depositar objetos en receptáculos.
- Razonamiento multi-paso con hasta 50 pasos por episodio en la evaluacion.
- Auto-reflexion entrenada: el modelo ha visto reflexiones propias sobre acciones alternativas ejecutadas en el entorno, lo que refuerza la correccion de errores en trayectorias largas.
- Soporte de conversaciones multiturno, ya que la perdida se aplica a cada turno del asistente.
- Capacidades multilingues: no disponibles de forma especifica en la informacion proporcionada; se heredan las del modelo base Llama 3.2.
- Tool calling / function calling: no documentado en la model card; no se garantiza en este ajuste.
- Vision o audio: no soportado (modelo de texto).

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir o extender el metodo "Agent Learning via Early Experience" usando este checkpoint como referencia de rendimiento en ALFWorld y comparar con variantes de datos (solo expertos, reflexiones sinteticas, mezclas).
- Evaluacion de tecnicas de auto-reflexion: analizar como el filtrado de reflexiones por ejecucion real en el entorno afecta a la tasa de exito frente a reflexiones generadas sin verificacion, usando el 79,7% como linea base.
- Generacion de datos sinteticos para agentes: emplear el modelo como generador de trayectorias y reflexiones en entornos textuales nuevos, aprovechando su entrenamiento en el formato de ALFWorld.
- Prototipado de asistentes de tareas domesticas simuladas: integrar el modelo en un simulador de hogar textual para validar estrategias de planificacion antes de trasladarlas a entornos con vision o robotica.
- Benchmark de pipelines de entrenamiento: usar la configuracion documentada (LlamaFactory, ZeRO-2, 4 x A100 40GB, batch 16, lr 1e-05) como plantilla reproducible para ajustes finos de modelos de 3B en tareas de agente.
- Estudio de coste-eficiencia: comparar un agente de 3B ajustado frente a modelos mucho mayores en tareas de planificacion acotadas, midiendo tasa de exito por GPU-hora y por token.
- Educacion y demos: mostrar en un cuaderno o demo interactiva como un modelo pequeno puede resolver tareas de manipulacion textual paso a paso tras un ajuste fino dirigido.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ALFWorld `valid_seen` | Tasa de exito | 79,7% | 128 episodios, worker seeds 1000+, maximo 50 pasos, temperatura 0,4, top-p 1,0 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni de otros benchmarks de proposito general. Tampoco se han publicado comparaciones con otros modelos en la model card. Nota: el autor advierte que no existe un conjunto de validacion separado y que los checkpoints se comparan sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas memoria para el contexto y el estado de la clave/valor; en la practica se recomienda al menos 10-12 GB para secuencias de 4.096 tokens.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB para pesos; en 4 bits, alrededor de 2,5 GB (no se publican versiones cuantizadas oficiales, habria que generarlas).
- GPU recomendadas para entrenamiento: 4 x A100 40GB con DeepSpeed ZeRO-2, tal como se uso en el ajuste fino.
- GPU para inferencia: cabe en GPU de consumo como RTX 3090 (24 GB), RTX 4090 (24 GB), RTX 4080 (16 GB) y, con cuantizacion, en RTX 3060 (12 GB) o incluso en GPUs de 8 GB en 4 bits.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` en bf16; llama.cpp u Ollama si se convierte a GGUF; vLLM o TGI para servir en produccion, aunque no se documenta compatibilidad explicita.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ALFWorld | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (alfworld_Llama-3.2-3B_SRreal) | 3,6B | 4.096 tokens de entrenamiento | 79,7% en `valid_seen` | llama3.2 | Hugging Face, 42 descargas |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128K tokens (nativo) | no disponible en la informacion | llama3.2 | Hugging Face, ampliamente disponible |
| Modelos de agente ALFWorld de la literatura (p. ej. variantes del paper Early Experience) | variable | no disponible | no disponible en la informacion | variable | variable |

No se dispone en la informacion proporcionada de resultados comparables de otros modelos en ALFWorld ni de otros checkpoints del mismo autor. La comparacion cuantitativa con alternativas queda por tanto limitada al modelo base, cuyo rendimiento en ALFWorld no se documenta en esta ficha.

## Limitaciones y advertencias

- El checkpoint publicado esta incompleto: corresponde a la actualizacion 4.000 de 5.234, por lo que no representa el final del calendario de entrenamiento.
- No se incluye el estado del optimizador, solo los pesos; no es posible reanudar el entrenamiento desde este repositorio.
- La evaluacion se realizo sobre el mismo conjunto de test usado para comparar checkpoints, sin validacion separada; la cifra del 79,7% es optimista.
- El modelo esta especializado en ALFWorld y su formato de acciones; su rendimiento fuera de ese entorno o en tareas generales puede degradarse respecto al modelo base.
- No se documentan sesgos conocidos, riesgos de alucinacion ni evaluaciones de seguridad especificas en la informacion disponible; se heredan los del modelo base Llama 3.2.
- Idiomas soportados no documentados; el entrenamiento se realizo presumiblemente en ingles (ALFWorld es un benchmark en ingles).
- Licencia llama3.2: el uso comercial esta sujeto a la politica de licencia de Llama 3.2 de Meta, que incluye restricciones y obligaciones de atribucion; conviene revisarla antes de un despliegue en produccion.
- No se publican versiones cuantizadas ni formatos GGUF; el despliegue eficiente requiere conversion manual.
- El modelo no documenta soporte de tool calling ni de function calling, por lo que no debe asumirse en integraciones con APIs externas.
- El numero de descargas (42) y de likes (0) indica una adopcion muy baja; no hay evidencia de uso en produccion ni de validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.4000.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Agent Learning via Early Experience, Zhang et al.): https://arxiv.org/abs/2510.08558
- Dataset de datos de entrenamiento (osunlp/early-experience): https://huggingface.co/datasets/osunlp/early-experience
- Framework de entrenamiento LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- Entorno ALFWorld: https://github.com/alfworld/alfworld
- DeepSpeed: https://github.com/microsoft/DeepSpeed
