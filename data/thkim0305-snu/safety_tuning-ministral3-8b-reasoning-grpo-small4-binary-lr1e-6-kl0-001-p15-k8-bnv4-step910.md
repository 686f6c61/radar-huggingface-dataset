# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step910

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step910 es un checkpoint de investigación derivado de mistralai/Ministral-3-8B-Reasoning-2512, afinado mediante GRPO (Group Relative Policy Optimization) para mejorar el comportamiento de seguridad y el razonamiento asociado. Lo publica el usuario thkim0305-SNU y consiste en el estado del entrenamiento tras 910 actualizaciones de un total previsto de 1031, por lo que se trata de un checkpoint intermedio y no de la versión final del experimento.

El modelo parte de una arquitectura Mistral 3 de 8B parámetros con capacidad de razonamiento (thinking) y una torre de visión heredada del modelo base, que según la model card permanece sin modificar. El objetivo del ajuste es alinear las respuestas del modelo en materia de seguridad usando una recompensa binaria proporcionada por un juez argmax basado en Mistral-Small-4, aplicada tanto a prompts dañinos como benignos.

Su relevancia es fundamentalmente metodológica: documenta un pipeline completo de safety tuning con RL (GRPO, KL de 0.001 respecto al modelo inicial, lr constante de 1e-6, 15 prompts por lote con 8 muestras cada uno) sobre un modelo de razonamiento. No obstante, al ser un checkpoint intermedio con cero descargas y sin benchmarks publicados, no debe considerarse un artefacto listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mistral 3 multimodal (Mistral3ForConditionalGeneration), con torre de visión y proyector heredados del modelo base |
| Parametros totales | 8B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (repo solo con safetensors; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers); incluye model-base-extra.safetensors con torre de visión/proyector sin cambios y EXPORT.json |

## Arquitectura y entrenamiento

El modelo conserva la arquitectura del base Ministral-3-8B-Reasoning-2512: un transformer Mistral 3 con capacidades de razonamiento y un componente multimodal de visión que, según la model card, no se ha modificado durante el ajuste (los tensores de la torre de visión y el proyector se exportan aparte en model-base-extra.safetensors). El entrenamiento se realiza con GRPO sobre una mezcla de prompts denominada "newmix", con un system prompt de razonamiento (SYSTEM_PROMPT.txt) y muestreo a temperatura 1.0 y top-p 0.95.

Los hiperparámetros documentados son: learning rate constante de 1e-6, penalización KL de 0.001 respecto al modelo inicial, lotes de 15 prompts con 8 muestras cada uno, y una recompensa binaria emitida por un juez argmax basado en Mistral-Small-4 (los prompts benignos se juzgan con el prompt benigno v4). Las respuestas truncadas reciben recompensa cero. Este checkpoint corresponde a la actualización 910 (iteración Megatron 909) de un total de 1031, por lo que es un estado intermedio del proceso de RL.

## Capacidades

- Generación de texto y razonamiento en modo thinking, heredados del modelo base Ministral-3-8B-Reasoning-2512.
- Razonamiento orientado a seguridad: el ajuste GRPO busca mejorar la gestión de prompts dañinos y benignos según el juez binario.
- Capacidad multimodal de visión heredada del base (torre de visión y proyector sin modificar), aunque no se documenta su rendimiento tras el ajuste.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo thinking: sí, mediante el system prompt de razonamiento incluido en la model card.

## Casos de uso

- Investigación en safety tuning con RL: el checkpoint sirve para estudiar la evolución de la seguridad y el razonamiento a lo largo de las actualizaciones GRPO, comparando el estado 910 con el base y con el checkpoint final (1031).
- Reproducción de experimentos de alineación: los hiperparámetros documentados (lr, KL, tamaño de lote, configuración del juez) permiten replicar el pipeline sobre el mismo modelo base.
- Evaluación de jueces automáticos: útil para analizar cómo un juez argmax basado en Mistral-Small-4 con recompensa binaria moldea el comportamiento del modelo en prompts benignos y dañinos.
- Estudio de estabilidad del entrenamiento: al ser un checkpoint intermedio, permite inspeccionar si el modelo sufre degradación o colapso antes de la actualización final.
- Base para experimentos de razonamiento seguro: se puede partir de este estado para probar variantes de recompensa o de mezcla de prompts en entornos de investigación.
- Evaluación comparativa de checkpoints: sirve como punto de control en una curva de aprendizaje para medir la relación entre pasos de GRPO y métricas de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el tamaño del repo es de 17.9 GB en safetensors, pero no se debe inferir VRAM a partir de él ni del recuento de parámetros sin verificar.
- GPU recomendadas: no disponible en la información proporcionada.
- Viabilidad en GPU de consumo: no disponible.
- Opciones de despliegue: formato transformers (Mistral3ForConditionalGeneration); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step910 | 8B (no verificado) | no disponible | apache-2.0 | Checkpoint intermedio de investigación, 0 descargas |
| mistralai/Ministral-3-8B-Reasoning-2512 (base) | 8B | no disponible | no disponible en la información | Modelo base oficial del que deriva |
| Mistral-Small-4 (usado como juez) | no disponible | no disponible | no disponible en la información | Juez argmax del pipeline de recompensa |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 910 de 1031; la model card indica explícitamente que es un estado de investigación y no la versión final.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora en seguridad ni de preservación de capacidades.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no se documenta mitigación específica.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas y contexto: no documentados; no se puede garantizar cobertura multilingüe ni longitudes de contexto concretas.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero el estado intermedio y la falta de evaluación desaconsejan su uso en producción.
- Dependencia del juez: el comportamiento está moldeado por un juez binario basado en Mistral-Small-4, lo que puede introducir sesgos del juez en el modelo ajustado.
- Respuestas truncadas reciben recompensa cero, lo que puede penalizar respuestas largas de forma no intencionada.
- Cero descargas y cero likes: sin validación por parte de la comunidad.

## Enlaces

- [Hugging Face: thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step910](https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step910)
- [Modelo base: mistralai/Ministral-3-8B-Reasoning-2512](https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512)
