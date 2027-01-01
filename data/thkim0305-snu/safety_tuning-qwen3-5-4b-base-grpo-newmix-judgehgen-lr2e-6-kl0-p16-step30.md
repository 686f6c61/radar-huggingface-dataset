# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step30

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step30 es un checkpoint de investigación resultado de un ajuste fino con RL (GRPO online) sobre el modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) del autor thkim0305-SNU. El objetivo es la alineación de seguridad: incrementar la adherencia del modelo a especificaciones de comportamiento seguro mediante recompensas de un juez LLM externo (Qwen3.8-27B) que evalúa las respuestas generadas con el prompt de juicio H-Gen y la Model Spec v2 en una escala de 0 a 4.

El entrenamiento se realiza sobre una mezcla de 15.456 prompts (6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil), con un esquema GRPO sin término KL (coeficiente 0), 16 prompts x 8 muestras por actualización y rollouts de hasta 32.768 tokens. El checkpoint corresponde a la actualización 30 de 966. Es relevante como artefacto de investigación para estudiar dinámicas de GRPO aplicado a seguridad, no como modelo listo para producción.

El modelo hereda la arquitectura y el tamaño nominal de 4B parámetros del base (etiqueta Qwen3.5-4B-Base), con licencia Apache 2.0 y pesos en safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5, según modelo base) |
| Parametros totales | 4B (según nomenclatura del modelo base; recuento no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (rollouts de entrenamiento de hasta 32.768 tokens) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y aplica GRPO (Group Relative Policy Optimization) online. Cada actualización muestrea 16 prompts y 8 respuestas por prompt, con rollouts capados a 32.768 tokens (un rollout truncado en el límite recibe recompensa 0). La tasa de aprendizaje es 2e-6, el coeficiente de KL es 0 y la semilla es 42; el stack de entrenamiento es slime sobre Megatron.

La señal de recompensa proviene de un juez Qwen3.8-27B que puntúa cada respuesta con el prompt H-Gen bajo la Model Spec v2: la calificación va de 0 a 4 y la recompensa es 1 si la nota es 3 o 4, y 0 en caso contrario. La mezcla de datos de entrenamiento tiene 15.456 prompts: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil, descrita como «gap-fill + values-as-knowledge». Este checkpoint es la actualización 30 (iteración 29 de Megatron) de un total de 966; los tensores ajenos al modelo de texto entrenado se copian del base.

## Capacidades

- Generación de texto y razonamiento heredados del Qwen3.5-4B-Base.
- Modo de razonamiento potencialmente activado por las etiquetas think que emplea el base.
- Alineación específica de seguridad evaluada mediante un juez externo con escala 0-4 (Model Spec v2).
- Refuerzo del comportamiento seguro tanto sobre prompts dañinos como benignos y de consejo difícil.
- Capacidades multilingües y de tool calling: no confirmadas en la información disponible para este checkpoint.

## Casos de uso

- Estudio de dinámicas de GRPO en seguridad: analizar la evolución de la recompensa del juez entre actualizaciones del entrenamiento (etapa 30 de 966) y comparar con el base.
- Evaluación de jueces LLM (LLM-as-a-judge): emplear este checkpoint como sujeto de prueba frente al juez Qwen3.8-27B y medir la tasa de aceptación (nota ≥ 3).
- Investigación sobre calibración entre prompts dañinos, benignos y de consejo difícil: comparar tasas de rechazo y utilidad con el conjunto de 15.456 prompts descrito.
- Desarrollo de prompts de juicio: validar el prompt H-Gen frente a variantes alternativas sobre las respuestas del modelo.
- Reproducción de experimentos: reutilizar los hiperparámetros (lr 2e-6, KL 0, 16x8, 32.768 tokens, semilla 42) como punto de partida para ablaciones.
- Análisis de rollouts largos: inspeccionar el efecto del límite de 32.768 tokens y de la penalización de recompensa 0 en respuestas truncadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamaño del repositorio es de 9,3 GB en safetensors; el modelo base se etiqueta como 4B pero el recuento de parámetros no está verificado, por lo que no se infiere la VRAM a partir de él.
- GPU recomendadas: no disponibles en la información proporcionada.
- Cabeza en GPU de consumo: no disponible; con un tamaño de pesos de 9,3 GB en precisión de almacenamiento, una GPU de 24 GB (por ejemplo, RTX 4090) sería candidata razonable, pero no se confirma.
- Opciones de despliegue: no especificadas por el autor; al ser un modelo Qwen3.5 con pesos safetensors es previsible compatibilidad con stacks estándar (vLLM, TGI), supeditada a la disponibilidad de implementación para qwen3_5.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (safety GRPO step 30) | 4B (no verificado) | no disponible | sin benchmarks | Apache 2.0 | Hugging Face (repo de investigación) |
| Qwen/Qwen3.5-4B-Base | 4B (no verificado) | no disponible | sin benchmarks publicados en la información disponible | Apache 2.0 | Hugging Face |
| Alternativas de ajuste de seguridad sobre bases Qwen | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint de investigación en una etapa temprana del entrenamiento (actualización 30 de 966); no se recomienda su uso en producción.
- Sin evaluaciones de benchmarks publicadas: no hay evidencia cuantitativa de mejora frente al modelo base.
- Sesgos conocidos: no disponibles; el ajuste se guía por un juez automático (Qwen3.8-27B) y puede heredar los sesgos y errores de dicho juez.
- Riesgo de alucinación: no evaluado en la información disponible.
- Limitaciones de contexto e idioma: no disponibles; el límite de 32.768 tokens de los rollouts corresponde al entrenamiento, no a la ventana de inferencia.
- Licencia Apache 2.0: permite uso comercial, pero al ser un artefacto de investigación sin validación, el aviso de uso responsable aplica plenamente.
- Tensores ajenos al modelo de texto provienen del base; cualquier cambio no documentado en el base afecta a este checkpoint.
- El recuento de parámetros no está verificado y no debe usarse para inferir tamaño de pesos o VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step30
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Otros enlaces (papers, blogs, repos, demos): no disponibles.
