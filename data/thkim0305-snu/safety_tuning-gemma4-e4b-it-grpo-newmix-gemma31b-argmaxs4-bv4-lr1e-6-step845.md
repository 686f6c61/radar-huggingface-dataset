# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step845

## Resumen

Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step845 es un checkpoint de investigación derivado de google/gemma-4-E4B-it (revisión 4ecc2ba6) mediante ajuste fino con GRPO (Group Relative Policy Optimization) orientado a seguridad. Lo desarrolla el usuario thkim0305-SNU y se publica en Hugging Face bajo licencia Gemma.

El entrenamiento aplica GRPO online sobre una mezcla de prompts de seguridad denominada "newmix", con recompensa binaria por argmax emitida por un juez Gemma-4-31B-it configurado con un prompt de juez más estricto ("S4": preámbulo de revisor adversarial, regla por tipo de caso y frase de tasa base; los prompts benignos se juzgan con la plantilla benign-v4). El checkpoint corresponde a la actualización 845 (iteración Megatron 844) de un total de 1031, con learning rate 1e-6, KL 0.001, 15 prompts x 8 muestras por actualización y rollouts de 32.768 tokens.

Es relevante como ejemplo reproducible de alineación de seguridad sobre un modelo base pequeño (E4B) mediante RL con juez automático, y porque documenta hiperparámetros y configuración de muestreo (T 1.0, top_p 0.95, top_k 64, muestreo Gemma) que permiten replicar o continuar el entrenamiento. Se trata de un checkpoint intermedio de investigación, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de google/gemma-4-E4B-it (detalles exactos no disponibles) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado; no se infiere tamaño a partir de él) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible (los rollouts de entrenamiento usan hasta 32.768 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Gemma |
| Formato de pesos | Safetensors (tamaño del repo: 16,0 GB) |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it y aplica GRPO online sobre una mezcla de prompts de seguridad ("newmix"). La recompensa la genera un juez binario por argmax basado en Gemma-4-31B-it, con un prompt de juez estricto ("S4") que incluye un preámbulo de revisor adversarial, una regla específica por tipo de caso y una frase de tasa base; los prompts benignos se evalúan con la plantilla benign-v4.

Hiperparámetros documentados: learning rate 1e-6, coeficiente KL 0.001, 15 prompts x 8 muestras por actualización, rollouts de 32.768 tokens, muestreo Gemma (temperatura 1.0, top_p 0.95, top_k 64). Se entrenan todos los parámetros de texto, incluidas las embeddings por capa, usando el framework slime sobre Megatron. Las torres no textuales y los tensores KV compartidos se copian del modelo base. El checkpoint es la actualización 845 (iteración Megatron 844) de 1031.

## Capacidades

- Generación de texto y razonamiento heredados de google/gemma-4-E4B-it (capacidades concretas no detalladas en la información disponible).
- Ajuste específico de seguridad: el entrenamiento con GRPO y juez adversarial busca mejorar la respuesta ante prompts de seguridad y reducir respuestas problemáticas.
- Soporte de razonamiento: la etiqueta "reasoning" aparece en los tags del modelo; no se detalla si el checkpoint emplea etiquetas think.
- Capacidades multilingües: no disponibles.
- Tool calling / function calling: no disponible.
- Soporte de agentes y multi-step reasoning: no disponible.
- Visión, audio u otras modalidades: no disponibles (las torres no textuales se copian del base, pero no se especifica qué modalidades incluye el base).

## Casos de uso

- Investigación en alineación de seguridad: el checkpoint sirve como referencia para estudiar el efecto de GRPO con juez automático (Gemma-4-31B-it) sobre un modelo pequeño. Su valor está en los hiperparámetros documentados y en la configuración del juez "S4".
- Evaluación de jueces automáticos: permite comparar el comportamiento del modelo ajustado frente al base bajo distintos prompts de juez (S4 vs. benign-v4), útil para calibrar pipelines de evaluación de seguridad.
- Reproducción de experimentos de RL: los datos de entrenamiento (lr, KL, batch de prompts, rollouts, muestreo) permiten reproducir o continuar el entrenamiento desde la actualización 845 de 1031.
- Estudio de degradación por sobreajuste: al ser un checkpoint intermedio, permite analizar si el ajuste de seguridad introduce regresiones en capacidades generales respecto al base.
- Base para ajuste posterior: puede usarse como punto de partida para experimentos de safety tuning con otras mezclas de prompts o jueces, siempre que se respete la licencia Gemma.
- Docencia y formación: ejemplo didáctico de pipeline GRPO con recompensa por juez LLM, incluyendo detalles de muestreo y gestión de tensores no textuales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo (16,0 GB) corresponde a los pesos en safetensors, pero no se especifica el número de parámetros ni la cuantización; no se debe inferir VRAM a partir del recuento de parámetros del repo.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles (no se documentan formatos GGUF ni integraciones con vLLM, llama.cpp, Ollama o TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-GRPO-...-step845 | No disponible | No disponible | Safety tuning con GRPO y juez Gemma-4-31B-it | Gemma | Checkpoint de investigación en HF (0 descargas) |
| google/gemma-4-E4B-it | No disponible | No disponible | Modelo base instruct | Gemma | Público en HF |
| Gemma-4-31B-it | No disponible | No disponible | Modelo mayor usado como juez | Gemma | Público en HF (según la model card) |

No se dispone de datos de rendimiento comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint de investigación: es la actualización 845 de 1031, no un modelo final; el autor lo etiqueta explícitamente como "Research checkpoint".
- Sesgos conocidos: no disponibles; al derivar de Gemma-4-E4B-it hereda los sesgos del base, que no se documentan aquí.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: no documentadas.
- Licencia Gemma: el uso comercial está sujeto a los términos de la licencia Gemma, que incluyen condiciones y restricciones de uso aceptable; conviene revisarlos antes de cualquier despliegue.
- Sin métricas de seguridad publicadas: no hay benchmarks que cuantifiquen la mejora en seguridad ni posibles regresiones en capacidades generales.
- Sin pipeline ni instrucciones de uso: la ficha de Hugging Face no indica pipeline, plantilla de chat ni formato de prompt recomendado.
- Tensores no textuales y KV compartidos copiados del base: cualquier cambio en el base no se refleja en este checkpoint.
- Repositorio con 0 descargas y 0 likes: no hay evidencia comunitaria de validación externa.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step845
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Modelo juez (según la model card): Gemma-4-31B-it, disponible en el espacio de Hugging Face de Google (no se proporciona URL directa en la información disponible).
- Paper, blog o repositorio adicionales: no disponibles en la información proporcionada.
