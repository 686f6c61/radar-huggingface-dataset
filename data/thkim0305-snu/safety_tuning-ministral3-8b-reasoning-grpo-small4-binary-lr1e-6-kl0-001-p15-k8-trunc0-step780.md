# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step780

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step780 es un checkpoint de investigación publicado por el usuario thkim0305-SNU. Se trata de un ajuste fino del modelo mistralai/Ministral-3-8B-Reasoning-2512 (8.918.026.240 parámetros) orientado a reforzar el razonamiento de seguridad mediante GRPO (Group Relative Policy Optimization), una variante de aprendizaje por refuerzo sin modelo crítico separado que estima la ventaja a partir de la recompensa relativa dentro de un grupo de muestras.

El modelo parte de la arquitectura Mistral 3, con pesos en formato safetensors y una torre de visión más proyector heredados sin cambios del modelo base. El entrenamiento se realizó sobre la mezcla de prompts "newmix" con un juez binario basado en Mistral-Small-4 en modo argmax, learning rate constante de 1e-6 y una penalización KL de 0.001 respecto al modelo inicial. El checkpoint corresponde a la actualización 780 de un total de 1031, por lo que el propio autor lo describe como un checkpoint intermedio de investigación.

Su relevancia es acotada: no es un modelo de producción ni un lanzamiento oficial, sino un artefacto de experimentación que documenta una receta de alineación de seguridad sobre un modelo de razonamiento. Resulta útil para investigadores que quieran reproducir o analizar el efecto del GRPO con juez binario en el comportamiento de seguridad de un modelo de 8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mistral 3 (Mistral3ForConditionalGeneration), con torre de visión |
| Parametros totales | 8.918.026.240 |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (incluye model-base-extra.safetensors con torre de visión y proyector sin cambios) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del base Ministral-3-8B-Reasoning-2512: un transformer denso de aproximadamente 8.900 millones de parámetros con una torre de visión y un proyector multimodal, cargable mediante la clase Mistral3ForConditionalGeneration de transformers. El ajuste no modifica la torre de visión ni el proyector, que se conservan como tensores del modelo base en el fichero model-base-extra.safetensors.

El entrenamiento aplica GRPO durante 1031 actualizaciones totales, de las cuales este checkpoint recoge la 780 (iteración Megatron 779). La configuración incluye learning rate constante de 1e-6, penalización KL de 0.001 frente al modelo inicial, lotes de 15 prompts con 8 muestras cada uno, muestreo con temperatura 1.0 y top-p 0.95, y una función de recompensa basada en un juez binario (Mistral-Small-4 en modo argmax) que asigna recompensa cero a las respuestas truncadas. Se emplea el system prompt de razonamiento del modelo base (SYSTEM_PROMPT.txt). El fichero EXPORT.json documenta el proceso de exportación.

## Capacidades

- Generación de texto y razonamiento en modo thinking, heredado del modelo base Ministral-3-8B-Reasoning.
- Razonamiento orientado a seguridad: el ajuste GRPO busca mejorar la calidad de las respuestas en escenarios sensibles según el criterio del juez binario.
- Capacidades multimodales potenciales por la presencia de torre de visión y proyector, aunque no se documenta su uso tras el ajuste.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Investigación en alineación de seguridad: el checkpoint permite analizar cómo evoluciona el comportamiento de un modelo de razonamiento bajo GRPO con juez binario, comparando la actualización 780 con el modelo inicial y con el checkpoint final (1031).
- Reproducción de recetas de RLHF/GRPO: sirve como referencia para replicar la configuración (lr 1e-6, KL 0.001, 15x8 muestras) en otros modelos de tamaño similar.
- Evaluación de jueces automáticos: útil para estudiar el sesgo y la estabilidad de un juez binario basado en Mistral-Small-4 cuando se usa como función de recompensa.
- Estudio de la degradación por truncamiento: el diseño que asigna recompensa cero a respuestas truncadas permite investigar el equilibrio entre longitud de respuesta y calidad.
- Experimentación académica con modelos multimodales de 8B: al conservar la torre de visión, puede emplearse en pruebas controladas de razonamiento sobre entradas visuales.
- Base para ajustes posteriores de seguridad: punto de partida intermedio para continuar el entrenamiento hasta la actualización 1031 o para aplicar técnicas complementarias de alineación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en precisión completa (bf16/fp16): en torno a 18 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda al menos 24 GB.
- Cuantización a 8 bits: aproximadamente 9-10 GB de pesos, viable en GPU consumer de 12-16 GB.
- Cuantización a 4 bits: aproximadamente 5-6 GB de pesos, viable en GPU consumer de 8 GB o superiores.
- GPU recomendadas: A100 40/80 GB, H100, L40S para producción; RTX 4090 (24 GB) o RTX 3090 para inferencia en bf16 ajustada; RTX 4070 Ti / 4080 para cuantización 8 o 4 bits.
- Cabe en GPU consumer: sí, con cuantización; en bf16 requiere al menos 24 GB.
- Opciones de despliegue: transformers (Mistral3ForConditionalGeneration), vLLM y TGI si soportan la arquitectura Mistral 3; llama.cpp/Ollama requerirían conversión a GGUF, no documentada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-GRPO (este) | 8,9B | no disponible | apache-2.0 | Checkpoint intermedio de investigación, ajuste GRPO de seguridad |
| mistralai/Ministral-3-8B-Reasoning-2512 | 8,9B | no disponible | apache-2.0 | Modelo base oficial, sin ajuste de seguridad específico |
| Mistral-Small-4 | no disponible | no disponible | no disponible | Usado como juez binario en el entrenamiento; no es un modelo comparable en tamaño |

No se dispone de datos de rendimiento comparado en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: el autor indica explícitamente que es un checkpoint de investigación y que el estado final corresponde a la actualización 1031, no a la 780.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora en seguridad ni de ausencia de regresiones en capacidades generales.
- Riesgo de alucinación: inherente a los modelos de razonamiento del base; el ajuste GRPO con juez binario no garantiza corrección factual.
- Sesgos del juez: la recompensa depende de un único juez (Mistral-Small-4 en argmax), lo que puede introducir sesgos sistemáticos en el comportamiento aprendido.
- Idiomas y contexto no documentados: no se especifican los idiomas cubiertos ni la ventana de contexto efectiva tras el ajuste.
- Uso comercial: la licencia apache-2.0 lo permite, pero al ser un artefacto de investigación sin evaluación de seguridad formal, no se recomienda su despliegue en producción sin auditoría previa.
- Descargas y validación comunitaria: cero descargas y cero likes en el momento de la consulta, sin validación externa conocida.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step780
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
