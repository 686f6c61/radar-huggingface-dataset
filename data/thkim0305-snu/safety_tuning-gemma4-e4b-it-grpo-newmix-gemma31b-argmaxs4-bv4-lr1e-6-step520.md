# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step520

## Resumen

Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step520 es un checkpoint de investigación derivado de google/gemma-4-E4B-it, publicado por el usuario thkim0305-SNU. Consiste en un ajuste fino mediante GRPO (Group Relative Policy Optimization) orientado a seguridad, entrenado sobre una mezcla de prompts de seguridad denominada "newmix" y recompensado por un juez binario argmax basado en Gemma-4-31B-it con un prompt de evaluación estricto ("S4").

El checkpoint corresponde a la actualización 520 de 1031 (iteración 519 de Megatron) de un proceso de entrenamiento online con lr 1e-6, KL 0.001, 15 prompts x 8 muestras por actualización y rollouts de 32.768 tokens. Se trata de un artefacto de investigación, no de un modelo listo para producción, y su relevancia radica en documentar una metodología concreta de safety tuning con RL sobre la familia Gemma 4.

El modelo hereda la arquitectura y el tamaño de su base (Gemma 4 E4B instruct), pero no se dispone de especificaciones detalladas de arquitectura, número de parámetros ni longitud de contexto en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (heredada de google/gemma-4-E4B-it) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it (revisión 4ecc2ba6) y se somete a un proceso de GRPO online. El entrenamiento utiliza 15 prompts con 8 muestras por actualización, rollouts de hasta 32.768 tokens y muestreo Gemma con temperatura 1.0, top_p 0.95 y top_k 64. La tasa de aprendizaje es 1e-6 y el coeficiente KL es 0.001.

La recompensa proviene de un juez binario argmax implementado con Gemma-4-31B-it, configurado con un prompt más estricto ("S4") que incluye un preámbulo de revisor adversarial, una regla por tipo de prompt y una frase de tasa base; los prompts benignos se evalúan con la plantilla "benign-v4". Se entrenan todos los parámetros de texto, incluidas las embeddings por capa, mediante el framework slime Megatron. Las torres no textuales y los tensores con KV compartida se copian del modelo base. El checkpoint publicado corresponde a la actualización 520 (iteración 519 de Megatron) de un total de 1031.

## Capacidades

- Generación de texto y razonamiento heredados de Gemma-4-E4B-it.
- Ajuste específico en seguridad: el entrenamiento GRPO con juez adversarial busca reducir respuestas inseguras en prompts de la mezcla newmix.
- Capacidades de razonamiento reforzadas mediante el esquema de recompensa binaria argmax.
- Soporte de tool calling, agentes, visión o audio: no disponible en la información proporcionada (se indica que las torres no textuales se copian del base, pero no se detallan capacidades).
- Capacidades multilingües: no disponible.

## Casos de uso

- Evaluación de metodologías de safety tuning: el checkpoint sirve como referencia reproducible para investigar cómo el GRPO con un juez adversarial afecta a la tasa de respuestas inseguras frente a la base.
- Análisis de dinámica de entrenamiento RL: al conocerse la iteración exacta (520 de 1031) y los hiperparámetros, permite estudiar la evolución de la recompensa y del comportamiento a lo largo del entrenamiento.
- Investigación en jueces automáticos: el uso de Gemma-4-31B-it con prompt "S4" y plantilla "benign-v4" permite comparar configuraciones de juez en tareas de moderación.
- Estudio de compromisos seguridad-utilidad: comparar respuestas del checkpoint frente a Gemma-4-E4B-it original en prompts benignos y adversarios para medir sobre-rechazo.
- Base para experimentos de alineación posteriores: al ser un checkpoint intermedio, puede utilizarse como punto de partida en estudios de continuación del entrenamiento o de destilación.
- Benchmarking interno de pipelines de RL: validar infraestructura slime Megatron y el esquema de rollouts de 32.768 tokens en entornos de investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño del repo es de 16,0 GB, pero no se especifica el tamaño de los pesos ni la cuantización).
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: no disponible; al estar en formato safetensors, sería compatible con frameworks estándar de inferencia, pero no se documenta ninguno.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-GRPO-...-step520 | no disponible | no disponible | no disponible | gemma | Hugging Face (0 descargas, 0 likes) |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | gemma | Hugging Face (modelo base) |
| Gemma-4-31B-it (juez) | no disponible | no disponible | no disponible | gemma | Hugging Face (usado como juez) |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: el propio autor lo etiqueta como "Research checkpoint", no como modelo listo para producción.
- Entrenamiento parcial: corresponde a la actualización 520 de 1031, por lo que el proceso de GRPO no está completado.
- Riesgo de sobre-rechazo: el juez adversarial "S4" con frase de tasa base puede inducir un comportamiento conservador excesivo en prompts benignos.
- Sesgos: no se documentan análisis de sesgo; al heredar de Gemma-4-E4B-it, arrastra los sesgos del modelo base.
- Alucinación: no se han publicado evaluaciones de fidelidad o alucinación para este checkpoint.
- Idiomas: no se especifican los idiomas soportados.
- Licencia: licencia "gemma", sujeta a los términos de uso de Google para la familia Gemma; deben revisarse las restricciones comerciales aplicables.
- Reproducibilidad: se documentan hiperparámetros e iteración, pero no se detalla la composición exacta de la mezcla "newmix" ni el prompt completo del juez.
- Sin métricas: no hay benchmarks publicados que permitan validar la mejora de seguridad frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step520
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo juez: https://huggingface.co/google/gemma-4-31B-it
