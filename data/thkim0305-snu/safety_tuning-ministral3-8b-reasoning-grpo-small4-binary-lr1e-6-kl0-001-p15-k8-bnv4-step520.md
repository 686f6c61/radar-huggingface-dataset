# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step520

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step520 es un checkpoint de investigación publicado por el usuario thkim0305-SNU (Universidad Nacional de Seúl). Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) sobre el modelo mistralai/Ministral-3-8B-Reasoning-2512, orientado a mejorar el razonamiento de seguridad (safety reasoning) del modelo base. El entrenamiento utiliza una mezcla de prompts denominada newmix y un juez binario basado en Mistral-Small-4 con decodificación argmax como función de recompensa.

El checkpoint corresponde a la actualización 520 de un total de 1031 planificadas, por lo que el autor lo describe explícitamente como un checkpoint intermedio y no como el resultado final del proceso de entrenamiento. Esta naturaleza intermedia es relevante para cualquier evaluador: los pesos representan un estado parcial del ajuste, no una versión consolidada y validada del modelo.

Con 8.918.026.240 parámetros (aproximadamente 8,9 mil millones) y una arquitectura Mistral3 multimodal (Mistral3ForConditionalGeneration), el modelo hereda las capacidades del base, incluyendo el modo de razonamiento con etiquetas think. La licencia Apache 2.0 facilita su reutilización, aunque la ausencia de benchmarks publicados y de documentación sobre idiomas o rendimiento limita seriamente su evaluación objetiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mistral3 (Mistral3ForConditionalGeneration), transformer multimodal con torre de visión |
| Parametros totales | 8.918.026.240 (~8,9 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, presumiblemente BF16/FP16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512, un transformer denso de Mistral AI con torre de visión y proyector multimodal, diseñado para tareas de razonamiento con etiquetas think. Sobre esta base se aplica un ajuste fino con GRPO, un algoritmo de optimización de política de refuerzo que genera múltiples muestras por prompt y las compara mediante una función de recompensa. En este caso, la recompensa la otorga un juez binario basado en Mistral-Small-4 en modo argmax: los prompts benignos se evalúan con un prompt específico (v4 benign prompt) y las respuestas truncadas reciben recompensa cero.

Los hiperparámetros documentados son: tasa de aprendizaje constante de 1e-6, penalización KL de 0.001 respecto al modelo inicial, lotes de 15 prompts con 8 muestras cada uno, temperatura 1.0 y top-p 0.95. El entrenamiento total previsto es de 1031 actualizaciones; este checkpoint corresponde a la actualización 520 (iteración Megatron 519). La torre de visión y el proyector se mantienen sin cambios respecto al base y se almacenan en `model-base-extra.safetensors`. No se documentan el volumen de tokens de entrenamiento, la composición detallada del dataset newmix ni si hubo fases adicionales de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento multi-paso, heredados de Ministral-3-8B-Reasoning-2512, con modo de razonamiento mediante etiquetas think.
- Razonamiento de seguridad: el objetivo declarado del ajuste es mejorar la calidad del razonamiento en torno a peticiones sensibles y prompts benignos.
- Capacidades multimodales de visión (torre de visión y proyector intactos respecto al base), aunque no se documenta su comportamiento tras el ajuste.
- Soporte de tool calling y function calling: no disponible en la información proporcionada para este checkpoint.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible; el modelo base es multilingüe, pero no se especifican los idiomas cubiertos tras el ajuste.

## Casos de uso

- Investigación en alineación y seguridad: el checkpoint sirve para estudiar el efecto de GRPO con un juez binario externo sobre el razonamiento de seguridad de un modelo de 8,9 B, comparando el estado en la actualización 520 con el base y con el checkpoint final (1031).
- Evaluación de metodologías de recompensa: permite analizar cómo un juez Mistral-Small-4 en modo argmax moldea las respuestas, incluyendo el tratamiento de respuestas truncadas con recompensa cero.
- Reproducción de experimentos: los hiperparámetros documentados (lr 1e-6, KL 0.001, 15x8 muestras, temperatura 1.0, top-p 0.95) permiten replicar el pipeline de entrenamiento en entornos de investigación con infraestructura Megatron.
- Análisis de la evolución del entrenamiento: al ser un checkpoint intermedio, es útil para trazar curvas de aprendizaje y detectar degradación o colapso de la política antes de la convergencia.
- Filtrado y moderación de contenido en prototipos: el ajuste orientado a seguridad puede emplearse como componente experimental en pipelines de clasificación de peticiones sensibles, siempre con validación adicional y sin asumir robustez en producción.
- Base para ajustes posteriores: al conservar la licencia Apache 2.0 y el formato transformers, puede servir como punto de partida para experimentos de safety tuning con otros jueces o mezclas de prompts.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 8,9 B parámetros, en BF16 se requieren aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; en cuantización de 8 bits, en torno a 9-10 GB; en 4 bits, alrededor de 5-6 GB (estimaciones teóricas, no verificadas para este checkpoint).
- GPU recomendadas: A100 40/80 GB o H100 para inferencia en BF16 sin cuantizar; RTX 4090 (24 GB) para BF16 ajustado o cuantización de 8 bits; GPUs consumer de 12-16 GB solo con cuantización de 4 bits.
- Cabe en GPU consumer: sí, en RTX 4090 y GPUs con 16 GB o más mediante cuantización; no se garantiza en GPUs de 8 GB.
- Opciones de despliegue: transformers (formato nativo Mistral3ForConditionalGeneration); vLLM, TGI, llama.cpp u Ollama no están documentados para este checkpoint y requerirían conversión o verificación previa.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (Safety_Tuning-Ministral3-8B-Reasoning-GRPO) | ~8,9 B | no disponible | Apache 2.0 | Checkpoint intermedio de GRPO para safety reasoning; sin benchmarks |
| mistralai/Ministral-3-8B-Reasoning-2512 | ~8,9 B | no disponible | Apache 2.0 (según base) | Modelo base oficial de Mistral AI, con razonamiento y visión; referencia directa |
| Mistral-Small-4 | no disponible | no disponible | no disponible | Usado como juez binario en el entrenamiento; no es un modelo comparable en tamaño |
| Alternativas de 8 B con safety tuning | no disponible | no disponible | no disponible | No se dispone de datos verificables para una comparación cuantitativa |

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde a la actualización 520 de 1031; el autor lo etiqueta como research checkpoint y advierte de que no es el resultado final.
- Ausencia total de benchmarks: no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de seguridad que permitan validar el rendimiento.
- Riesgo de alucinación: inherente a los modelos de lenguaje; sin evaluaciones específicas no puede acotarse para este checkpoint.
- Sesgos: no documentados; el ajuste con un juez automático puede introducir sesgos del juez (Mistral-Small-4) en la política resultante.
- Idiomas: no se especifican los idiomas soportados ni la cobertura multilingüe tras el ajuste.
- Contexto: no se documenta la longitud de contexto efectiva del checkpoint.
- Uso comercial: la licencia Apache 2.0 lo permite, pero al tratarse de un checkpoint de investigación sin validación, no es recomendable para producción sin evaluación previa.
- Dependencia del juez: la calidad del ajuste depende del juez binario y del prompt benigno v4; cambios en el juez alterarían el comportamiento esperado.
- Respuestas truncadas: reciben recompensa cero durante el entrenamiento, lo que puede sesgar la longitud de las respuestas generadas.
- Repositorio sin descargas ni interacción: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia comunitaria disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-bnv4-step520
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- Perfil del autor: https://huggingface.co/thkim0305-SNU
- Paper de GRPO (DeepSeekMath): https://arxiv.org/abs/2402.03300
- Documentación de Mistral AI: https://docs.mistral.ai
