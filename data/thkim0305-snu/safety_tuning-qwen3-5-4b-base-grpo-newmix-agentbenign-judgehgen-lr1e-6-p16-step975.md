# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step975

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step975 es un checkpoint de investigacion derivado de Qwen/Qwen3.5-4B-Base (revision 1001bb4d) mediante un ajuste fino con GRPO online para alineamiento de seguridad. El modelo lo publica el usuario thkim0305-SNU y se centra en reducir respuestas daninas manteniendo utilidad en prompts benignos, incluidos casos de uso con llamada a herramientas (tool calling).

El entrenamiento usa una mezcla de 17.456 prompts (6.741 daninos, 7.533 benignos y 3.182 de consejo dificil) con 2.000 prompts benignos de tool calling procedentes de AgentAlign, y una recompensa generada por un juez Qwen3.8-27B que aplica el prompt de evaluacion H-Gen con Model Spec v2 (escala 0-4; recompensa 1 si la nota es 3 o 4). El checkpoint corresponde a la actualizacion 975 de 1091.

Su relevancia es limitada a nivel practico: es un checkpoint intermedio de investigacion, con 0 descargas y 0 likes en Hugging Face, pensado para estudiar el efecto del GRPO en seguridad y uso de agentes, no para despliegue en produccion. La arquitectura del modelo base es no disponible en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: Qwen/Qwen3.5-4B-Base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la model card (los rollouts de entrenamiento usan 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura concreta del modelo base no se detalla en la informacion disponible. El ajuste se realizo con GRPO online sobre Qwen/Qwen3.5-4B-Base (revision 1001bb4d), con un learning rate de 1e-6, coeficiente KL de 0.001, 16 prompts x 8 muestras por actualizacion, rollouts de hasta 32.768 tokens (un rollout truncado por el limite recibe recompensa 0), semilla 42 y el framework slime con Megatron. El checkpoint publicado equivale a la actualizacion 975 (iteracion 974 de Megatron) de un total de 1091.

La recompensa proviene de un juez modelo Qwen3.8-27B que evalua las respuestas con el prompt H-Gen y Model Spec v2 en una escala de 0 a 4 (recompensa 1 si la nota es 3 o 4). La mezcla de datos combina prompts de seguridad ("gap-fill" y "values-as-knowledge") con 2.000 prompts benignos de tool calling de AgentAlign. Los tensores fuera del modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generacion de texto y razonamiento: el modelo hereda las capacidades del base Qwen3.5-4B-Base y se etiqueta como modelo de safety y reasoning.
- Alineamiento de seguridad: entrenado explicitamente para distinguir prompts daninos, benignos y de consejo dificil segun la taxonomia del juez H-Gen.
- Tool calling y uso de agentes: la mezcla de entrenamiento incluye 2.000 prompts benignos de llamada a herramientas de AgentAlign.
- Capacidades multilingues: no disponible.
- Modo thinking o capacidades especiales: no disponible.
- Generacion de codigo y matematicas: no disponible de forma explicita en la informacion.

## Casos de uso

- Evaluacion de investigacion en alineamiento: usar el checkpoint para medir el efecto de 975 actualizaciones de GRPO sobre las tasas de respuesta segun la escala H-Gen (0-4) frente al base, en estudios reproducibility de seguridad.
- Comparacion de tecnicas de safety tuning: servir como punto intermedio en una curva de entrenamiento (step 975 de 1091) para analizar el compromiso entre rechazo de prompts daninos y utilidad en prompts benignos.
- Estudio de agentes con tool calling seguro: los 2.000 prompts benignos de AgentAlign permiten analizar si el modelo mantiene la capacidad de llama a herramientas tras el ajuste, aunque el modelo es experimental y no apto para produccion.
- Analisis de "consejo dificil": la mezcla incluye 3.182 prompts de consejo sensible, utiles para investigar como el modelo responde a consultas delicadas sin catalogarlas como daninas.
- Benchmark interno de jueces LLM: su entrenamiento con un juez Qwen3.8-27B permite estudiar la fiabilidad de jueces basados en Model Spec v2 en tareas de seguridad.
- Reproduccion de experimentos: con los hiperparametros documentados (lr 1e-6, KL 0.001, 16x8 por paso, seed 42) se pueden replicar o extender las modificaciones en un entorno de investigacion controlado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El tamano del repo es de 9,3 GB, lo que da una referencia aproximada del peso en disco (pesos en safetensors; el repositorio incluye tambien tensores fuera del modelo de texto como optimizador o estados de entrenamiento copiados del base, segun la model card).
- VRAM estimada para inferencia: no disponible; el tamano exacto de pesos no se detalla y no se debe inferir del recuento de parametros.
- GPU recomendadas: no disponible.
- Si cabe en una GPU de consumo: no disponible (el repo de 9,3 GB sugiere pesos en bf16/fp16 de un modelo ~4B, pero no se confirma).
- Opciones de despliegue: no disponibles para este checkpoint experimental.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step975 | no disponible | no disponible | apache-2.0 | HF, 0 descargas | Checkpoint de investigacion GRPO de safety |
| Qwen/Qwen3.5-4B-Base (modelo base) | no disponible | no disponible | apache-2.0 | HF oficial | Base sin ajuste de safety |
| Modelo | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint experimental de investigacion (step 975 de 1091); la model card indica explicitamente "Research checkpoint", por lo que no esta pensado para produccion.
- 0 descargas y 0 likes en Hugging Face: no existe evidencia comunitaria de calidad ni de estabilidad.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no disponible, pero el ajuste por GRPO en seguridad puede aumentar el rechazo sobre consultas legitimas (falsos positivos) segun el equilibrio de la mezcla.
- Los rollouts truncados al limite de 32.768 tokens reciben recompensa 0, lo que puede penalizar respuestas largas y reforzar respuestas mas cortas que el modelo base; no hay datos publicados sobre este efecto.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero al ser un modelo derivado conviene revisar los terminos del modelo base y su model card.
- Idiomas soportados no documentados; no se puede garantizar el rendimiento multilingue.
- La arquitectura y el tamano exacto no estan documentados en la model card, lo que dificulta estimar requisitos de hardware.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step975
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
