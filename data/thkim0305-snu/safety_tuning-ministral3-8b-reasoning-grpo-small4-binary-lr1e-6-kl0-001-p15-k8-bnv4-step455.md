# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step455

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step455 es un checkpoint de investigacion de tipo fine-tuning sobre el modelo mistralai/Ministral-3-8B-Reasoning-2512, desarrollado por el usuario thkim0305-SNU. Se trata de un ajuste de seguridad (safety tuning) realizado mediante GRPO (Group Relative Policy Optimization) con un juez binario basado en Mistral-Small-4 en modo argmax. El checkpoint corresponde a la actualizacion 455 de un total de 1031, por lo que es un estado intermedio del entrenamiento.

El modelo parte de la familia Ministral 3 de Mistral AI, una arquitectura transformer multimodal con torre de vision, y conserva intactos los tensores del codificador visual y del proyector. El objetivo del entrenamiento es reforzar el razonamiento orientado a seguridad, es decir, que el modelo razone de forma mas robusta ante peticiones potencialmente peligrosas o ambiguas, manteniendo su capacidad de razonamiento general.

Es relevante ahora porque documenta una receta concreta de safety tuning con RL (GRPO, KL 0.001 frente al modelo inicial, juez binario externo) sobre un modelo de razonamiento de 8B con licencia Apache 2.0, lo que permite reproducir y auditar el proceso. No obstante, al ser un checkpoint intermedio y con 0 descargas, debe tratarse como material de investigacion, no como un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Mistral3ForConditionalGeneration) con torre de vision y proyector |
| Parametros totales | 8.918.026.240 (8,92 B) |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers), con `model-base-extra.safetensors` para torre de vision y proyector |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Ministral-3-8B-Reasoning-2512: un transformer multimodal de tipo Mistral3ForConditionalGeneration que incluye una torre de vision y un proyector para entrada de imagenes. En este checkpoint, los tensores de vision y proyector son los del modelo base sin modificar (almacenados en `model-base-extra.safetensors`), de modo que el ajuste afecta unicamente a los pesos del modelo de lenguaje.

El entrenamiento se realizo con GRPO durante 1031 actualizaciones totales, de las cuales este checkpoint corresponde a la 455 (iteracion Megatron 454). La configuracion registrada es: learning rate constante de 1e-6, coeficiente KL de 0.001 frente al modelo inicial (f92c85ca), lotes de 15 prompts por 8 muestras, temperatura 1.0 y top-p 0.95. La recompensa proviene de un juez binario basado en Mistral-Small-4 en modo argmax, con un prompt especifico para prompts benignos (v4 benign prompt); las respuestas truncadas reciben recompensa 0. Se utiliza el system prompt de razonamiento del modelo base (SYSTEM_PROMPT.txt) y se emplea la mezcla de prompts "newmix". El export queda registrado en EXPORT.json.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades de razonamiento del modelo base Ministral-3-8B-Reasoning.
- Razonamiento orientado a seguridad: el ajuste GRPO busca mejorar la robustez ante peticiones peligrosas o ambiguas mediante razonamiento explicito.
- Procesamiento multimodal: mantiene la torre de vision y el proyector del modelo base, por lo que conserva capacidad de entrada de imagenes.
- Modo de razonamiento: utiliza el system prompt de razonamiento del modelo base (etiquetas think).
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (audio, thinking mode adicional): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en safety tuning: sirve como checkpoint intermedio para estudiar la evolucion del entrenamiento GRPO con juez binario y comparar con el checkpoint final (step 1031) y con el modelo base.
- Evaluacion de robustez ante jailbreaks: permite medir si el ajuste de seguridad reduce respuestas daninas en prompts adversariales, usando el mismo juez binario como referencia.
- Auditoria de recetas de RL: al documentarse lr, KL, tamano de lote y juez, se puede reproducir o modificar la receta y analizar el efecto de cada hiperparametro.
- Analisis de degradacion o alineacion excesiva: comparar el checkpoint con el modelo base para detectar perdida de capacidades generales (over-refusal) tras el safety tuning.
- Base para experimentos de razonamiento multimodal seguro: al conservar vision, permite estudiar seguridad en entradas de imagen ademas de texto.
- Generacion de datos sinteticos de seguridad: usar el modelo para producir razonamientos etiquetados en tareas de clasificacion de seguridad, con supervision humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; como referencia orientativa para 8,92 B parametros, en FP16 se requiere aproximadamente 18 GB de pesos, en 8 bits unos 9 GB y en 4 bits unos 5-6 GB, mas overhead de activaciones y KV cache.
- GPU recomendadas: no disponible en la informacion; por tamano, GPUs con 24 GB o mas (A100 40/80 GB, H100, L40S, RTX 4090) para FP16, y GPUs consumer de 8-16 GB para cuantizacion.
- Cabe en consumer GPU: previsiblemente si, con cuantizacion en GPUs de 8-16 GB, aunque no se ha publicado confirmacion ni pesos cuantizados.
- Opciones de despliegue: transformers (Mistral3ForConditionalGeneration segun la model card); vLLM, llama.cpp, Ollama o TGI no estan confirmados en la informacion.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary (este) | 8,92 B | no disponible | apache-2.0 | Hugging Face, 0 descargas | Checkpoint intermedio de safety tuning con GRPO |
| mistralai/Ministral-3-8B-Reasoning-2512 (base) | 8 B aprox. | no disponible | no disponible en la informacion | Hugging Face | Modelo base sin safety tuning; referencia de comparacion |
| Mistral-Small-4 (juez) | no disponible | no disponible | no disponible | no disponible | Usado como juez binario en el entrenamiento, no como modelo comparable de inferencia |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualizacion 455 de 1031; el autor indica que es un estado de investigacion y no el checkpoint final.
- Sin datos de evaluacion: no hay benchmarks ni metricas de seguridad publicadas, por lo que no se puede verificar la eficacia del tuning.
- Riesgo de over-refusal: el entrenamiento con juez binario puede aumentar los rechazos ante prompts benignos; no se ha medido.
- Riesgo de alucinacion: inherente a los modelos de razonamiento; no cuantificado en la informacion.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Idiomas: no se especifican los idiomas soportados.
- Contexto: no se indica la longitud de contexto, lo que limita la planificacion de despliegues.
- Licencia: apache-2.0 permite uso comercial, pero al derivar de Ministral-3-8B-Reasoning-2512 conviene verificar las condiciones del modelo base.
- Uso en produccion: no recomendado sin evaluacion adicional, dado que es un checkpoint de investigacion con 0 descargas y sin validacion externa.
- Dependencia del juez: la calidad del tuning esta condicionada por el juez Mistral-Small-4 y su prompt benigno v4, no auditados de forma independiente.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step455
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Paper de GRPO: no disponible en la informacion proporcionada
- Blog o demo: no disponible en la informacion proporcionada
- Repositorio de codigo: no disponible en la informacion proporcionada
