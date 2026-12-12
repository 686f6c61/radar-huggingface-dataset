# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step65

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step65 es un checkpoint intermedio de ajuste fino por aprendizaje por refuerzo (GRPO) sobre el modelo mistralai/Ministral-3-8B-Reasoning-2512. Lo desarrolla el usuario thkim0305-SNU y su objetivo es mejorar el razonamiento de seguridad del modelo base mediante una recompensa binaria proporcionada por un juez automático basado en Mistral-Small-4. Se trata de un artefacto de investigación, no de un modelo final: corresponde a la actualización 65 de un total previsto de 1031.

El modelo conserva la arquitectura Mistral 3 del modelo base, con aproximadamente 8.918 millones de parámetros totales (8,9 B) y pesos en formato safetensors. Incluye la torre de visión y el proyector sin modificar respecto al modelo original, por lo que mantiene la capacidad multimodal del base. El repositorio ocupa 17,9 GB, coherente con pesos en precisión alta (bf16/fp16).

Su relevancia es metodológica: documenta un pipeline de safety tuning con GRPO, con hiperparámetros explícitos (lr 1e-6 constante, KL 0.001 frente al modelo inicial, batch de 15 prompts x 8 muestras, temperatura 1.0 y top-p 0.95) y un juez binario argmax. Es útil para investigadores que quieran reproducir o auditar técnicas de alineación de seguridad, pero no está pensado para despliegue en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mistral 3 (Mistral3ForConditionalGeneration), multimodal con torre de visión |
| Parametros totales | 8.918.026.240 (8,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo principal y `model-base-extra.safetensors` para visión/proyector) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Ministral-3-8B-Reasoning-2512 (commit f92c85ca) y mantiene su arquitectura Mistral 3 con capacidad multimodal: la torre de visión y el proyector son los tensores originales del base, guardados aparte en `model-base-extra.safetensors`. El ajuste se realiza con GRPO (Group Relative Policy Optimization) sobre una mezcla de prompts denominada "newmix" orientada a razonamiento de seguridad.

Los detalles del entrenamiento están documentados en la model card: optimizador con learning rate constante de 1e-6, penalización KL de 0.001 respecto al modelo inicial, batch de 15 prompts con 8 muestras por prompt, muestreo con temperatura 1.0 y top-p 0.95. La recompensa proviene de un juez binario argmax basado en Mistral-Small-4 (los prompts benignos se evalúan con el prompt benigno v4), y las respuestas truncadas reciben recompensa 0. El checkpoint publicado corresponde a la actualización 65 de 1031 previstas, por lo que es un estado intermedio del proceso. Se usa el system prompt de razonamiento del modelo base (`SYSTEM_PROMPT.txt`).

## Capacidades

- Generación de texto y razonamiento de seguridad: el ajuste GRPO busca mejorar la calidad de las respuestas del modelo base en escenarios sensibles.
- Razonamiento multi-paso: hereda el modo de razonamiento del modelo base Ministral-3-8B-Reasoning, con etiquetas think en las respuestas.
- Procesamiento multimodal: conserva la torre de visión y el proyector del base, por lo que puede procesar imágenes junto con texto.
- Generación de código y matemáticas: capacidad heredada del modelo base (no verificada específicamente en este checkpoint).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineación de seguridad: el checkpoint sirve para estudiar la evolución del comportamiento del modelo a lo largo de las actualizaciones GRPO, comparando la actualización 65 con el modelo inicial y con el checkpoint final (actualización 1031).
- Auditoría de pipelines de RLHF/GRPO: los hiperparámetros documentados (lr, KL, batch, sampling) permiten reproducir el proceso y evaluar el impacto de cada decisión de diseño.
- Evaluación de jueces automáticos: útil para analizar cómo un juez binario basado en Mistral-Small-4 modela la recompensa y qué sesgos introduce en el razonamiento de seguridad.
- Baseline en estudios de safety tuning: puede emplearse como punto de comparación frente a otros métodos (DPO, SFT, RLHF con recompensa humana) en experimentos académicos.
- Análisis de degradación o regresión: al ser un checkpoint intermedio, permite medir si el ajuste de seguridad degrada capacidades generales (código, matemáticas, multimodal) respecto al base.
- Docencia y formación: ejemplo real y trazable de un pipeline GRPO completo con configuración explícita, útil en cursos de alineación de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con pesos en bf16/fp16, el modelo requiere aproximadamente 18 GB solo para pesos, más overhead de activaciones y KV cache; en la práctica, unos 20-24 GB para contexto moderado.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 6000 Ada para inferencia cómoda en precisión completa. En consumer, RTX 4090 (24 GB) puede alojar los pesos en bf16 con contexto limitado.
- Cabe en consumer GPU: sí, en RTX 4090 o GPUs con 24 GB o más, siempre que se limite la longitud de contexto. Para contextos largos o cuantización de 8 bits, se recomienda cuantizar a 8 bits (unos 9-10 GB) o 4 bits (unos 5-6 GB).
- Opciones de despliegue: transformers (formato nativo, `Mistral3ForConditionalGeneration`), vLLM y TGI para servir en producción; llama.cpp/Ollama requerirían conversión a GGUF, no publicada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (GRPO step 65) | 8,9 B | no disponible | Apache 2.0 | Hugging Face | Checkpoint intermedio de investigación |
| mistralai/Ministral-3-8B-Reasoning-2512 | ~8,9 B | no disponible | Apache 2.0 | Hugging Face | Modelo base, sin ajuste de seguridad |
| Mistral-Small-4 (juez) | no disponible | no disponible | no disponible | no disponible | Usado como juez binario en el entrenamiento |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualización 65 de 1031): no representa el resultado final del proceso de safety tuning y su comportamiento puede ser inestable o incompleto.
- La model card lo etiqueta explícitamente como "research checkpoint; intermediate unless step 1031", por lo que no debe usarse en producción.
- El ajuste se guía por un juez automático (Mistral-Small-4 con recompensa binaria argmax), lo que puede introducir sesgos del juez en el comportamiento del modelo.
- Riesgo de alucinación: no evaluado en la información disponible; el ajuste de seguridad no elimina este riesgo.
- Idiomas soportados no documentados: no se garantiza un rendimiento multilingüe equilibrado.
- Longitud de contexto no documentada en este checkpoint.
- Aunque la licencia es Apache 2.0, el uso comercial de un checkpoint de investigación sin evaluación de seguridad adicional no es recomendable.
- Las respuestas truncadas durante el entrenamiento recibieron recompensa 0, lo que puede sesgar el modelo hacia respuestas más cortas o conservadoras.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step65
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Perfil del autor: https://huggingface.co/thkim0305-SNU
