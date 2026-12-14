# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step1031

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step1031 es un checkpoint de investigación publicado por el usuario thkim0305-SNU en Hugging Face. Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) del modelo base mistralai/Ministral-3-8B-Reasoning-2512, orientado a mejorar el razonamiento de seguridad (safety reasoning). El entrenamiento se realizó sobre una mezcla de prompts denominada "newmix" y utiliza como recompensa un juez binario basado en Mistral-Small-4 en modo argmax.

El checkpoint corresponde a la actualización 1031 (iteración Megatron 1030) de un proceso de optimización con learning rate constante de 1e-6, penalización KL de 0.001 respecto al modelo inicial, batch de 15 prompts por 8 muestras y muestreo con temperatura 1.0 y top-p 0.95. El autor lo etiqueta explícitamente como "research checkpoint; intermediate unless step 1031", lo que indica que su uso previsto es experimental y no de producción.

El modelo se distribuye en formato safetensors compatible con Hugging Face transformers bajo la clase Mistral3ForConditionalGeneration, con un tamaño de repositorio de 17.9 GB y licencia Apache 2.0. No cuenta con descargas ni likes en el momento de la consulta, lo que refleja su naturaleza de artefacto de investigación reciente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (Mistral3ForConditionalGeneration), transformer multimodal con torre de visión |
| Parametros totales | 8B (según el nombre del modelo base; no verificado en la información proporcionada) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model-base-extra.safetensors para torre de visión y proyector) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Ministral-3-8B-Reasoning-2512 (commit f92c85ca) y se ajusta mediante GRPO, un algoritmo de optimización de política por refuerzo que agrupa muestras por prompt para estimar ventajas relativas. El proceso acumula 1031 actualizaciones con learning rate constante de 1e-6 y una penalización KL de 0.001 frente al modelo inicial, lo que limita la deriva respecto al comportamiento original. Cada paso utiliza 15 prompts con 8 muestras por prompt, muestreando con temperatura 1.0 y top-p 0.95.

La señal de recompensa proviene de un juez binario implementado con Mistral-Small-4 en modo argmax: los prompts benignos se evalúan con el prompt benigno de la versión v4, y las respuestas truncadas reciben recompensa 0. El entrenamiento emplea el system prompt de razonamiento del modelo base (SYSTEM_PROMPT.txt). La torre de visión y el proyector permanecen sin cambios respecto al modelo base y se almacenan en model-base-extra.safetensors. El archivo EXPORT.json documenta el proceso de exportación.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento (etiquetas think) heredado del modelo base Ministral-3-8B-Reasoning.
- Razonamiento de seguridad: el ajuste GRPO está orientado a que el modelo responda de forma segura ante prompts potencialmente dañinos.
- Capacidades multimodales de visión heredadas del modelo base (torre de visión y proyector sin modificar), aunque no se detallan en la información disponible.
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el modo de razonamiento del modelo base sugiere capacidad de cadena de pensamiento.

## Casos de uso

- Investigación en alignment y safety tuning: el checkpoint sirve como referencia experimental para estudiar el efecto de GRPO con juez binario sobre el comportamiento de seguridad de un modelo de 8B, comparando la actualización 1031 frente a checkpoints intermedios.
- Evaluación de métodos de recompensa: permite analizar cómo un juez binario basado en Mistral-Small-4 en modo argmax influye en la política aprendida, incluyendo el tratamiento de respuestas truncadas con recompensa 0.
- Reproducción de experimentos de RLHF/GRPO: los hiperparámetros documentados (lr 1e-6, KL 0.001, batch 15x8, temperatura 1.0, top-p 0.95) permiten replicar el pipeline de entrenamiento en entornos de investigación.
- Estudio de deriva respecto al modelo base: la penalización KL de 0.001 hace de este checkpoint un caso útil para medir cuánto se aleja la política de seguridad del modelo original Ministral-3-8B-Reasoning.
- Análisis de robustez ante prompts benignos: el uso del prompt benigno v4 del juez permite investigar falsos positivos y comportamiento en consultas legítimas.
- Base para ajustes posteriores: al mantener intacta la torre de visión y el proyector, el checkpoint puede reutilizarse como punto de partida para experimentos multimodales de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 17.9 GB, lo que incluye pesos en safetensors; no se debe inferir el tamaño exacto de pesos a partir del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en consumer GPU: no disponible; depende de la cuantización, que no está documentada.
- Opciones de despliegue: compatible con Hugging Face transformers mediante Mistral3ForConditionalGeneration; otras opciones (vLLM, llama.cpp, Ollama, TGI) no están confirmadas en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step1031 | 8B (según nombre del base) | no disponible | apache-2.0 | Hugging Face, 0 descargas | Checkpoint de investigación GRPO para safety reasoning |
| mistralai/Ministral-3-8B-Reasoning-2512 | 8B | no disponible | no disponible en la información | Modelo base oficial | Punto de partida del ajuste |
| Mistral-Small-4 | no disponible | no disponible | no disponible en la información | Usado como juez binario | Empleado como evaluador de recompensa, no como modelo comparable directo |

No se dispone de datos de rendimiento de ninguno de los modelos comparados en la información proporcionada, por lo que la comparativa se limita a metadatos de disponibilidad y licencia.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo describe como "research checkpoint; intermediate unless step 1031", por lo que no está pensado para uso en producción.
- Sin datos de benchmarks: no hay métricas publicadas que permitan evaluar su rendimiento real en tareas de seguridad o razonamiento.
- Sin descargas ni validación comunitaria: 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o revisión por terceros.
- Sesgos conocidos: no disponibles en la información proporcionada; hereda los sesgos del modelo base Ministral-3-8B-Reasoning-2512.
- Riesgo de alucinación: no cuantificado; el ajuste GRPO con recompensa binaria podría favorecer respuestas seguras a costa de precisión en prompts ambiguos.
- Limitaciones de contexto e idioma: no disponibles; no se documenta la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base y el juez Mistral-Small-4 pueden tener condiciones propias que deben verificarse antes de un despliegue.
- Caveat de entrenamiento: las respuestas truncadas reciben recompensa 0, lo que puede sesgar la política hacia respuestas más cortas; el juez binario argmax puede introducir ruido en la señal de recompensa.
- Torre de visión sin cambios: las capacidades multimodales no han sido específicamente ajustadas para seguridad.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step1031
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
