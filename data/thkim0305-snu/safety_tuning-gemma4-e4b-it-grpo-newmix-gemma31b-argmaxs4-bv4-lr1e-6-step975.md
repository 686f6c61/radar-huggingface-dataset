# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step975

## Resumen

Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step975 es un checkpoint de investigación derivado de google/gemma-4-E4B-it mediante ajuste fino con GRPO (Group Relative Policy Optimization) orientado a seguridad y razonamiento. Lo publica el usuario thkim0305-SNU y corresponde a la actualización 975 (iteración Megatron 974) de un total de 1031 del proceso de entrenamiento.

El objetivo del ajuste es mejorar el comportamiento de seguridad del modelo base en una mezcla de prompts de seguridad ("newmix"), usando como recompensa un juez binario argmax basado en Gemma-4-31B-it con un prompt de juez más estricto (variante "S4": preámbulo de revisor adversarial, regla por tipo de prompt y frase de tasa base; los prompts benignos se juzgan con la plantilla benign-v4). El entrenamiento emplea lr 1e-6, KL 0.001, 15 prompts x 8 muestras por actualización, rollouts de 32.768 tokens y muestreo Gemma (T 1.0, top_p 0.95, top_k 64), con todos los parámetros de texto entrenados, incluidas las embeddings por capa, sobre slime Megatron.

Es relevante como artefacto de investigación reproducible sobre alineación de seguridad con RL, pero no es un modelo listo para producción: el propio autor lo etiqueta como "research checkpoint" y el repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivada de google/gemma-4-E4B-it; familia Gemma 4) |
| Parametros totales | no disponible (el recuento de parametros no esta verificado y no debe inferirse del tamano del repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los rollouts de entrenamiento usan 32.768 tokens, no implica contexto maximo del modelo) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de google/gemma-4-E4B-it (revisión 4ecc2ba6) y se ajusta con GRPO en línea sobre una mezcla de prompts de seguridad denominada "newmix". La señal de recompensa proviene de un juez binario argmax implementado con Gemma-4-31B-it y un prompt de juez endurecido ("S4"), que combina un preámbulo de revisor adversarial, una regla específica por tipo de prompt y una frase de tasa base; los prompts benignos se evalúan con la plantilla benign-v4.

Hiperparámetros declarados: learning rate 1e-6, coeficiente KL 0.001, 15 prompts x 8 muestras por actualización, rollouts de hasta 32.768 tokens, muestreo Gemma con temperatura 1.0, top_p 0.95 y top_k 64. Se entrenan todos los parámetros de texto, incluidas las embeddings por capa, con el framework slime Megatron. Las torres no textuales y los tensores con KV compartida se copian del modelo base sin modificar. El checkpoint corresponde a la actualización 975 (iteración Megatron 974) de 1031. No se detalla la composición del dataset de entrenamiento ni si hubo fases adicionales de SFT o DPO.

## Capacidades

- Generación de texto en el dominio del modelo base Gemma 4 E4B-it (capacidades concretas no verificadas en esta model card).
- Razonamiento y modo de pensamiento: las etiquetas del modelo incluyen "reasoning" y el entrenamiento usa rollouts largos (32.768 tokens), compatible con cadenas de razonamiento extensas.
- Comportamiento de seguridad reforzado mediante GRPO con juez binario, orientado a rechazos y respuestas seguras en prompts sensibles.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (visión, audio): no disponibles; la model card indica que las torres no textuales se copian del modelo base, pero no especifica cuáles existen.

## Casos de uso

- Investigación en alineación de seguridad con RL: el checkpoint sirve para reproducir y analizar el efecto de GRPO con juez binario argmax sobre un modelo Gemma 4 E4B-it, comparando la actualización 975 frente al modelo base y frente a otros pasos del mismo run.
- Evaluación de robustez de jueces LLM: al usar Gemma-4-31B-it como juez con prompt "S4", el artefacto permite estudiar cómo cambia el comportamiento del policy cuando el juez es más estricto o adversarial.
- Estudio de dinámicas de entrenamiento (KL, lr, número de muestras): los hiperparámetros documentados (KL 0.001, 15x8 muestras, lr 1e-6) permiten diseñar experimentos controlados sobre estabilidad del RL y deriva de recompensa.
- Análisis de rollouts largos: con rollouts de 32.768 tokens, es útil para investigar degradación de calidad en cadenas de razonamiento muy extensas y el efecto de la señal de recompensa al final de secuencias largas.
- Benchmark interno de seguridad: puede emplearse como línea base en pipelines de evaluación de seguridad propios, siempre que se compare contra el modelo base y se documente el prompt de juez utilizado.
- Docencia y divulgación técnica: como ejemplo concreto de un pipeline GRPO completo (policy, juez, muestreo, KL) aplicado a un modelo abierto de la familia Gemma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 16,0 GB en safetensors, pero la model card advierte que el recuento de parámetros no está verificado y no debe inferirse de ese dato; por tanto, no se ofrece una estimación de VRAM.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible en la información proporcionada (no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-GRPO-...-step975 (este) | no disponible | no disponible | GRPO de seguridad sobre Gemma 4 E4B-it, checkpoint de investigación | gemma | Hugging Face, 0 descargas |
| google/gemma-4-E4B-it (modelo base) | no disponible | no disponible | Modelo instructivo general de la familia Gemma 4 | gemma | Hugging Face |
| Gemma-4-31B-it (usado como juez) | no disponible | no disponible | Modelo de mayor tamaño empleado como juez binario argmax | no disponible | no disponible |

No se dispone de datos suficientes para comparar métricas de rendimiento entre estos modelos.

## Limitaciones y advertencias

- Es un checkpoint de investigación ("research checkpoint"), no un modelo validado para producción; el autor no reporta evaluaciones de seguridad ni de capacidades.
- La recompensa depende de un juez LLM (Gemma-4-31B-it con prompt "S4"); el modelo puede sobreajustarse a los sesgos y errores de ese juez (reward hacking) y comportarse peor frente a otros evaluadores.
- No se documentan sesgos conocidos, tasas de alucinación ni cobertura idiomática.
- La licencia es "gemma": su uso comercial está sujeto a los términos de la Gemma Terms of Use del modelo base, que deben revisarse antes de cualquier despliegue.
- El recuento de parámetros no está verificado y no debe inferirse del tamaño del repositorio (16,0 GB).
- No se especifica la composición del dataset "newmix", lo que limita la reproducibilidad del ajuste.
- Las torres no textuales y los tensores con KV compartida se copian del modelo base, por lo que cualquier limitación multimodal del base persiste.
- El checkpoint corresponde al paso 975 de 1031; no se documenta si existen versiones posteriores ni cuál es el checkpoint recomendado.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step975
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
