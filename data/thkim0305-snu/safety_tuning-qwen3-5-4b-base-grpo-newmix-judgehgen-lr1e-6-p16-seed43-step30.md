# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step30

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step30 es un checkpoint de investigación publicado por el usuario thkim0305-SNU en Hugging Face. Consiste en un ajuste fino mediante GRPO (Group Relative Policy Optimization) en línea sobre el modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d), orientado a alineamiento de seguridad.

El ajuste emplea una mezcla de 15.456 prompts de seguridad (6.741 dañinos, 5.533 benignos y 3.182 de consejos difíciles) y una función de recompensa basada en un juez Qwen3.8-27B con el prompt de evaluación H-Gen y Model Spec v2, que otorga recompensa 1 cuando la nota es 3 o 4 sobre 4. El entrenamiento se realizó con slime sobre Megatron, a tasa de aprendizaje 1e-6, KL 0,001, 16 prompts x 8 muestras por actualización y rollouts de hasta 32.768 tokens.

Este checkpoint corresponde a la actualización 30 de 966 (iteración 29 de Megatron), por lo que se trata de un estado intermedio de entrenamiento y no de un modelo final. Su interés radica en documentar la metodología de safety tuning con RL y recompensa por juez LLM, más que en su rendimiento listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, heredada del modelo base); detalles internos no disponibles |
| Parametros totales | El ID del repositorio indica 4B; el conteo no está verificado en la model card |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los rollouts de entrenamiento alcanzan 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Tamano del repositorio | 9,3 GB |
| Modelo base | Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) |
| Metodo de ajuste | GRPO en línea |
| Paso de entrenamiento | Actualización 30 de 966 (iteración Megatron 29) |
| Semilla | 43 |

## Arquitectura y entrenamiento

El checkpoint deriva de Qwen/Qwen3.5-4B-Base y conserva la arquitectura del modelo base, sin modificaciones estructurales documentadas: los tensores ajenos al modelo de texto entrenado se copian del modelo base. No se detalla en la información disponible si Qwen3.5-4B-Base emplea atención estándar, atención lineal u otra variante.

El entrenamiento aplica GRPO en línea con un juez Qwen3.8-27B que evalúa las respuestas con el prompt H-Gen y Model Spec v2 en una escala de 0 a 4, asignando recompensa 1 a las notas 3 o 4. La mezcla de prompts («new safety prompt mixture», con gap-fill y values-as-knowledge) contiene 15.456 ejemplos: 6.741 dañinos, 5.533 benignos y 3.182 de consejos difíciles. Hiperparámetros: tasa de aprendizaje 1e-6, coeficiente KL 0,001, 16 prompts con 8 muestras por actualización, rollouts de 32.768 tokens (un rollout truncado por límite recibe recompensa 0), semilla 43 y stack slime/Megatron. No se documenta SFT previo, DPO ni datos de RLHF adicionales.

## Capacidades

- Generación de texto en el modelo base Qwen3.5-4B, con ajuste específico orientado a respuestas seguras.
- Comportamiento reforzado para manejar prompts dañinos, benignos y solicitudes de consejo difícil, según la mezcla de entrenamiento.
- Razonamiento de múltiples pasos en la medida en que lo soporte el modelo base y el formato de rollout de 32.768 tokens (etiquetas think: no confirmado en la información disponible).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Modo visión, audio u otras modalidades: no disponible.

## Casos de uso

- Investigación en safety tuning con RL: reproducción de la receta GRPO con recompensa basada en juez LLM para comparar configuraciones (lr, KL, tamaño del batch, semilla) en un modelo de 4B.
- Evaluación de jueces LLM: uso del checkpoint como sujeto de prueba frente al juez Qwen3.8-27B con H-Gen para medir la correlación entre recompensa y juicio humano.
- Estudios de calibración de rechazos: la mezcla incluye 5.533 prompts benignos y 3.182 de consejo difícil para analizar falsos positivos de rechazo frente a verdaderos positivos.
- Análisis de trayectorias de entrenamiento: al ser el paso 30 de 966, permite estudiar la evolución temprana de la política antes de la convergencia.
- Investigación sobre recompensa por nota discreta: la recompensa binaria (1 si nota 3-4) permite estudiar el efecto de umbrales en la alineación.
- Pruebas de seguridad en pipelines de evaluación: como modelo de referencia de 4B con licencia Apache 2.0 para pruebas internas, siempre con la advertencia de que es un checkpoint intermedio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible oficialmente. Con el tamaño de repo de 9,3 GB (que incluye pesos del modelo más estados del entrenador), la inferencia en safetensors en precisión nativa requeriría al menos el espacio equivalente a los pesos del modelo; no se especifica el tipo de precisión. No se infieren cifras de VRAM a partir del ID del repositorio.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible; no se confirma por falta de datos verificados de pesos y precisión.
- Opciones de despliegue: no disponibles en la información proporcionada (al ser safetensors, sería compatible con stack de la familia Transformers, sin confirmación del autor).
- Latencia y throughput: no disponibles.
- Nota de entrenamiento: los rollouts se generaron con ventanas de hasta 32.768 tokens, lo que da una referencia del contexto efectivo al que se enfrentó el modelo durante el ajuste.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen (este) | ~4B (ID del repo, no verificado) | no disponible | Sin benchmarks | Apache 2.0 | Hugging Face, checkpoint de investigación |
| Qwen/Qwen3.5-4B-Base (modelo base) | 4B (según ID) | no disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Qwen3.8-27B (juez del entrenamiento) | 27B | no disponible | No disponible en esta ficha | No disponible en esta ficha | No disponible en esta ficha |

No se dispone de datos de rendimiento ni de fichas verificadas de alternativas en la información proporcionada, por lo que la comparativa cuantitativa no está disponible.

## Limitaciones y advertencias

- Checkpoint intermedio: actualización 30 de 966; no es un modelo convergido ni recomendado para producción.
- Checkpoint de investigación: la model card lo etiqueta explícitamente como «Research checkpoint».
- Sin benchmarks publicados: no hay evidencia en la información disponible de su rendimiento en tareas estándar ni de mejora de seguridad medida externamente.
- Riesgo de alucinación: inherente a un modelo de 4B ajustado con RL; no cuantificado.
- Sesgos: no documentados; la mezcla de prompts de seguridad puede inducir rechazos excesivos o insuficientes según el caso.
- Contexto e idiomas: no disponibles; la cobertura multilingüe no está garantizada.
- Licencia Apache 2.0: permite uso comercial, pero al ser un estado intermedio de entrenamiento no debe asumirse idoneidad para despliegue.
- Recompensa dependiente de un juez externo: el comportamiento está optimizado para el juez Qwen3.8-27B con H-Gen y Model Spec v2, y puede no generalizar a otros evaluadores.
- Los rollouts truncados a 32.768 tokens recibieron recompensa 0, lo que puede sesgar la política hacia respuestas más cortas.
- Tamaño de repo de 9,3 GB: el almacenamiento incluye estados adicionales, por lo que la descarga y el despliegue requieren revisar los archivos antes de servirlo.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step30
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
