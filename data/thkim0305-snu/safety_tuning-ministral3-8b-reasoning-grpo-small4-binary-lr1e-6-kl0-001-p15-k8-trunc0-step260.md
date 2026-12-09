# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step260

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step260 es un checkpoint de investigación publicado por el usuario thkim0305-SNU en Hugging Face. Consiste en un ajuste fino mediante GRPO (Group Relative Policy Optimization) del modelo mistralai/Ministral-3-8B-Reasoning-2512, orientado a mejorar el razonamiento de seguridad (safety reasoning). El nombre del repositorio codifica la configuración exacta del entrenamiento: tasa de aprendizaje 1e-6, coeficiente KL 0.001, 15 prompts por lote con 8 muestras cada uno, sin truncamiento y el paso 260 de un total de 1031.

El modelo conserva la arquitectura Mistral3 multimodal del modelo base (clase Mistral3ForConditionalGeneration), con 8.918.026.240 parámetros totales y un tamaño de repositorio de 17,9 GB. La torre de visión y el proyector permanecen como tensores sin modificar del modelo base, por lo que el ajuste se centra en el comportamiento de razonamiento y seguridad del componente lingüístico.

Es relevante como ejemplo de aplicación de RL con recompensa basada en un juez externo (Mistral-Small-4 en modo argmax binario) para alinear un modelo de razonamiento en materia de seguridad. Se trata explícitamente de un checkpoint intermedio: el autor indica que el estado final corresponde al paso 1031, por lo que este paso 260 no debe considerarse la versión definitiva del ajuste.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 multimodal (Mistral3ForConditionalGeneration); transformer con torre de visión y proyector |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); incluye `model-base-extra.safetensors` con torre de visión y proyector sin modificar |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512, un transformer multimodal de la familia Mistral3 que combina un decodificador lingüístico con una torre de visión y un proyector. En este checkpoint, la torre de visión y el proyector se conservan como tensores del modelo base sin cambios (`model-base-extra.safetensors`), de modo que el ajuste GRPO afecta únicamente a la parte lingüística del modelo.

El entrenamiento se realizó con GRPO sobre una mezcla de prompts denominada "newmix", con un juez binario externo (Mistral-Small-4 en modo argmax) que asigna recompensa a cada respuesta. La configuración registrada es: tasa de aprendizaje constante de 1e-6, penalización KL de 0.001 respecto al modelo inicial, lotes de 15 prompts con 8 muestras por prompt, temperatura 1.0 y top-p 0.95. Las respuestas truncadas reciben recompensa 0. Se utilizó el system prompt de razonamiento del modelo base (SYSTEM_PROMPT.txt) y el proceso total consta de 1031 actualizaciones, de las cuales este checkpoint representa la actualización 260 (iteración 259 en Megatron). El archivo EXPORT.json documenta la exportación.

## Capacidades

- Razonamiento con modo de pensamiento: hereda del modelo base la capacidad de generar cadenas de razonamiento (etiquetas think) antes de la respuesta final.
- Razonamiento orientado a seguridad: el ajuste GRPO busca mejorar la calidad y la seguridad de las respuestas en escenarios sensibles.
- Procesamiento multimodal: al conservar la torre de visión y el proyector del modelo base, mantiene la capacidad de procesar entradas de imagen junto con texto.
- Generación de texto general: al derivar de un modelo de 8B de la familia Mistral, conserva las capacidades lingüísticas del modelo original.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este checkpoint.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineación de seguridad: sirve como punto de comparación intermedio para estudiar cómo evoluciona el comportamiento de seguridad a lo largo del entrenamiento GRPO (paso 260 frente al paso final 1031).
- Evaluación de recompensas con juez externo: permite reproducir y analizar el efecto de un juez binario (Mistral-Small-4 argmax) sobre el comportamiento del modelo en tareas de razonamiento.
- Análisis de estabilidad del entrenamiento RL: la configuración con KL 0.001 y lr 1e-6 permite estudiar la deriva respecto al modelo inicial y el equilibrio entre recompensa y fidelidad al base.
- Filtrado y moderación de contenido en pipelines de investigación: como modelo ajustado para razonamiento de seguridad, puede emplearse en experimentos de clasificación y respuesta segura ante prompts sensibles.
- Estudio de modelos multimodales ajustados: al mantener la torre de visión intacta, permite investigar cómo el ajuste del componente lingüístico afecta a tareas que combinan imagen y texto.
- Reproducibilidad de experimentos: el nombre del repositorio y EXPORT.json documentan hiperparámetros completos, lo que facilita replicar el ajuste sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en fp16/bf16, los 8.918.026.240 parámetros requieren aproximadamente 17,8 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica se recomienda al menos 24 GB para contexto corto.
- Cuantización: en 8 bits, aproximadamente 9 GB de pesos; en 4 bits, aproximadamente 4,5 GB, aunque no se documentan variantes cuantizadas oficiales para este checkpoint.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para fp16 con contexto moderado; GPU consumer de 16 GB solo con cuantización.
- Cabe en GPU consumer: sí, en RTX 4090/3090 (24 GB) en fp16 con contexto limitado, y en GPUs de 12-16 GB con cuantización de 4-8 bits.
- Opciones de despliegue: transformers (clase Mistral3ForConditionalGeneration, formato nativo del checkpoint); vLLM, TGI, llama.cpp u Ollama no están documentados para este checkpoint en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo de ajuste | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (paso 260) | 8,92B | no disponible | GRPO safety, juez binario | apache-2.0 | Hugging Face, 0 descargas |
| mistralai/Ministral-3-8B-Reasoning-2512 (base) | ~8B | no disponible | Modelo base de razonamiento | no disponible en la información | Hugging Face (modelo oficial) |
| Mistral-Small-4 (usado como juez) | no disponible | no disponible | Modelo juez para recompensa | no disponible en la información | Uso interno en el pipeline de entrenamiento |

La comparación con alternativas de la misma categoría (modelos de 8B ajustados para seguridad) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: el autor indica explícitamente que el estado final corresponde al paso 1031; este paso 260 no es la versión definitiva y su comportamiento de seguridad puede estar a medio converger.
- Sin datos de evaluación: no se publican benchmarks ni métricas de seguridad, por lo que no es posible verificar la eficacia del ajuste.
- Riesgo de alucinación: inherente a los modelos de razonamiento de esta escala; no se documentan mitigaciones específicas.
- Sesgos: no se documenta ningún análisis de sesgos del modelo base ni del ajuste.
- Idiomas: no se especifican los idiomas soportados; se desconoce el comportamiento multilingüe tras el ajuste.
- Restricciones de licencia: licencia apache-2.0, que permite uso comercial, pero el modelo base y el juez empleado pueden tener condiciones propias que deben verificarse por separado.
- Uso en producción: al ser un checkpoint de investigación con 0 descargas y sin validación externa, no se recomienda su despliegue en producción sin una evaluación adicional.
- Dependencia del juez: la recompensa se basa en un juez binario externo (Mistral-Small-4), lo que puede introducir sesgos del juez en el comportamiento aprendido.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step260
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
