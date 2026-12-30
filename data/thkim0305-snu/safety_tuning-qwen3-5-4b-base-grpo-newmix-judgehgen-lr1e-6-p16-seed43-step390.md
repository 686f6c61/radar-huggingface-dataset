# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step390

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step390 es un checkpoint de investigacion publicado por thkim0305-SNU (Universidad Nacional de Seul) que aplica ajuste fino con GRPO (Group Relative Policy Optimization) en linea sobre Qwen/Qwen3.5-4B-Base (revision 1001bb4d). El objetivo es la alineacion de seguridad del modelo base mediante un juez automatico (Qwen3.8-27B con prompt de juicio H-Gen y Model Spec v2, escala 0-4 donde las notas 3 y 4 otorgan recompensa 1).

El entrenamiento emplea una mezcla nueva de prompts de seguridad de 15.456 ejemplos: 6.741 prompts daninos, 5.533 benignos y 3.182 de consejo dificil, combinando "gap-fill" y "values-as-knowledge". Se trata de un checkpoint intermedio (update 390 de 966) con hiperparametros especificos (lr 1e-6, KL 0,001, 16 prompts x 8 muestras por actualizacion, rollouts de 32.768 tokens, semilla 43) y los tensores fuera del modelo de texto entrenado se copian del modelo base.

Su relevancia es experimental: es un artefacto reproducible de investigacion sobre como el RL con un juez LLM modela el comportamiento de seguridad y el razonamiento de un modelo de 4B, util para estudiar dinámicas de alineacion y no para despliegue en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (etiqueta `qwen3_5`), no disponible la configuracion exacta en la informacion disponible |
| Parametros totales | No disponible (el nombre indica 4B, dato no verificado) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; los rollouts de entrenamiento son de 32.768 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors en precision nativa) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tamano del repo: 9,3 GB) |

## Arquitectura y entrenamiento

Modelo base Qwen/Qwen3.5-4B-Base (revision 1001bb4d) sobre el que se aplica ajuste fino con GRPO en linea, un metodo de RL con politicas generadas por muestreo y recompensa basada en un juez externo. El juez es Qwen3.8-27B usando el prompt de juicio H-Gen con Model Spec v2; la recompensa es 1 si la nota del juez es 3 o 4 (escala 0-4) y 0 en caso contrario. Los rollouts tienen un limite de 32.768 tokens y un rollout cortado por limite de tokens recibe recompensa 0.

El entrenamiento usa una mezcla de 15.456 prompts compuesta por 6.741 prompts daninos, 5.533 benignos y 3.182 de consejo dificil, con una estrategia de "gap-fill" mas "values-as-knowledge". Configuracion: learning rate 1e-6, KL de 0,001, 16 prompts por actualizacion con 8 muestras generadas por prompt, semilla 43, ejecutado con slime y Megatron. Este checkpoint corresponde a la actualizacion 390 (iteracion Megatron 389) de 966; los tensores fuera del modelo de texto entrenado se copian del modelo base. No se publican detalles sobre datos de preentrenamiento, uso de DPO/SFT previo ni innovaciones tecnicas adicionales.

## Capacidades

- Generacion de texto y razonamiento: modelo base Qwen3.5-4B-Base con etiquetado de "reasoning" en la ficha; el prompt de entrenamiento incluye un juez que valora la respuesta final, no se documenta un modo de pensamiento explicito.
- Alineacion de seguridad: el ajuste GRPO busca que las respuestas a prompts daninos obtengan notas altas (3-4) del juez H-Gen con Model Spec v2.
- Respuestas a prompts benignos y de consejo dificil: la mezcla de entrenamiento incluye 5.533 prompts benignos y 3.182 de consejo dificil para evitar rechazos excesivos.
- Tool calling / function calling: no disponible (no documentado en la model card del checkpoint).
- Agentes y razonamiento multi-paso: no disponible (no documentado).
- Capacidades multilingues: no disponible.
- Capacidades especiales: no se documenta vision, audio ni thinking mode explicito.

## Casos de uso

- Investigacion sobre alineacion de seguridad: permite evaluar el efecto de GRPO con un juez LLM (Qwen3.8-27B, prompt H-Gen, Model Spec v2) sobre un modelo de 4B en prompts daninos, benignos y de consejo dificil.
- Estudios de sobre-rechazo: la mezcla con 5.533 prompts benignos permite analizar la tasa de falsos rechazos frente a la tasa de cumplimiento en prompts daninos.
- Reproduccion de experimentos de RL: los hiperparametros explicitos (lr 1e-6, KL 0,001, semilla 43, 16 prompts x 8 muestras) permiten replicar la curva de entrenamiento en la iteracion 390 de 966.
- Evaluacion de jueces automaticos: comparar las notas 0-4 de Qwen3.8-27B frente a evaluacion humana o a otros jueces en la misma mezcla de 15.456 prompts.
- Analisis de robustez en prompts de consejo dificil: los 3.182 ejemplos de consejo dificil permiten estudiar el comportamiento en consultas de doble uso.
- Fine-tuning posterior en seguridad: servir como punto de partida para experimentos adicionales (por ejemplo, SFT o DPO) sobre politicas ya parcialmente alineadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion; el repositorio ocupa 9,3 GB en safetensors (pesos en precision nativa, probablemente BF16/FP16). Como referencia general, un modelo de 4B en BF16 ronda los 8-9 GB de pesos, pero el dato exacto no esta verificado.
- GPU recomendadas: no disponible (no se documenta).
- Cabe en GPU de consumo: no disponible de forma explicita; no se publican requisitos.
- Opciones de despliegue: no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI; los pesos estan en safetensors con etiqueta `qwen3_5`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de variantes comparables publicadas junto a este checkpoint; la comparacion se limita a caracteristicas documentadas.

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-seed43-step390 | No disponible (el nombre indica 4B) | No disponible | Apache-2.0 | Checkpoint de investigacion (update 390/966) |
| Qwen/Qwen3.5-4B-Base | No disponible (el nombre indica 4B) | No disponible | Apache-2.0 | Modelo base, no ajustado para seguridad |
| Otros checkpoints de la misma serie (seeds/hiperparametros distintos) | No disponible | No disponible | Apache-2.0 | No disponible en la informacion proporcionada |

Rendimiento comparado: no disponible.

## Limitaciones y advertencias

- Checkpoint de investigacion: es la actualizacion 390 de 966, por lo que el entrenamiento esta incompleto; el autor lo etiqueta explicitamente como "Research checkpoint".
- Los tensores fuera del modelo de texto se copian del modelo base, lo que puede introducir inconsistencias en componentes no entrenados.
- Riesgo de alucinacion: no se documenta evaluacion de fidelidad factual; el entrenamiento con RL puede amplificar respuestas seguras pero no verificadas.
- Sesgos: no se reportan analisis de sesgos por idioma, genero, religion o demografia.
- Idiomas: no se concretan los idiomas soportados.
- Licencia Apache-2.0 permite uso comercial, pero no hay garantias de calidad ni un proceso de validacion de seguridad independiente del juez automatico.
- Dependencia del juez: la recompensa se define con una sola escala de notas (0-4, umbral 3-4) del juez Qwen3.8-27B con Model Spec v2; el modelo puede estar sobreajustado al estilo del juez ("reward hacking").
- Rollout cortado a 32.768 tokens recibe recompensa 0, lo que penaliza respuestas largas y puede favorecer respuestas breves de forma no deseada.
- No disponible pipeline ni ejemplo de inferencia en la model card; descargas y likes: 0 en el momento de la consulta.

## Enlaces

- checkpoint: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step390
- modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- juez referenciado (Qwen3.8-27B): no disponible el enlace exacto en la informacion proporcionada
- articulos, papers, repos y demos: no disponibles en la informacion proporcionada
