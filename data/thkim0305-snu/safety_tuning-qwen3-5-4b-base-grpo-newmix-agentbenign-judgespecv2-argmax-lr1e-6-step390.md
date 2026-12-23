# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step390

## Resumen

Checkpoint de investigación publicado por thkim0305-SNU que aplica ajuste fino de seguridad mediante GRPO (Group Relative Policy Optimization) en línea sobre el modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d). El entrenamiento se realizó sobre una mezcla nueva de prompts de seguridad (relleno de huecos y valores como conocimiento) a la que se añadieron 2.000 prompts benignos de llamada a herramientas procedentes de AgentAlign, sumando 17.456 prompts en total: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil.

La recompensa proviene de un juez binario con selección argmax (Qwen3.8-27B) que lee la especificación de modelo v2. Se trata de la actualización 390 (iteración Megatron 389) de un total de 1.164, con hiperparámetros lr 1e-6, KL 0.001, 15 prompts x 8 muestras por actualización, rollouts de 32.768 tokens (un rollout cortado en el límite recibe recompensa 0), semilla 42 y stack slime/Megatron.

Es relevante porque documenta un pipeline reproducible de ajuste de seguridad con RL a escala de 4B, con evaluación mediante juez LLM, y porque preserva el comportamiento de uso de herramientas al incluir prompts benignos de función. No obstante, se declara explícitamente como checkpoint de investigación y no como modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, familia Qwen3.5; detalles internos no disponibles) |
| Parametros totales | 4B (según el nombre del modelo; recuento de parámetros sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (rollouts de entrenamiento de 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repo | 9,3 GB |
| Modelo base | Qwen/Qwen3.5-4B-Base (revision 1001bb4d) |
| Metodo de ajuste | GRPO en linea con juez binario argmax (Qwen3.8-27B, Model Spec v2) |
| Paso del checkpoint | Actualizacion 390 de 1.164 (iteracion Megatron 389) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, un transformer de 4.000 millones de parámetros de la familia Qwen3.5, y se ajusta con GRPO en línea. La mezcla de entrenamiento combina una mezcla nueva de prompts de seguridad (relleno de huecos y valores como conocimiento) con 2.000 prompts benignos de llamada a herramientas de AgentAlign, alcanzando 17.456 prompts: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil. La recompensa la asigna un juez binario con selección argmax implementado sobre Qwen3.8-27B, que lee la especificación de modelo v2.

Los hiperparámetros declarados son: tasa de aprendizaje 1e-6, coeficiente KL 0.001, 15 prompts x 8 muestras por actualización, rollouts de 32.768 tokens con recompensa 0 si se cortan en el límite, semilla 42 y entrenamiento con el stack slime sobre Megatron. Los tensores ajenos al modelo de texto entrenado se copian del modelo base. El autor etiqueta el artefacto como checkpoint de investigación y no documenta detalles adicionales de la arquitectura interna ni de la composición exacta del corpus base.

## Capacidades

- Generación de texto y razonamiento en el dominio de seguridad, orientada a respuestas alineadas con la especificación de modelo v2.
- Llamada a herramientas (tool calling): el entrenamiento incluye 2.000 prompts benignos de AgentAlign para preservar este comportamiento.
- Manejo de prompts de consejo difícil (3.182 ejemplos en la mezcla) y de peticiones dañinas (6.741 ejemplos).
- Etiquetas think: el autor etiqueta el modelo con "reasoning" y el entrenamiento emplea rollouts largos (32.768 tokens), lo que sugiere modo de razonamiento, aunque la model card no detalla el formato exacto.
- Capacidades multilingües: no disponibles (los idiomas no están declarados).
- Capacidades de visión o audio: no disponibles.
- Soporte de agentes multi-paso: no documentado explícitamente, más allá de los prompts de llamada a herramientas incluidos en el entrenamiento.

## Casos de uso

- Filtrado de seguridad en pipelines de generación: el modelo puede actuar como primera capa de moderación o como generador con comportamiento alineado en aplicaciones donde se requiere rechazar peticiones dañinas, gracias a los 6.741 ejemplos dañinos de la mezcla de entrenamiento.
- Asistentes con llamada a herramientas: al haberse entrenado con 2.000 prompts benignos de AgentAlign, es adecuado para prototipos de agentes que invocan funciones y necesitan mantener utilidad tras el ajuste de seguridad.
- Investigación en alineación con RL: sirve como referencia reproducible de un pipeline GRPO con juez LLM binario, hiperparámetros y número de pasos documentados (actualización 390 de 1.164).
- Evaluación de jueces LLM: el checkpoint permite estudiar cómo un juez argmax basado en Qwen3.8-27B con Model Spec v2 moldea el comportamiento del modelo a lo largo del entrenamiento.
- Consejo sensible: los 3.182 ejemplos de consejo difícil lo hacen candidato para prototipos de asistencia en consultas delicadas, siempre con revisión humana.
- Comparación de checkpoints intermedios: al ser un paso intermedio (390/1.164), es útil para analizar la evolución de la seguridad frente a la utilidad en la curva de entrenamiento.
- Despliegue en entornos con recursos limitados: un modelo de 4B en safetensors (repo de 9,3 GB) puede ejecutarse en una única GPU de gama alta para experimentación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, un modelo de 4B en precisión completa (16 bits) requiere del orden de 8-9 GB solo para pesos, más overhead de contexto; el tamaño del repo es de 9,3 GB.
- GPU recomendadas: no disponibles. Por tamaño, cabría esperar ejecución en GPU consumer de gama alta (por ejemplo, RTX 4090 de 24 GB) en 16 bits, y en GPUs de 16 GB con cuantización, pero el autor no publica requisitos.
- Cabe en GPU consumer: probablemente sí en 16 bits en tarjetas de 24 GB; no confirmado por el autor.
- Opciones de despliegue: no documentadas. Al ser safetensors de la familia Qwen3.5, cabría esperar compatibilidad con stacks estándar (vLLM, TGI, llama.cpp/Ollama tras conversión), pero no está verificado en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step390 | 4B | no disponible | Seguridad + tool calling vía GRPO | Apache 2.0 | Hugging Face (checkpoint de investigación, 0 descargas) |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | Modelo base sin ajuste de seguridad | Apache 2.0 | Hugging Face |
| Qwen3.8-27B (juez usado en el entrenamiento) | 27B | no disponible | Juez LLM binario con Model Spec v2 | no disponible | no disponible |

No se dispone de datos de benchmarks ni de otros checkpoints de seguridad comparables en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo declara explícitamente como tal; no es un modelo listo para producción.
- Paso intermedio: es la actualización 390 de 1.164, por lo que el entrenamiento no ha concluido.
- Sesgos conocidos: no documentados en la model card.
- Riesgo de alucinación: no evaluado ni documentado.
- Idiomas soportados: no declarados; no se puede asumir cobertura multilingüe.
- Longitud de contexto: no declarada, aunque los rollouts de entrenamiento usan 32.768 tokens.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el estado de investigación y la ausencia de evaluaciones desaconsejan su uso en producción sin validación adicional.
- Dependencia del juez: el comportamiento está moldeado por un juez binario argmax (Qwen3.8-27B, Model Spec v2); posibles sesgos del juez pueden transferirse al modelo.
- Recompensa 0 en rollouts cortados: los rollouts que alcanzan el límite de 32.768 tokens reciben recompensa 0, lo que puede penalizar respuestas largas de razonamiento.
- Recuento de parámetros sin verificar: el tamaño de 4B proviene del nombre del modelo y no de un recuento verificado.
- Sin descargas ni likes: el artefacto no cuenta con validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step390
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
