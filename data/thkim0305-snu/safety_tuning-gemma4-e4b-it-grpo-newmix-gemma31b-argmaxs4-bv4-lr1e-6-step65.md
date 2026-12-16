# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step65

## Resumen

Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step65 es un checkpoint de investigación derivado de `google/gemma-4-E4B-it` (revisión 4ecc2ba6) mediante aprendizaje por refuerzo con GRPO en línea sobre una mezcla de prompts de seguridad denominada "newmix". El ajuste lo realiza el usuario `thkim0305-SNU` y corresponde al paso 65 de una trayectoria planificada de 1031 actualizaciones, lo que lo convierte en un punto intermedio de entrenamiento y no en un modelo final.

El objetivo del ajuste es mejorar el comportamiento de seguridad del modelo base mediante una recompensa binaria proporcionada por un juez argmax (Gemma-4-31B-it) con un prompt de evaluación más estricto ("S4": preámbulo de revisor adversarial, regla por tipo de prompt y frase de tasa base). El entrenamiento utiliza una tasa de aprendizaje de 1e-6, coeficiente KL de 0.001, 15 prompts por actualización con 8 muestras cada uno, rollouts de 32.768 tokens y muestreo Gemma (temperatura 1.0, top_p 0.95, top_k 64), con todos los parámetros de texto entrenados, incluidas las embeddings por capa, sobre la infraestructura slime Megatron.

La relevancia de este checkpoint es metodológica: documenta una receta reproducible de safety tuning mediante RL con juez automático y muestra el estado intermedio del proceso. No obstante, al ser un checkpoint de investigación en el paso 65 de 1031, sin benchmarks publicados y con cero descargas, no debe considerarse un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Gemma 4 (modelo base `google/gemma-4-E4B-it`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parámetros del hub no está verificado y no se debe inferir el tamaño a partir de los pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la información proporcionada; los rollouts de entrenamiento usan 32.768 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan cuantizaciones GGUF/AWQ/GPTQ) |
| Idiomas soportados | No disponibles (heredados del modelo base, sin listado explícito) |
| Licencia | Gemma (términos de la licencia Gemma) |
| Formato de pesos | Safetensors (tamaño del repositorio: 16,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-E4B-it` y conserva su arquitectura base, de la que no se detallan capas, dimensiones ni mecanismos de atención en la información disponible. El ajuste se realiza con GRPO en línea (online GRPO) sobre la mezcla de prompts de seguridad "newmix". La recompensa es binaria y proviene de un juez argmax implementado con Gemma-4-31B-it, usando un prompt de evaluación estricto ("S4") que combina un preámbulo de revisor adversarial, una regla específica por tipo de prompt y una frase de tasa base; los prompts benignos se evalúan con la plantilla "benign-v4".

Los hiperparámetros documentados son: tasa de aprendizaje 1e-6, coeficiente KL 0.001, 15 prompts por actualización con 8 muestras cada uno, rollouts de 32.768 tokens, muestreo Gemma con temperatura 1.0, top_p 0.95 y top_k 64. Se entrenan todos los parámetros de texto, incluidas las embeddings por capa, mediante slime Megatron. Las torres no textuales y los tensores con KV compartida se copian del modelo base sin modificar. El checkpoint corresponde a la actualización 65 (iteración 64 de Megatron) de un total previsto de 1031, por lo que representa un estado intermedio del entrenamiento.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Gemma 4 E4B instruct, con el ajuste orientado a respuestas más seguras.
- Comportamiento de seguridad reforzado mediante RL con recompensa de juez binario, orientado a reducir respuestas dañinas en prompts de la mezcla "newmix".
- Razonamiento de múltiples pasos y cadenas de pensamiento: la model card etiqueta el ajuste como "reasoning" y los rollouts de 32.768 tokens sugieren generaciones largas; no se detalla si el modelo usa etiquetas think explícitas.
- Soporte multilingüe: no disponible en la información proporcionada (depende del modelo base).
- Tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agente: no disponibles de forma explícita; el ajuste es de seguridad, no de uso de herramientas.
- Capacidades de visión o audio: no disponibles; las torres no textuales se copian del modelo base sin entrenarse.

## Casos de uso

- Evaluación de recetas de safety tuning: el checkpoint permite reproducir y analizar el efecto del paso 65 de GRPO con juez argmax sobre el comportamiento de seguridad, comparándolo con el modelo base y con checkpoints posteriores de la misma trayectoria.
- Investigación sobre jueces automáticos: sirve para estudiar cómo un juez Gemma-4-31B-it con prompt "S4" (revisor adversarial y regla por tipo) influye en la política aprendida, incluyendo posibles sesgos del juez.
- Análisis de dinámica de entrenamiento RL: al ser un punto intermedio (65 de 1031), es útil para trazar curvas de recompensa, divergencia KL y degradación de capacidades a lo largo del entrenamiento.
- Experimentos de alineación con KL bajo (0.001): permite medir el compromiso entre seguridad y capacidad general cuando la penalización KL es pequeña y la tasa de aprendizaje es 1e-6.
- Base para ablaciones de mezcla de datos: la mezcla "newmix" y la plantilla "benign-v4" para prompts benignos pueden compararse frente a otras mezclas y plantillas en el mismo modelo base.
- Estudio de rollouts largos: los 32.768 tokens de rollout permiten investigar respuestas extensas y su relación con la recompensa binaria del juez.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 16,0 GB en safetensors, pero el recuento de parámetros no está verificado y no se debe inferir el tamaño de pesos ni la VRAM a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar sin datos de parámetros y cuantización.
- Opciones de despliegue: no documentadas en la información proporcionada (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step65 | No disponible | No disponible | Sin benchmarks publicados | Gemma | Checkpoint de investigación en Hugging Face (0 descargas) |
| google/gemma-4-E4B-it (modelo base) | No disponible | No disponible | No disponible en la información proporcionada | Gemma | Público en Hugging Face |
| Otros checkpoints de la misma trayectoria GRPO | No disponible | No disponible | No disponible | Gemma | No disponible |

No se dispone de datos suficientes para comparar parámetros, contexto o rendimiento con alternativas concretas; la comparación se limita al modelo base declarado y a la licencia compartida.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 65 de 1031, por lo que la política de seguridad puede estar incompletamente convergida y no representa el resultado final del entrenamiento.
- Sin benchmarks: no hay evaluaciones publicadas de seguridad, capacidad general ni regresiones, lo que impide validar su comportamiento en producción.
- Riesgo de alucinación: no evaluado; el ajuste RL con recompensa binaria puede incentivar respuestas que satisfagan al juez sin mejorar la veracidad.
- Sesgo del juez: la recompensa depende de un juez automático (Gemma-4-31B-it) con prompt "S4"; los sesgos y errores del juez se transfieren a la política aprendida.
- Posible sobreajuste a la mezcla "newmix": el entrenamiento se realiza sobre una mezcla concreta de prompts de seguridad, lo que puede degradar el rendimiento fuera de esa distribución.
- Idiomas y contexto: no documentados; no se puede garantizar cobertura multilingüe ni una ventana de contexto concreta más allá de los 32.768 tokens usados en rollouts.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma, que incluyen condiciones y restricciones de uso aceptable; debe revisarse antes de cualquier despliegue.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validación externa.
- Torres no textuales y tensores KV compartidos copiados del modelo base: cualquier capacidad multimodal depende del modelo base y no ha sido ajustada.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step65
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Licencia Gemma: https://ai.google.dev/gemma/terms
