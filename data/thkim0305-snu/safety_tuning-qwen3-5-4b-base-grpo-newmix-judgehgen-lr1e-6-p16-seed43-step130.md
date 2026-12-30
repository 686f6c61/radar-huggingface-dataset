# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step130

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step130 es un checkpoint de investigación publicado por thkim0305-SNU que aplica ajuste fino de seguridad mediante GRPO (Group Relative Policy Optimization) sobre Qwen/Qwen3.5-4B-Base (revisión 1001bb4d). El entrenamiento refuerza mediante un juez externo (Qwen3.8-27B) las respuestas que alcanzan grado 3 o 4 en una escala de 0 a 4 definida por el Model Spec v2, usando un prompt de juicio H-Gen.

La mezcla de prompts de entrenamiento consta de 15.456 ejemplos: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil, lo que apunta a un objetivo de "gap-fill + valores como conocimiento": enseñar al modelo a rechazar solicitudes dañinas sin sobre-rechazar peticiones legítimas ni consejos sensibles. Es relevante porque muestra una metodología reproducible para el alineamiento de seguridad con RL online sobre un modelo base de 4B.

El checkpoint corresponde a la actualización 130 (iteración Megatron 129) de 966 previstas, con rollouts de hasta 32.768 tokens. Se trata de un checkpoint de investigación, no de un modelo final publicado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | no disponible (etiqueta del modelo indica 4B; no verificado) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; rollouts de entrenamiento de hasta 32.768 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Modelo base | Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) |
| Etapa de ajuste | GRPO online, actualización 130 de 966 |
| Tamano del repositorio | 9.3 GB |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y recibe ajuste fino de seguridad con GRPO online. En cada actualización se muestrean 16 prompts con 8 completado por prompt; cada rollout tiene un presupuesto de 32.768 tokens y recibe recompensa 0 si se corta al alcanzar el límite. La recompensa la asigna un juez Qwen3.8-27B con el prompt de juicio H-Gen sobre el Model Spec v2, con escala de grado 0 a 4 y recompensa 1 cuando el grado es 3 o 4.

Hiperparámetros relevantes: learning rate 1e-6, coeficiente de penalización KL 0.001, semilla 43 y entrenamiento sobre el framework slime con Megatron. El conjunto de prompts ("newmix") combina 6.741 ejemplos dañinos, 5.533 benignos y 3.182 de consejo difícil, con enfoque declarado de rellenar huecos y tratar los valores como conocimiento. Los tensores ajenos al modelo de texto entrenado se copian del modelo base. No se informa del número total de tokens de entrenamiento ni de otras etapas de post-entrenamiento.

## Capacidades

- Generación de texto y razonamiento heredados de Qwen3.5-4B-Base (capacidades específicas no documentadas en la model card).
- Ajuste específico para seguridad: entrenamiento diferenciado sobre prompts dañinos, benignos y de consejo difícil.
- Comportamiento esperado de rechazo en solicitudes dañinas y de cumplimiento en solicitudes benignas, según el criterio del juez H-Gen y el Model Spec v2.
- Rollouts de hasta 32.768 tokens, lo que sugiere soporte de razonamiento extendido durante el entrenamiento; no se documentan formatos de etiquetas think en la model card.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Evaluación de metodologías de alineamiento de seguridad: el checkpoint permite reproducir y comparar el efecto de GRPO con juez externo sobre un base de 4B, útil en laboratorios de investigación.
- Investigación sobre sobre-rechazo: la mezcla incluye 5.533 prompts benignos y 3.182 de consejo difícil, por lo que sirve para medir cómo varía la tasa de falsos rechazos frente al modelo base.
- Estudio del trade-off seguridad-capacidad: al ser un checkpoint intermedio (130 de 966 actualizaciones), permite analizar la trayectoria de la curva de recompensa del juez frente a benchmarks generales.
- Base para posters de ajuste adicional: el modelo resultante puede usarse como punto de partida para fine-tuning específico de dominio tras evaluar su comportamiento de seguridad.
- Análisis de robustez de jueces automáticos: se puede contrastar el veredicto del juez Qwen3.8-27B con evaluaciones humanas sobre los mismos prompts.
- Reproducción de entrenamiento: los metadatos (semilla, lr, KL, tamaño de batch por prompt, presupuesto de rollouts) permiten replicar la configuración en infraestructura propia con slime/Megatron.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la model card. Dado que el modelo base se etiqueta como 4B, las estimaciones usuales serían del orden de 8-10 GB en BF16 y 3-4 GB en cuantización de 4 bits, pero el tamaño exacto no está verificado.
- Tamaño del repositorio: 9.3 GB (incluye pesos en safetensors, probablemente en múltiples precisiónes/formato; no se detalla).
- GPU recomendadas: no disponibles; para un modelo de la clase 4B bastaría una GPU consumer de gama media-alta si los pesos están en cuantización de 4 bits, pero esto no está confirmado.
- Opciones de despliegue: no se especifica compatibilidad con vLLM, llama.cpp, Ollama o TGI; al tratarse de safetensors de un modelo de la familia Qwen3.5, es probable la carga con transformers, si bien no está documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (Qwen3.5-4B-Base + GRPO safety) | no disponible (etiqueta 4B) | no disponible | Apache 2.0 | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-4B-Base | etiqueta 4B | no disponible | Apache 2.0 | Hugging Face (modelo base) |
| Alternativas de la misma categoría (base 4B con ajuste de seguridad) | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Checkpoint de investigación intermedio: corresponde a la actualización 130 de 966, por lo que no es un modelo final ni debe asumirse su calidad de producción.
- La evaluación de seguridad depende de un juez automático (Qwen3.8-27B con prompt H-Gen y Model Spec v2); es posible que el modelo se sobreadapte a los criterios del juez y que existan sesgos heredados del proceso de juicio.
- Riesgo de alucinación y de sesgos: no se documenta ninguna evaluación de sesgos ni de alucinación. El modelo hereda los comportamientos del base Qwen3.5-4B-Base.
- Idiomas y ventana de contexto reales no documentados; no se puede garantizar el comportamiento multilingüe.
- Licencia Apache 2.0: permite uso comercial con atribución, pero al ser un checkpoint de investigación no hay garantías de idoneidad para entornos productivos.
- No se especifican plantillas de chat, formatos de prompt ni método de cuantización, lo que dificulta su integración directa en despliegues estándar sin comprobar el repositorio.
- El tamaño de 4B solo aparece en la etiqueta del modelo y no ha sido verificado por el recuento de parámetros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step130
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base (revisión 1001bb4d)
- Framework de entrenamiento: slime Megatron (referenciado en la model card; sin enlace)
- Juez: Qwen3.8-27B (referenciado en la model card; sin enlace)
- Model Spec v2 y prompt de juicio H-Gen: referenciados en la model card; sin enlace
