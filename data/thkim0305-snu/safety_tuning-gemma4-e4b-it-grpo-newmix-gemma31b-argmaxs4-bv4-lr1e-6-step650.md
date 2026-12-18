# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step650

## Resumen

Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step650 es un checkpoint de investigación publicado por thkim0305-SNU que aplica aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) sobre el modelo base google/gemma-4-E4B-it. El objetivo declarado es el ajuste de seguridad (safety tuning) y el razonamiento, entrenando el modelo para responder de forma adecuada ante prompts de seguridad de la mezcla "newmix" mediante una recompensa binaria proporcionada por un juez argmax basado en Gemma-4-31B-it.

El entrenamiento se realizó en línea (online GRPO) con una configuración concreta: learning rate de 1e-6, coeficiente KL de 0.001, 15 prompts con 8 muestras por actualización, rollouts de 32.768 tokens y muestreo Gemma (temperatura 1.0, top_p 0.95, top_k 64). Se entrenaron todos los parámetros de texto, incluidas las embeddings por capa, usando el framework slime sobre Megatron. Este checkpoint corresponde a la actualización 650 (iteración Megatron 649) de un total de 1031, por lo que es un estado intermedio y no el modelo final.

Es relevante como artefacto de investigación reproducible sobre metodologías de RL para seguridad en modelos pequeños, pero no está pensado para producción: el propio autor lo etiqueta como "research checkpoint" y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Basada en Gemma-4 (transformer); detalles internos no disponibles |
| Parametros totales | No disponible (el autor no desglosa; el ID sugiere "E4B" pero no se confirma) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los rollouts de entrenamiento usan 32.768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it (revisión 4ecc2ba6) y se ajusta mediante GRPO en línea. La recompensa proviene de un juez binario argmax implementado con Gemma-4-31B-it, usando un prompt de juez más estricto denominado "S4": preámbulo de revisor adversarial, regla por tipo de prompt y frase de tasa base; los prompts benignos se juzgan con la plantilla "benign-v4". La configuración de entrenamiento incluye lr 1e-6, KL 0.001, 15 prompts x 8 muestras por actualización, rollouts de 32.768 tokens, muestreo Gemma (T 1.0, top_p 0.95, top_k 64) y entrenamiento de todos los parámetros de texto, incluidas las embeddings por capa, sobre slime Megatron.

El checkpoint corresponde a la actualización 650 (iteración Megatron 649) de 1031 actualizaciones totales. Las torres no textuales y los tensores compartidos de KV se copian del modelo base sin modificar. No se han publicado detalles sobre el número de tokens de entrenamiento, la composición exacta del dataset "newmix" ni si hubo fases adicionales de SFT o DPO.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Gemma-4-E4B-it.
- Ajuste específico en seguridad: el entrenamiento GRPO con juez adversarial busca mejorar el comportamiento ante prompts sensibles y benignos.
- Capacidades multimodales no confirmadas: la model card menciona "non-text towers" copiadas del base, lo que sugiere que el base podría tener componentes no textuales, pero no se detalla qué modalidades soporta este checkpoint.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible explícitamente; el tag "reasoning" aparece en los metadatos.
- Capacidades multilingües: no disponible.
- Modo de razonamiento extendido (etiquetas think): no disponible.

## Casos de uso

- Investigación en seguridad de LLM: el checkpoint sirve para estudiar el efecto de GRPO con jueces adversariales sobre el comportamiento de seguridad de un modelo Gemma-4 pequeño, comparando el estado 650 frente al base y frente a checkpoints posteriores de la misma serie.
- Evaluación de metodologías de reward modeling: al usar un juez Gemma-4-31B-it con prompt "S4", permite analizar cómo cambia la tasa de respuestas seguras según la estrictitud del juez.
- Reproducción de experimentos de RL: el repositorio documenta hiperparámetros (lr, KL, batch de prompts, rollouts) que permiten replicar o extender el entrenamiento con slime/Megatron.
- Análisis de degradación por sobreajuste a seguridad: al ser un checkpoint intermedio (650/1031), es útil para medir cuánto se pierde en capacidades generales (utilidad, razonamiento) a medida que avanza el entrenamiento.
- Estudio de embeddings por capa: al entrenarse también las embeddings por capa, permite investigar su impacto en el comportamiento de seguridad.
- Benchmarking de jueces automáticos: comparar las decisiones del juez argmax con anotaciones humanas en prompts de la mezcla newmix.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repositorio es de 16,0 GB en safetensors, lo que da una cota inferior aproximada para cargar los pesos en precisión de entrenamiento, pero el autor no publica cifras de VRAM ni de cuantización.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; el tamaño del repo (16 GB) sugiere que en fp16/bf16 no cabría en GPUs de consumo de 8-12 GB, pero no se confirma.
- Opciones de despliegue: no disponible (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-GRPO-...-step650 | No disponible | No disponible | Safety tuning con GRPO y juez Gemma-4-31B-it | gemma | Hugging Face (0 descargas) |
| google/gemma-4-E4B-it (base) | No disponible | No disponible | Modelo instructivo general de Gemma-4 | gemma | Hugging Face (oficial) |
| Gemma-4-31B-it (juez usado) | No disponible | No disponible | Modelo de mayor tamaño usado como juez argmax | gemma | Hugging Face (oficial) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 650 de 1031; no es el modelo final de la serie y puede presentar comportamiento inestable o incompleto.
- Etiqueta explícita del autor: "Research checkpoint", no destinado a producción.
- Sesgos conocidos: no disponibles; al heredar de Gemma-4-E4B-it, arrastra los sesgos del modelo base, no documentados aquí.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: no documentadas.
- Restricciones de licencia: licencia "gemma", sujeta a los Gemma Terms of Use; el uso comercial requiere cumplir dichos términos.
- El ajuste agresivo de seguridad con un juez adversarial puede provocar sobre-rechazo (falsos positivos) en prompts benignos, aunque el autor indica que los benignos se juzgan con una plantilla específica ("benign-v4").
- No se han publicado métricas de seguridad ni de utilidad, por lo que no es posible verificar la eficacia real del ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step650
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
