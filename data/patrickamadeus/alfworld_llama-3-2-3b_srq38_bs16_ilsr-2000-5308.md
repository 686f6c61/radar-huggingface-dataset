# patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.2000.5308

## Resumen

El modelo `alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.2000.5308` es un ajuste fino completo de `meta-llama/Llama-3.2-3B-Instruct` publicado por el usuario patrickamadeus en Hugging Face, especializado en actuar como agente en el entorno ALFWorld (tareas de manipulacion de objetos en texto dentro de habitaciones simuladas). No es un modelo de proposito general, sino un artefacto de investigacion que reproduce el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) sobre un modelo base pequeno de 3.606 millones de parametros.

El entrenamiento combina 21.335 filas expertas extraidas de los gold walkthroughs del dataset `osunlp/early-experience` con 21.122 filas de reflexion generadas por Qwen3.8-27B a partir de resultados reales de acciones alternativas ejecutadas por el modelo base en el entorno. El checkpoint liberado corresponde a la actualizacion 2.000 de un calendario de 5.308 actualizaciones (0,75 epocas sobre 42.457 filas), y reporta una tasa de exito del 85,9% sobre 128 episodios de `valid_seen` de ALFWorld.

Su relevancia es acotada: se trata de un checkpoint intermedio de un experimento de investigacion, con 31 descargas y sin pipeline declarado, pensado para reproducir resultados de agentes con aprendizaje por experiencia temprana mas que para uso en produccion. La ficha se completa igualmente con las especificaciones tecnicas disponibles y con las limitaciones explicitas que el autor reconoce.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; contexto nativo de Llama 3.2 no indicado en la informacion) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors en bf16) |
| Idiomas soportados | no disponibles (entrenado sobre ALFWorld, que es en ingles) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |
| Modelo base | meta-llama/Llama-3.2-3B-Instruct |
| Tamano del repositorio | 7,2 GB |
| Framework de entrenamiento | LlamaFactory (SFT, parametros completos, bf16, gradient checkpointing) |
| Hardware de entrenamiento | 4 x A100 40GB, DeepSpeed ZeRO-2 |
| Optimizador | paged AdamW 8-bit, lr 1e-05, cosine con 3% warmup, seed 0 |
| Batch | 16 filas por actualizacion (4 por GPU) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion causal estandar, sin innovaciones de atencion lineal ni capas SSM. El ajuste es de parametros completos (no LoRA), en bf16, con gradient checkpointing y DeepSpeed ZeRO-2 sobre 4 A100 de 40 GB, usando LlamaFactory como framework de SFT. La perdida se calcula sobre cada turno del asistente en las filas multiturno, de modo que cada respuesta del agente es un objetivo de entrenamiento.

Los datos combinan dos fuentes: 21.335 filas expertas derivadas de los walkthroughs gold del split de entrenamiento de ALFWorld en `osunlp/early-experience`, y 21.122 filas de reflexion sintetizadas por Qwen3.8-27B (sin modo thinking) a partir de resultados reales de acciones alternativas que el modelo base propuso y ejecuto en el entorno. El filtrado de reflexiones exigia que fueran completas, que evitaran las palabras prohibidas del release y que llevaran al modelo base a la accion experta; se conservaba la primera valida y se descartaba el estado si ninguna lo era. El checkpoint publicado corresponde a la actualizacion 2.000 de 5.308, es decir, un estado intermedio del calendario de 0,75 epocas.

## Capacidades

- Generacion de texto y razonamiento de proposito general heredados de Llama 3.2 3B Instruct, aunque el ajuste esta orientado casi exclusivamente a la tarea de agente.
- Planificacion y ejecucion de acciones en entornos textuales tipo ALFWorld: navegar entre habitaciones, recoger, examinar, calentar, enfriar, limpiar y colocar objetos.
- Razonamiento multi-paso y multi-turno: el modelo emite una accion por turno y reacciona a la observacion devuelta por el entorno.
- Reflexion sobre acciones alternativas: el entrenamiento incluye filas de auto-reflexion, por lo que el modelo ha visto trayectorias con correcciones explicitas.
- Tool calling / function calling: no documentado en la informacion disponible; el formato de accion es el de ALFWorld, no un esquema JSON generico.
- Capacidades multilingues: no documentadas; el dataset de entrenamiento esta en ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.
- No se declara soporte de agentes genericos fuera del entorno ALFWorld.

## Casos de uso

- Reproduccion de experimentos de agentes: sirve como checkpoint intermedio para replicar la curva de aprendizaje del metodo "Early Experience" y comparar el efecto de las reflexiones sinteticas frente a las filas expertas puras.
- Investigacion en aprendizaje por auto-reflexion: permite analizar como influye el filtrado de reflexiones (completas, sin palabras prohibidas, que llevan a la accion experta) en la tasa de exito del agente.
- Baseline para ajustes finos sobre ALFWorld: al ser un full fine-tune de Llama 3.2 3B, se puede usar como punto de partida para experimentos con otros entornos textuales o con mas datos de experiencia.
- Evaluacion de agentes en entornos simulados: util para medir la brecha entre `valid_seen` y otros splits, o para estudiar el sobreajuste al conjunto de test que el propio autor advierte.
- Estudio de destilacion de reflexiones desde un modelo mayor: las reflexiones provienen de Qwen3.8-27B, por lo que el checkpoint permite analizar la transferencia de conocimiento de un modelo grande a uno de 3B en tareas de decision secuencial.
- Docencia y divulgacion: ejemplo compacto (3,6B parametros, 7,2 GB en bf16) de pipeline completo de SFT para agentes, ejecutable en una sola GPU de 40 GB o en consumer de gama alta con cuantizacion.
- No se recomienda como asistente conversacional general ni como agente de produccion, dado su caracter de checkpoint intermedio y su especializacion.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| ALFWorld `valid_seen` (128 episodios) | 85,9% de tasa de exito | Maximo 50 pasos, temperatura 0,4, top-p 1,0, semillas de worker 1000+ |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general en la informacion disponible. El autor advierte que no existe un conjunto de validacion separado: los checkpoints se comparan sobre este mismo test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 7,2 GB solo para pesos, mas overhead de activaciones y cache KV (depende de la longitud de contexto; con 4.096 tokens el consumo adicional es moderado).
- VRAM estimada en cuantizacion 8 bits: aproximadamente 3,6-4 GB de pesos; en 4 bits, en torno a 2-2,5 GB (estimaciones a partir del numero de parametros, no publicadas por el autor).
- GPU recomendadas: A100 40GB o H100 para reproducir el entorno de entrenamiento; para inferencia basta una RTX 4090 (24 GB) o incluso una RTX 3090 en bf16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en cuantizacion 4/8 bits y con 16 GB o mas en bf16.
- Opciones de despliegue: vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF (no se publican pesos GGUF en el repo); el repo solo contiene safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.2000.5308 | 3,6B | 4.096 (entrenamiento) | Agente ALFWorld | llama3.2 | Hugging Face, 31 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K (nativo) | Proposito general | llama3.2 | Hugging Face, ampliamente usado |
| osunlp/early-experience (modelos de referencia) | no disponible | no disponible | Agente ALFWorld | no disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada; la comparacion se limita a parametros, contexto, licencia y disponibilidad.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualizacion 2.000 de 5.308), no el modelo final del calendario de entrenamiento.
- El autor reconoce que la puntuacion de 85,9% es optimista porque los checkpoints se seleccionan sobre el mismo conjunto de test, sin validacion separada.
- Especializado en ALFWorld: fuera de ese entorno, su comportamiento como asistente puede degradarse respecto al modelo base.
- Entrenado sobre datos en ingles; no hay evidencia de capacidades multilingues.
- Riesgo de alucinacion en acciones: puede emitir comandos no validos en el entorno, aunque el bucle de interaccion los rechace.
- Sesgos: no documentados por el autor; hereda los del modelo base Llama 3.2 y los del corpus de reflexiones generado por Qwen3.8-27B.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion ("Built with Llama"); revisar los terminos antes de cualquier despliegue.
- No incluye estado del optimizador, por lo que no es reanudable tal cual desde el checkpoint.
- Solo pesos safetensors: no hay GGUF ni cuantizaciones publicadas, lo que anade un paso de conversion para despliegue en llama.cpp u Ollama.
- Sin pipeline declarado ni model card de uso; no apto para produccion sin evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRq38_bs16_ILSR.2000.5308
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper del metodo (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Dataset de reflexiones: https://huggingface.co/datasets/patrickamadeus/early-experience-srr_Qwen3.8-27B
- Framework de entrenamiento (LlamaFactory): https://github.com/hiyouga/LLaMA-Factory
- Entorno ALFWorld: https://github.com/alfworld/alfworld
