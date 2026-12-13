# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step650

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step650 es un checkpoint de investigacion derivado del modelo mistralai/Ministral-3-8B-Reasoning-2512, publicado por el usuario thkim0305-SNU. Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) orientado a mejorar el razonamiento de seguridad del modelo, es decir, la capacidad de razonar sobre peticiones potencialmente peligrosas y responder de forma segura. El checkpoint corresponde a la actualizacion 650 de un total previsto de 1031, por lo que es un estado intermedio del entrenamiento.

El modelo conserva la arquitectura del base: un transformer multimodal Mistral3ForConditionalGeneration de aproximadamente 8.918 millones de parametros (8,9 mil millones), con una torre de vision y un proyector que permanecen sin modificar respecto al modelo original. La licencia es Apache 2.0 y los pesos se distribuyen en formato safetensors, con un repositorio de 17,9 GB.

Su relevancia es acotada: no es un modelo de produccion, sino un artefacto de investigacion para estudiar como el RL con recompensa basada en un juez binario afecta al comportamiento de seguridad y al razonamiento del modelo base. El nombre del repositorio codifica los hiperparametros del experimento (learning rate 1e-6, KL 0.001, 15 prompts por lote, 8 muestras, juez binario, checkpoint 650).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Mistral3ForConditionalGeneration) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo principal + model-base-extra.safetensors con torre de vision y proyector sin cambios) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512 (commit f92c85ca) y mantiene su arquitectura Mistral3ForConditionalGeneration, que combina un decoder transformer de lenguaje con una torre de vision y un proyector multimodal. Durante el ajuste, la torre de vision y el proyector se mantienen congelados con los tensores originales del base, de modo que el entrenamiento afecta unicamente a la parte de lenguaje.

El entrenamiento emplea GRPO con las siguientes caracteristicas: learning rate constante de 1e-6, penalizacion KL de 0.001 respecto al modelo inicial, lotes de 15 prompts con 8 muestras por prompt, temperatura 1.0 y top-p 0.95. La recompensa la otorga un juez binario basado en Mistral-Small-4 (decision argmax), que evalua las respuestas; los prompts benignos se juzgan con el prompt benigno v4, y las respuestas truncadas reciben recompensa 0. Se utiliza el system prompt de razonamiento del modelo base (SYSTEM_PROMPT.txt). El checkpoint publicado corresponde a la actualizacion 650 de 1031 previstas, por lo que es un estado intermedio del proceso.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, heredado de Ministral-3-8B-Reasoning-2512, con etiquetas think en la salida.
- Razonamiento de seguridad: el ajuste GRPO esta orientado a que el modelo razone sobre peticiones peligrosas y produzca respuestas seguras.
- Capacidades multimodales (vision) heredadas del base, con torre de vision y proyector intactos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidad especial: modo de razonamiento (thinking) con system prompt especifico.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el checkpoint permite estudiar como evoluciona la tasa de respuestas seguras a lo largo del entrenamiento GRPO comparando distintos pasos (por ejemplo, 650 frente a 1031).
- Evaluacion de jueces automaticos: sirve para analizar el efecto de un juez binario basado en Mistral-Small-4 sobre el comportamiento del modelo ajustado, midiendo la correlacion entre recompensa del juez y evaluaciones humanas.
- Estudios de deriva respecto al modelo base: la penalizacion KL de 0.001 permite medir cuanto se aleja el modelo ajustado del Ministral-3-8B-Reasoning original en tareas generales.
- Analisis de razonamiento de seguridad: util para examinar las cadenas de razonamiento (etiquetas think) que produce el modelo ante prompts adversarios y benignos.
- Reproduccion de experimentos de RL: los hiperparametros estan codificados en el nombre del repositorio, lo que facilita replicar o variar el entrenamiento.
- Baseline para comparativas de safety tuning: sirve como referencia intermedia frente a checkpoints finales o frente a otros metodos de alineacion (DPO, RLHF).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 18 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomienda 24 GB o mas.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 9-10 GB de pesos, con overhead adicional.
- VRAM estimada en cuantizacion de 4 bits: alrededor de 5-6 GB de pesos, con overhead adicional.
- GPU recomendadas: A100 40/80 GB, H100, L40S para despliegue en BF16; RTX 4090 (24 GB) para BF16 ajustado o cuantizacion; RTX 3090/4080 para cuantizacion 8/4 bits.
- Cabe en GPU de consumo: si, en RTX 4090 en BF16 con contexto moderado, y en GPUs de 12-16 GB mediante cuantizacion.
- Opciones de despliegue: transformers (clase Mistral3ForConditionalGeneration, formato nativo del checkpoint); vLLM y TGI para servir en produccion si el soporte de la arquitectura Mistral3 esta disponible; llama.cpp/Ollama requeririan conversion a GGUF, no publicada.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-GRPO (este) | 8,9 B | no disponible | Safety tuning via GRPO, checkpoint 650/1031 | Apache 2.0 | Hugging Face, 0 descargas |
| mistralai/Ministral-3-8B-Reasoning-2512 | 8,9 B | no disponible | Razonamiento general (modelo base) | Apache 2.0 | Hugging Face |
| Mistral-Small-4 | no disponible | no disponible | Juez binario usado como recompensa | no disponible | no disponible |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Es un checkpoint intermedio (paso 650 de 1031), no el estado final del entrenamiento; su comportamiento puede no representar el resultado definitivo del experimento.
- Modelo de investigacion: el autor lo etiqueta explicitamente como research checkpoint, sin garantias de calidad para produccion.
- Sesgos conocidos: no documentados en la informacion disponible, pero hereda los del modelo base Ministral-3-8B-Reasoning-2512.
- Riesgo de alucinacion: presente, como en cualquier modelo de lenguaje de esta escala; el ajuste de seguridad no lo elimina.
- Limitaciones de contexto e idioma: no documentadas en la informacion proporcionada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero al derivar de un modelo base conviene verificar las condiciones del modelo original y de los datos de entrenamiento.
- El juez de recompensa es un modelo automatico (Mistral-Small-4); el ajuste puede sobreoptimizar frente a ese juez concreto y no reflejar necesariamente criterios humanos de seguridad.
- Las respuestas truncadas reciben recompensa 0, lo que puede sesgar el modelo hacia respuestas mas cortas.
- Repositorio con 0 descargas y 0 likes: no hay validacion de la comunidad ni informes independientes de uso.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step650
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
