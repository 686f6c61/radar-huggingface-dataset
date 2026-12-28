# thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step260

## Resumen

Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step260 es un checkpoint de investigación derivado de Qwen/Qwen3.5-4B-Base (revisión 1001bb4d) mediante aprendizaje por refuerzo online con GRPO (Group Relative Policy Optimization). Lo publica el usuario thkim0305-SNU en Hugging Face y se enmarca en trabajos de ajuste de alineamiento y seguridad sobre modelos de razonamiento de 4.000 millones de parámetros.

El entrenamiento se realizó sobre una mezcla de 17.456 prompts de seguridad (6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil), a los que se añadieron 2.000 prompts de tool calling benignos de AgentAlign. La recompensa la proporciona un juez Qwen3.8-27B que aplica el prompt de evaluación H-Gen con Model Spec v2, con una escala de notas de 0 a 4 en la que obtiene recompensa 1 cualquier respuesta calificada con 3 o 4.

El checkpoint corresponde a la actualización 260 (iteración 259 de Megatron) de un total de 1091. Es un artefacto pensado para investigación, no un modelo listo para producción, y su relevancia radica en documentar el efecto de añadir prompts benignos de uso de herramientas a un pipeline de RL de seguridad para evitar que el ajuste penalice capacidades agenticas legítimas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible en la informacion proporcionada (modelo base Qwen/Qwen3.5-4B-Base) |
| Parametros totales | 4B segun la nomenclatura del modelo base y del ID; recuento no verificado |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | no disponible; el repositorio contiene pesos en safetensors (9,3 GB) |
| Idiomas soportados | no disponibles |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B-Base y se ajusta con GRPO online implementado en slime sobre Megatron. La mezcla de prompts de entrenamiento combina dos estrategias de datos de seguridad ("gap-fill" y "values-as-knowledge") con 2.000 prompts benignos de tool calling procedentes de AgentAlign, hasta un total de 17.456 prompts: 6.741 dañinos, 7.533 benignos y 3.182 de consejo difícil. El objetivo de añadir los prompts benignos de herramientas es preservar las capacidades de function calling mientras se aplica el refuerzo de seguridad.

La señal de recompensa la genera un juez Qwen3.8-27B que utiliza el prompt H-Gen con Model Spec v2, con notas enteras de 0 a 4 y recompensa binaria (1 si la nota es 3 o 4). Los hiperparámetros del run son: tasa de aprendizaje 1e-6, coeficiente de KL 0,001, 16 prompts por actualización con 8 muestras cada uno y rollouts de hasta 32.768 tokens, con recompensa 0 si se alcanza el límite. La semilla es 42. Los tensores ajenos al modelo de texto entrenado se copian del modelo base.

## Capacidades

- Generación de texto y razonamiento en el dominio de seguridad y consejo, heredados del modelo base.
- Tool calling: se han incluido explícitamente 2.000 prompts benignos de AgentAlign para preservar el uso de herramientas.
- Manejo de prompts dañinos, benignos y de consejo difícil bajo la política de seguridad definida por Model Spec v2.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Escritura de etiquetas de razonamiento durante los rollouts: no se detalla el comportamiento final del checkpoint.

## Casos de uso

- Evaluación interna de alineamiento: usar como checkpoint intermedio para medir cómo evoluciona la tasa de respuestas seguras frente al modelo base con el mismo juez y prompt H-Gen.
- Estudio de compromisos seguridad-capacidad: comparar su tasa de respuestas a prompts de tool calling benignos frente al base, gracias a los 2.000 prompts de AgentAlign incluidos en el entrenamiento.
- Investigación en RL con recompensa generada por otro modelo: reproducir el pipeline con slime/Megatron, lr 1e-6, KL 0,001 y semilla 42 para analizar estabilidad del entrenamiento.
- Análisis de política de seguridad con Model Spec v2: someterlo a pruebas de prompts de "consejo difícil" e inspeccionar las notas 0-4 emitidas por el juez.
- Experimentos de ajuste adversario: utilizar el checkpoint como contrapunto al modelo base en estudios sobre manipulación de respuestas seguras.
- Docencia y demostración de técnicas GRPO: ilustrar el uso de rollouts largos (32.768 tokens) y castigo por corte como mecanismo de control de longitud.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 8-10 GB para un modelo de 4B de parámetros, asumiendo pesos safetensors de 9,3 GB más overhead de activaciones; cifra estimada y no verificada.
- En cuantización de 8 bits: aproximadamente 4-6 GB de VRAM; en 4 bits, aproximadamente 3-4 GB, según implementación.
- GPU recomendadas: para GPU de servidor, A100 40 GB, H100 o H200 permiten batching amplio y contextos largos; para consumidor, RTX 4090 (24 GB) o RTX 4080 (16 GB) son suficientes en bf16 para una sola petición con contexto moderado.
- Opciones de despliegue: vLLM o TGI para servicio de alto rendimiento, llama.cpp y Ollama para entornos locales si se convierte a GGUF; el repo solo publica safetensors, por lo que la cuantización con llama.cpp requiere conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step260 | 4B (nomenclatura) | no disponible | sin benchmarks publicados | apache-2.0 | Hugging Face, checkpoint de investigación |
| Qwen/Qwen3.5-4B-Base | 4B (nomenclatura) | no disponible en esta ficha | no disponible | apache-2.0 | Hugging Face |
| Checkpoints homólogos del mismo pipeline (otras actualizaciones) | 4B (nomenclatura) | no disponible | no disponible | apache-2.0 | no disponible |

## Limitaciones y advertencias

- Es un checkpoint de investigación en un punto intermedio (actualización 260 de 1091), no un modelo finalizado ni validado para producción.
- El repositorio no publica resultados de benchmarks fiables, por lo que no hay evidencia de mejora medible frente al modelo base.
- La seguridad del modelo depende de un juez externo (Qwen3.8-27B con prompt H-Gen) que puede tener sus propios sesgos y errores de calibración; los grados 0-4 no están validados externamente.
- Riesgo de alucinación y sesgos: no disponibles en la información proporcionada; heredados del modelo base y de la mezcla de prompts concreta.
- Los rollouts se recortan a 32.768 tokens y los truncados reciben recompensa 0, lo que puede sesgar hacia respuestas cortas.
- Idiomas soportados no documentados.
- Licencia apache-2.0 favorable a uso comercial, pero el autor lo etiqueta explícitamente como "research checkpoint", por lo que se recomienda validación exhaustiva antes de usarlo en entornos de producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Qwen3.5-4B-Base-GRPO-Newmix-AgentBenign-JudgeHGen-lr1e-6-p16-step260
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
