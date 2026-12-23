# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step650

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step650 es un checkpoint de investigacion publicado por el usuario thkim0305-SNU. Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) en linea sobre el modelo base Qwen/Qwen3.5-4B-Base (revision 1001bb4d), orientado a alinear el comportamiento de seguridad del modelo mediante recompensas de un juez binario.

El entrenamiento emplea una mezcla de 17.456 prompts (6.741 daninos, 7.533 benignos y 3.182 de consejo dificil), a la que se anaden 2.000 prompts de tool calling benignos procedentes de AgentAlign. La recompensa la proporciona un juez argmax binario basado en Qwen3.8-27B que lee la Model Spec v2. El checkpoint corresponde a la actualizacion 650 (iteracion Megatron 649) de un total de 1.164.

Es relevante como ejemplo de metodologia de safety tuning con RL a escala de 4B, con rollouts de 32.768 tokens y un esquema de recompensa basado en especificacion. No obstante, se declara explicitamente como checkpoint de investigacion, sin descargas ni validacion publica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, segun tags del repo); detalles no disponibles |
| Parametros totales | No disponible (el nombre indica 4B, dato no verificado) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los rollouts de entrenamiento usan 32.768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y se ajusta con GRPO en linea. La configuracion declarada incluye learning rate 1e-6, coeficiente KL de 0.001, 15 prompts por actualizacion con 8 muestras cada uno, rollouts de 32.768 tokens (un rollout truncado al limite recibe recompensa 0), semilla 42 y el framework slime sobre Megatron. El checkpoint corresponde a la actualizacion 650 de 1.164.

La recompensa proviene de un juez argmax binario (Qwen3.8-27B) que evalua las respuestas segun la Model Spec v2. La mezcla de datos combina prompts de relleno de huecos y de valores como conocimiento, mas 2.000 prompts de tool calling benignos de AgentAlign. Los tensores ajenos al modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Qwen3.5-4B-Base.
- Tool calling / function calling: el entrenamiento incluye 2.000 prompts benignos de AgentAlign, orientados a reforzar el uso correcto de herramientas.
- Comportamiento de seguridad alineado con la Model Spec v2 mediante recompensa de juez binario.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Evaluacion de metodologias de safety tuning: sirve como referencia reproducible de un pipeline GRPO con juez argmax y Model Spec v2 para comparar configuraciones de recompensa.
- Investigacion en alineacion con RL: permite estudiar el efecto del learning rate, el coeficiente KL y el numero de actualizaciones sobre el comportamiento de seguridad en un modelo de 4B.
- Analisis de trade-off seguridad-utilidad: la mezcla incluye prompts benignos y de consejo dificil, adecuada para medir si el ajuste degrada la utilidad en tareas normales.
- Estudio de tool calling seguro: los prompts de AgentAlign permiten evaluar si el modelo mantiene el uso correcto de herramientas tras el ajuste de seguridad.
- Base para ablaciones: al ser un checkpoint intermedio (650 de 1.164), permite comparar con otros pasos del mismo entrenamiento.
- Referencia para pipelines de RL con rollouts largos: el limite de 32.768 tokens y la regla de recompensa 0 al truncar son un caso de estudio de gestion de longitud en GRPO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamano del repo es de 9,3 GB en safetensors, pero el recuento de parametros no esta verificado y no se debe inferir VRAM a partir de el.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles en la informacion proporcionada (formato safetensors, compatible con frameworks estandar de inferencia de transformers, sin confirmar).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-...-step650 | No disponible (nombre indica 4B) | No disponible | apache-2.0 | Checkpoint de investigacion, 0 descargas |
| Qwen/Qwen3.5-4B-Base | No disponible | No disponible | No disponible | Modelo base del ajuste |
| Alternativas de safety tuning de 4B | No disponible | No disponible | No disponible | No se dispone de datos comparables |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Checkpoint de investigacion declarado explicitamente por el autor; no apto para produccion sin validacion adicional.
- Sin descargas ni likes: no existe evidencia publica de uso o evaluacion.
- El recuento de parametros no esta verificado; no se debe inferir tamano de pesos ni VRAM a partir de el.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Idiomas soportados: no disponibles.
- Restricciones de licencia: apache-2.0, permite uso comercial con atribucion, pero el estado de investigacion desaconseja su despliegue directo.
- El entrenamiento usa un juez binario argmax; posibles sesgos del juez pueden transferirse al modelo.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede sesgar el comportamiento en contextos largos.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeSpecV2-Argmax-lr1e-6-step650
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
