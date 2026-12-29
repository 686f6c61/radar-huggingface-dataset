# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step650

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step650 es un checkpoint de investigacion derivado de Qwen/Qwen3.5-4B-Base (revision 1001bb4d), publicado por el usuario thkim0305-SNU. Consiste en un ajuste fino mediante GRPO (Group Relative Policy Optimization) online orientado a una mezcla de prompts de seguridad: relleno de huecos y valores como conocimiento, con 2.000 prompts de tool calling benignos de AgentAlign anadidos.

El objetivo del ajuste es mejorar el comportamiento de seguridad y razonamiento del modelo base, penalizando las respuestas daninas y premiando las benignas mediante un juez Qwen3.8-27B que aplica el prompt de juicio H-Gen con Model Spec v2 en una escala de 0 a 4. Es relevante como evidencia experimental de como el RL con un juez grande puede modelar la alineacion en un modelo de 4B, aunque se trata de un checkpoint intermedio (update 650 de 1091) y no de un lanzamiento final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen/Qwen3.5-4B-Base, familia transformer) |
| Parametros totales | no disponible (el ID indica 4B; cifra no verificada) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (rollouts de 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revision 1001bb4d) y se somete a GRPO online sobre una mezcla de prompts de seguridad de nueva generacion (17.456 en total: 6.741 daninos, 7.533 benignos y 3.182 de consejo dificil), a la que se anaden 2.000 prompts benignos de tool calling del dataset AgentAlign. La recompensa la asigna un juez Qwen3.8-27B con el prompt de juicio H-Gen y Model Spec v2, con una escala de notas de 0 a 4 y recompensa 1 para las notas 3 o 4.

La configuracion de entrenamiento utiliza una tasa de aprendizaje de 1e-6, coeficiente de KL de 0,001, 16 prompts por actualizacion (p16) con 8 muestras cada uno (p16, 16x8), rollouts de 32.768 tokens penalizados con recompensa 0 si se cortan por longitud, semilla 42 y el framework slime sobre Megatron. El checkpoint corresponde a la actualizacion 650 (iteracion 649 de Megatron) de un total de 1091. Los tensores ajenos al modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generacion de texto y conversacion multi-turno heredada del modelo base.
- Razonamiento reforzado mediante GRPO, orientado por un juez en escala 0 a 4.
- Tool calling y function calling, con exposicion durante el entrenamiento a 2.000 prompts benignos de AgentAlign.
- Comportamiento de seguridad reforzado: reduccion de respuestas daninas y mejora del manejo de solicitudes de consejo dificil.
- Capacidad potencial de modo de razonamiento por las etiquetas think del modelo base (no confirmado en el README).
- Capacidades multilingues: no disponibles (el README no documenta idiomas).

## Casos de uso

- Evalucion de metodologias de RL para alineacion: este checkpoint es material de investigacion para comparar el efecto de la mezcla de prompts de seguridad frente al modelo base.
- Investigacion en seguridad de tool calling: el ajuste incluye prompts benignos de AgentAlign, lo que permite estudiar como el modelo evita alucinar herramientas o invocar acciones daninas.
- Generacion de respuestas a consejo dificil: el conjunto de 3.182 prompts de consejo dificil entrena el modelo para responder con matices en lugar de rechazar de forma brusca o dar consejo danino.
- Aplicacion en pipelines de agentes: al conservar el soporte de tool calling del base model, puede emplearse en prototipos de asistente con llamadas a funciones, siempre tras evaluacion adicional de seguridad.
- Investigacion sobre recompensa con juez externo: reproduce el pipeline del Qwen3.8-27B judge con H-Gen y Model Spec v2 para validar si un juez de 27B puede supervisar a un modelo de 4B en seguridad.
- Base para ajuste adicional: sirve como punto de partida para continuar el entrenamiento desde la iteracion 650 hasta el final de las 1091 iteraciones.
- Estudio de dynamic de GRPO: el checkpoint intermedio permite analizar como evoluciona la recompensa media a lo largo del entrenamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible; el repositorio pesa 9,3 GB, pero el tamano real de los pesos no se ha verificado y no se debe inferir del ID del modelo.
- GPU recomendadas: no disponible.
- Cabe en GPU consumer: no disponible; la familia base indica un modelo de ~4B, que tipicamente cabe en GPUs de 24 GB (RTX 4090) en cuantizacion, pero el README no confirma peso ni precision.
- Opciones de despliegue: no disponible; al ser safetensors, puede intentarse la carga con librerias compatibles con el base model, pero no hay documentacion al respecto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Documentacion |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step650 | no disponible (ID: 4B) | no disponible | apache-2.0 | Solo README de checkpoint intermedio |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | no disponible en esta ficha | Modelo base upstream |
| Modelos de seguridad comparables | no disponibles | no disponibles | no disponibles | No disponible |

No se dispone de informacion suficiente para comparar con alternativas concretas en la misma categoria.

## Limitaciones y advertencias

- Checkpoint de investigacion: el propio README lo etiqueta como "Research checkpoint", no apto para produccion sin evaluacion adicional.
- Checkpoint intermedio: corresponde a la actualizacion 650 de 1091, por lo que el entrenamiento no ha concluido.
- Sin benchmarks publicados: no hay evaluaciones estandar que confirmen mejoras de seguridad o calidad frente al base model.
- Riesgo de alucinacion: no cuantificado; el modelo hereda las limitaciones del base y no se documenta mitigacion.
- Sesgos: no documentados.
- Idiomas: no documentados.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero las condiciones de uso del modelo base deben revisarse antes de distribuir el modelo en produccion.
- El proceso de recompensa con juez externo puede trasladar al modelo los sesgos del juez (Qwen3.8-27B) y de la especificacion Model Spec v2.
- El modelo no se ha validado con cuantizaciones publicadas ni en formatos de inferencia mas alla de safetensors.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step650
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
