# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step845

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step845 es un checkpoint de investigación publicado por el usuario thkim0305-SNU. Se trata de un ajuste fino por RL (GRPO) del modelo mistralai/Ministral-3-8B-Reasoning-2512, orientado a mejorar el razonamiento de seguridad (safety reasoning) sobre una mezcla de prompts denominada "newmix". El entrenamiento utiliza como recompensa un juez binario basado en Mistral-Small-4 en modo argmax, con truncamiento de respuestas penalizado con recompensa cero.

El checkpoint corresponde a la actualización 845 de un total de 1031, por lo que el propio autor lo describe como un checkpoint intermedio de investigación, no como un modelo final. El modelo conserva la arquitectura Mistral3 multimodal del modelo base (Mistral3ForConditionalGeneration), con 8.918.026.240 parámetros totales y un repositorio de 17,9 GB en safetensors. La licencia es Apache 2.0, heredada del modelo base.

Su relevancia es acotada: se trata de un artefacto de investigación con cero descargas y sin pipeline declarado, útil para estudiar dinámicas de RL con GRPO aplicadas a alineamiento de seguridad, pero no pensado para despliegue en producción. No se han publicado idiomas soportados, benchmarks ni documentación adicional más allá de la model card mínima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral3 (Mistral3ForConditionalGeneration) |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (modelo principal + model-base-extra.safetensors con vision tower y projector sin cambios) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Ministral-3-8B-Reasoning-2512 (commit f92c85ca) y mantiene su arquitectura Mistral3 multimodal: un transformer de lenguaje con torre de visión y projector asociados. Según la model card, la torre de visión y el projector son los tensores originales del modelo base, sin modificar, y se distribuyen aparte en `model-base-extra.safetensors`. El ajuste se aplica, por tanto, sobre el componente de lenguaje.

El entrenamiento emplea GRPO (Group Relative Policy Optimization) con 1031 actualizaciones totales, de las cuales este checkpoint corresponde a la número 845. Los hiperparámetros declarados son: learning rate constante de 1e-06, coeficiente KL de 0.001 respecto al modelo inicial, batch de 15 prompts por 8 muestras (120 generaciones por paso), muestreo con temperatura 1.0 y top-p 0.95. La recompensa proviene de un juez binario basado en Mistral-Small-4 en modo argmax; las respuestas truncadas reciben recompensa 0. Se usa el system prompt de "thinking" del modelo base (SYSTEM_PROMPT.txt). El autor advierte que el checkpoint es intermedio salvo que se trate del paso 1031.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Ministral-3-8B-Reasoning, incluyendo modo de razonamiento con etiquetas think.
- Razonamiento de seguridad: el objetivo declarado del ajuste es mejorar el comportamiento en tareas de safety reasoning.
- Procesamiento multimodal: conserva la torre de visión y el projector del modelo base, por lo que mantiene capacidad de entrada de imágenes (aunque el ajuste se centra en texto).
- Tool calling / function calling: no documentado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para este checkpoint.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Capacidades especiales (visión, audio): visión heredada del base; audio no disponible.

## Casos de uso

- Investigación en alineamiento de seguridad: el checkpoint permite estudiar la evolución del comportamiento de seguridad a lo largo de las actualizaciones GRPO (paso 845 de 1031) comparándolo con el modelo base y con checkpoints posteriores.
- Estudio de dinámicas de recompensa con juez binario: útil para analizar cómo un juez argmax basado en Mistral-Small-4 moldea las respuestas y qué sesgos introduce en el razonamiento.
- Evaluación de robustez ante truncamiento: dado que las respuestas truncadas reciben recompensa 0, el modelo sirve para estudiar el efecto de esta penalización en la longitud y estructura de las respuestas.
- Reproducción de experimentos de RL: los hiperparámetros documentados (lr, KL, batch, temperatura, top-p) permiten reproducir o extender el entrenamiento en entornos de investigación.
- Análisis comparativo de checkpoints intermedios: al ser un punto intermedio de una trayectoria de 1031 pasos, es adecuado para trazar curvas de aprendizaje en métricas de seguridad.
- Base para experimentos de safety tuning posteriores: puede servir como punto de partida para ajustes adicionales en laboratorio, siempre con validación propia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; por el tamaño (8,9 mil millones de parámetros) se estima en torno a 18 GB en fp16/bf16, unos 9-10 GB en cuantización de 8 bits y unos 5-6 GB en 4 bits, aunque estas cifras son estimaciones y no datos publicados.
- GPU recomendadas: no documentadas por el autor. Por tamaño, cabría en A100, H100 y en GPUs consumer de gama alta con suficiente VRAM (por ejemplo, RTX 4090 de 24 GB en fp16, o GPUs de 8-12 GB con cuantización).
- Cabe en consumer GPU: probablemente sí con cuantización; no confirmado por el autor.
- Opciones de despliegue: el formato es Hugging Face transformers (Mistral3ForConditionalGeneration). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI; al ser un modelo multimodal Mistral3, la compatibilidad con estos motores no está garantizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Ministral3-8B-Reasoning-GRPO, step 845) | 8,9 B | no disponible | Apache 2.0 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| mistralai/Ministral-3-8B-Reasoning-2512 | 8,9 B (mismo base) | no disponible en la información | Apache 2.0 | Hugging Face (modelo base) | Modelo base oficial; capacidades completas documentadas por Mistral |
| Mistral-Small-4 | no disponible | no disponible | no disponible | Usado como juez en el entrenamiento | Solo referenciado como juez binario argmax, no como alternativa desplegable |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: el autor indica explícitamente que es un checkpoint de investigación e intermedio salvo que se trate del paso 1031; no debe tratarse como modelo final.
- Sin benchmarks ni evaluación publicada: no hay métricas de seguridad, calidad ni rendimiento que respalden su uso.
- Sin descargas ni validación comunitaria: cero descargas y cero likes en el momento de la ficha.
- Idiomas no declarados: se desconoce el soporte multilingüe efectivo.
- Riesgo de alucinación: inherente a los modelos de lenguaje; no cuantificado para este checkpoint.
- Sesgos: no documentados; el ajuste con un juez binario concreto puede introducir sesgos específicos del juez (Mistral-Small-4) en el comportamiento del modelo.
- Licencia Apache 2.0: permite uso comercial según los términos de la licencia, pero el estado de investigación y la falta de evaluación desaconsejan su uso en producción sin validación propia.
- Dependencia del system prompt: el entrenamiento usa un system prompt de "thinking" específico (SYSTEM_PROMPT.txt); su comportamiento fuera de ese formato no está garantizado.
- Formato multimodal: requiere cargar tensores adicionales (`model-base-extra.safetensors`) para la torre de visión; un despliegue solo con el modelo principal puede quedar incompleto.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step845
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
