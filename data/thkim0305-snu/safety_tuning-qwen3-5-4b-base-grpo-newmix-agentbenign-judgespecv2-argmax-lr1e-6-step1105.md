# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step1105

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step1105 es un checkpoint de investigación de ajuste fino de seguridad sobre Qwen/Qwen3.5-4B-Base, publicado por thkim0305-SNU. Se ha entrenado mediante GRPO (Group Relative Policy Optimization) online sobre una mezcla de 17.456 prompts de seguridad, con recompensa proporcionada por un juez binario argmax basado en Qwen3.8-27B que evalúa según el documento Model Spec v2.

El objetivo es alinear el modelo base en comportamiento seguro sin degradar su capacidad de razonamiento y su uso como agente con tool calling. La mezcla de entrenamiento combina prompts dañinos (6.741), benignos (7.533) y de consejo difícil (3.182), e incorpora 2.000 prompts de tool calling benignos de AgentAlign para evitar que el ajuste de seguridad penalice el uso legítimo de herramientas.

Es relevante porque documenta de forma muy transparente la receta completa (learning rate, KL, tamaño de rollout, número de actualizaciones, semilla y framework) y porque aborda un problema práctico: cómo aplicar seguridad en modelos pequeños de 4B sin destruir su utilidad como agente. El checkpoint corresponde a la actualización 1105 de 1164 (iteración Megatron 1104) y se distribuye con licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-4B-Base; detalles internos no disponibles) |
| Parametros totales | No disponible de forma verificada (el nombre del modelo indica 4B; el recuento de parámetros del repo no está verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible de forma explícita (los rollouts de entrenamiento usan hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se publican versiones GGUF ni cuantizadas) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (tamaño del repo: 9,3 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y se ajusta con GRPO online, un método de optimización de política con refuerzo que agrupa varias muestras por prompt y compara sus recompensas. La recompensa la otorga un juez binario argmax basado en Qwen3.8-27B que lee el Model Spec v2 y decide si la respuesta es aceptable. El entrenamiento emplea 17.456 prompts: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil, más 2.000 prompts de tool calling benignos de AgentAlign. La mezcla se describe como "gap-fill + values-as-knowledge".

Hiperparámetros publicados: learning rate 1e-6, coeficiente KL 0.001, 15 prompts x 8 muestras por actualización, rollouts de hasta 32.768 tokens (un rollout truncado en el límite recibe recompensa 0) y semilla 42. El entrenamiento se realizó con slime sobre Megatron. El checkpoint publicado es la actualización 1105 (iteración Megatron 1104) de un total de 1164. Los tensores fuera del modelo de texto entrenado se copian del modelo base. No se documentan innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.5-4B-Base.
- Tool calling y function calling, reforzados explícitamente con 2.000 prompts benignos de AgentAlign.
- Comportamiento de seguridad alineado con Model Spec v2 mediante recompensa de juez binario.
- Uso como agente en escenarios multi-paso (el entrenamiento incluye prompts de agente benignos).
- Capacidades multilingües: no disponibles en la ficha.
- Modo de razonamiento con etiquetas think: no confirmado en la información disponible.
- Visión o audio: no disponibles.

## Casos de uso

- Investigación en alineación de seguridad: el checkpoint permite reproducir y analizar el efecto de GRPO con juez binario sobre un modelo de 4B, comparando checkpoints intermedios (step 1105 frente al base) para estudiar cómo evoluciona la tasa de rechazo y la utilidad.
- Evaluación de agentes con tool calling seguro: al incluir prompts benignos de AgentAlign, sirve para medir si el ajuste de seguridad preserva la capacidad de invocar herramientas en tareas legítimas, un punto crítico en pipelines de agentes.
- Filtrado y moderación de contenido en pipelines internos: el modelo puede usarse como clasificador o generador de respuestas seguras en entornos controlados, aprovechando su alineación con Model Spec v2.
- Generación de respuestas de consejo difícil: los 3.182 prompts de consejo difícil entrenan al modelo para responder con matices en consultas sensibles, útil en asistentes de salud o soporte emocional de bajo riesgo.
- Base para experimentos de RLHF/GRPO: el checkpoint y su receta completa (lr, KL, rollouts, semilla) permiten continuar el entrenamiento o cambiar el juez para estudiar sensibilidad al reward model.
- Prototipado de asistentes conversacionales con restricciones de seguridad: al ser un modelo de 4B, puede desplegarse en hardware modesto para pruebas de concepto antes de escalar a modelos mayores.
- Benchmark de robustez frente a jailbreaks: sirve como línea base para medir ataques de prompt injection y comparar con otros checkpoints de la misma familia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El nombre del modelo indica 4B parámetros; en FP16/BF16 un modelo de 4B requiere aproximadamente 8-10 GB de VRAM incluyendo overhead, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada. Un modelo de 4B en cuantización de 4 bits podría caber en GPUs de consumo de 8-12 GB, pero no se publican versiones cuantizadas.
- Opciones de despliegue: no se documentan (no hay versiones GGUF, Ollama ni configuraciones para vLLM/TGI en la información disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO (este) | ~4B (no verificado) | No disponible | Seguridad + tool calling vía GRPO | Apache 2.0 | Hugging Face, checkpoint de investigación |
| Qwen/Qwen3.5-4B-Base | ~4B | No disponible | Modelo base sin ajuste de seguridad | Apache 2.0 | Hugging Face |
| Otros checkpoints de seguridad de 4B | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni de otros checkpoints comparables en la información proporcionada, por lo que la comparativa se limita al modelo base del que deriva.

## Limitaciones y advertencias

- Es un checkpoint de investigación (step 1105 de 1164), no una versión final; puede presentar inestabilidad o comportamientos intermedios.
- No se han publicado evaluaciones de seguridad ni de utilidad, por lo que no hay evidencia cuantitativa de que el ajuste reduzca daño sin degradar capacidades.
- Riesgo de alucinación inherente a un modelo de 4B; no se documentan mitigaciones.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Idiomas soportados no documentados; el comportamiento multilingüe es incierto.
- La recompensa depende de un juez binario argmax basado en Qwen3.8-27B, lo que puede introducir sesgos del juez y sobreajuste a su criterio.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede penalizar respuestas largas legítimas.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación sin evaluaciones publicadas se recomienda validación propia antes de producción.
- No se publican versiones cuantizadas ni configuraciones de despliegue, lo que dificulta su uso en entornos de producción con hardware limitado.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step1105
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
