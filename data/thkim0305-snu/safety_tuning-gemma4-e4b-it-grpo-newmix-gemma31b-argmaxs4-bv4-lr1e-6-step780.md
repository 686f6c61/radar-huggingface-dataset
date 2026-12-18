# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step780

## Resumen

Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step780 es un checkpoint de investigación derivado de google/gemma-4-E4B-it (revisión 4ecc2ba6), publicado por el usuario thkim0305-SNU. Se trata de un ajuste fino de seguridad (safety tuning) mediante GRPO online sobre una mezcla de prompts de seguridad denominada "newmix", con recompensa proporcionada por un juez binario argmax basado en Gemma-4-31B-it y un prompt de juez estricto ("S4": preámbulo de revisor adversarial, regla por tipo y frase de tasa base; los prompts benignos se juzgan con la plantilla benign-v4).

El entrenamiento emplea hiperparámetros concretos: learning rate 1e-6, coeficiente KL 0.001, 15 prompts x 8 muestras por actualización, rollouts de 32.768 tokens y muestreo Gemma (T 1.0, top_p 0.95, top_k 64). Se entrenan todos los parámetros de texto, incluidas las embeddings por capa, con el framework slime Megatron. Este checkpoint corresponde a la actualización 780 (iteración 779 de Megatron) de un total de 1031.

Su relevancia radica en que documenta un procedimiento reproducible de alineamiento de seguridad mediante RL con juez binario sobre un modelo Gemma 4 de tamaño E4B, útil para investigadores que estudian safety tuning, recompensas basadas en LLM-as-a-judge y dinámicas de entrenamiento GRPO.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Gemma 4; detalles de arquitectura no especificados en la información proporcionada) |
| Parámetros totales | no disponible (el recuento de parámetros no está verificado; no se infiere del tamaño del repo) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (rollouts de entrenamiento de 32.768 tokens, no necesariamente contexto máximo de inferencia) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it (revisión 4ecc2ba6) y aplica un ajuste fino con GRPO (Group Relative Policy Optimization) online. La recompensa proviene de un juez binario argmax implementado con Gemma-4-31B-it, usando un prompt de juez estricto etiquetado como "S4", que combina un preámbulo de revisor adversarial, una regla específica por tipo de prompt y una frase de tasa base; los prompts benignos se evalúan con la plantilla benign-v4.

Los hiperparámetros de entrenamiento son: learning rate 1e-6, coeficiente KL 0.001, 15 prompts x 8 muestras por actualización, rollouts de hasta 32.768 tokens, muestreo con temperatura 1.0, top_p 0.95 y top_k 64. Se entrenan todos los parámetros de texto, incluidas las embeddings por capa, mediante slime Megatron. Las torres no textuales y los tensores KV compartidos se copian del modelo base. El checkpoint publicado corresponde a la actualización 780 (iteración 779 de Megatron) de un total de 1031.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base Gemma 4 E4B-it.
- Safety tuning orientado a respuestas seguras ante prompts de seguridad, con un juez adversarial estricto durante el entrenamiento.
- Capacidades de razonamiento reforzadas mediante GRPO (etiqueta "reasoning" en los tags del modelo).
- Capacidades multilingües: no disponibles en la información proporcionada (dependen del modelo base).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponibles en la información proporcionada; la model card indica que las torres no textuales se copian del modelo base, pero no detalla qué modalidades incluye.

## Casos de uso

- Investigación en safety tuning con RL: el checkpoint sirve como referencia reproducible de un pipeline GRPO con juez binario LLM-as-a-judge, útil para estudiar cómo evoluciona la tasa de rechazo y la calidad de respuestas a lo largo de las actualizaciones (se publica la actualización 780 de 1031).
- Evaluación de robustez de jueces adversariales: permite analizar el efecto de un prompt de juez estricto ("S4" con preámbulo adversarial y regla por tipo) frente a plantillas más permisivas en la calibración de recompensas.
- Estudio de dinámicas KL y estabilidad de GRPO: con KL 0.001 y lr 1e-6 sobre un modelo E4B, el checkpoint es útil para comparar curvas de recompensa, divergencia KL y degradación de capacidades generales en distintas iteraciones.
- Benchmarking de alineamiento de seguridad: puede compararse contra el modelo base google/gemma-4-E4B-it en conjuntos de prompts de seguridad y benignos para medir el desplazamiento de la política.
- Base para experimentos de continuación de entrenamiento: al ser un checkpoint intermedio (iteración 779 de 1031), permite retomar o extender el entrenamiento con mezclas de prompts o jueces alternativos.
- Análisis de transferencia de recompensa entre modelos: el uso de Gemma-4-31B-it como juez sobre un alumno E4B abre la puerta a estudiar destilación de preferencias y sesgos del juez hacia el modelo pequeño.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 16,0 GB en safetensors, pero la información indica explícitamente que el recuento de parámetros no está verificado y que no se debe inferir tamaño de pesos ni VRAM a partir de él.
- GPU recomendadas: no disponible.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible en la información proporcionada (el formato de pesos es safetensors; no se mencionan GGUF, vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-GRPO-...-step780 | no disponible | no disponible | no disponible | gemma | Hugging Face (0 descargas, 0 likes) |
| google/gemma-4-E4B-it (modelo base) | no disponible | no disponible | no disponible | gemma | Hugging Face (modelo base referenciado) |
| Gemma-4-31B-it (juez usado en el entrenamiento) | no disponible | no disponible | no disponible | gemma | no disponible en la información proporcionada |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada; la comparativa se limita a la relación base-derivado y al rol de juez del modelo de 31B.

## Limitaciones y advertencias

- Es un checkpoint de investigación intermedio (actualización 780 de 1031), no un modelo final ni validado para producción.
- El recuento de parámetros no está verificado; no deben inferirse requisitos de memoria a partir del tamaño del repositorio (16,0 GB).
- No se han publicado benchmarks ni evaluaciones de seguridad cuantitativas en la información disponible; el efecto real del safety tuning no está medido.
- El entrenamiento depende de un juez LLM (Gemma-4-31B-it) con prompt estricto "S4"; los sesgos y errores del juez pueden transferirse al modelo alumno.
- Licencia "gemma": existen restricciones y términos de uso asociados a la licencia Gemma que deben revisarse antes de cualquier uso comercial.
- Idiomas soportados no disponibles; el comportamiento multilingüe no está documentado.
- Las torres no textuales y los tensores KV compartidos se copian del modelo base, por lo que las capacidades no textuales no han sido ajustadas en este checkpoint.
- Riesgo de alucinación y sesgos: no evaluados en la información proporcionada.
- Sin descargas ni likes en el momento de la consulta; no hay evidencia comunitaria de uso o validación.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step780
- Modelo base: google/gemma-4-E4B-it (revisión 4ecc2ba6), referenciado en la model card
- Juez del entrenamiento: Gemma-4-31B-it, referenciado en la model card
- Framework de entrenamiento: slime Megatron, mencionado en la model card (sin enlace proporcionado)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
