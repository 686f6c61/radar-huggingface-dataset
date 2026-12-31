# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step780

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step780 es un checkpoint de investigación publicado por thkim0305-SNU que consiste en un ajuste fino por refuerzo (online GRPO) del modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d). El objetivo declarado es mejorar el comportamiento de seguridad del modelo ante prompts dañinos, benignos y de consejo difícil, mediante una mezcla nueva de 15.456 prompts y un juez externo (Qwen3.8-27B) que aplica un prompt de evaluación H-Gen con Model Spec v2.

El entrenamiento emplea razón de aprendizaje 1e-6, coeficiente KL 0.001, 16 prompts por actualización con 8 muestras cada uno (p16), rollouts de hasta 32.768 tokens (los truncados reciben recompensa 0), semilla 43 y la infraestructura slime Megatron. El checkpoint corresponde a la actualización 780 de un total de 966, por lo que se trata de un punto intermedio y no del modelo final.

Su relevancia radica en que documenta una receta completa y reproducible de "safety tuning" con GRPO sobre un modelo de 4B, útil para investigar alineamiento de seguridad con recompensa basada en jueces LLM. El repositorio ocupa 9,3 GB en safetensors y se distribuye con licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, según el tag `qwen3_5`); detalles internos no disponibles |
| Parametros totales | 4B por nombre del modelo base (Qwen/Qwen3.5-4B-Base); recuento de parámetros sin verificar y no disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible como spec del modelo; el entrenamiento usó rollouts de hasta 32.768 tokens |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | No disponibles |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) y aplica un ajuste por refuerzo online con GRPO (Group Relative Policy Optimization). La mezcla de prompts de seguridad utilizada contiene 15.456 ejemplos: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil, con un enfoque descrito como "gap-fill + values-as-knowledge". La recompensa la otorga un juez Qwen3.8-27B que emplea un prompt de evaluación H-Gen con Model Spec v2, asignando una nota de 0 a 4 y concediendo recompensa 1 únicamente cuando la nota es 3 o 4.

Hiperparámetros del entrenamiento: lr 1e-6, KL 0.001, 16 prompts x 8 muestras por actualización, rollouts con límite de 32.768 tokens (un rollout cortado en el límite obtiene recompensa 0), semilla 43 y slime Megatron como infraestructura. El checkpoint publicado es la actualización 780 (iteración Megatron 779) de 966. Los tensores ajenos al modelo de texto entrenado se copian del modelo base. No se especifica número total de tokens de entrenamiento, composición ampliada del dataset ni si se aplicó RLHF/DPO adicional.

## Capacidades

- Generación de texto y razonamiento, heredados de Qwen3.5-4B-Base (etiqueta `reasoning` en el modelo).
- Ajuste específico para seguridad: manejo de prompts dañinos, benignos y de consejo difícil según Model Spec v2.
- El entrenamiento incluye rollouts largos (hasta 32.768 tokens) que pueden cubrir cadenas de razonamiento extensas; la model card menciona etiquetas think dentro del proceso de entrenamiento.
- Soporte de tool calling, function calling, agentes, visión o audio: no disponible (no se menciona en la información proporcionada).
- Capacidades multilingües: no disponibles.

## Casos de uso

- Investigación en alineamiento de seguridad: el checkpoint permite reproducir y estudiar el efecto de GRPO con juez LLM sobre un modelo de 4B, comparando la actualización 780 con el modelo base y con el checkpoint final (966) de la misma receta.
- Evaluación de métodos de recompensa basados en jueces: útil para analizar cómo un juez Qwen3.8-27B con Model Spec v2 (escala 0-4) influye en la tasa de rechazo y en la calidad de respuestas a prompts dañinos.
- Estudio del compromiso entre seguridad y utilidad: la mezcla incluye 5.533 prompts benignos y 3.182 de consejo difícil, lo que permite medir regresiones de capacidad en tareas legítimas tras el tuning de seguridad.
- Análisis de rollouts largos en RL: con 32.768 tokens por rollout y penalización por truncamiento, el modelo sirve para investigar el comportamiento de GRPO en generaciones extensas con etiquetas think.
- Punto de partida para ajustes posteriores: al estar bajo Apache-2.0 y en safetensors, puede emplearse como base de SFT o DPO adicional en proyectos de seguridad.
- Benchmarking de seguridad en modelos de 4B: comparar este checkpoint frente al Qwen3.5-4B-Base en conjuntos de prompts dañinos para cuantificar el efecto del tuning.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio (9,3 GB en safetensors) corresponde a los pesos y estados auxiliares del checkpoint; la VRAM real depende del tipo de precisión y no debe inferirse directamente de ese dato.
- GPU recomendadas: no disponibles en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponibles; el formato safetensors es compatible con frameworks estándar de inferencia, pero no se han documentado instrucciones.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen (este) | 4B (por nombre; sin verificar) | No disponible | Apache-2.0 | GRPO de seguridad con juez LLM | Hugging Face (0 descargas, checkpoint de investigación) |
| Qwen/Qwen3.5-4B-Base | 4B | No disponible | Apache-2.0 | Modelo base sin tuning de seguridad | Hugging Face |
| Otros modelos de 4B ajustados para seguridad | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento comparativo ni de alternativas documentadas en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualización 780 de 966) declarado explícitamente como "research checkpoint"; no debe asumirse comportamiento equivalente al del modelo final.
- El recuento de parámetros no está verificado; el dato de 4B proviene únicamente del nombre del modelo base.
- No hay benchmarks ni evaluaciones publicadas que respalden el efecto del tuning de seguridad.
- La recompensa depende de un único juez (Qwen3.8-27B) con un prompt específico (H-Gen, Model Spec v2); existe riesgo de sobreoptimización al juez y de sesgos derivados de su criterio.
- Los rollouts truncados a 32.768 tokens reciben recompensa 0, lo que puede penalizar sistemáticamente respuestas largas durante el entrenamiento.
- Sesgos conocidos, riesgos de alucinación, idiomas soportados y limitaciones de contexto: no disponibles en la información proporcionada.
- Licencia Apache-2.0: sin restricciones de uso comercial conocidas, pero al ser un checkpoint de investigación se recomienda validación previa a producción.
- Repositorio sin descargas ni likes en el momento de la consulta; clase `pipeline` no definida, por lo que el uso con `transformers` requiere configuración manual.

## Enlaces

- [Modelo en Hugging Face](https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step780)
- [Modelo base Qwen/Qwen3.5-4B-Base](https://huggingface.co/Qwen/Qwen3.5-4B-Base)
- No se encontraron otros enlaces (papers, blogs, repos o demos) en la información proporcionada.
