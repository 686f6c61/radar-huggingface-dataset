# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step325

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step325 es un checkpoint intermedio de ajuste fino del modelo Ministral-3-8B-Reasoning-2512 de Mistral AI, entrenado por el usuario thkim0305-SNU mediante GRPO (Group Relative Policy Optimization) para mejorar el razonamiento orientado a seguridad. El objetivo es reforzar el comportamiento del modelo ante peticiones benignas y potencialmente dañinas usando un juez binario basado en Mistral-Small-4 como funcion de recompensa.

Se trata de un checkpoint de investigacion en el paso 325 de un total previsto de 1031 actualizaciones; el autor indica explicitamente que es intermedio y que solo el paso 1031 seria el checkpoint final. El modelo conserva la arquitectura Mistral3ForConditionalGeneration del base, incluyendo la torre de vision sin modificar, y los pesos se distribuyen en formato safetensors con un total de 8.918.026.240 parametros.

Su relevancia es acotada: no es un modelo de proposito general pulido ni un lanzamiento oficial, sino un artefacto de investigacion para estudiar tecnicas de safety tuning con RL sobre modelos de razonamiento. La licencia Apache 2.0 heredada del base facilita su reutilizacion, pero su naturaleza de checkpoint intermedio lo hace inadecuado para produccion sin evaluacion adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral3ForConditionalGeneration (hereda la del base Ministral-3-8B-Reasoning-2512) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; no se publican GGUF ni otras variantes) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Hugging Face transformers); incluye `model-base-extra.safetensors` con torre de vision y proyector sin cambios |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512, un transformer multimodal de Mistral AI con torre de vision y proyector, y se ajusta con GRPO. El entrenamiento usa la mezcla de prompts "newmix", con un batch de 15 prompts por 8 muestras (120 generaciones por actualizacion), temperatura 1.0 y top-p 0.95, learning rate constante de 1e-6 y una penalizacion KL de 0.001 respecto al modelo inicial (f92c85ca). La funcion de recompensa es un juez binario basado en Mistral-Small-4 en modo argmax, con un prompt especifico para peticiones benignas (v4 benign prompt); las respuestas truncadas reciben recompensa cero.

El checkpoint corresponde a la actualizacion 325 de un total de 1031 (iteracion Megatron 324). Se aplica el system prompt de razonamiento incluido en SYSTEM_PROMPT.txt de la model card del base. La torre de vision y el proyector se mantienen congelados y se exportan aparte en `model-base-extra.safetensors`, mientras que EXPORT.json registra los detalles de la exportacion. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion detallada del dataset ni si hubo etapas adicionales de RLHF o DPO mas alla del propio GRPO.

## Capacidades

- Generacion de texto y razonamiento multi-paso heredados de Ministral-3-8B-Reasoning, con modo de razonamiento mediante etiquetas think.
- Capacidades multimodales (vision) heredadas del base, con torre de vision y proyector sin modificar.
- Comportamiento orientado a seguridad reforzado por GRPO: el modelo ha sido optimizado para responder de forma adecuada tanto a prompts benignos como a peticiones potencialmente dañinas, segun el criterio del juez binario.
- Generacion de codigo y matematicas: capacidad esperable por herencia del base, aunque no se documentan evaluaciones especificas en este checkpoint.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para este checkpoint.
- Soporte de agentes y razonamiento multi-paso: no documentado especificamente; el modo de razonamiento del base es la base para ello.
- Capacidades multilingues: no disponibles (no se declaran idiomas en la model card).
- Capacidad especial: checkpoint de investigacion para safety tuning con RL; no es un modelo final pulido.

## Casos de uso

- Investigacion en safety tuning con RL: el checkpoint sirve para estudiar la evolucion del comportamiento de seguridad a lo largo de las actualizaciones GRPO, comparando el paso 325 con el base y con el checkpoint final (paso 1031).
- Evaluacion de jueces binarios como recompensa: permite analizar como un juez basado en Mistral-Small-4 moldea las respuestas del modelo y que sesgos introduce en el ajuste.
- Experimentos de alineacion con penalizacion KL: util para medir el equilibrio entre deriva respecto al modelo inicial (KL 0.001) y mejora en seguridad.
- Base para ablaciones de hiperparametros: al fijar lr, batch, temperatura y top-p, se puede reutilizar como punto de partida para variar la mezcla de prompts o el juez.
- Analisis de respuestas truncadas: dado que las respuestas truncadas reciben recompensa cero, el checkpoint es util para estudiar el efecto de la longitud de generacion en el entrenamiento.
- Prototipado de asistentes con requisitos de seguridad: en entornos controlados, se puede desplegar para inspeccionar cualitativamente como responde ante prompts sensibles, siempre con evaluacion humana adicional.
- Estudio de la preservacion de capacidades multimodales: al mantener la torre de vision intacta, permite comprobar si el ajuste de texto afecta a tareas de vision.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16/fp16): aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: en torno a 9-10 GB de pesos, con margen adicional para contexto.
- VRAM estimada en cuantizacion de 4 bits: en torno a 5-6 GB de pesos, con margen adicional para contexto (las variantes cuantizadas no se publican en el repo y habria que generarlas).
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para despliegue en bf16 con contexto largo; RTX 4090 (24 GB) para bf16 con contexto moderado o cuantizacion.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) en bf16 con contexto limitado, y en GPUs de 12-16 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: transformers (Mistral3ForConditionalGeneration), vLLM y TGI para servir el modelo; llama.cpp y Ollama requeririan conversion previa a GGUF, no incluida en el repo.
- Latencia y throughput estimados: no disponibles; dependen del hardware, la cuantizacion y la longitud de contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning Ministral3-8B GRPO, paso 325) | 8.918.026.240 | no disponible | Safety tuning con GRPO sobre Ministral-3-8B-Reasoning | apache-2.0 | Hugging Face, checkpoint intermedio |
| mistralai/Ministral-3-8B-Reasoning-2512 (base) | ~8.9B | no disponible | Razonamiento multimodal | apache-2.0 | Hugging Face, modelo oficial |
| Mistral-Small-4 (usado como juez) | no disponible | no disponible | Modelo de Mistral AI usado como juez binario | no disponible | no disponible en esta ficha |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: el autor indica que es un checkpoint de investigacion y que solo el paso 1031 seria el final; no debe tratarse como modelo pulido.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan mitigaciones especificas en este checkpoint.
- Sesgos conocidos: no documentados en la informacion proporcionada; el ajuste con un juez binario puede introducir sesgos derivados del propio juez.
- Limitaciones de contexto e idioma: no se declaran idiomas ni longitud de contexto en la model card; hay que consultar la del modelo base.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de Ministral-3-8B-Reasoning conviene revisar los terminos del modelo base y de los datos de entrenamiento.
- Caveat de produccion: al ser un checkpoint de safety tuning con recompensa binaria, puede sobrerrechazar peticiones benignas o mostrar comportamientos inconsistentes; requiere evaluacion de seguridad y de calidad antes de cualquier despliegue.
- Respuestas truncadas: durante el entrenamiento recibieron recompensa cero, lo que puede influir en la longitud y el estilo de las respuestas.
- Repo de 17.9 GB con pesos safetensors y torre de vision separada; no se ofrecen variantes cuantizadas oficiales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step325
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Perfil del autor: https://huggingface.co/thkim0305-SNU
