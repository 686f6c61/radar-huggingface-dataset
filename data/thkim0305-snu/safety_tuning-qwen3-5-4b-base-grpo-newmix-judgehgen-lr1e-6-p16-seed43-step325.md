# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step325

## Resumen
Este checkpoint es un ajuste fino (safety tuning) del modelo base Qwen/Qwen3.5-4B-Base, desarrollado por thkim0305-SNU. Se ha entrenado mediante Online GRPO (Group Relative Policy Optimization) sobre una mezcla de 15.456 prompts orientada a seguridad, que incluye instrucciones dañinas, benignas y de consejo difícil, con recompensas proporcionadas por un juez Qwen3.8-27B siguiendo un prompt de evaluación H-Gen con Model Spec v2.

El problema que resuelve es mejorar el comportamiento de seguridad del modelo base sin perder capacidades generales, mediante un proceso de RL en línea con un presupuesto de 32.768 tokens por rollout y una penalización KL de 0,001. Esta ficha documenta la actualización 325 de 966, por lo que se trata de un checkpoint de investigación, no de una versión final. No se dispone de información sobre la arquitectura interna, el contexto o los idiomas del modelo base más allá de los datos disponibles.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parámetros totales | no disponible (el identificador indica un modelo base Qwen/Qwen3.5-4B-Base) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (los rollouts de entrenamiento usan hasta 32.768 tokens) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
La arquitectura del modelo base no se detalla en la información disponible; el identificador indica que deriva de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d). El ajuste se ha realizado con Online GRPO, un método de aprendizaje por refuerzo, sobre una mezcla de 15.456 prompts de seguridad que incluye 6.741 prompts dañinos, 5.533 benignos y 3.182 de consejo difícil.

Las recompensas provienen de un juez Qwen3.8-27B que aplica un prompt de evaluación H-Gen con Model Spec v2, con una escala de notas de 0 a 4 y recompensa 1 para notas 3 o 4. El entrenamiento usa una tasa de aprendizaje de 1e-6, una penalización KL de 0,001, 16 prompts con 8 muestras por actualización, rollouts de hasta 32.768 tokens (un rollout truncado en el límite recibe recompensa 0), semilla 43 y el framework slime Megatron. Este checkpoint corresponde a la actualización 325 (iteración 324 de Megatron) de un total de 966. Los tensores ajenos al modelo de texto entrenado se copian del modelo base.

## Capacidades
- Generación de texto en español y en otros idiomas no documentados explícitamente (idiomas no disponibles).
- Razonamiento y modos de pensamiento asociados al modelo base Qwen3.5, si bien no se especifican las capacidades concretas habilitadas en el checkpoint.
- Comportamiento orientado a seguridad: el ajuste busca que el modelo responda de forma segura ante prompts dañinos, benignos y de consejo difícil, según la evaluación del juez utilizado en el entrenamiento.
- No se dispone de información sobre tool calling, function calling, agentes, matemáticas, código, visión o audio en la información proporcionada.
- El checkpoint incorpora sufijo "base" en el nombre del base_model, lo que puede implicar que se trata de un modelo base sin instrucciones; no obstante, se ha ajustado para seguridad mediante RL.

## Casos de uso
- Evaluación de seguridad en investigación: el modelo sirve como checkpoint intermedio para estudiar la evolución del comportamiento seguro durante el entrenamiento GRPO con recompensas de juez.
- Clasificación y filtrado de prompts de seguridad: puede emplearse en pipelines de evaluación de datasets de prompts dañinos, benignos y de consejo difícil similares a los usados en el entrenamiento.
- Comparativa de estrategias de RLHF/GRPO: útil para contrastar tasas de aprendizaje, penalizaciones KL y configuración de rollouts en estudios de ajuste fino de seguridad.
- Análisis de comportamiento ante prompts de consejo difícil: el modelo se ha entrenado específicamente con 3.182 prompts de este tipo, por lo que puede servir en estudios de robustez de respuestas en dominios delicados.
- Prototipado de asistentes conversacionales con restricciones de seguridad: como punto de partida para entornos controlados donde se necesite un modelo de 4B manteniendo salvaguardas.
- Investigación en evaluación automática con jueces: al haber sido entrenado con un juez Qwen3.8-27B, es útil para analizar la correlación entre recompensa del juez y calidad humana en tareas de seguridad.
- No se recomienda su uso en producción comercial sin evaluación adicional, dado que se trata de un checkpoint de investigación intermedio (actualización 325 de 966).

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 9,3 GB, lo que puede orientar sobre los pesos almacenados, pero no se confirma el tamaño del modelo ni su cuantización.
- GPU recomendadas: no disponible.
- Capacidad en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible.
- Latencia y throughput: no disponible. Los rollouts de entrenamiento usan hasta 32.768 tokens, pero no se proporcionan métricas de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-... | no disponible (base 4B según nombre) | no disponible | no disponible | apache-2.0 | Hugging Face: thkim0305-SNU |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | no disponible | no disponible en la información | Hugging Face: Qwen |
| Otros modelos de seguridad de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias
- Es un checkpoint de investigación en la actualización 325 de 966, no una versión final; el comportamiento puede variar en actualizaciones posteriores.
- La recompensa del entrenamiento se define con un juez automático (Qwen3.8-27B con Model Spec v2), lo que puede introducir sesgos o preferencias propias del juez.
- No se han documentado los idiomas soportados ni la longitud de contexto del modelo base.
- No se han publicado benchmarks, por lo que no se puede verificar el rendimiento en tareas estándar.
- El tamaño del repositorio (9,3 GB) sugiere que puede incluir pesos sin cuantizar o múltiples archivos; no se detalla.
- La licencia apache-2.0 permite uso comercial, pero al ser un checkpoint de seguridad investigacional se debe evaluar antes de desplegar en producción.
- No se especifica si el modelo conserva todas las capacidades del base o si ha sufrido degradación en tareas generales tras el ajuste GRPO.
- La información sobre parámetros es "no disponible"; no se debe inferir el tamaño del modelo solo por el identificador.

## Enlaces
- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step325
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se proporcionan otros enlaces (papers, blogs, repos, demos) en la información disponible.
