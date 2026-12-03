# patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.2500.5234

## Resumen

alfworld_Llama-3.2-3B_IL_bs16_IL.2500.5234 es un ajuste fino completo de meta-llama/Llama-3.2-3B-Instruct orientado a la resolucion de tareas de manipulacion de objetos y navegacion en entornos textuales del benchmark ALFWorld. Lo publica el usuario patrickamadeus y se enmarca en la metodologia "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558), que entrena agentes sobre trayectorias expertas generadas por los walkthroughs dorados incluidos en los propios juegos de ALFWorld.

El modelo parte de la arquitectura Llama 3.2 de 3.600 millones de parametros, con 3.606.752.256 parametros segun los pesos en safetensors, y se entrena mediante supervised fine-tuning completo en bf16 sobre 21.335 filas expertas, con una longitud maxima de 4.096 tokens y un esquema de 5.234 actualizaciones (1,87 epocas). El checkpoint publicado corresponde a la actualizacion 2.500 de esa programacion, es decir, un estado intermedio del entrenamiento, no el final.

Su relevancia es acotada pero concreta: demuestra que un modelo de 3B puede alcanzar una tasa de exito del 78,9% en el split valid_seen de ALFWorld con solo imitacion sobre datos expertos, lo que lo convierte en una referencia util para investigacion en agentes textuales de bajo coste computacional y en la comparacion de estrategias de aprendizaje por experiencia temprana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible en la model card; compatible con cuantizacion estandar de Llama (bf16, fp16, int8, int4) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un ajuste fino completo de Llama-3.2-3B-Instruct, un transformer decoder-only de 3.600 millones de parametros con atencion causal estandar y sin mecanismos MoE ni hibridos. El entrenamiento se realizo con LlamaFactory en modo supervised fine-tuning de todos los parametros, en bf16, con gradient checkpointing, sobre 4 GPU A100 de 40 GB con DeepSpeed ZeRO-2 en paralelismo de datos. Se uso el optimizador paged AdamW de 8 bits con learning rate 1e-05, programacion coseno con 3% de warmup y semilla 0. El batch fue de 16 filas por actualizacion (4 por GPU) y la longitud maxima de 4.096 tokens.

Los datos de entrenamiento son las 21.335 filas expertas liberadas en osunlp/early-experience, derivadas de los walkthroughs dorados de los juegos de entrenamiento de ALFWorld. La perdida se calcula sobre cada turno del asistente de una fila, de modo que en las filas multiturno cada respuesta es un objetivo. El checkpoint publicado corresponde a la actualizacion 2.500 de una programacion de 5.234, equivalente a 1,87 epocas sobre el conjunto de entrenamiento; se guardaron checkpoints cada 500 actualizaciones y el ultimo, y todos se evaluaron con el mismo protocolo. No se incluye el estado del optimizador, solo los pesos.

## Capacidades

- Generacion de texto y razonamiento paso a paso en el dominio de tareas de ALFWorld (buscar, coger, examinar, calentar, enfriar, limpiar, colocar objetos en receptaculos).
- Planificacion de secuencias de acciones multi-paso en entornos textuales con observaciones parciales.
- Formato de agente textual: produce comandos de accion interpretables por el entorno ALFWorld.
- Soporte de conversaciones multiturno, ya que el entrenamiento cubre cada turno del asistente en filas multiturno.
- Capacidades heredadas del modelo base Llama-3.2-3B-Instruct: generacion de texto general, codigo basico, matematicas elementales y tool calling, aunque no se han evaluado ni documentado en esta ficha.
- Capacidades multilingues: no disponibles (no documentadas para este ajuste).
- Capacidades especiales: no disponibles (sin vision, audio ni modo thinking documentado).

## Casos de uso

- Investigacion en agentes textuales: sirve como baseline de imitacion sobre ALFWorld para comparar con metodos de RL o de experiencia temprana, dado que el checkpoint intermedio permite estudiar la curva de aprendizaje entre las actualizaciones 2.500 y 5.234.
- Evaluacion de estrategias de aprendizaje: al ser un ajuste por imitacion pura sobre walkthroughs dorados, permite aislar el efecto de los datos expertos frente a datos de exploracion o de experiencia propia.
- Prototipado de agentes de manipulacion en entornos simulados: el modelo produce secuencias de acciones validas para ALFWorld, util para probar planificadores o reward models antes de escalar a entornos mas complejos.
- Generacion de trayectorias sinteticas: puede usarse para producir rollouts que alimenten pipelines de destilacion o de aprendizaje por refuerzo en agentes de bajo coste.
- Docencia y experimentacion con modelos de 3B: cabe en una sola GPU consumer, lo que facilita reproducir experimentos de agentes en laboratorios con recursos limitados.
- Comparacion de checkpoints intermedios: el nombre del modelo codifica actualizacion y programacion, lo que facilita barridos sistematicos sobre el numero de actualizaciones en estudios de scaling de datos expertos.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado |
|---|---|---|
| ALFWorld valid_seen (128 episodios, max. 50 pasos, temperatura 0,4, top-p 1,0) | Tasa de exito | 78,9% (checkpoint en actualizacion 2.500) |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte que no existe un conjunto de validacion separado y que los checkpoints se compararon sobre el mismo conjunto de test, por lo que la puntuacion del mejor checkpoint es optimista.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16/fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos de 4.096 tokens.
- VRAM estimada en cuantizacion int8: alrededor de 4 GB; en int4 (GGUF Q4): alrededor de 2,5 GB.
- GPU recomendadas: A100 40 GB u H100 para entrenamiento o evaluacion a gran escala; RTX 4090, RTX 3090 o RTX A6000 para inferencia en bf16.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas en bf16 (RTX 3060 Ti 8 GB, RTX 3070, RTX 4060 Ti 16 GB) y en tarjetas con 4-6 GB en cuantizacion int4.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate; el formato safetensors es directamente compatible con vLLM y TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld valid_seen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IL (este modelo) | 3,6B | 4.096 | 78,9% | llama3.2 | Hugging Face (patrickamadeus) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128K | no disponible | llama3.2 | Hugging Face (Meta) |
| Modelos de agente ALFWorld de referencia (p. ej. los reportados en Zhang et al., 2025) | variable | no disponible | no disponible en esta ficha | variable | no disponible |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento queda limitada al resultado de ALFWorld de este checkpoint.

## Limitaciones y advertencias

- Checkpoint intermedio: los pesos corresponden a la actualizacion 2.500 de 5.234, no al modelo final; el rendimiento puede diferir del checkpoint ultimo.
- Evaluacion optimista: no hay conjunto de validacion separado y los checkpoints se compararon sobre el mismo test, por lo que el 78,9% no es una estimacion insesgada del rendimiento en datos no vistos.
- Dominio estrecho: entrenado exclusivamente sobre filas expertas de ALFWorld; fuera de ese entorno su comportamiento como agente no esta caracterizado.
- Riesgo de alucinacion: como todo modelo generativo, puede producir acciones no validas o secuencias que no corresponden a comandos validos del entorno; no se documentan filtros de validacion.
- Sesgos: no documentados por el autor; hereda los sesgos del corpus de Llama-3.2-3B-Instruct y de los walkthroughs dorados.
- Idiomas: no documentados; el entrenamiento se realizo sobre texto en ingles de ALFWorld.
- Licencia: Llama 3.2 Community License, que impone restricciones de uso comercial (limite de 700 millones de usuarios mensuales para el licenciatario, obligaciones de atribucion "Built with Llama" y politicas de uso aceptable); conviene revisar los terminos antes de un despliegue en produccion.
- Sin estado del optimizador: el repositorio solo contiene pesos, lo que impide reanudar el entrenamiento desde este checkpoint sin reinicializar el optimizador.
- Uso en produccion: no se documentan pruebas de robustez, latencia ni seguridad; no se recomienda su uso directo en sistemas de atencion al cliente o automatizacion sin evaluacion adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IL_bs16_IL.2500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Paper de referencia (Agent Learning via Early Experience): https://arxiv.org/abs/2510.08558
- Dataset de entrenamiento (osunlp/early-experience): https://huggingface.co/datasets/osunlp/early-experience
- Repositorio de LlamaFactory: https://github.com/hiyouga/LLaMA-Factory
- Repositorio de ALFWorld: https://github.com/alfworld/alfworld
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
