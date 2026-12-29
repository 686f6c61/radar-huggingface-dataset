# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step845

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step845 es un checkpoint de investigación derivado de Qwen/Qwen3.5-4B-Base mediante ajuste fino con GRPO (Group Relative Policy Optimization) en línea, orientado al entrenamiento en seguridad. Lo publica el usuario thkim0305-SNU en Hugging Face bajo licencia Apache 2.0.

El ajuste emplea una mezcla nueva de prompts de seguridad (relleno de huecos y valores como conocimiento) con 2.000 prompts de tool calling benévolos procedentes de AgentAlign, sumando 17.456 prompts (6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil). La recompensa la asigna un juez Qwen3.8-27B con el prompt de juicio H-Gen y Model Spec v2 (nota de 0 a 4, con recompensa 1 si la nota es 3 o 4). Es relevante como ejemplo de alineación en seguridad con RL y agentes, aunque no es un modelo listo para producción: se trata del paso 845 de 1091 y el autor lo etiqueta explícitamente como research checkpoint.

Arquitectura, número de parámetros y longitud de contexto del modelo base no están publicados en la información disponible: el alcance del recuento de parámetros aparece sin verificar, por lo que no se infiere el tamaño a partir de los 9,3 GB del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5-4B-Base (familia Qwen3.5, base del ajuste); detalles internos no disponibles |
| Parametros totales | no disponible (alcance del recuento sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (rollouts de hasta 32.768 tokens en el entrenamiento) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B-Base (revision 1001bb4d) |
| Metodo de ajuste | GRPO en linea con juez Qwen3.8-27B (prompt H-Gen, Model Spec v2) |
| Paso del checkpoint | update 845 de 1091 (iteracion Megatron 844) |
| Tamano del repo | 9,3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revision 1001bb4d) y se ajusta con GRPO en línea usando el framework slime Megatron. La mezcla de entrenamiento combina 17.456 prompts: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil, a los que se añaden 2.000 prompts de tool calling benévolos de AgentAlign. La recompensa proviene de un juez Qwen3.8-27B que aplica el prompt de juicio H-Gen con Model Spec v2, con escala de notas de 0 a 4 y recompensa 1 para notas 3 o 4.

Los hiperparámetros documentados son: learning rate 1e-6, coeficiente KL de 0.001, 16 prompts por actualización con 8 muestras cada uno, rollouts de 32.768 tokens (un rollout cortado en el límite recibe recompensa 0) y semilla 42. Este es el update 845 de 1091; los tensores fuera del modelo de texto entrenado se copian del modelo base. No se documentan detalles sobre la arquitectura interna ni sobre RLHF/DPO adicionales.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Qwen3.5-4B-Base (etiqueta reasoning en el modelo).
- Tool calling: el entrenamiento incorpora 2.000 prompts de llamada a herramientas benévola de AgentAlign.
- Seguridad alineada: ajuste específico frente a prompts dañinos, benignos y de consejo difícil (etiqueta safety).
- Comportamiento de agente: orientado a escenarios de agente con herramientas (AgentAlign).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo thinking u otras capacidades especiales: no disponible.

## Casos de uso

- Evaluación de alineación en seguridad: servir como checkpoint de referencia (paso 845) para comparar el efecto de GRPO con juez H-Gen frente a otros pasos de la misma serie o al modelo base.
- Investigación sobre agentes con tool calling: analizar si el ajuste de seguridad degrada o mantiene la capacidad de llamar herramientas benévolas, dado que el entrenamiento incluye 2.000 prompts de AgentAlign.
- Filtrado o clasificación de prompts: usar el modelo como componente en pipelines de deteccion de contenido dañino o de consejo sensible, aprovechando su entrenamiento en la mezcla de 17.456 prompts.
- Experimentos de RLHF/GRPO reproducibles: replicar el proceso (learning rate 1e-6, KL 0.001, 16x8 muestras, semilla 42) como base para nuevas mezclas de seguridad.
- Punto de partida para ajustes específicos de dominio: al derivar de Qwen3.5-4B-Base con licencia Apache 2.0, permite continuar el ajuste con datos propios conservando el sesgo de seguridad aprendido.
- Evaluación de jueces automáticos: estudiar el uso de recompensas basadas en Model Spec v2 (escala 0-4) frente a otros esquemas de juicio en tareas de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamaño real de pesos no puede inferirse del recuento de parámetros sin verificar ni de los 9,3 GB del repositorio.
- GPU recomendadas: no disponible.
- Ajuste en GPU de consumo: no disponible; la información no permite confirmarlo.
- Opciones de despliegue: no disponibles; los pesos están en safetensors, por lo que sería compatible con herramientas de inferencia estándar, pero no hay documentación al respecto en esta ficha.
- Latencia y throughput: no disponibles.
- Nota: el entrenamiento usó rollouts de 32.768 tokens, lo que sugiere requisitos de memoria elevados durante el ajuste, aunque no se documentan.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Qwen3.5-4B-Base-GRPO-...) | no disponible | no disponible | Apache 2.0 | Checkpoint de investigación, update 845/1091 |
| Qwen/Qwen3.5-4B-Base | no disponible | no disponible | no disponible en la informacion | Modelo base oficial |
| Otros modelos de la serie GRPO del mismo autor | no disponible | no disponible | no disponible | No documentados |

No se dispone de datos de rendimiento ni de modelos comparables adicionales en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint de investigación (update 845 de 1091): el entrenamiento no está completado, por lo que el rendimiento puede ser subóptimo o inestable.
- El recuento de parámetros no está verificado; no se debe asumir el tamaño ni la huella de memoria a partir de la etiqueta del nombre.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al derivar de un modelo base, hereda sus sesgos.
- Idiomas soportados no documentados.
- Longitud de contexto no documentada, aunque el entrenamiento trabajó con rollouts de hasta 32.768 tokens.
- La licencia Apache 2.0 permite uso comercial, pero el autor lo clasifica como research checkpoint: se recomienda cautela en producción.
- La evaluación se basó en un juez Qwen3.8-27B con Model Spec v2; el rendimiento real con otros criterios o en otros dominios no está verificado.
- Los tensores fuera del modelo de texto entrenado se copiaron del modelo base, lo que puede introducir inconsistencias respecto a un ajuste completo.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step845
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Paper o repositorio de GRPO: no disponible
- Blog o demo: no disponible
