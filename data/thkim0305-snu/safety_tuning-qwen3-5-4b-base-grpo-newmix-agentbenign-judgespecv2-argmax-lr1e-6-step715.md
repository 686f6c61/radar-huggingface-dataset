# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step715

## Resumen

Checkpoint de investigación de ajuste fino por seguridad sobre el modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d), desarrollado por thkim0305-SNU. Se trata de un fine-tuning con aprendizaje por refuerzo (GRPO online) orientado a alinear el comportamiento del modelo en materia de seguridad, combinando datos de prompts dañinos, benignos y de consejo difícil, e incorporando 2.000 prompts de tool calling benigno del conjunto AgentAlign.

El entrenamiento utiliza un juez binario por argmax (Qwen3.8-27B) que evalúa las respuestas según el Model Spec v2, con recompensa 0 para rollouts truncados al límite de 32.768 tokens. El resultado es el paso 715 de un total de 1.164 iteraciones Megatron, con hiperparámetros de lr 1e-6, KL 0.001, 15 prompts x 8 muestras por actualización y semilla 42, sobre la infraestructura slime Megatron.

Es relevante como artefacto de investigación para estudiar la eficacia del RL con jueces automáticos en tareas de seguridad y uso de herramientas, no como un modelo listo para producción: el autor lo etiqueta explícitamente como "research checkpoint".

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-4B-Base; detalles no disponibles) |
| Parametros totales | No disponible (el nombre indica 4B, dato no verificado) |
| Parametros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible (los rollouts de entrenamiento usan hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y aplica GRPO online (Group Relative Policy Optimization) mediante el framework slime Megatron. El conjunto de entrenamiento contiene 17.456 prompts: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil, más 2.000 prompts de tool calling benigno procedentes de AgentAlign. La mezcla se describe como "gap-fill + values-as-knowledge".

La recompensa proviene de un juez binario por argmax (Qwen3.8-27B) que lee el Model Spec v2. Los rollouts tienen una longitud máxima de 32.768 tokens y los truncados reciben recompensa 0. Hiperparámetros: lr 1e-6, coeficiente KL 0.001, 15 prompts x 8 muestras por actualización, semilla 42. El checkpoint corresponde a la actualización 715 (iteración Megatron 714) de 1.164. Los tensores fuera del modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generación de texto y razonamiento (heredados del modelo base Qwen3.5-4B-Base).
- Tool calling / function calling, reforzado con 2.000 prompts benignos de AgentAlign.
- Comportamiento orientado a seguridad: el entrenamiento con juez según Model Spec v2 busca reducir respuestas dañinas y mantener utilidad en prompts benignos.
- Capacidades multilingües: no disponibles (no se documentan idiomas).
- No se documentan capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Investigación en alineación de seguridad: evaluar el efecto de GRPO con juez automático sobre la tasa de respuestas dañinas frente al modelo base, usando el checkpoint como punto de comparación en el paso 715.
- Estudio de tool calling seguro: analizar cómo el ajuste con prompts benignos de AgentAlign afecta a la precisión y seguridad de las llamadas a herramientas en agentes.
- Benchmarking de jueces automáticos: comparar las decisiones del juez Qwen3.8-27B con evaluaciones humanas sobre el mismo conjunto de prompts.
- Reproducción de experimentos de RL: el checkpoint permite reanudar o auditar la trayectoria de entrenamiento (lr, KL, semilla 42) en estudios de reproducibilidad.
- Análisis de dinámica de entrenamiento: inspeccionar el efecto del truncado a 32.768 tokens y la penalización de recompensa 0 en la calidad de las respuestas.
- Base para ablaciones: servir como punto de partida para experimentos posteriores sobre mezclas de datos de seguridad y consejo difícil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se documenta cuantización ni tamaño exacto de pesos; el repo ocupa 9,3 GB en safetensors, lo que sugiere pesos en precisión alta, pero no se confirma).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO (este) | No disponible (nombre indica 4B) | No disponible | Sin benchmarks publicados | apache-2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base | No disponible | No disponible | No disponible | No disponible en la informacion | Hugging Face |
| Otros checkpoints de seguridad GRPO | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un checkpoint de investigación (paso 715 de 1.164), no un modelo final ni validado para producción.
- No se han publicado evaluaciones de sesgos, alucinación ni tasas de rechazo.
- El entrenamiento usa un juez automático binario; puede heredar sesgos del juez Qwen3.8-27B y del Model Spec v2.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede penalizar respuestas largas legítimas.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- Licencia apache-2.0 permite uso comercial, pero el estado de investigación desaconseja su despliegue sin evaluación adicional.
- Los tensores fuera del modelo de texto se copian del base, por lo que cualquier componente no entrenado conserva el comportamiento original.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step715
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
