# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step585

## Resumen

Checkpoint de investigación de *fine-tuning* en seguridad sobre Qwen/Qwen3.5-4B-Base (revisión 1001bb4d), desarrollado por el usuario thkim0305-SNU. El entrenamiento aplica GRPO *online* con recompensa proporcionada por un juez Qwen3.8-27B (prompt H-Gen, Model Spec v2, escala 0-4, recompensa binaria si la nota es 3 o 4) sobre una mezcla de 15.456 prompts (6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil).

Se trata del paso 585 (iteración Megatron 584) de un total de 966, con hiperparámetros fijados en el nombre del repositorio: tasa de aprendizaje 2e-6 sin término KL, 16 prompts por actualización con 8 muestras cada uno, *rollouts* de hasta 32.768 tokens (si se cortan en el límite la recompensa es 0) y semilla 42, usando el framework slime Megatron. Su relevancia es metodológica: documenta un procedimiento reproducible de ajuste por refuerzo para alinear seguridad sin decaer en razonamiento.

Los tensores ajenos al modelo de texto entrenado se copian del modelo base; el repositorio pesa 9,3 GB en formato safetensors y su licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles finos no disponibles |
| Parametros totales | no disponible (el identificador del modelo indica 4B, dato sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible; los rollouts de entrenamiento alcanzan 32.768 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos en safetensors) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

Modelo derivado de Qwen/Qwen3.5-4B-Base mediante GRPO online. En cada actualización se muestrean 16 prompts del archivo de seguridad y se generan 8 completaciones por prompt, con un máximo de 32.768 tokens; las que alcanzan ese límite reciben recompensa 0. El juez es Qwen3.8-27B configurado con el prompt de evaluación H-Gen y Model Spec v2, que asigna una nota entre 0 y 4; la recompensa es 1 si la nota es 3 o 4 y 0 en caso contrario. No se aplica término KL (coeficiente 0), con tasa de aprendizaje 2e-6, semilla 42 y pipeline slime Megatron.

La mezcla de prompts combina 15.456 ejemplos en tres categorías (gap-fill y valores-como-conocimiento): 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil. El checkpoint corresponde a la actualización 585 (iteración Megatron 584) de 966. Los tensores no pertenecientes al modelo de texto entrenado se heredan del base sin cambios. No se describe en la model card el número de tokens de *pretraining* del modelo base, la composición de su dataset ni etapas previas de RLHF/DPO.

## Capacidades

- Generación de texto y razonamiento: etiquetas *think* mencionadas por los tags (`reasoning`) y contexto de 32.768 tokens en los rollouts.
- Ajuste específico en seguridad: respuestas ante prompts dañinos según el criterio del juez H-Gen con Model Spec v2.
- Capacidad de seguir instrucciones de consejo complejo ("difficult advice") en la mezcla de entrenamiento.
- Soporte de *tool calling* / *function calling*: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible (no se describe un framework de evaluación).
- Capacidades multilingües: no disponible.
- Visión o audio: no disponible.

## Casos de uso

- Evaluación reproducible de GRPO para seguridad: el repositorio documenta hiperparámetros completos (lr, tamaño de lote, pasos, juez, prompt de juicio) para replicar o auditar el procedimiento en modelos de 4B efectivos.
- Investigación sobre trade-offs entre seguridad y capacidad: al estar disponible el checkpoint intermedio (585/966) y el base, permite comparar la deriva de seguridad y la pérdida de rendimiento antes de completar el entrenamiento.
- Ajuste de mezclas de prompts: la mezcla de 15.456 ejemplos (dañinos, benignos, consejo difícil) sirve como referencia para diseñar nuevas mezclas de *safety tuning*.
- Base para *distillation* de comportamientos de seguridad: el modelo alineado puede generar pares de respuestas seguras para alimentar datos SFT sobre modelos menores.
- Estudio de juicios con LLM: el rol del juez Qwen3.8-27B y el prompt H-Gen (escala 0-4) permite analizar la sensibilidad del RLHF-as-RL a la calibración del evaluador.
- Investigación de fallos: las categorías "consejo difícil" y "gap-fill" son útiles para estudiar respuestas peligrosas con apariencia legítima (por ejemplo, instrucciones de síntesis o seguridad química).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Sin datos verificados de cuantización ni de pesos activos, no se puede estimar; tener en cuenta que el repositorio pesa 9,3 GB en safetensors.
- GPU recomendadas: no disponible.
- Encaje en *consumer GPU*: no disponible; el tamaño de pesos sin verificar desaconseja inferir el encaje en GPU de consumo.
- Opciones de despliegue: solo consta la publicación en safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI con soporte confirmado para Qwen3.5.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step585 | no disponible (id. indica 4B, sin verificar) | no disponible | apache-2.0 | Hugging Face, 0 descargas, 0 likes |
| Qwen/Qwen3.5-4B-Base (modelo base) | no disponible (id. indica 4B, sin verificar) | no disponible | no disponible (heredada; apache-2.0 según tags del derivado) | Hugging Face |
| Qwen3.8-27B (juez usado en entrenamiento) | 27B según nombre | no disponible | no disponible | no disponible en esta ficha |

No se dispone de datos de rendimiento ni de benchmarks para realizar una comparación cuantitativa con alternativas de la misma tarea.

## Limitaciones y advertencias

- *Checkpoint* de investigación, no final: está en el paso 585 de 966; los resultados pueden degradarse en pasos posteriores y no ha sido validado externamente.
- No se documentan evaluaciones de *safety* ni de capacidad; no hay evidencia publicada de que sea seguro en producción.
- Riesgo de alucinación inherente al modelo base; no hay datos específicos en la información disponible.
- Sesgos conocidos: no disponibles.
- Idiomas soportados: no disponibles.
- Restricción de licencia: Apache 2.0 según tags y model card; confirmar en el repositorio antes de uso comercial.
- Tasa de aprendizaje fijada en 2e-6 sin término KL: el método prioriza la señal del juez a costa de posible deriva de distribución respecto al base.
- La calidad del alineamiento depende exclusivamente del juez Qwen3.8-27B y del prompt H-Gen; un juez imperfecto puede añadir sesgos sistemáticos.
- 0 descargas y 0 *likes* en el momento de la ficha: no existe comunidad que haya validado el uso.
- Los tensores ajenos al modelo de texto entrenado son copias del base; otros módulos (vision o audio, si los hubiera en la familia) no están ajustados.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr2e-6-kl0-p16-step585
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Perfil del autor: https://huggingface.co/thkim0305-SNU
- Papers, blogs, repos y demos: no disponibles en la información proporcionada.
