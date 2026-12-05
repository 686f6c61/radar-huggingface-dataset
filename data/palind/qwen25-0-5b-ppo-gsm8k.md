# Palind/qwen25-0.5b-ppo-gsm8k

## Resumen

Palind/qwen25-0.5b-ppo-gsm8k es un ajuste fino experimental del modelo Qwen2.5-0.5B-Instruct mediante aprendizaje por refuerzo con el algoritmo PPO (Proximal Policy Optimization) sobre el conjunto de datos GSM8K de problemas aritmeticos. Lo desarrolla el usuario Palind y se publica como artefacto de investigacion y aprendizaje, no como modelo de produccion. El objetivo concreto es mejorar la capacidad de razonamiento aritmetico de un modelo muy pequeno (494 millones de parametros) ensenandole a producir la respuesta final en el formato `#### numero` que exige el parser de recompensa de GSM8K.

El modelo parte de la arquitectura Qwen2 (transformer decoder-only) con 494.032.768 parametros totales y una ventana de contexto heredada del modelo base de Qwen2.5. El entrenamiento se realizo con el framework verl, usando PPO sincrono con ventajas GAE y una recompensa basada en reglas sobre GSM8K, en una sola GPU RTX 4090D de 24 GB durante 15 epocas. El resultado reportado es un salto de 0,61% a 55,57% de precision estricta en el conjunto de test de GSM8K (1.319 ejemplos), lo que ilustra el potencial del RL para especializar modelos pequenos en una tarea concreta.

Es relevante ahora porque demuestra, con recursos de consumo, como el RL con recompensas verificables puede transformar el comportamiento de un modelo de menos de 1.000 millones de parametros en una tarea de razonamiento. No obstante, es un checkpoint unico, no reproducido de forma independiente, y sus capacidades generales pueden haberse degradado tras el entrenamiento especifico de dominio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 494.032.768 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; admite cuantizacion estandar via transformers/bitsandbytes, no verificada en la model card) |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato transformers) |

## Arquitectura y entrenamiento

La arquitectura es la del modelo base Qwen2.5-0.5B-Instruct: un transformer decoder-only denso de 494 millones de parametros, con atencion causal estandar y sin componentes MoE ni SSM. El repositorio contiene unicamente el modelo Actor fusionado en formato Hugging Face Transformers estandar; no incluye el Critic, el estado del optimizador ni el checkpoint distribuido completo del entrenamiento.

El ajuste se realizo con verl (Quickstart de PPO sobre GSM8K), usando PPO sincrono con ventajas GAE y una recompensa basada en reglas que exige la respuesta final en formato `#### numero`. Se entrenaron los parametros completos (full-parameter) durante 15 epocas sobre los 7.473 ejemplos de entrenamiento de openai/gsm8k, con batch de 256 prompts, longitud maxima de prompt de 512 tokens, longitud maxima de respuesta de 512 tokens, learning rate del Actor de 1e-6 y del Critic de 1e-5. Todo el entrenamiento cupo en una unica NVIDIA RTX 4090D de 24 GB.

La innovacion tecnica destacable no es arquitectonica sino metodologica: aplicar RL con recompensa verificable a un modelo sub-1B para forzar un formato de salida concreto y mejorar la precision aritmetica. La evaluacion se realizo con una generacion estocastica por prompt (temperatura 1.0, top-p 1.0, maximo 512 tokens nuevos) y la funcion de puntuacion `verl.utils.reward_score.gsm8k.compute_score`.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base instruct.
- Razonamiento aritmetico de varios pasos sobre problemas tipo GSM8K, con salida en formato `#### numero`.
- Generacion paso a paso (chain-of-thought) inducida por el prompt y reforzada por el entrenamiento.
- Formato de chat compatible con `apply_chat_template` de Transformers.
- Soporte de tool calling / function calling: no disponible de forma especifica en este checkpoint (el modelo base lo soporta, pero el ajuste PPO puede haber alterado este comportamiento).
- Soporte de agentes y razonamiento multi-paso: limitado; el entrenamiento se centra en una unica tarea.
- Capacidades multilingues: solo ingles declarado en la model card.
- Capacidades especiales: no dispone de modo thinking explicito, vision ni audio.

## Casos de uso

- Investigacion educativa sobre RL: servir como ejemplo reproducible de un pipeline PPO completo con verl sobre GSM8K, util para aprender a configurar recompensas basadas en reglas y ventajas GAE en un entorno de una sola GPU.
- Evaluacion de tecnicas de RL con recompensa verificable: comparar el efecto del PPO frente al modelo base en tareas aritmeticas, midiendo la precision estricta con el parser de GSM8K.
- Generacion de soluciones aritmeticas en entornos de bajo recursos: el modelo cabe en GPUs de consumo y puede resolver problemas de suma, resta, multiplicacion y division de varios pasos con el formato de salida esperado.
- Prototipado de tutores de matematicas: integrar el modelo en un chatbot que explique paso a paso problemas escolares de aritmetica, siempre con supervision humana y validacion de la respuesta.
- Benchmark de referencia para modelos pequenos: usar el checkpoint como linea base en estudios que comparen tecnicas de RL (PPO, GRPO, DPO) sobre modelos sub-1B en GSM8K.
- Pruebas de pipelines de inferencia ligeros: desplegar el modelo en vLLM o llama.cpp para medir latencia y throughput en hardware de consumo con fines de investigacion, no de produccion.

## Benchmarks y rendimiento

Evaluacion sobre los 1.319 ejemplos de test de GSM8K, una generacion estocastica por prompt (temperatura 1.0, top-p 1.0, maximo 512 tokens nuevos), segun la model card:

| Modelo | Precision estricta | Extraccion numerica flexible |
|---|---:|---:|
| Qwen2.5-0.5B-Instruct original | 0,61% (8/1319) | 24,72% (326/1319) |
| Este checkpoint PPO | 55,57% (733/1319) | 55,65% (734/1319) |

La metrica estricta exige el formato `#### numero`. La metrica flexible es un diagnostico comparativo y no una puntuacion oficial de GSM8K. Los resultados provienen de una unica ejecucion experimental y no han sido reproducidos de forma independiente. No se han publicado otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1 GB en fp16 (494 millones de parametros), en torno a 0,5 GB en int8 y 0,3 GB en int4, sin contar el overhead de activaciones y KV cache.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM; el entrenamiento reportado se realizo en una RTX 4090D de 24 GB, pero la inferencia es mucho mas ligera.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (RTX 3060, RTX 4060, RTX 4090, e incluso iGPU con suficiente memoria compartida mediante llama.cpp).
- Opciones de despliegue: transformers (referencia de la model card), vLLM, llama.cpp, Ollama y TGI, siempre que se conviertan o carguen los pesos safetensors en el formato adecuado.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada; al ser un modelo de 0,5B, la latencia deberia ser muy baja en GPU moderna, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (estricto) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Palind/qwen25-0.5b-ppo-gsm8k | 494 M | no disponible | 55,57% | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-0.5B-Instruct | 494 M | no disponible | 0,61% | Apache-2.0 | Hugging Face |
| Qwen/Qwen2.5-1.5B-Instruct | 1,5 B | no disponible | no disponible en esta ficha | Apache-2.0 | Hugging Face |

La comparativa directa mas relevante es con su propio modelo base, ya que el checkpoint PPO es una especializacion del mismo. Frente a modelos de mayor tamano de la familia Qwen2.5, la ventaja del checkpoint es el coste computacional minimo, a cambio de una especializacion estrecha en GSM8K y una posible perdida de capacidades generales. No se dispone de datos de benchmarks de los modelos alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion y aprendizaje, no un modelo de produccion, tal como advierte el autor.
- Entrenado y evaluado principalmente en problemas aritmeticos tipo GSM8K; las capacidades generales pueden degradarse tras el RL de dominio especifico.
- Los resultados son sensibles al formato del prompt, a los parametros de muestreo y al parser de recompensa; fuera de ese formato la precision puede caer drasticamente.
- La evaluacion proviene de una unica ejecucion y no ha sido reproducida de forma independiente.
- Riesgo de alucinacion: como todo modelo de lenguaje pequeno, puede generar pasos intermedios plausibles pero incorrectos, especialmente fuera de la distribucion de GSM8K.
- Sesgos conocidos: no documentados en la model card; se heredan los del modelo base Qwen2.5-0.5B-Instruct.
- Limitaciones de idioma: solo se declara ingles; el rendimiento en castellano no esta evaluado y probablemente sea deficiente.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero debe revisarse la licencia y model card del modelo base al redistribuir o usar este derivado.
- El repositorio no incluye el Critic ni el estado del optimizador, por lo que no es posible reanudar el entrenamiento tal cual desde este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/Palind/qwen25-0.5b-ppo-gsm8k
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Framework verl: https://github.com/volcengine/verl
- No se han encontrado en la informacion proporcionada papers, blogs, repos adicionales ni demos especificos de este checkpoint.
