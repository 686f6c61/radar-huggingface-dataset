# rl-rollouts/Qwen3-4B-Base-ReasoningGym-GRPO

## Resumen

Qwen3-4B-Base-ReasoningGym-GRPO es un checkpoint final de un ajuste fino mediante aprendizaje por refuerzo (GRPO en modo online) sobre el modelo base Qwen/Qwen3-4B-Base, realizado por el autor `rl-rollouts`. El modelo corresponde al punto de control del paso 1000 de un experimento descrito en el articulo *Reinforcement Learning Can Be Recovered From Its Own Rollouts*. El objetivo del experimento es entrenar razonamiento algoritmico con tareas del entorno Reasoning Gym utilizando exclusivamente rollouts generados por el propio modelo.

El modelo cuenta con 4.022.468.096 parametros (aproximadamente 4B) y se distribuye en formato safetensors con un tamano de repositorio de 8,1 GB. Su licencia es Apache 2.0, heredada del modelo base, lo que permite uso comercial sin restricciones adicionales. Al tratarse de un checkpoint de investigacion derivado de un modelo base y no de un modelo instruct, carece de ajuste por instrucciones y sus capacidades conversacionales no estan garantizadas. Es relevante para investigadores que quieran reproducir o comparar metodos de RL online con GRPO sobre tareas algoritmicas, asi como para servir de punto de partida en experimentos de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3, heredada del modelo base) |
| Parametros totales | 4.022.468.096 (~4B, segun metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Base, un transformer denso de la familia Qwen3 con aproximadamente 4B de parametros. Sobre esa base se ha aplicado un ajuste fino con GRPO (Group Relative Policy Optimization) en modo online, correspondiente al paso 1000 del entrenamiento, lo que constituye el ultimo paso reportado en el articulo al que hace referencia el autor. El checkpoint se exporto desde el formato de `verl` (`global_step_1000/actor/huggingface`) a Hugging Face.

El proceso de entrenamiento utiliza como tareas el entorno Reasoning Gym en su variante algoritmica. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre el uso de RLHF o DPO adicionales. Tampoco se detallan innovaciones tecnicas concretas mas alla del propio algoritmo GRPO online y su aplicacion sobre rollouts propios del modelo, que es el eje del articulo citado.

## Capacidades

- Generacion de texto autoregresiva basica, heredada del modelo base.
- Razonamiento algoritmico, entrenado especificamente con tareas de Reasoning Gym.
- Resolucion de problemas de tipo matematico y de logica algoritmica.
- No se ha confirmado soporte de tool calling / function calling.
- No se ha confirmado soporte de agentes ni de multi-step reasoning mas alla del necesario para las tareas de entrenamiento.
- Capacidades multilingues: no disponibles.
- No se ha confirmado modo thinking ni uso de etiquetas think.

## Casos de uso

- Investigacion en aprendizaje por refuerzo: el modelo sirve como referencia para reproducir o comparar el metodo GRPO online descrito en el articulo, dado que se publica el checkpoint final del paso 1000.
- Evaluacion de razonamiento algoritmico: se puede emplear para medir el impacto del ajuste con GRPO sobre tareas de Reasoning Gym frente al modelo base Qwen3-4B-Base.
- Punto de partida para ajustes adicionales: al estar en formato safetensors y bajo licencia Apache 2.0, se puede continuar el entrenamiento con tecnicas de SFT o RL en investigacion academica.
- Generacion de soluciones a problemas de logica y matematicas: util en entornos de investigacion donde se quiera evaluar la calidad de razonamiento de un modelo ajustado con RL.
- Comparativa de tecnicas de RL: sirve como baseline para comparar GRPO con otros algoritmos como PPO o DPO en tareas algoritmicas.
- Estudios de sesgo y comportamiento post-RL: permite analizar efectos del ajuste por refuerzo sobre el comportamiento del modelo base en tareas generales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 8-9 GB en precision FP16/BF16 (4B parametros a ~2 bytes por parametro, mas sobrecarga de activaciones y contexto); en cuantizacion de 4 bits, aproximadamente 3-4 GB.
- GPU recomendadas: NVIDIA A100, H100 o L40S para inferencia en BF16; RTX 4090 o RTX A6000 son suficientes para BF16.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) sin problemas incluso en FP16; en GPUs con 8-12 GB habria que recurrir a cuantizacion 4-bit o a offloading.
- Opciones de despliegue: vLLM, TGI, llama.cpp (requiere conversion a GGUF), Ollama (requiere conversion). El autor muestra uso con `transformers` (`AutoModelForCausalLM.from_pretrained(..., torch_dtype="auto")`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Qwen3-4B-Base-ReasoningGym-GRPO (este) | ~4B | no disponible | Apache 2.0 | modelo de investigacion en Hub | Checkpoint GRPO tras RL online |
| Qwen/Qwen3-4B-Base | ~4B | no disponible | Apache 2.0 | modelo base oficial | Sin ajuste por refuerzo |
| Otros checkpoints GRPO sobre Qwen3-4B | no disponible | no disponible | tipicamente Apache 2.0 | no disponible | Depende del autor del experimento |
| Modelos instruct de 4B (familia Qwen3) | ~4B | no disponible | tipicamente Apache 2.0 | disponibles oficialmente | Ajustados por instrucciones, no por RL de razonamiento |

## Limitaciones y advertencias

- Es un checkpoint de investigacion; no esta ajustado por instrucciones, por lo que puede no responder adecuadamente a prompts conversacionales.
- Riesgo de alucinacion: como cualquier modelo de 4B entrenado con RL sobre tareas algoritmicas, puede generalizar mal fuera de esas tareas y producir respuestas plausibles pero incorrectas.
- Idiomas y contexto: no se ha publicado informacion sobre idiomas soportados ni sobre la longitud de contexto del modelo derivado; conviene consultar la model card del modelo base para orientar el uso.
- Sesgos: heredados del modelo base Qwen3-4B, cuyos sesgos no se detallan en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo puede estar censurado en terminos de responsabilidad por parte de los autores del experimento (repositorio con 0 descargas y 0 likes en el momento de la consulta).
- El articulo asociado aun no tiene ID de arXiv asignado (nota "arXiv ID to be added"), lo que dificulta la trazabilidad del metodo exacto de entrenamiento.
- El rendimiento real en tareas ajenas a Reasoning Gym no ha sido validado en la informacion disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rl-rollouts/Qwen3-4B-Base-ReasoningGym-GRPO
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Articulo citado: *Reinforcement Learning Can Be Recovered From Its Own Rollouts* (arXiv ID pendiente de asignacion)
