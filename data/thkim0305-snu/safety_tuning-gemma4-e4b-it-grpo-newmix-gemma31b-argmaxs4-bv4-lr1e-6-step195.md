# thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step195

## Resumen

Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step195 es un checkpoint de investigación publicado por thkim0305-SNU que aplica ajuste fino con GRPO (Group Relative Policy Optimization) sobre el modelo base google/gemma-4-E4B-it (revisión 4ecc2ba6). El objetivo es el ajuste de seguridad (safety tuning) del modelo mediante recompensas generadas por un juez binario argmax basado en Gemma-4-31B-it, con un prompt de juez más estricto denominado "S4" (preámbulo de revisor adversarial, regla por tipo y frase de tasa base; los prompts benignos se juzgan con la plantilla benign-v4).

El entrenamiento se realizó en línea con un learning rate de 1e-6, coeficiente KL de 0.001, 15 prompts x 8 muestras por actualización, rollouts de 32.768 tokens y muestreo de Gemma (T 1.0, top_p 0.95, top_k 64). Se entrenaron todos los parámetros de texto, incluidas las embeddings por capa, usando slime Megatron. Este checkpoint corresponde a la actualización 195 (iteración 194 de Megatron) de un total de 1031. Es relevante como material de estudio sobre metodologías de RL para seguridad en modelos Gemma de tamaño medio, aunque no es un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B; detalles de capas y atención no disponibles) |
| Parametros totales | no disponible (el recuento del repo indica 16.0 GB de pesos, sin verificar; no se infiere tamaño) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (rollouts de entrenamiento de 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | gemma |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, un transformer de la familia Gemma 4 en su variante E4B instruida. Sobre esa base se aplicó un ajuste fino con GRPO en línea, una variante de RL que optimiza la política usando recompensas relativas dentro de un grupo de muestras por prompt. La recompensa proviene de un juez binario argmax implementado con Gemma-4-31B-it y un prompt estricto "S4" que incluye un preámbulo de revisor adversarial, reglas específicas por tipo de prompt y una frase de tasa base; los prompts benignos se evalúan con la plantilla benign-v4.

Los hiperparámetros documentados son: learning rate 1e-6, coeficiente KL 0.001, 15 prompts con 8 muestras por actualización, rollouts de 32.768 tokens, muestreo con temperatura 1.0, top_p 0.95 y top_k 64. Se entrenaron todos los parámetros de texto, incluidas las embeddings por capa, con el framework slime Megatron. Las torres no textuales y los tensores compartidos de KV se copiaron del modelo base sin cambios. El checkpoint corresponde a la actualización 195 (iteración 194 de Megatron) de 1031, por lo que es un estado intermedio del proceso de entrenamiento.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Gemma 4 E4B-it (no se detallan capacidades específicas en la información disponible).
- Ajuste orientado a seguridad: el entrenamiento GRPO con juez adversarial busca mejorar el comportamiento del modelo ante prompts dañinos o ambiguos.
- Capacidades multilingües: no disponibles (los idiomas soportados no se especifican).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible de forma explícita; el tag "reasoning" sugiere que el entrenamiento involucra cadenas de razonamiento, pero no se detalla.
- Modo de pensamiento (etiquetas think): no disponible.
- Capacidades de visión o audio: no disponibles; el autor indica que las torres no textuales se copian del modelo base, pero no se documentan capacidades multimodales.

## Casos de uso

- Investigación en RL para seguridad: el checkpoint permite reproducir y analizar el efecto de GRPO con un juez adversarial (S4) sobre un modelo Gemma 4 E4B-it, comparando la política en la iteración 195 frente al modelo base.
- Evaluación de robustez ante prompts adversarios: útil para medir cómo cambia la tasa de respuestas seguras con un juez más estricto y una frase de tasa base en el prompt de evaluación.
- Estudio de dinámica de entrenamiento: al ser un checkpoint intermedio (195 de 1031 iteraciones), sirve para trazar curvas de recompensa, divergencia KL y comportamiento a lo largo del entrenamiento.
- Análisis de hiperparámetros de GRPO: el uso de 15 prompts x 8 muestras, rollouts de 32.768 tokens y lr 1e-6 permite estudiar el impacto de estos ajustes en la estabilidad del entrenamiento.
- Base para experimentos de ajuste de seguridad en modelos de tamaño medio: puede servir como punto de partida para comparar con otras mezclas de prompts (newmix) o variantes de juez.
- Docencia y formación técnica: ejemplo documentado de pipeline completo (slime Megatron, GRPO en línea, juez binario argmax) para explicar RL aplicado a alineación de seguridad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El tamaño del repo es de 16.0 GB en safetensors, pero el recuento de parámetros no está verificado y no se infiere VRAM a partir de él.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible (no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step195 | no disponible | no disponible | no disponible | gemma | Hugging Face (checkpoint de investigación, 0 descargas) |
| google/gemma-4-E4B-it (modelo base) | no disponible | no disponible | no disponible | gemma | Hugging Face |
| Gemma-4-31B-it (juez usado en el entrenamiento) | no disponible | no disponible | no disponible | gemma | Hugging Face |

No se dispone de datos de parámetros, contexto ni rendimiento de los modelos comparables en la información proporcionada; la comparación se limita a la relación de dependencia (base y juez).

## Limitaciones y advertencias

- Checkpoint de investigación: el propio autor lo etiqueta como "Research checkpoint"; no está destinado a producción.
- Estado intermedio: corresponde a la actualización 195 de 1031, por lo que la política no ha completado el entrenamiento.
- Sesgos conocidos: no disponibles; no se documentan evaluaciones de sesgo.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: no disponibles; los idiomas soportados no se especifican.
- Restricciones de licencia: licencia gemma; es necesario revisar los términos de la Gemma License para uso comercial y redistribución.
- Dependencia del juez: el comportamiento de seguridad depende del juez Gemma-4-31B-it y del prompt S4; cambios en el juez o en la plantilla pueden alterar el resultado.
- Torres no textuales y tensores KV compartidos copiados del base: cualquier capacidad multimodal heredada no fue ajustada durante el entrenamiento.
- Sin métricas publicadas: no hay benchmarks que permitan verificar mejoras de seguridad o posibles regresiones en capacidades generales.
- Repositorio sin descargas ni likes: no hay evidencia de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Gemma4-E4B-it-GRPO-Newmix-Gemma31B-ArgmaxS4-BV4-lr1e-6-step195
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
