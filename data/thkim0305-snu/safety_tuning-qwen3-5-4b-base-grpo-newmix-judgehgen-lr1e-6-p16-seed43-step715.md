# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step715

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step715 es un checkpoint de investigación derivado de Qwen/Qwen3.5-4B-Base, publicado por el usuario thkim0305-SNU en Hugging Face bajo licencia Apache 2.0. Consiste en un ajuste fino mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) orientado a seguridad, entrenado sobre una mezcla nueva de prompts de seguridad que combina relleno de huecos y "valores como conocimiento". El checkpoint corresponde a la actualización 715 de un total de 966 planificadas.

El modelo emplea un juez externo basado en Qwen3.8-27B con el prompt de evaluación H-Gen y Model Spec v2, que asigna una nota de 0 a 4 y otorga recompensa 1 cuando la nota es 3 o 4. Se trata de un checkpoint intermedio de un proceso de entrenamiento más amplio, no de un modelo final publicado para producción, y no incluye datos de benchmarks ni idiomas declarados en su ficha.

Su relevancia radica en documentar una metodología reproducible de alineamiento de seguridad sobre un modelo base de 4B parámetros, lo que permite a investigadores analizar el efecto del RL con juez externo sobre el comportamiento de seguridad de Qwen3.5-4B-Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Qwen/Qwen3.5-4B-Base; detalles de la arquitectura interna no disponibles) |
| Parametros totales | 4B (según la denominación del modelo base; alcance no verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los rollouts de entrenamiento se limitan a 32.768 tokens) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ/GPTQ no publicadas) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y se somete a GRPO online sobre una mezcla de prompts de seguridad denominada "Newmix", compuesta por 15.456 prompts: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil. La recompensa la proporciona un juez Qwen3.8-27B que aplica el prompt de evaluación H-Gen con Model Spec v2, con escala de notas 0 a 4 y recompensa 1 si la nota es 3 o 4. Los hiperparámetros incluyen tasa de aprendizaje 1e-6, coeficiente KL de 0.001, 16 prompts × 8 muestras por actualización, rollouts de 32.768 tokens (un rollout truncado en el límite recibe recompensa 0) y semilla 43, ejecutado con slime Megatron. Este checkpoint corresponde a la actualización 715 (iteración Megatron 714) de 966. Los tensores fuera del modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generación de texto y razonamiento en el modelo base Qwen3.5-4B-Base, con ajuste adicional orientado a comportamiento seguro.
- Aprendizaje por refuerzo guiado por juez externo (Qwen3.8-27B con prompt H-Gen y Model Spec v2) para mejorar respuestas ante prompts dañinos.
- Rollouts de hasta 32.768 tokens durante el entrenamiento, lo que sugiere capacidad de generación extensa en el modelo.
- Capacidad de tool calling, agentes, visión o audio: no disponible en la información proporcionada.
- Idiomas y capacidades multilingües: no disponible.

## Casos de uso

- Investigación en alineamiento de seguridad: analizar la curva de efectividad del GRPO con juez externo sobre Qwen3.5-4B-Base comparando checkpoints intermedios como esta actualización 715 frente a la versión final 966.
- Reproducción de experimentos: usar los hiperparámetros documentados (lr 1e-6, KL 0.001, semilla 43, slime Megatron) para reproducir o extender la metodología de entrenamiento.
- Estudio del efecto de la composición de datos de seguridad: evaluar cómo la mezcla de 6.741 prompts dañinos, 5.533 benignos y 3.182 de consejo difícil influye en el trade-off entre seguridad y utilidad.
- Base de fine-tuning posterior: partir de un modelo con seguridad reforzada por RL para tareas específicas de dominio, siempre que se valide el rendimiento del checkpoint intermedio.
- Análisis de robustez ante jailbreaks: someter el checkpoint a baterías de ataques de jailbreak para medir la resistencia adquirida durante el entrenamiento RL.
- Demostraciones académicas de recompensas modeladas por juez: ilustrar el uso de rúbricas Model Spec v2 (notas 0-4) en pipelines de RLHF/GRPO.
- Benchmarking de seguridad en modelos de 4B: comparar el checkpoint frente a Qwen3.5-4B-Base original en tareas de rechazo de peticiones dañinas y utilidad en peticiones benignas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; de forma orientativa para un modelo de 4B parámetros, pesos en FP16 ocuparían aproximadamente 8 GB y en cuantización de 4 bits en torno a 2,5-3 GB, pero estos valores son estimaciones no confirmadas por el autor.
- GPU recomendadas: no disponibles.
- Encaje en GPU de consumo: no confirmado; no obstante, el tamaño de repositorio de 9,3 GB (correspondiente a pesos safetensors en precisión de 16 bits aproximadamente) sugiere que sería viable en GPUs con al menos 12-16 GB de VRAM, sin confirmación del autor.
- Opciones de despliegue: no disponibles en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen (este) | 4B (no verificado) | no disponible | no disponible | Apache 2.0 | Hugging Face, checkpoint de investigación |
| Qwen/Qwen3.5-4B-Base | 4B (según denominación) | no disponible | no disponible | Apache 2.0 | Hugging Face, modelo base |
| Otros checkpoints GRPO de seguridad del mismo autor | no disponible | no disponible | no disponible | Apache 2.0 | Hugging Face (parcial) |
| Qwen3.8-27B (juez del entrenamiento) | 27B (según denominación) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualización 715 de 966), por lo que no representa el modelo final del entrenamiento.
- La model card lo identifica explícitamente como "Research checkpoint", no destinado a producción.
- No se han publicado benchmarks, idiomas, contexto ni métricas de rendimiento.
- Riesgo de alucinación y sesgos: no evaluados en la información disponible.
- La recompensa durante el entrenamiento la otorga un juez LLM (Qwen3.8-27B con Model Spec v2), por lo que el comportamiento aprendido puede reflejar los sesgos y errores del juez.
- Los tensores fuera del modelo de texto entrenado se copian del modelo base, lo que puede producir inconsistencias si el proceso de RL afectó a otras componentes.
- La licencia Apache 2.0 permite uso comercial, pero el autor no garantiza idoneidad para ello.
- Restricciones de idioma: no se declaran idiomas soportados.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step715
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Perfil del autor: https://huggingface.co/thkim0305-SNU
