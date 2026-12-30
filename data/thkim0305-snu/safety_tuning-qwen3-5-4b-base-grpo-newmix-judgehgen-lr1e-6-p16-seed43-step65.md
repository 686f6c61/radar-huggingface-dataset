# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step65

## Resumen

Checkpoint de investigación obtenido mediante ajuste fino con GRPO en línea (online GRPO) sobre el modelo base Qwen/Qwen3.5-4B-Base (revisión 1001bb4d). Lo desarrolla el usuario thkim0305-SNU y su objetivo es el entrenamiento en seguridad (safety tuning) y razonamiento, aplicando una mezcla nueva de prompts de seguridad que combina relleno de huecos (gap-fill) y valores como conocimiento (values-as-knowledge).

El entrenamiento cubre 15.456 prompts divididos en 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil, con recompensa otorgada por un juez Qwen3.8-27B usando el prompt de evaluación H-Gen con Model Spec v2 (calificación 0-4; recompensa 1 si la nota es 3 o 4). Se trata de la actualización 65 (iteración 64 de Megatron) de un total de 966, por lo que es un punto intermedio del proceso, no un modelo final.

Es relevante porque documenta una metodología concreta de RL para alineamiento de seguridad sobre una base de 4.000 millones de parámetros, con hiperparámetros trazables (lr 1e-6, KL 0,001, 16 prompts x 8 muestras por actualización, rollouts de 32.768 tokens, semilla 43) y el framework slime Megatron. El contexto de 32.768 tokens en los rollouts sugiere una ventana de contexto amplia, aunque no se especifica explícitamente la longitud oficial del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5); detalles internos no disponibles |
| Parametros totales | 4B (según nomenclatura del modelo base); recuento sin verificar |
| Parametros activos | no disponible (no consta que sea MoE) |
| Longitud de contexto | No especificada; los rollouts de entrenamiento usan 32.768 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d), un transformer de aproximadamente 4.000 millones de parámetros. Sobre él se aplica un proceso de online GRPO con el framework slime Megatron. La mezcla de prompts nueva contiene 15.456 ejemplos: 6.741 dañinos, 5.533 benignos y 3.182 de consejo difícil, diseñados con las estrategias de gap-fill y values-as-knowledge.

La recompensa la calcula un juez Qwen3.8-27B que emplea el prompt H-Gen con Model Spec v2, con escala de calificación 0-4 y recompensa binaria (1 si la nota es 3 o 4). Los hiperparámetros son: lr 1e-6, coeficiente KL 0,001, 16 prompts x 8 muestras por actualización, rollouts de hasta 32.768 tokens (un rollout truncado en el límite recibe recompensa 0), semilla 43. El checkpoint corresponde a la actualización 65 de 966. Los tensores ajenos al modelo de texto entrenado se copian del modelo base. No se detalla la composición del dataset preentrenado ni si hubo RLHF o DPO adicionales.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.5-4B-Base y ajustados parcialmente hacia comportamiento seguro.
- Alineamiento de seguridad: el entrenamiento GRPO con juez penaliza respuestas dañinas y recompensa respuestas correctas ante prompts sensibles (calificación 3 o 4).
- Manejo de prompts de consejo difícil mediante la estrategia values-as-knowledge.
- Rollouts de hasta 32.768 tokens, lo que implica capacidad de razonamiento extendido durante el entrenamiento; la ventana de contexto efectiva del modelo no está documentada.
- Capacidades multilingües: no disponibles en la información.
- Tool calling / function calling: no disponible.
- Capacidades de visión o audio: no disponibles.
- Etiquetas think: no se mencionan en la model card.

## Casos de uso

- Evaluación de metodologías de seguridad en RL: este checkpoint intermedio permite estudiar la evolución de la tasa de cumplimiento con el juez a lo largo de las 966 actualizaciones, comparando puntos de control como el paso 65 frente a otros.
- Investigación en jueces LLM para recompensas: validar si el esquema Qwen3.8-27B con H-Gen y Model Spec v2 produce señales consistentes frente a prompts dañinos, benignos y de consejo difícil.
- Filtrado de contenido en prototipos: usar el modelo como filtro o clasificador generativo para detectar solicitudes dañinas en aplicaciones de chat, aunque su licencia Apache-2.0 permite pruebas sin restricciones comerciales.
- Reproducibilidad de experimentos de GRPO: los hiperparámetros, la semilla (43) y el framework slime Megatron permiten reproducir o extender el entrenamiento en entornos académicos con GPU de centro de datos.
- Análisis de comportamiento de razonamiento: los rollouts de 32.768 tokens sirven para estudiar cadenas de razonamiento largas en tareas de consejo difícil.
- Punto de partida para experimentos de ablación: comparar esta mezcla (gap-fill + values-as-knowledge) con mezclas clásicas de refuerzo de seguridad sobre el mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información; el repositorio ocupa 9,3 GB en safetensors, dato que no debe usarse para estimar VRAM.
- GPU recomendadas: no disponibles; por tamaño del modelo base (4B), en categoría general cabe en GPU de consumo con cuantización, pero no hay datos concretos en la ficha.
- Cabe en GPU de consumo: no disponible en la información.
- Opciones de despliegue: no disponibles (no se mencionan vLLM, llama.cpp, Ollama ni TGI).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Estado |
|---|---|---|---|---|
| Este checkpoint (Qwen3.5-4B-Base + GRPO, paso 65) | 4B (sin verificar) | no disponible | Apache-2.0 | Checkpoint de investigación intermedio |
| Qwen/Qwen3.5-4B-Base | 4B | no disponible | Apache-2.0 | Modelo base oficial |
| Juez Qwen3.8-27B | 27B | no disponible | no disponible | Usado como evaluador en este entrenamiento |

No constan otros checkpoints de la misma familia de experimentos ni modelos comparables con datos de rendimiento en la información proporcionada.

## Limitaciones y advertencias

- Es un checkpoint intermedio (actualización 65 de 966), por lo que no representa el estado final del ajuste y su comportamiento de seguridad puede no estar consolidado.
- Es un checkpoint de investigación; no hay garantías de calidad para producción.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinación: no evaluado en la información; inherente a los modelos de la familia Qwen3.5.
- Idiomas soportados no documentados; el comportamiento multilingüe no está verificado.
- Ventana de contexto no especificada: los rollouts de entrenamiento de 32.768 tokens no implican necesariamente esa ventana en inferencia.
- Licencia Apache-2.0: permite uso comercial, pero al derivar de Qwen/Qwen3.5-4B-Base conviene revisar los términos del modelo base.
- Los tensores ajenos al modelo de texto entrenado se copian del modelo base, lo que puede introducir discrepancias si se modificaron componentes auxiliares.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-JudgeHGen-lr1e-6-p16-seed43-step65
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información disponible.
