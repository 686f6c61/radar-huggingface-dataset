# thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step390

## Resumen

Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step390 es un checkpoint de ajuste fino del modelo mistralai/Ministral-3-8B-Reasoning-2512, desarrollado por el usuario thkim0305-SNU. Se trata de un experimento de investigación centrado en el alineamiento de seguridad mediante aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization), aplicado sobre la mezcla de prompts denominada "newmix". El objetivo es mejorar el razonamiento de seguridad del modelo base sin degradar sus capacidades originales, manteniendo una divergencia KL controlada respecto al modelo de partida.

El modelo conserva la arquitectura Mistral3ForConditionalGeneration del base, con aproximadamente 8.918 millones de parámetros totales (8,9 mil millones) y un repositorio de 17,9 GB en formato safetensors. La torre de visión y el proyector multimodal permanecen intactos respecto al modelo original, almacenados en el fichero `model-base-extra.safetensors`. La licencia es Apache 2.0.

Este checkpoint corresponde a la actualización 390 de un total de 1031 planificadas, por lo que el autor lo describe explícitamente como un checkpoint intermedio de investigación y no como un modelo final. Su relevancia radica en documentar la metodología de safety tuning con GRPO sobre modelos de razonamiento y en servir como referencia para investigadores interesados en alineamiento de seguridad con jueces automáticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Mistral3ForConditionalGeneration (Mistral3) |
| Parametros totales | 8.918.026.240 (~8,9 mil millones) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (el modelo base Mistral es multilingue, pero no se detalla en esta ficha) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); incluye `model-base-extra.safetensors` con torre de vision y proyector sin cambios |

## Arquitectura y entrenamiento

El modelo parte de Ministral-3-8B-Reasoning-2512, un transformer multimodal de la familia Mistral3 que integra una torre de visión y un proyector para entrada de imágenes, además del decodificador de lenguaje. En este checkpoint, la torre de visión y el proyector se conservan sin modificar respecto al base y se exportan por separado en `model-base-extra.safetensors`, mientras que el resto de pesos se ajustan mediante GRPO.

El entrenamiento de safety tuning se realizó sobre la mezcla de prompts "newmix" con los siguientes hiperparámetros: tasa de aprendizaje constante de 1e-6, coeficiente KL de 0.001 respecto al modelo inicial (f92c85ca), batch de 15 prompts por 8 muestras (120 generaciones por actualización), muestreo con temperatura 1.0 y top-p 0.95. La función de recompensa emplea un juez binario basado en Mistral-Small-4 con decodificación argmax; las respuestas truncadas reciben recompensa cero. Se utiliza el system prompt de razonamiento documentado en `SYSTEM_PROMPT.txt`. El proceso total planificado es de 1031 actualizaciones, y este checkpoint corresponde a la actualización 390 (iteración Megatron 389). El fichero `EXPORT.json` registra los detalles de la exportación.

## Capacidades

- Generación de texto y razonamiento de seguridad: el ajuste GRPO se orienta específicamente a mejorar las respuestas del modelo ante prompts sensibles.
- Razonamiento multi-paso: hereda del base Ministral-3-8B-Reasoning la capacidad de generar cadenas de razonamiento (etiquetas think) antes de la respuesta final.
- Capacidades multimodales: al conservar la torre de visión y el proyector originales, mantiene la entrada de imágenes del modelo base.
- Generación de código y matemáticas: capacidades heredadas del base, no evaluadas específicamente en este checkpoint.
- Multilingüismo: potencialmente heredado del base Mistral, aunque no se documenta en esta ficha.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para este checkpoint.

## Casos de uso

- Investigación en alineamiento de seguridad: el checkpoint sirve como referencia intermedia para estudiar la evolución del comportamiento de seguridad a lo largo del entrenamiento GRPO, comparando las actualizaciones 390 con las 1031 finales.
- Evaluación de metodologías GRPO: permite reproducir y analizar el efecto de hiperparámetros concretos (lr 1e-6, KL 0.001, batch 15x8) sobre la seguridad del modelo.
- Análisis de jueces automáticos: útil para estudiar el impacto de un juez binario basado en Mistral-Small-4 con recompensa cero ante truncamiento en la calidad final del modelo.
- Filtrado y moderación de contenido: el modelo puede emplearse en pipelines de clasificación o reescritura de respuestas sensibles, siempre con validación humana adicional.
- Base para ajustes posteriores: al ser un checkpoint intermedio con licencia Apache 2.0, puede servir como punto de partida para experimentos de safety tuning propios.
- Investigación multimodal con foco en seguridad: al conservar la torre de visión, permite estudiar cómo el ajuste de seguridad afecta a entradas de imagen y texto combinadas.
- Docencia y divulgación: ejemplo práctico de un pipeline completo de RLHF/GRPO con juez automático y control KL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 18 GB solo para pesos, más overhead de activaciones y caché KV; se recomienda un mínimo de 24 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 9-10 GB de pesos, con overhead adicional.
- VRAM estimada en cuantización de 4 bits: alrededor de 5-6 GB de pesos, con overhead adicional.
- GPU recomendadas: A100 40/80 GB, H100 80 GB para FP16 sin cuantizar; RTX 4090 (24 GB) o RTX A6000 (48 GB) para FP16 con margen; GPUs consumer de 16 GB (RTX 4080, 4070 Ti Super) solo con cuantización de 8 o 4 bits.
- Cabe en GPU consumer: sí, en configuraciones cuantizadas de 4-8 bits en GPUs de 16-24 GB.
- Opciones de despliegue: transformers (Mistral3ForConditionalGeneration), vLLM, TGI y llama.cpp/Ollama si se generan conversiones GGUF (no publicadas en el repo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Safety_Tuning-Ministral3-8B-Reasoning-GRPO (este) | ~8,9 B | no disponible | Apache 2.0 | Hugging Face (checkpoint intermedio, 0 descargas) | Checkpoint de investigación en step 390 de 1031 |
| mistralai/Ministral-3-8B-Reasoning-2512 | ~8,9 B | no disponible | Apache 2.0 | Hugging Face (modelo base oficial) | Modelo base sin safety tuning GRPO |
| Mistral-Small-4 (juez) | no disponible | no disponible | no disponible | no disponible | Usado como juez binario en el entrenamiento; no es un modelo comparable en tamaño |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Checkpoint intermedio: el autor indica explícitamente que este modelo es de investigación y que el resultado final corresponde al step 1031, no a este step 390.
- Sin benchmarks publicados: no hay evaluación cuantitativa de seguridad, utilidad o regresiones respecto al base.
- Riesgo de alucinación: inherente a los modelos de lenguaje; el ajuste de seguridad no elimina este comportamiento.
- Sesgos: no documentados; el modelo base Mistral puede presentar sesgos de género, idioma y cultura no evaluados en este checkpoint.
- Idiomas: no se especifica la cobertura lingüística del ajuste de seguridad; el entrenamiento con juez en inglés puede sesgar el comportamiento hacia ese idioma.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el estado intermedio del checkpoint desaconseja su uso en producción.
- Dependencia multimodal: requiere cargar `model-base-extra.safetensors` junto con los pesos principales; un uso incorrecto puede degradar las capacidades de visión.
- Juez automático: la recompensa binaria con truncamiento a cero puede introducir artefactos en el comportamiento final (por ejemplo, respuestas más cortas o evasivas).
- Sin datos de descargas ni validación comunitaria: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia externa sobre su calidad.

## Enlaces

- Hugging Face: https://huggingface.co/thkim0305-SNU/Safety_Tuning-Ministral3-8B-Reasoning-GRPO-Small4-binary-lr1e-6-kl0.001-p15-k8-trunc0-step390
- Modelo base: https://huggingface.co/mistralai/Ministral-3-8B-Reasoning-2512
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la información proporcionada.
