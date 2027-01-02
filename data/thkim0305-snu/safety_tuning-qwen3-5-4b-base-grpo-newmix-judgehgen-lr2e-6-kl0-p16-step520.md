# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step520

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step520 es un checkpoint de investigación derivado de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) mediante aprendizaje por refuerzo online con GRPO sobre una mezcla de prompts de seguridad. Lo publica el usuario thkim0305-SNU en Hugging Face con licencia Apache 2.0. El objetivo es mejorar el comportamiento del modelo base en escenarios sensibles (prompts dañinos, benignos y de consejo difícil) sin recurrir a datos de preferencias etiquetados manualmente, usando como señal de recompensa un juez automático.

El entrenamiento emplea un juez Qwen3.8-27B con el prompt de evaluación H-Gen y el Model Spec v2 para puntuar las respuestas de 0 a 4, otorgando recompensa 1 cuando la nota es 3 o 4. El ajuste se realizó con el framework slime sobre Megatron, con un learning rate de 2e-6, sin término KL (coeficiente 0), 16 prompts y 8 muestras por actualización, y rollouts de hasta 32.768 tokens (un rollout truncado en el límite recibe recompensa 0). El checkpoint corresponde a la actualización 520 de 966.

Es relevante por su enfoque metodológico: muestra cómo se puede afinar un modelo de 4B para seguridad mediante RL con recompensa basada en LLM-juez y procesamiento de rollouts largos. Al ser un checkpoint intermedio de investigación, no está pensado como modelo de producción, y no se han publicado evaluaciones de benchmarks ni datos verificados de parámetros totales o arquitectura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (fine-tune de Qwen/Qwen3.5-4B-Base; familia Qwen3.5) |
| Parametros totales | no disponible (el identificador indica 4B, dato sin verificar) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los rollouts de entrenamiento llegan a 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (repo de 9,3 GB) |

## Arquitectura y entrenamiento

El checkpoint es un ajuste del modelo base Qwen/Qwen3.5-4B-Base. La arquitectura hereda la del modelo base de la familia Qwen3.5, pero la model card no detalla parámetros, número de capas ni mecanismos de atención. Los tensores fuera del modelo de texto entrenado se copian del modelo base.

El entrenamiento es GRPO online con un juez automático: un modelo Qwen3.8-27B evalúa cada respuesta con el prompt H-Gen y el Model Spec v2 (nota 0-4; recompensa 1 si la nota es 3 o 4). Se usó una mezcla de 15.456 prompts: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil ("gap-fill + values-as-knowledge"). Hiperparámetros: learning rate 2e-6, coeficiente KL 0, 16 prompts x 8 muestras por actualización, rollouts de hasta 32.768 tokens (truncados = recompensa 0), semilla 42. Entrenamiento con slime Megatron; el checkpoint es la actualización 520 (iteración 519 de Megatron) de 966. Es un checkpoint intermedio, no el final.

## Capacidades

- Generación de texto y razonamiento: el tag "reasoning" sugiere uso de razonamiento extendido; la model card no detalla mecanismos concretos (etiquetas think no mencionadas).
- Seguridad: entrenado explícitamente con recompensa de juez para responder correctamente a prompts dañinos, benignos y de consejo difícil.
- Multilingüe: no disponible (idiomas no declarados; el modelo base Qwen3.5 es plurilingüe, pero no se confirma en esta ficha).
- Tool calling / function calling: no disponible.
- Capacidades de agentes y multi-step reasoning: no disponible.
- Cualquier capacidad especial: no disponible.

## Casos de uso

- Investigación en RLHF/RL para seguridad: usar este checkpoint para analizar cómo evoluciona la alineación con juez automático a lo largo del entrenamiento (step 520 de 966), comparando con otros checkpoints de la misma serie.
- Evaluación de recompensas basadas en LLM-juez: reproduce el pipeline con Qwen3.8-27B y el prompt H-Gen para validar la fiabilidad del juez automático en tareas de seguridad.
- Desarrollo de filtros de contenido: el modelo puede servir como componente experimental en pipelines de moderación, aunque requiere validación y no garantiza robustez en producción.
- Estudio de rollouts largos: los 32.768 tokens de rollout permiten investigar estabilidad del GRPO en secuencias largas y el efecto de truncar con recompensa 0.
- Experimentos de seguridad con mezclas de prompts: reutilizar la mezcla (15.456 prompts, tres categorías) para comparar estrategias de RL y coeficiente KL.
- Formación y demos educativas: ilustrar cómo se implementa GRPO online con slime/Megatron y un juez automático en un modelo de 4B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El repo ocupa 9,3 GB en safetensors; como referencia orientativa (sin verificar), un modelo de 4B en fp16 requeriría aproximadamente 8-9 GB de VRAM, más memoria para el KV cache y activaciones.
- GPU recomendadas: no disponible en la información proporcionada.
- ¿Cabe en GPU consumer?: no disponible.
- Opciones de despliegue: no disponibles (no se declaran compatibilidades con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Benchmarks | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step520 | no disponible (ID sugiere 4B) | no disponible | no disponible | apache-2.0 | HF, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B-Base (modelo base) | no disponible | no disponible | no disponible | no disponible | HF |
| Otros fine-tunes de seguridad sobre Qwen3.5-4B | no disponible | no disponible | no disponible | no disponible | no disponible |

Datos comparativos adicionales no disponibles en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación intermedio (step 520 de 966); no es el modelo final ni está optimizado para producción.
- Sesgos conocidos: no disponibles; hereda los del modelo base, no documentados aquí.
- Riesgo de alucinación: no evaluado; no hay benchmarks ni análisis cualitativos publicados.
- Idiomas y contexto: no declarados; no se puede confirmar cobertura multilingüe ni longitud máxima efectiva.
- El entrenamiento depende de un juez automático (Qwen3.8-27B, Model Spec v2); la calidad de la recompensa puede estar sesgada por el propio juez (reward hacking).
- Coeficiente KL 0: riesgo de deriva respecto al modelo base y de degradación de capacidades generales; requiere evaluación.
- Los rollouts truncados en 32.768 tokens reciben recompensa 0, lo que puede penalizar respuestas legítimamente largas.
- Licencia Apache 2.0 permite uso comercial, pero el estado de investigación y la falta de validaciones desaconsejan su despliegue sin evaluaciones propias.
- 0 descargas y 0 likes: sin evidencia de comunidad ni de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step520
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
