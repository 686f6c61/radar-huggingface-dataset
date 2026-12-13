# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step585

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step585 es un checkpoint de investigación publicado por el usuario thkim0305-SNU (Universidad Nacional de Seúl) que aplica ajuste fino por RL con GRPO sobre el modelo mistralai/Ministral-3-8B-Reasoning-2512, con el objetivo de mejorar el razonamiento de seguridad. El entrenamiento utiliza una recompensa binaria proporcionada por un juez Mistral-Small-4 en modo argmax, aplicada sobre una mezcla de prompts denominada "newmix".

Se trata de un checkpoint intermedio del proceso de entrenamiento: de las 1031 actualizaciones totales previstas, este artefacto corresponde a la actualización 585 (iteración 584 de Megatron). El autor lo etiqueta explícitamente como checkpoint de investigación, no como versión final. El modelo conserva la arquitectura Mistral3ForConditionalGeneration del modelo base, con 8.918.026.240 parámetros totales y un peso de repositorio de 17,9 GB en safetensors.

Su relevancia es acotada: no hay descargas ni likes, no se publican benchmarks ni idiomas soportados, y su interés principal es documental para quienes investigan técnicas de safety tuning con GRPO y recompensas basadas en LLM juez. La licencia Apache 2.0 heredada del modelo base permite uso comercial, pero la ausencia de evaluación publicada desaconseja su uso en producción sin validación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3ForConditionalGeneration (transformer multimodal con torre de visión y proyector) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo principal y `model-base-extra.safetensors` con torre de visión y proyector sin cambios) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512 y mantiene su arquitectura Mistral3ForConditionalGeneration, que incluye una torre de visión y un proyector multimodal. Según la model card, esos componentes visuales son los tensores originales del modelo base, sin modificar, y se distribuyen aparte en `model-base-extra.safetensors`. El ajuste se realizó con GRPO (Group Relative Policy Optimization) usando Megatron, con 1031 actualizaciones totales previstas y este checkpoint en la actualización 585.

Los hiperparámetros documentados son: learning rate constante de 1e-6, penalización KL de 0.001 respecto al modelo inicial, batch de 15 prompts por 8 muestras, muestreo con temperatura 1.0 y top-p 0.95. La recompensa proviene de un juez binario basado en Mistral-Small-4 en modo argmax, con un prompt específico para prompts benignos (v4); las respuestas truncadas reciben recompensa 0. Se emplea el system prompt de razonamiento del modelo base (`SYSTEM_PROMPT.txt`). El archivo `EXPORT.json` registra los detalles de la exportación.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think), heredado del modelo base Reasoning.
- Capacidades multimodales de visión, conservadas del modelo base mediante la torre de visión y el proyector sin cambios.
- Razonamiento orientado a seguridad: el ajuste GRPO busca mejorar el comportamiento del modelo ante prompts sensibles.
- Generación de código y matemáticas: capacidad esperable por herencia del modelo base, aunque no verificada en esta ficha.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en safety tuning: sirve como punto de comparación entre checkpoints intermedios (585 frente a 1031 actualizaciones) para estudiar la evolución del comportamiento de seguridad durante el entrenamiento GRPO.
- Estudio de recompensas con LLM juez: permite analizar el efecto de un juez binario Mistral-Small-4 en modo argmax sobre la política del modelo, incluyendo el tratamiento de respuestas truncadas con recompensa 0.
- Evaluación de estabilidad de GRPO: con KL de 0.001 y learning rate constante de 1e-6, es útil para medir deriva respecto al modelo inicial en distintas etapas del entrenamiento.
- Reproducción de pipelines Megatron: los hiperparámetros documentados (batch 15x8, temperatura 1.0, top-p 0.95) permiten replicar el entrenamiento en entornos de investigación.
- Análisis de preservación multimodal: al mantener intactos torre de visión y proyector, permite estudiar si el ajuste de seguridad degrada capacidades visuales del modelo base.
- Base para ajustes posteriores: al ser un checkpoint intermedio con licencia Apache 2.0, puede servir de inicialización para experimentos propios de safety tuning, siempre con validación previa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (BF16): aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, 24 GB o más.
- Cuantización a 8 bits: alrededor de 9-10 GB de pesos; a 4 bits: alrededor de 5-6 GB, aunque no se distribuyen versiones GGUF ni cuantizadas oficiales.
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en BF16 con contexto largo; RTX 4090 (24 GB) puede alojar el modelo en BF16 con contexto moderado.
- GPU de consumo: posible en RTX 4090 y, con cuantización, en GPUs de 12-16 GB, siempre que se genere la cuantización a partir de los safetensors.
- Opciones de despliegue: transformers (clase Mistral3ForConditionalGeneration, indicada en la model card); vLLM, TGI, llama.cpp u Ollama no están confirmados para esta arquitectura concreta en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (GRPO step 585) | 8,9 B | no disponible | Safety tuning con GRPO | Apache 2.0 | Hugging Face, 0 descargas |
| mistralai/Ministral-3-8B-Reasoning-2512 | 8,9 B | no disponible | Razonamiento base | Apache 2.0 (según modelo derivado) | Modelo base oficial |
| Mistral-Small-4 (juez del reward) | no disponible | no disponible | Juez binario para recompensas | no disponible | Uso interno en el pipeline |

La comparación con alternativas de la misma categoría (modelos de 8-9 B con razonamiento) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: el autor indica que es un checkpoint de investigación y que el paso 1031 sería el definitivo; no debe tratarse como versión final.
- Sin evaluación publicada: no hay benchmarks, ni datos de idiomas, ni pipeline declarado; cualquier uso en producción requiere validación propia.
- Riesgo de alucinación: inherente a los modelos de lenguaje; el ajuste GRPO con recompensa binaria no garantiza calibración factual.
- Sesgos: no documentados; el juez de recompensa (Mistral-Small-4) puede introducir sesgos en el comportamiento aprendido.
- Respuestas truncadas: durante el entrenamiento recibieron recompensa 0, lo que puede penalizar respuestas largas o con razonamiento extendido.
- Idiomas: no disponibles; no se puede asumir un rendimiento multilingüe equivalente al del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y de los datos de entrenamiento no publicados.
- Reproducibilidad: la mezcla de prompts "newmix" y el prompt benigno v4 no se detallan en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step585
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Perfil del autor: https://huggingface.co/thkim0305-SNU
- Paper de GRPO: no disponible en la información proporcionada
- Blog o demo: no disponible en la información proporcionada
