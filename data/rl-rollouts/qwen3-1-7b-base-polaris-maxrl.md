# rl-rollouts/Qwen3-1.7B-Base-Polaris-MaxRL

## Resumen

Qwen3-1.7B-Base-Polaris-MaxRL es un checkpoint final de politica (policy) obtenido tras 1000 pasos de aprendizaje por refuerzo online con el algoritmo MaxRL sobre el modelo base Qwen/Qwen3-1.7B-Base. Lo publica la organizacion rl-rollouts como material reproducible del articulo *Reinforcement Learning Can Be Recovered From Its Own Rollouts*, que estudia el entrenamiento con RL a partir de los propios rollouts generados por el modelo.

Con 1.720.574.976 parametros y pesos en safetensors bf16 (3,5 GB de repositorio), el modelo hereda la arquitectura transformer densa de la familia Qwen3 en su variante de 1,7B sin cabecera de instrucciones (base). Su interes es metodologico: permite inspeccionar el efecto final de MaxRL en un modelo pequeno y comparar directamente con el checkpoint base, ademas de servir como pieza para replicar el pipeline de RL con verl.

El checkpoint se genero fusionando los 16 shards FSDP de `global_step_1000/actor` mediante el `model_merger` de verl; no incluye estado del optimizador. La licencia es Apache 2.0, la misma del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (familia Qwen3, variante densa base) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16 safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (bf16, fusionados desde 16 shards FSDP con verl `model_merger`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B-Base, un transformer causal denso de 1,72B de parametros. Sobre el se aplico un ajuste fino por refuerzo online con el algoritmo MaxRL durante 1000 pasos (el ultimo paso reportado en el articulo), en el escenario denominado Qwen3-1.7B-Base / Polaris-53K. El entrenamiento se ejecuto con FSDP en 16 shards y el checkpoint final se obtuvo fusionando el actor de `global_step_1000/actor` con `model_merger` de verl, en bf16.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni detalles de la funcion de recompensa, RLHF o DPO. El articulo asociado, *Reinforcement Learning Can Be Recovered From Its Own Rollouts*, indica que el metodo se basa en recuperar el aprendizaje a partir de los rollouts del propio modelo, pero la model card no detalla hiperparametros ni innovaciones arquitectonicas adicionales. Los rollouts de esta ejecucion se publican por separado en el dataset `rl-rollouts/Qwen3-1.7B-Base-Polaris-MaxRL-rollouts`, lo que facilita reproducir o analizar el proceso.

## Capacidades

- Generacion de texto autoregresiva en ingles y otros idiomas, heredada del modelo base Qwen3-1.7B-Base (idiomas concretos no disponibles).
- Modelo base sin ajuste de instrucciones: no se garantiza seguimiento de instrucciones ni formato conversacional.
- Punto de partida para evaluar el efecto de MaxRL frente al checkpoint original de Qwen3-1.7B-Base.
- Uso como componente en pipelines de investigacion en RL (politica, referencia o baseline).
- No se declaran capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion proporcionada.
- Compatible con la API de `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`).

## Casos de uso

- Investigacion en refuerzo online: reproducir el experimento Qwen3-1.7B-Base / Polaris-53K usando este checkpoint como referencia final y compararlo con el paso 0 (modelo base).
- Estudio de estabilidad del policy: analizar los pesos fusionados en bf16 tras 1000 pasos para detectar deriva, colapso de diversidad o perdida de perplejidad respecto al modelo base.
- Analisis de rollouts: cruzar el modelo con el dataset `rl-rollouts/Qwen3-1.7B-Base-Polaris-MaxRL-rollouts` para caracterizar el comportamiento de la politica generadora y del modelo final.
- Benchmarking de algoritmos RL: servir de baseline frente a otros metodos (PPO, GRPO, DPO) aplicados sobre el mismo Qwen3-1.7B-Base en tareas de razonamiento o generacion.
- Prototipado con modelos pequenos en una sola GPU: con 1,72B parametros en bf16 cabe en GPUs de gama media y permite iterar rapido en entornos academicos o de laboratorio.
- Reajuste posterior (SFT o RL adicional): usar este checkpoint como punto de partida si se quiere estudiar el apilamiento de etapas de entrenamiento sobre un modelo ya entrenado con MaxRL.
- Evaluacion de sesgo y alucinacion en comparacion con el modelo base: al compartir arquitectura y tokenizer, cualquier diferencia es atribuible al entrenamiento RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tablas de MMLU, HumanEval, GSM8K u otras metricas, ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- VRAM estimada: aproximadamente 3,4 GB en bf16 solo para pesos (1,72B x 2 bytes); con cache KV y activaciones, entre 5 y 7 GB segun longitud de contexto.
- En cuantizacion 8 bits: aproximadamente 1,8 GB de pesos; en 4 bits (si se convierte a GGUF/AWQ, no publicado) alrededor de 1 GB.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, L4, A10); en A100/H100 sobra capacidad y se puede ejecutar con lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas consumer de gama media desde 8 GB (comprobadamente conceptual, los tests no estan en la informacion).
- Opciones de despliegue: `transformers` (clase `AutoModelForCausalLM`), vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF (no se publica GGUF en el repo).
- Latencia y throughput: no disponibles. Con un modelo de 1,7B en bf16 se espera un rendimiento alto en GPUs modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Entrenamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-1.7B-Base-Polaris-MaxRL | 1,72B | no disponible | RL online con MaxRL, 1000 pasos | apache-2.0 | Hugging Face (repo rl-rollouts, 0 descargas) |
| Qwen/Qwen3-1.7B-Base | 1,72B | no disponible | Preentrenamiento + etapa base | apache-2.0 | Hugging Face (modelo base de Qwen) |
| rl-rollouts/Qwen3-1.7B-Base-Polaris-MaxRL-rollouts | n/a (dataset de rollouts) | n/a | Rollouts del mismo run | no disponible | Hugging Face (dataset) |
| Otros checkpoints RL sobre Qwen3-1.7B-Base | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa se limita a los elementos publicados en esta ficha porque no hay otros modelos equivalentes descritos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo base sin ajuste de instrucciones: no responde necesariamente a prompts conversacionales ni sigue formatos de sistema.
- Riesgo de alucinacion propio de un transformer de 1,7B: la capacidad de conocimiento factual es limitada y las salidas pueden contener errores plausibles.
- Sesgos: no se ha publicado ninguna evaluacion de sesgo ni de toxicidad; el comportamiento en dominios sensibles puede heredar los sesgos del corpus de preentrenamiento de Qwen3.
- Idiomas: la informacion disponible no declara idiomas soportados; el rendimiento fuera de ingles y chino no esta documentado.
- Longitud de contexto: no disponible en la model card; debe consultarse la del modelo base antes de planificar tareas de contexto largo.
- Licencia Apache 2.0 permisiva, pero el modelo se distribuye con `author = TBD` y `arXiv ID to be added` en la cita: la referencia bibliografica no esta completa.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni validacion externa.
- No incluye el estado del optimizador: no sirve para reanudar el entrenamiento desde el paso 1000.
- Al ejecutarse, no aplica etiquetas think de forma automatica; el comportamiento tras MaxRL puede diferir del observado en otros formatos de generacion.
- Para produccion en entornos con requisitos de latencia o de contexto largo, conviene validar con baterias propias antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rl-rollouts/Qwen3-1.7B-Base-Polaris-MaxRL
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B-Base
- Dataset de rollouts: https://huggingface.co/datasets/rl-rollouts/Qwen3-1.7B-Base-Polaris-MaxRL-rollouts
- Articulo citado: *Reinforcement Learning Can Be Recovered From Its Own Rollouts* (autores TBD, 2027; arXiv ID pendiente de publicacion)
- Repositorio de entrenamiento referenciado en la model card: verl (proyecto de RLHF/RL para LLM), sin enlace explicito en la informacion disponible
