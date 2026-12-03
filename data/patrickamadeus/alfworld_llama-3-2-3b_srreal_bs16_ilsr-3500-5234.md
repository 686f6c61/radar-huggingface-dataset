# patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.3500.5234

## Resumen

alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.3500.5234 es un ajuste fino completo del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus, orientado especificamente a la resolucion de tareas de agente en el entorno ALFWorld (tareas de manipulacion de objetos en texto). No es un modelo de proposito general: es un artefacto de investigacion que materializa el metodo "Agent Learning via Early Experience" (Zhang et al., arXiv 2510.08558) sobre un transformer denso de 3.600 millones de parametros.

El modelo parte de la arquitectura Llama 3.2 Instruct (transformer decoder-only, contexto nativo de 128.000 tokens en el modelo base) y se entrena con supervisión completa (full fine-tune) sobre 41.872 filas: 21.335 filas expertas extraidas de las partidas de entrenamiento de ALFWorld y 20.537 filas de reflexion generadas por el propio modelo base a partir de resultados reales de acciones alternativas ejecutadas en el entorno.

Es relevante ahora porque demuestra un pipeline de "experiencia temprana" para agentes: en lugar de depender solo de trayectorias expertas, el modelo genera sus propias reflexiones, las valida contra el entorno y las mezcla con los datos expertos. El checkpoint publicado alcanza un 75,8% de tasa de exito en 128 episodios del split valid_seen de ALFWorld, aunque con una caveat importante: la seleccion de checkpoint se hizo sobre el mismo conjunto de test, por lo que la cifra es optimista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), denso |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens en entrenamiento (contexto nativo del base: 128.000) |
| Tipos de cuantizacion | no disponible en la model card (pesos en bf16 safetensors) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 3.600 millones de parametros, heredado de Llama-3.2-3B-Instruct. El ajuste fino es completo (todos los parametros, bf16, gradient checkpointing), realizado con LlamaFactory y DeepSpeed ZeRO-2 sobre 4 x A100 de 40 GB, con optimizer paged AdamW 8-bit, learning rate 1e-5, schedule coseno con 3% de warmup, semilla 0 y batch de 16 filas por actualizacion (4 por GPU), con longitud maxima de 4.096 tokens. La perdida se calcula sobre cada turno del asistente en filas multi-turno.

El dataset combina 21.335 filas expertas (walkthroughs dorados de las partidas de entrenamiento de ALFWorld, del dataset osunlp/early-experience) con 20.537 filas de reflexion generadas por el propio modelo base: para cada estado experto se propusieron acciones alternativas, se ejecutaron en el entorno y el modelo escribio 5 reflexiones con el prompt del articulo (seccion 4.3); se conservo la primera reflexion completa, sin palabras prohibidas y que llevaba al mismo modelo a la accion experta. El checkpoint publicado corresponde a la actualizacion 3.500 de un schedule de 5.234 (1,34 epocas sobre 41.872 filas); no se incluye el estado del optimizer.

## Capacidades

- Generacion de texto y razonamiento paso a paso en el dominio de tareas de ALFWorld (navegacion, manipulacion de objetos, transformaciones como calentar o limpiar objetos).
- Planificacion de acciones multi-paso en entornos textuales con observaciones y comandos.
- Formato de agente interactivo: el modelo emite comandos de accion que se ejecutan en el entorno y recibe observaciones.
- Reflexion sobre resultados de acciones alternativas (capacidad inducida por los datos de entrenamiento).
- Capacidad de seguir instrucciones heredada de Llama-3.2-3B-Instruct.
- Soporte de tool calling: no documentado en la model card.
- Capacidades multilingues: no documentadas; el entrenamiento es en ingles (ALFWorld).
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en aprendizaje de agentes: reproducir o extender el metodo "Agent Learning via Early Experience" usando este checkpoint como punto de partida para experimentos de reflexion y datos sinteticos.
- Evaluacion de agentes en entornos textuales: banco de pruebas para comparar politicas de agente en ALFWorld con una linea base de 75,8% de exito en valid_seen.
- Generacion de trayectorias sinteticas: usar el modelo para producir rollouts y reflexiones que alimenten pipelines de entrenamiento de agentes mas grandes.
- Estudio de mezcla de datos expertos y autogenerados: analizar el efecto de las filas de reflexion frente a las filas expertas en la tasa de exito.
- Destilacion hacia modelos menores: dado su tamano de 3.600 millones de parametros, sirve como profesor para destilar politicas de agente en modelos mas pequenos desplegables en consumer GPU.
- Prototipado de asistentes de tareas domesticas simuladas: entorno de bajo coste para validar logicas de planificacion antes de pasar a entornos reales o simuladores 3D.

## Benchmarks y rendimiento

| Benchmark | Resultado | Condiciones |
|---|---|---|
| ALFWorld valid_seen (128 episodios) | 75,8% tasa de exito | maximo 50 pasos, temperatura 0,4, top-p 1,0, semillas de worker 1000+ |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible. La cifra de 75,8% es optimista porque el checkpoint se selecciono comparando sobre el mismo conjunto de test, sin validacion separada.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB de pesos mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantizacion 8-bit: alrededor de 4 GB; en 4-bit: alrededor de 2,5 GB (estimaciones teoricas, no publicadas por el autor).
- GPU recomendadas: A100 40 GB (usada en entrenamiento), H100, o cualquier GPU con al menos 10 GB para bf16.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080 y modelos con 12 GB o mas en bf16; en 4-bit cabe en GPUs de 6-8 GB.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama (previa conversion a GGUF), transformers con safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ALFWorld valid_seen | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRreal (este) | 3,6B | 4.096 (entrenamiento) | 75,8% | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3,2B | 128.000 | no disponible | llama3.2 | Hugging Face |
| osunlp/early-experience (referencia del metodo) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de resultados comparables de otros checkpoints de agente sobre ALFWorld en la informacion proporcionada; las cifras de la literatura no se incluyen para no inventar datos.

## Limitaciones y advertencias

- La tasa de exito del 75,8% es optimista: el checkpoint se selecciono sobre el mismo conjunto de test (valid_seen), sin validacion independiente.
- Modelo especializado en ALFWorld; su rendimiento fuera de ese dominio no esta evaluado y probablemente sea inferior al del modelo base.
- Entrenado solo en ingles (ALFWorld); no hay datos de capacidades multilingues.
- Riesgo de alucinacion en la generacion de comandos de accion no validos para el entorno.
- Licencia llama3.2: uso comercial sujeto a la Llama 3.2 Community License, que impone restricciones (por ejemplo, umbral de 700 millones de usuarios mensuales para ciertos usos) y obligaciones de atribucion ("Built with Llama").
- Es un artefacto de investigacion con 38 descargas y 0 likes; no hay garantias de mantenimiento ni soporte.
- El contexto de entrenamiento es de 4.096 tokens, muy inferior al nativo del base; el comportamiento con contextos mas largos no esta validado.
- No se incluye el estado del optimizer, por lo que reanudar el entrenamiento exactamente desde este punto no es posible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRreal_bs16_ILSR.3500.5234
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/osunlp/early-experience
- Articulo del metodo: Agent Learning via Early Experience (Zhang et al., arXiv 2510.08558), https://arxiv.org/abs/2510.08558
- Framework de entrenamiento (LlamaFactory): https://github.com/hiyouga/LLaMA-Factory
- Entorno ALFWorld: https://github.com/alfworld/alfworld
