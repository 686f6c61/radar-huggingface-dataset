# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step585

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step585 es un checkpoint de investigacion derivado de Qwen/Qwen3.5-4B-Base (revision 1001bb4d), publicado por thkim0305-SNU. Consiste en un ajuste fino mediante GRPO (Group Relative Policy Optimization) en linea sobre una mezcla nueva de prompts de seguridad que combina relleno de lagunas y valores como conocimiento, con 15.456 prompts (6.741 daninos, 5.533 benignos y 3.182 de consejo dificil).

El entrenamiento utiliza como recompensa un juez Qwen3.8-27B con el prompt de evaluacion H-Gen y Model Spec v2 (calificacion de 0 a 4; recompensa 1 si la calificacion es 3 o 4). Se trata de la actualizacion 585 de 966 (iteracion Megatron 584), con lr 1e-6, KL 0.001, 16 prompts x 8 muestras por actualizacion, rollouts de 32.768 tokens (un rollout cortado en el limite recibe recompensa 0), semilla 42 y framework slime Megatron.

El checkpoint exporta unicamente los tensores del modelo de texto entrenado (model.language_model.*); los tensores fuera de ese prefijo, como el codificador de vision, no se incluyen y corresponden al modelo base. Es relevante como referencia reproducible de ajuste por RL para seguridad en un modelo de 4B, aunque se trata de un checkpoint intermedio de investigacion, no de un modelo final.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5), familia qwen3_5 |
| Parametros totales | 4.205.751.296 (4,2B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (rollouts de entrenamiento de 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base, revision 1001bb4d, y se ajusta con GRPO en linea sobre una mezcla de prompts de seguridad de 15.456 ejemplos: 6.741 daninos, 5.533 benignos y 3.182 de consejo dificil. La recompensa la asigna un juez Qwen3.8-27B que emplea el prompt de evaluacion H-Gen con Model Spec v2, con escala de calificacion 0 a 4 y recompensa binaria (1 si la calificacion es 3 o 4).

Hiperparametros declarados: lr 1e-6, coeficiente KL 0.001, 16 prompts x 8 muestras por actualizacion, rollouts de 32.768 tokens (los rollouts truncados en el limite reciben recompensa 0), semilla 42 y entrenamiento con slime Megatron. El checkpoint corresponde a la actualizacion 585 de 966 (iteracion Megatron 584). La exportacion contiene solo los tensores del modelo de texto (model.language_model.*); el codificador de vision y otros tensores fuera de ese prefijo no se incluyen y son los del modelo base.

## Capacidades

- Generacion de texto y razonamiento, heredados del modelo base Qwen3.5-4B.
- Ajuste orientado a seguridad: respuestas a prompts daninos, benignos y de consejo dificil segun el criterio Model Spec v2 del juez.
- Etiquetas think: la model card menciona razonamiento y rollouts de 32.768 tokens, compatibles con modos de razonamiento del modelo base.
- Capacidades de vision: no disponibles en este export, ya que el codificador de vision no se incluye y corresponde al del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Evaluacion de tecnicas de RL para seguridad: el checkpoint permite reproducir y comparar el efecto de GRPO con juez H-Gen sobre un modelo base de 4B, con hiperparametros y semilla documentados.
- Investigacion sobre mezclas de prompts de seguridad: la mezcla de 15.456 prompts (daninos, benignos, consejo dificil) sirve como referencia para disenar y validar mezclas propias.
- Estudio de recompensas basadas en juez: permite analizar el comportamiento de un juez Qwen3.8-27B con Model Spec v2 y escala 0-4 frente a recompensas heuristicas.
- Analisis de truncamiento de rollouts: los rollouts de 32.768 tokens con recompensa 0 al corte permiten estudiar el impacto del limite de longitud en el aprendizaje.
- Punto de partida para ajuste posterior: al ser un checkpoint intermedio (585 de 966), puede usarse como base para continuar el entrenamiento o para comparar estados intermedios.
- Experimentos de alineacion en modelos pequenos: un modelo de 4,2B con licencia Apache 2.0 facilita pruebas academicas y de laboratorio sin restricciones de licencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; el tamano del repo es de 8,4 GB en safetensors, lo que da una referencia aproximada para pesos en precision completa.
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen (este) | 4,2B | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base (modelo base) | 4,2B | no disponible | no disponible | Hugging Face |
| Otros checkpoints de ajuste de seguridad de 4B | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio de investigacion (actualizacion 585 de 966), no un modelo final ni validado para produccion.
- El export no incluye el codificador de vision; las capacidades multimodales dependen del modelo base y no se han entrenado aqui.
- La evaluacion de seguridad depende de un juez Qwen3.8-27B con Model Spec v2; el comportamiento fuera de ese criterio no esta documentado.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede sesgar el aprendizaje en respuestas largas.
- No hay datos de benchmarks, idiomas soportados ni sesgos conocidos en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigacion sin validacion adicional conviene evaluarlo antes de desplegarlo.
- Riesgo de alucinacion: no documentado en la informacion proporcionada.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-step585
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion proporcionada.
