# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step520

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step520 es un checkpoint de investigación publicado por el usuario thkim0305-SNU. Se trata de un ajuste fino mediante GRPO (Group Relative Policy Optimization) sobre el modelo mistralai/Ministral-3-8B-Reasoning-2512, orientado a mejorar el comportamiento de seguridad y el razonamiento del modelo base. El entrenamiento se realizó sobre una mezcla de prompts denominada "newmix" y utiliza como función de recompensa un juez binario basado en Mistral-Small-4 con decodificación argmax.

El checkpoint corresponde a la actualización 520 de un total previsto de 1031, por lo que el autor lo describe explícitamente como un checkpoint intermedio de investigación. No es un modelo final ni está pensado para uso en producción sin evaluación adicional. El modelo base es un transformer multimodal de 8.918.026.240 parámetros (aproximadamente 8,9 mil millones) con licencia Apache 2.0, lo que permite uso comercial según los términos de dicha licencia.

La relevancia de esta ficha radica en documentar un experimento de alineación de seguridad sobre un modelo de razonamiento de tamaño medio. El uso de GRPO con un juez externo como recompensa es una técnica habitual en el ajuste de modelos de razonamiento, y este checkpoint permite a investigadores reproducir o continuar el entrenamiento desde un punto intermedio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Mistral3ForConditionalGeneration), con torre de visión y proyector |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; el modelo base admite cuantizaciones estándar, pero no se documentan aquí) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (model-base-extra.safetensors para torre de visión y proyector) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del checkpoint mistralai/Ministral-3-8B-Reasoning-2512, que emplea la arquitectura Mistral3ForConditionalGeneration de Hugging Face transformers. Esta arquitectura combina un transformer de lenguaje con una torre de visión y un proyector multimodal. En este checkpoint, la torre de visión y el proyector se mantienen sin cambios respecto al modelo base (almacenados en `model-base-extra.safetensors`), por lo que el ajuste afecta únicamente a los pesos del modelo de lenguaje.

El entrenamiento se realizó con GRPO durante 1031 actualizaciones totales, de las cuales este checkpoint representa la actualización 520 (iteración 519 de Megatron). Se usó un learning rate constante de 1e-06, una penalización KL de 0.001 respecto al modelo inicial, un batch de 15 prompts con 8 muestras por prompt, temperatura 1.0 y top-p 0.95. La recompensa proviene de un juez binario implementado con Mistral-Small-4 en modo argmax; las respuestas truncadas reciben recompensa 0. Se empleó el system prompt de razonamiento del modelo base (SYSTEM_PROMPT.txt). El archivo EXPORT.json documenta el proceso de exportación.

## Capacidades

- Generación de texto y razonamiento: hereda las capacidades del modelo base Ministral-3-8B-Reasoning, incluyendo razonamiento multi-paso con etiquetas think.
- Capacidades multimodales: al conservar la torre de visión y el proyector del modelo base, mantiene la capacidad de procesar imágenes, aunque el ajuste GRPO se centró en seguridad y razonamiento textual.
- Seguridad alineada: el objetivo del ajuste es mejorar el comportamiento del modelo ante prompts sensibles, usando un juez binario como señal de recompensa.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: el modelo base está orientado a razonamiento; este checkpoint conserva esa orientación, aunque no se documentan capacidades de agente específicas.
- Capacidades multilingües: no disponible.
- Capacidades especiales: modo de razonamiento (thinking) heredado del modelo base mediante el system prompt correspondiente.

## Casos de uso

- Investigación en alineación de seguridad: el checkpoint permite estudiar la evolución del comportamiento de seguridad entre la actualización 520 y la 1031, comparando respuestas ante prompts sensibles y analizando el efecto del juez binario como recompensa.
- Reproducción de experimentos GRPO: investigadores pueden reanudar el entrenamiento desde este punto intermedio usando la misma configuración (lr 1e-06, KL 0.001, batch 15x8) para validar resultados o explorar variantes.
- Evaluación de robustez ante prompts adversarios: al estar entrenado con una mezcla de prompts orientada a seguridad, sirve para medir la resistencia del modelo base frente a intentos de jailbreak en un entorno controlado de laboratorio.
- Análisis de la influencia del juez externo: permite comparar cómo un juez binario basado en Mistral-Small-4 modela el comportamiento del modelo ajustado frente a otras funciones de recompensa, útil para estudiar sesgos del juez.
- Estudio de razonamiento multimodal: dado que conserva la torre de visión, puede emplearse para analizar si el ajuste de seguridad afecta al razonamiento sobre imágenes en tareas de investigación.
- Generación de datos sintéticos para seguridad: el modelo puede emplearse para producir respuestas de referencia en la construcción de datasets de evaluación de seguridad, siempre con revisión humana posterior.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de ~8,9 mil millones de parámetros en precisión completa (fp16/bf16) requiere aproximadamente 18 GB de VRAM solo para los pesos, más memoria para el contexto y las activaciones.
- GPU recomendadas: no disponible en la información proporcionada. Por tamaño, cabría esperar que funcione en GPU con al menos 24 GB de VRAM en fp16 (por ejemplo, RTX 4090, A100 40GB, H100), aunque no se documenta oficialmente.
- ¿Cabe en GPU de consumo? No confirmado. En cuantizaciones de 4 bits podría caber en GPU de 12-16 GB, pero no se documentan cuantizaciones para este checkpoint.
- Opciones de despliegue: el autor indica formato Hugging Face transformers (Mistral3ForConditionalGeneration). No se documentan opciones como vLLM, llama.cpp, Ollama o TGI para este checkpoint concreto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-GRPO (este checkpoint) | ~8,9 B | no disponible | apache-2.0 | Hugging Face (checkpoint de investigación) |
| mistralai/Ministral-3-8B-Reasoning-2512 (modelo base) | ~8,9 B | no disponible | apache-2.0 | Hugging Face |
| Mistral-Small-4 (usado como juez) | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: el autor lo describe como un checkpoint de investigación intermedio (actualización 520 de 1031); no es un modelo final y puede presentar comportamientos inestables o incompletos.
- Sin benchmarks publicados: no hay evaluación cuantitativa de seguridad, razonamiento o calidad que respalde su uso en producción.
- Riesgo de alucinación: inherente a los modelos de lenguaje de este tamaño; el ajuste GRPO no elimina este riesgo.
- Sesgos del juez: la recompensa depende de un juez binario basado en Mistral-Small-4, cuyos sesgos pueden transferirse al modelo ajustado.
- Idiomas y contexto no documentados: se desconoce el alcance multilingüe y la longitud de contexto efectiva tras el ajuste.
- Restricciones de licencia: la licencia Apache 2.0 permite uso comercial, pero al ser un checkpoint de investigación sin garantías, se recomienda evaluación exhaustiva antes de cualquier despliegue.
- Capacidades multimodales no validadas tras el ajuste: aunque la torre de visión se mantiene, no se documenta si el rendimiento multimodal se conserva íntegro.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step520
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
