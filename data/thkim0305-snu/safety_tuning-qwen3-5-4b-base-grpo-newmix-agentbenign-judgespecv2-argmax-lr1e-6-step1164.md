# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step1164

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step1164 es un checkpoint de investigación publicado por el usuario thkim0305-SNU, consistente en un ajuste fino mediante GRPO (Group Relative Policy Optimization) sobre el modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d). El entrenamiento se ha realizado en línea sobre una mezcla de prompts de seguridad (gap-fill y values-as-knowledge) a la que se añadieron 2.000 prompts benignos de tool calling procedentes de AgentAlign, con un total de 17.456 prompts (6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil).

El objetivo del ajuste es mejorar el comportamiento de seguridad del modelo sin degradar su capacidad de uso de herramientas, empleando como recompensa un juez binario argmax basado en Qwen3.8-27B que aplica el Model Spec v2. El checkpoint corresponde a la iteración 1.164 de 1.164, con hiperparámetros lr 1e-6, KL 0.001, 15 prompts x 8 muestras por actualización, rollouts de 32.768 tokens y semilla 42, entrenado con slime Megatron.

Se trata de un modelo de 4B parámetros con licencia Apache 2.0, pensado para investigación en alineamiento de seguridad y razonamiento, no como un modelo de producción listo para usar. Los tensores ajenos al modelo de texto entrenado se copian del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B-Base); detalles internos no disponibles |
| Parametros totales | 4B (según el nombre del modelo base; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; los rollouts de entrenamiento usan 32.768 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y se ajusta mediante GRPO en línea con la infraestructura slime Megatron. La mezcla de entrenamiento combina prompts de seguridad de tipo gap-fill y values-as-knowledge con 2.000 prompts benignos de tool calling de AgentAlign, sumando 17.456 prompts: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil.

La señal de recompensa proviene de un juez binario argmax implementado con Qwen3.8-27B que lee y aplica el Model Spec v2. Los hiperparámetros documentados son: learning rate 1e-6, coeficiente KL 0.001, 15 prompts x 8 muestras por actualización, rollouts de hasta 32.768 tokens (un rollout truncado en el límite recibe recompensa 0) y semilla 42. El checkpoint publicado corresponde a la actualización 1.164 (iteración Megatron 1163) de 1.164. Los tensores fuera del modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.5-4B-Base.
- Uso de herramientas (tool calling / function calling), reforzado explícitamente con 2.000 prompts benignos de AgentAlign.
- Comportamiento orientado a seguridad, entrenado contra un juez que aplica el Model Spec v2.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Modo de razonamiento con etiquetas think: no se confirma en la model card, aunque el tag "reasoning" aparece en los metadatos.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Investigación en alineamiento de seguridad: el checkpoint permite estudiar el efecto de GRPO con un juez basado en Model Spec v2 sobre el equilibrio entre rechazo de peticiones dañinas y utilidad en peticiones benignas.
- Evaluación de tool calling seguro: los 2.000 prompts benignos de AgentAlign permiten medir si el ajuste de seguridad degrada la capacidad de invocar herramientas en flujos legítimos.
- Análisis de robustez ante prompts de consejo difícil: los 3.182 prompts de esta categoría sirven para estudiar cómo responde el modelo en peticiones ambiguas que no son claramente dañinas.
- Reproducción de experimentos: los hiperparámetros documentados (lr 1e-6, KL 0.001, 15x8 muestras, semilla 42, 32.768 tokens de rollout) permiten replicar o comparar el pipeline de entrenamiento.
- Estudio de jueces automáticos: el uso de Qwen3.8-27B como juez binario argmax con Model Spec v2 es un caso concreto para analizar sesgos y límites de la recompensa basada en LLM juez.
- Base para ajustes posteriores: al conservar la licencia Apache 2.0 y los tensores del modelo base, puede servir como punto de partida para experimentos de seguridad adicionales en investigación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia general para un modelo de 4B en safetensors, la inferencia en fp16 requeriría del orden de 8-10 GB, pero este dato no está confirmado por el autor.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Qwen3.5-4B-Base-GRPO...) | 4B (no verificado) | no disponible | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base (modelo base) | 4B | no disponible | no disponible en esta ficha | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo ni de otros checkpoints de seguridad comparables en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación (la model card lo califica explícitamente como "Research checkpoint"), no un modelo validado para producción.
- No se han publicado benchmarks, por lo que no hay evidencia cuantitativa de mejora en seguridad ni de posible degradación de capacidades.
- La recompensa depende de un juez automático (Qwen3.8-27B con Model Spec v2); los sesgos o errores del juez pueden trasladarse al modelo ajustado.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede penalizar respuestas largas legítimas.
- No se documentan idiomas soportados ni sesgos conocidos.
- Licencia Apache 2.0: permite uso comercial según la licencia, pero el estado de investigación del checkpoint desaconseja su despliegue directo sin evaluación previa.
- El recuento de parámetros no está verificado y no debe inferirse el tamaño de los pesos ni la VRAM a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step1164
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repos o demos) en la información disponible.
