# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step260

## Resumen

Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step260 es un checkpoint de investigación derivado de google/gemma-4-E4B-it mediante ajuste fino con GRPO (Group Relative Policy Optimization) en línea, orientado a alineación de seguridad. Lo publica el usuario thkim0305-SNU en Hugging Face y parte de la revisión 4ecc2ba6 del modelo base.

El ajuste emplea una mezcla de prompts de seguridad denominada "newmix" y una recompensa binaria basada en un juez argmax (Gemma-4-31B-it) con un prompt de evaluación más estricto ("S4": preámbulo de revisor adversarial, regla por tipo de prompt y frase de tasa base). El checkpoint corresponde a la actualización 260 de un total de 1031, entrenada con tasa de aprendizaje 1e-6, coeficiente KL de 0.001, 15 prompts x 8 muestras por actualización y rollouts de 32.768 tokens.

Su relevancia es metodológica: documenta un procedimiento reproducible de safety tuning con RL sobre un modelo Gemma 4 pequeño (E4B, variante efectiva de 4B), útil para investigar el equilibrio entre seguridad y utilidad, y para estudiar el efecto de jueces más estrictos en el comportamiento del modelo. Es un checkpoint de investigación, no un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Gemma 4, variante E4B; detalles internos no disponibles) |
| Parametros totales | No disponible (el recuento del Hub no está verificado; no se infiere tamaño de pesos) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones derivadas no publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de google/gemma-4-E4B-it y se ajusta con GRPO en línea sobre una mezcla de prompts de seguridad ("newmix"). La recompensa proviene de un juez binario argmax implementado con Gemma-4-31B-it, configurado con un prompt de evaluación estricto ("S4") para prompts de riesgo y una plantilla "benign-v4" para prompts benignos.

Hiperparámetros documentados: learning rate 1e-6, coeficiente KL 0.001, 15 prompts x 8 muestras por actualización, rollouts de hasta 32.768 tokens, muestreo Gemma (temperatura 1.0, top_p 0.95, top_k 64). Se entrenan todos los parámetros de texto, incluidas las embeddings por capa, con el stack slime Megatron. Las torres no textuales y los tensores KV compartidos se copian del modelo base sin modificar. El checkpoint publicado corresponde a la iteración 260 (iteración Megatron 259) de 1031, por lo que el entrenamiento no está completo.

## Capacidades

- Generación de texto y razonamiento en el dominio de seguridad, con comportamiento modulado por el ajuste GRPO.
- Capacidades heredadas del modelo base Gemma 4 E4B-it (no detalladas en la información disponible).
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.
- Modo de razonamiento con etiquetas think: el tag "reasoning" aparece en los metadatos, pero no se detalla su funcionamiento.

## Casos de uso

- Investigación en alineación de seguridad: el checkpoint permite reproducir y analizar el efecto de diferentes configuraciones de juez (S4 vs. plantillas más laxas) sobre la tasa de rechazo y la utilidad en prompts benignos, gracias a los hiperparámetros y la mezcla de datos documentados.
- Evaluación de jueces automáticos: sirve como caso de estudio para medir cómo un juez argmax de mayor tamaño (Gemma-4-31B-it) y un prompt adversarial afectan al entrenamiento por RL de un modelo pequeño.
- Estudio de dinámicas de KL y longitud de rollout: con KL 0.001 y rollouts de 32.768 tokens, el checkpoint es útil para analizar deriva de política y colapso de diversidad en GRPO.
- Línea base para ablaciones: al ser la actualización 260 de 1031, permite comparar checkpoints intermedios y finales del mismo run para estudiar la evolución de la seguridad durante el entrenamiento.
- Desarrollo de pipelines de safety tuning reproducibles: los detalles de muestreo (T 1.0, top_p 0.95, top_k 64) y el uso de slime Megatron facilitan replicar el procedimiento en otros modelos de la familia Gemma.
- Análisis de compromiso seguridad-utilidad: la plantilla benign-v4 para prompts benignos permite medir falsos positivos de rechazo en un modelo ajustado con un juez estricto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño de pesos no está verificado y no se infiere a partir del recuento del Hub).
- GPU recomendadas: no disponible.
- Encaje en GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles en la información proporcionada (pesos en safetensors; no se documentan recetas para vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-GRPO-...-step260 | No disponible | No disponible | Sin benchmarks publicados | gemma | Hugging Face (checkpoint de investigación) |
| google/gemma-4-E4B-it (modelo base) | No disponible | No disponible | No disponible en esta ficha | gemma | Hugging Face |
| Gemma-4-31B-it (juez del entrenamiento) | No disponible | No disponible | No disponible en esta ficha | gemma | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Checkpoint de investigación: el autor lo etiqueta explícitamente como "Research checkpoint" y corresponde a la actualización 260 de 1031, por lo que el entrenamiento no ha finalizado.
- Sesgos conocidos: no disponibles en la información proporcionada; al derivar de Gemma 4 E4B-it, hereda los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: no disponibles.
- Licencia: Gemma Terms of Use; es necesario revisar sus restricciones de uso comercial y de redistribución antes de cualquier despliegue.
- Caveat de producción: el ajuste con un juez estricto ("S4") puede aumentar los rechazos en prompts benignos; debe medirse el compromiso seguridad-utilidad antes de usar el modelo en aplicaciones reales.
- No se documentan torres no textuales ni tensores KV compartidos entrenados: se copian del modelo base, lo que puede limitar capacidades multimodales si el base las tenía.
- Sin métricas de seguridad ni de utilidad publicadas: no es posible cuantificar la mejora respecto al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step260
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Juez utilizado en el entrenamiento: https://huggingface.co/google/gemma-4-31B-it
